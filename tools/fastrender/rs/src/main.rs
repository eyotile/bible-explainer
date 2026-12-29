//! fastraster: a tiny frame compositor in the spirit of fframes' layer cache (written from scratch, no fframes code).
//! Reads one JSON object per line on stdin and writes one RGBA frame (W*H*4 bytes) per line to stdout.
//!
//! line = {"shots":[{"op":1.0,"passes":[pass,...]}]}
//! pass = {"cache":"<key>","file":"<static.svg>","scale":1.5,"m":[sx,ky,kx,sy,tx,ty]}   draw a cached raster with matrix m
//!      | {"svg":"<svg ...>...</svg>"}                                                    render live SVG on top
//! A cached raster is the static part of a layer, rasterized once by resvg and then only re-projected per frame.
use resvg::{tiny_skia, usvg};
use std::collections::HashMap;
use std::io::{BufRead, BufWriter, Write};
use std::sync::{Arc, Mutex};
use std::time::Instant;

fn resolvers(res_dir: &str) -> usvg::Resolvers<'static> {
    let mut r = usvg::Resolvers::default();
    // read each referenced image file once; usvg would otherwise re-read it from disk on every frame
    let files: Arc<Mutex<HashMap<String, Arc<Vec<u8>>>>> = Arc::default();
    let dir = res_dir.to_string();
    r.image_href.resolve_string = Box::new(move |href: &str, _o: &usvg::Options, _r: &usvg::Resolvers| {
        let mut f = files.lock().unwrap();
        let data = f
            .entry(href.to_string())
            .or_insert_with(|| Arc::new(std::fs::read(std::path::Path::new(&dir).join(href)).unwrap_or_default()))
            .clone();
        if href.ends_with(".png") {
            Some(usvg::ImageKind::PNG(data))
        } else if href.ends_with(".jpg") || href.ends_with(".jpeg") {
            Some(usvg::ImageKind::JPEG(data))
        } else {
            None
        }
    });
    r
}

/// Fast path for the usual camera move (translate + uniform scale, no rotation): bilinear resample of a cached
/// premultiplied RGBA raster straight onto the frame with source-over (SWAR: two 8-bit channels per u32 op),
/// skipping fully transparent texels and copying opaque ones. Returns false on rotation/skew (caller uses tiny-skia).
fn project(dst: &mut tiny_skia::Pixmap, src: &tiny_skia::Pixmap, m: &[f32], op: f32, aff: bool) -> bool {
    if m[1].abs() > 1e-6 || m[2].abs() > 1e-6 || m[0] <= 0.0 || m[3] <= 0.0 {
        return aff && project_affine(dst, src, m, op);
    }
    const MASK: u32 = 0x00FF_00FF;
    #[inline(always)]
    fn lerp(a: u32, b: u32, w: u32) -> u32 {
        let rb = (((a & MASK) * (256 - w) + (b & MASK) * w) >> 8) & MASK;
        let ag = ((((a >> 8) & MASK) * (256 - w) + ((b >> 8) & MASK) * w) >> 8) & MASK;
        rb | (ag << 8)
    }
    let opw = (op.clamp(0.0, 1.0) * 256.0).round() as u32;
    let (dw, dh) = (dst.width() as usize, dst.height() as usize);
    let (sw, sh) = (src.width() as i64, src.height() as i64);
    let s: &[u32] = unsafe { std::slice::from_raw_parts(src.data().as_ptr() as *const u32, (sw * sh) as usize) };
    let d: &mut [u32] = unsafe { std::slice::from_raw_parts_mut(dst.data_mut().as_mut_ptr() as *mut u32, dw * dh) };
    let at = |x: i64, y: i64| -> u32 { if x < 0 || y < 0 || x >= sw || y >= sh { 0 } else { s[(y * sw + x) as usize] } };
    // only visit the destination rectangle the source can reach
    let xa = ((m[4] - m[0]).floor().max(0.0) as usize).min(dw);
    let xb = ((m[4] + m[0] * (sw as f32 + 1.0)).ceil().max(0.0) as usize).min(dw);
    let ya = ((m[5] - m[3]).floor().max(0.0) as usize).min(dh);
    let yb = ((m[5] + m[3] * (sh as f32 + 1.0)).ceil().max(0.0) as usize).min(dh);
    if xa >= xb || ya >= yb { return true; }
    let mut xs: Vec<(i64, u32)> = Vec::with_capacity(xb - xa);
    for x in xa..xb {
        let fx = (x as f32 + 0.5 - m[4]) / m[0] - 0.5;
        let x0 = fx.floor() as i64;
        xs.push(if x0 < -1 || x0 >= sw { (-2, 0) } else { (x0, ((fx - x0 as f32) * 256.0) as u32) });
    }
    for y in ya..yb {
        let fy = (y as f32 + 0.5 - m[5]) / m[3] - 0.5;
        let y0 = fy.floor() as i64;
        if y0 < -1 || y0 >= sh { continue; }
        let wy = ((fy - y0 as f32) * 256.0) as u32;
        let inside_y = y0 >= 0 && y0 + 1 < sh;
        let (r0, r1) = if inside_y { ((y0 * sw) as usize, ((y0 + 1) * sw) as usize) } else { (0, 0) };
        let drow = &mut d[y * dw..(y + 1) * dw];
        for (i, &(x0, wx)) in xs.iter().enumerate() {
            let x = xa + i;
            if x0 == -2 { continue; }
            let (a, b, c, e) = if inside_y && x0 >= 0 && x0 + 1 < sw {
                let i = x0 as usize;
                (s[r0 + i], s[r0 + i + 1], s[r1 + i], s[r1 + i + 1])
            } else {
                (at(x0, y0), at(x0 + 1, y0), at(x0, y0 + 1), at(x0 + 1, y0 + 1))
            };
            if (a | b | c | e) == 0 { continue; }
            let mut px = lerp(lerp(a, b, wx), lerp(c, e, wx), wy);
            if opw < 256 { px = lerp(0, px, opw); }
            let sa = px >> 24;
            if sa >= 255 { drow[x] = px; continue; }
            let dp = drow[x];
            let inv = 255 - sa;
            let rb = (((dp & MASK) * inv + 0x0080_0080) >> 8) & MASK;
            let ag = ((((dp >> 8) & MASK) * inv + 0x0080_0080) >> 8) & MASK;
            drow[x] = px.wrapping_add(rb | (ag << 8));
        }
    }
    true
}

/// Any affine m (rotation, skew: the handheld roll, sway strips): bilinear resample by walking the inverse map along each
/// destination row, same texel blend and source-over as `project`. Only used when the frame says "aff" (cinematic
/// stories), so older stories keep tiny-skia's path pixel for pixel.
fn project_affine(dst: &mut tiny_skia::Pixmap, src: &tiny_skia::Pixmap, m: &[f32], op: f32) -> bool {
    const MASK: u32 = 0x00FF_00FF;
    #[inline(always)]
    fn lerp(a: u32, b: u32, w: u32) -> u32 {
        let rb = (((a & MASK) * (256 - w) + (b & MASK) * w) >> 8) & MASK;
        let ag = ((((a >> 8) & MASK) * (256 - w) + ((b >> 8) & MASK) * w) >> 8) & MASK;
        rb | (ag << 8)
    }
    let det = (m[0] as f64) * (m[3] as f64) - (m[1] as f64) * (m[2] as f64);
    if det.abs() < 1e-12 { return true; }
    let (a, b, c, d, e, f) = (m[0] as f64, m[1] as f64, m[2] as f64, m[3] as f64, m[4] as f64, m[5] as f64);
    // inverse: sx = ia*x + ic*y + ie ; sy = ib*x + id*y + iff
    let (ia, ib, ic, id) = (d / det, -b / det, -c / det, a / det);
    let (ie, iff) = ((c * f - d * e) / det, (b * e - a * f) / det);
    let opw = (op.clamp(0.0, 1.0) * 256.0).round() as u32;
    let (dw, dh) = (dst.width() as i64, dst.height() as i64);
    let (sw, sh) = (src.width() as i64, src.height() as i64);
    let s: &[u32] = unsafe { std::slice::from_raw_parts(src.data().as_ptr() as *const u32, (sw * sh) as usize) };
    let dd: &mut [u32] = unsafe { std::slice::from_raw_parts_mut(dst.data_mut().as_mut_ptr() as *mut u32, (dw * dh) as usize) };
    let at = |x: i64, y: i64| -> u32 { if x < 0 || y < 0 || x >= sw || y >= sh { 0 } else { s[(y * sw + x) as usize] } };
    let (mut x0, mut y0, mut x1, mut y1) = (f64::MAX, f64::MAX, f64::MIN, f64::MIN);
    for (px, py) in [(-1.0, -1.0), (sw as f64 + 1.0, -1.0), (-1.0, sh as f64 + 1.0), (sw as f64 + 1.0, sh as f64 + 1.0)] {
        let (qx, qy) = (a * px + c * py + e, b * px + d * py + f);
        x0 = x0.min(qx); y0 = y0.min(qy); x1 = x1.max(qx); y1 = y1.max(qy);
    }
    let xa = (x0.floor().max(0.0) as i64).min(dw); let xb = (x1.ceil().max(0.0) as i64).min(dw);
    let ya = (y0.floor().max(0.0) as i64).min(dh); let yb = (y1.ceil().max(0.0) as i64).min(dh);
    // 16.16 fixed point walk along each row (no float work per pixel)
    const ONE: f64 = 65536.0;
    let (dxs, dys) = ((ia * ONE).round() as i64, (ib * ONE).round() as i64);
    let (swf, shf) = ((sw as i64) << 16, (sh as i64) << 16);
    for y in ya..yb {
        let py = y as f64 + 0.5;
        let mut fx = ((ia * (xa as f64 + 0.5) + ic * py + ie - 0.5) * ONE).round() as i64;
        let mut fy = ((ib * (xa as f64 + 0.5) + id * py + iff - 0.5) * ONE).round() as i64;
        let row = (y * dw) as usize;
        for x in xa..xb {
            let (gx, gy) = (fx, fy);
            fx += dxs; fy += dys;
            if gx < -65536 || gy < -65536 || gx >= swf || gy >= shf { continue; }
            let (xi, yi) = (gx >> 16, gy >> 16);
            let (wx, wy) = (((gx >> 8) & 255) as u32, ((gy >> 8) & 255) as u32);
            let (p, q, r, t) = if xi >= 0 && yi >= 0 && xi + 1 < sw && yi + 1 < sh {
                let i = (yi * sw + xi) as usize;
                unsafe { (*s.get_unchecked(i), *s.get_unchecked(i + 1), *s.get_unchecked(i + sw as usize), *s.get_unchecked(i + sw as usize + 1)) }
            } else {
                (at(xi, yi), at(xi + 1, yi), at(xi, yi + 1), at(xi + 1, yi + 1))
            };
            if (p | q | r | t) == 0 { continue; }
            let mut px = if (p & q & r & t) >> 24 == 255 && p == q && p == r && p == t { p } else { lerp(lerp(p, q, wx), lerp(r, t, wx), wy) };
            if opw < 256 { px = lerp(0, px, opw); }
            let sa = px >> 24;
            let k = row + x as usize;
            if sa >= 255 { dd[k] = px; continue; }
            let dp = dd[k];
            let inv = 255 - sa;
            let rb = (((dp & MASK) * inv + 0x0080_0080) >> 8) & MASK;
            let ag = ((((dp >> 8) & MASK) * inv + 0x0080_0080) >> 8) & MASK;
            dd[k] = px.wrapping_add(rb | (ag << 8));
        }
    }
    true
}

/// Horizontal motion blur of a whole shot (whip): three box passes approximate a Gaussian of `sigma` px (premultiplied).
fn hblur(pm: &mut tiny_skia::Pixmap, sigma: f32) {
    if sigma < 0.5 { return; }
    let (w, h) = (pm.width() as usize, pm.height() as usize);
    let r = (((12.0 * sigma * sigma / 3.0 + 1.0).sqrt() - 1.0) / 2.0).round().max(1.0) as usize;
    let data = pm.data_mut();
    let mut tmp = vec![0u8; w * 4];
    let n = (2 * r + 1) as u32;
    for _pass in 0..3 {
        for y in 0..h {
            let row = &mut data[y * w * 4..(y + 1) * w * 4];
            tmp.copy_from_slice(row);
            for ch in 0..4 {
                let px = |i: i64| -> u32 { tmp[(i.clamp(0, w as i64 - 1) as usize) * 4 + ch] as u32 };
                let mut acc: u32 = 0;
                for i in -(r as i64)..=(r as i64) { acc += px(i); }
                for x in 0..w {
                    row[x * 4 + ch] = ((acc + n / 2) / n) as u8;
                    acc += px(x as i64 + r as i64 + 1);
                    acc -= px(x as i64 - r as i64);
                }
            }
        }
    }
}

/// CSS `grayscale(g) brightness(b)` on the scene (the explainer's grey beat), applied before overlays.
fn grey(frame: &mut tiny_skia::Pixmap, j: &serde_json::Value) {
    let Some(g) = j["grey"].as_array() else { return };
    let (gr, br) = (g[0].as_f64().unwrap_or(0.0) as f32, g[1].as_f64().unwrap_or(1.0) as f32);
    for px in frame.data_mut().chunks_exact_mut(4) {
        let (r, gg, b) = (px[0] as f32, px[1] as f32, px[2] as f32);
        // the CSS grayscale matrix
        let nr = (0.2126 + 0.7874 * (1.0 - gr)) * r + (0.7152 - 0.7152 * (1.0 - gr)) * gg + (0.0722 - 0.0722 * (1.0 - gr)) * b;
        let ng = (0.2126 - 0.2126 * (1.0 - gr)) * r + (0.7152 + 0.2848 * (1.0 - gr)) * gg + (0.0722 - 0.0722 * (1.0 - gr)) * b;
        let nb = (0.2126 - 0.2126 * (1.0 - gr)) * r + (0.7152 - 0.7152 * (1.0 - gr)) * gg + (0.0722 + 0.9278 * (1.0 - gr)) * b;
        px[0] = (nr * br).clamp(0.0, 255.0) as u8; px[1] = (ng * br).clamp(0.0, 255.0) as u8; px[2] = (nb * br).clamp(0.0, 255.0) as u8;
    }
}

/// Source-over of `src` onto `dst`, only inside the columns [x0, x1) (fractional edges get partial coverage, like the
/// browser's anti-aliased clipPath). Both are premultiplied RGBA. Used by the light-seam wipe.
fn clip_over(dst: &mut tiny_skia::Pixmap, src: &tiny_skia::Pixmap, x0: f32, x1: f32, op: f32) {
    let (w, h) = (dst.width() as usize, dst.height() as usize);
    let c0 = (x0.max(0.0).floor() as usize).min(w);
    let c1 = (x1.min(w as f32).ceil().max(0.0) as usize).min(w);
    if c1 <= c0 { return; }
    let cov: Vec<f32> = (c0..c1).map(|c| ((c as f32 + 1.0).min(x1) - (c as f32).max(x0)).clamp(0.0, 1.0) * op.clamp(0.0, 1.0)).collect();
    let s = src.data();
    let d = dst.data_mut();
    for y in 0..h {
        for (k, c) in (c0..c1).enumerate() {
            let a = cov[k];
            if a <= 0.0 { continue; }
            let i = (y * w + c) * 4;
            let sa = s[i + 3] as f32 * a / 255.0;
            if sa <= 0.0 { continue; }
            for ch in 0..4 {
                d[i + ch] = (s[i + ch] as f32 * a + d[i + ch] as f32 * (1.0 - sa)).round().clamp(0.0, 255.0) as u8;
            }
        }
    }
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let (w, h, res_dir) = (args[1].parse::<u32>().unwrap(), args[2].parse::<u32>().unwrap(), args[3].clone());
    let mut opt = usvg::Options::default();
    opt.resources_dir = Some(res_dir.clone().into());
    let res = resolvers(&res_dir);
    let mut cache: HashMap<String, (tiny_skia::Pixmap, f32, f32)> = HashMap::new();
    let mut images: HashMap<String, Option<tiny_skia::Pixmap>> = HashMap::new();
    let (mut t_img, mut t_decode) = (0f64, 0f64);
    let mut frame = tiny_skia::Pixmap::new(w, h).unwrap();
    let mut shot = tiny_skia::Pixmap::new(w, h).unwrap();
    let mut out = BufWriter::with_capacity(1 << 24, std::io::stdout().lock());
    // motion blur: sub-frames tagged "acc":[j,n] are summed in linear light and written once, as their average
    let to_lin: Vec<u32> = (0..256).map(|v| { let c = v as f64 / 255.0;
        ((if c <= 0.04045 { c / 12.92 } else { ((c + 0.055) / 1.055).powf(2.4) }) * 65535.0).round() as u32 }).collect();
    let to_srgb: Vec<u8> = (0..65536).map(|v| { let l = v as f64 / 65535.0;
        ((if l <= 0.0031308 { l * 12.92 } else { 1.055 * l.powf(1.0 / 2.4) - 0.055 }) * 255.0).round().clamp(0.0, 255.0) as u8 }).collect();
    let mut acc: Vec<u32> = Vec::new();
    let (mut t_cache_build, mut t_draw, mut t_live, mut n) = (0f64, 0f64, 0f64, 0u32);
    let stdin = std::io::stdin();
    for line in stdin.lock().lines() {
        let line = line.unwrap();
        if line.is_empty() {
            continue;
        }
        let j: serde_json::Value = serde_json::from_str(&line).expect("bad json");
        frame.fill(tiny_skia::Color::BLACK);
        let mut greyed = false;
        let aff = j["aff"].as_bool() == Some(true) || j["aff"].as_i64() == Some(1);
        for s in j["shots"].as_array().unwrap() {
            if s["overlay"].as_bool() == Some(true) && !greyed { grey(&mut frame, &j); greyed = true; }
            let op = s["op"].as_f64().unwrap_or(1.0) as f32;
            let sblur = s["blur"].as_f64().unwrap_or(0.0) as f32;
            // light-seam wipe (engine.js reelPost): only the columns [x0, x1) of the incoming shot are drawn
            let clip: Option<(f32, f32)> = s["clipx"].as_array().map(|a| (a[0].as_f64().unwrap_or(0.0) as f32, a[1].as_f64().unwrap_or(w as f64) as f32));
            // a dissolving (or whip-blurred, or wiping) shot is drawn on its own canvas, then blended in with its opacity
            let own = op < 0.999 || sblur >= 0.5 || clip.is_some();
            let target: &mut tiny_skia::Pixmap = if own {
                shot.fill(tiny_skia::Color::TRANSPARENT);
                &mut shot
            } else {
                &mut frame
            };
            for p in s["passes"].as_array().unwrap() {
                if let Some(key) = p["cache"].as_str() {
                    if !cache.contains_key(key) {
                        let t0 = Instant::now();
                        let svg = std::fs::read_to_string(p["file"].as_str().unwrap()).unwrap();
                        let tree = usvg::Tree::from_str(&svg, &opt, &res).expect("static svg");
                        let sc = p["scale"].as_f64().unwrap_or(1.0) as f32;
                        let sz = tree.size();
                        // only rasterize where there is content (a mote is a few pixels, not a whole frame)
                        let (bx, by, bw, bh) = match tree.root().abs_layer_bounding_box() {
                            Some(b) => {
                                let x0 = b.left().max(0.0).floor(); let y0 = b.top().max(0.0).floor();
                                let x1 = b.right().min(sz.width()).ceil(); let y1 = b.bottom().min(sz.height()).ceil();
                                (x0, y0, (x1 - x0).max(1.0), (y1 - y0).max(1.0))
                            }
                            None => (0.0, 0.0, 1.0, 1.0),
                        };
                        let mut pm = tiny_skia::Pixmap::new((bw * sc).ceil() as u32 + 1, (bh * sc).ceil() as u32 + 1).unwrap();
                        resvg::render(&tree, tiny_skia::Transform::from_scale(sc, sc).pre_translate(-bx, -by), &mut pm.as_mut());
                        cache.insert(key.to_string(), (pm, bx * sc, by * sc));
                        t_cache_build += t0.elapsed().as_secs_f64();
                    }
                    let t0 = Instant::now();
                    let m0: Vec<f32> = p["m"].as_array().unwrap().iter().map(|v| v.as_f64().unwrap() as f32).collect();
                    let (pm, ox, oy) = &cache[key];
                    // m maps cache pixels -> frame; shift by where the cropped raster starts
                    let m = vec![m0[0], m0[1], m0[2], m0[3], m0[0] * ox + m0[2] * oy + m0[4], m0[1] * ox + m0[3] * oy + m0[5]];
                    let op = p["op"].as_f64().unwrap_or(1.0) as f32;
                    let q = match std::env::var("FR_QUALITY").as_deref() { Ok("nearest") => tiny_skia::FilterQuality::Nearest, Ok("bicubic") => tiny_skia::FilterQuality::Bicubic, _ => tiny_skia::FilterQuality::Bilinear };
                    let paint = tiny_skia::PixmapPaint { quality: q, opacity: op, ..Default::default() };
                    if std::env::var("FR_SKIA").is_ok() || !project(target, pm, &m, op, aff) {
                        target.draw_pixmap(0, 0, pm.as_ref(), &paint, tiny_skia::Transform::from_row(m[0], m[1], m[2], m[3], m[4], m[5]), None);
                    }
                    t_draw += t0.elapsed().as_secs_f64();
                } else if let Some(href) = p["img"].as_str() {
                    // a puppet part: decoded once, then only re-projected (resvg would decode the PNG every frame)
                    if !images.contains_key(href) {
                        let t0 = Instant::now();
                        images.insert(href.to_string(), tiny_skia::Pixmap::load_png(std::path::Path::new(&res_dir).join(href)).ok());
                        t_decode += t0.elapsed().as_secs_f64();
                    }
                    let t0 = Instant::now();
                    if let Some(pm) = &images[href] {
                        let g = |k: &str| p[k].as_f64().unwrap_or(0.0) as f32;
                        let m0: Vec<f32> = p["m"].as_array().unwrap().iter().map(|v| v.as_f64().unwrap() as f32).collect();
                        let t = tiny_skia::Transform::from_row(m0[0], m0[1], m0[2], m0[3], m0[4], m0[5])
                            .pre_translate(g("x"), g("y"))
                            .pre_scale(g("w") / pm.width() as f32, g("h") / pm.height() as f32);
                        let m = [t.sx, t.ky, t.kx, t.sy, t.tx, t.ty];
                        let op = p["op"].as_f64().unwrap_or(1.0) as f32;
                        if !project(target, pm, &m, op, aff) {
                            let paint = tiny_skia::PixmapPaint { quality: tiny_skia::FilterQuality::Bilinear, opacity: op, ..Default::default() };
                            target.draw_pixmap(0, 0, pm.as_ref(), &paint, t, None);
                        }
                    }
                    t_img += t0.elapsed().as_secs_f64();
                } else if let Some(svg) = p["svg"].as_str() {
                    let t0 = Instant::now();
                    match usvg::Tree::from_str(svg, &opt, &res) {
                        Ok(tree) => resvg::render(&tree, tiny_skia::Transform::identity(), &mut target.as_mut()),
                        Err(e) => eprintln!("fastraster: live svg error: {e}"),
                    }
                    t_live += t0.elapsed().as_secs_f64();
                }
            }
            if own {
                if sblur >= 0.5 { hblur(&mut shot, sblur); }
                if let Some((x0, x1)) = clip {
                    clip_over(&mut frame, &shot, x0, x1, op);
                } else {
                    let paint = tiny_skia::PixmapPaint { opacity: op, ..Default::default() };
                    frame.draw_pixmap(0, 0, shot.as_ref(), &paint, tiny_skia::Transform::identity(), None);
                }
            }
        }
        if !greyed { grey(&mut frame, &j); }
        if let Some(a) = j["acc"].as_array() {
            let (k, cnt) = (a[0].as_u64().unwrap_or(0) as usize, a[1].as_u64().unwrap_or(1).max(1) as usize);
            if k == 0 { acc.clear(); acc.resize((w * h * 3) as usize, 0); }
            for (i, px) in frame.data().chunks_exact(4).enumerate() {
                acc[i * 3] += to_lin[px[0] as usize]; acc[i * 3 + 1] += to_lin[px[1] as usize]; acc[i * 3 + 2] += to_lin[px[2] as usize];
            }
            if k + 1 < cnt { continue; }
            let c = cnt as u32;
            for (i, px) in frame.data_mut().chunks_exact_mut(4).enumerate() {
                px[0] = to_srgb[((acc[i * 3] + c / 2) / c) as usize]; px[1] = to_srgb[((acc[i * 3 + 1] + c / 2) / c) as usize];
                px[2] = to_srgb[((acc[i * 3 + 2] + c / 2) / c) as usize]; px[3] = 255;
            }
        }
        out.write_all(frame.data()).unwrap();
        n += 1;
    }
    out.flush().unwrap();
    let k = 1000.0 / n.max(1) as f64;
    eprintln!(
        "fastraster: {n} frames | ms/frame: cached-layer draw {:.1}, puppet parts {:.1}, live svg {:.1} | one-time: layer rasterization {:.0} ms ({} layers), image decode {:.0} ms ({} images)",
        t_draw * k, t_img * k, t_live * k, t_cache_build * 1000.0, cache.len(), t_decode * 1000.0, images.len()
    );
}
