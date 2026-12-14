"""Render the Biblyn brand cast sheet: every locked character, front-on and flipped, on one page (no credits, all code)."""
import pathlib, sys, asyncio
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from chars import character, PRESETS  # noqa: E402

CAST = [("jesus", "Jesus", None), ("leah", "Leah", None), ("sam", "Sam", None),
        ("jesus", "Jesus", "storybook"), ("leah", "Leah", "storybook"), ("sam", "Sam", "storybook"),
        ("nana", "Nana", "storybook"), ("eli", "Eli", "storybook"), ("maya", "Maya", "storybook"),
        ("kid", "Theo (kid)", None), ("girl", "Ava (kid)", None), ("jesus12", "Jesus (12)", None)]


def page():
    cells = []
    for i, (k, name, st) in enumerate(CAST):
        x, y = 200 + (i % 3) * 340, 590 + (i // 3) * 420
        o = dict(PRESETS[k], hose=False, **({"style": st} if st else {}))
        sc = .58 if st else .72
        if i % 3 == 0:
            cells.append(f'<text x="30" y="{y - 330}" font-family="Nunito,sans-serif" font-weight="900" font-size="30" fill="#c0563a">'
                         f'{["KIDS STYLE", "STORYBOOK STYLE (grown-up stories)", "", ""][i // 3]}</text>')
        cells.append(f'<g transform="translate({x},{y}) scale({sc})">{character(f"c{i}", o)}</g>'
                     f'<text x="{x}" y="{y + 50}" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="900" font-size="32" fill="#2a1a10">{name}</text>')
    return (f'<html><body style="margin:0;background:#f7efe2"><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">'
            f'<text x="540" y="110" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="900" font-size="64" fill="#2a1a10">Biblyn cast</text>'
            f'<text x="540" y="165" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="700" font-size="30" fill="#7a5a44">locked looks: same face, hair, colours, clothes in every video</text>'
            + "".join(cells) + "</svg></body></html>")


async def main(dst):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.set_content(page()); await pg.screenshot(path=dst); await b.close()

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parents[2] / "video-studio/brand/cast_sheet.png")))
