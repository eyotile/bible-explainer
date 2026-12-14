#!/usr/bin/env python3
"""KJV lookup from data/kjv (offline).

  verse.py "Proverbs 15:1"            one verse
  verse.py "Eph 5:25-28"              a range (book names can be abbreviated)
  verse.py "Psalm 23"                 a whole chapter
  verse.py --find "soft answer" [--book Proverbs] [--limit 20]   search
  add --json for machine-readable output
"""
import json, re, sys, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "kjv"
BOOKS = json.load(open(DATA / "Books.json"))
ALIASES = {"psalm": "Psalms", "song of songs": "Song of Solomon", "canticles": "Song of Solomon"}


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def find_book(name):
    n = name.strip().lower()
    if n in ALIASES:
        return ALIASES[n]
    key = norm(n)
    exact = [b for b in BOOKS if norm(b) == key]
    if exact:
        return exact[0]
    pref = [b for b in BOOKS if norm(b).startswith(key)]
    if len(pref) == 1:
        return pref[0]
    sys.exit(f"book '{name}' is {'ambiguous: ' + ', '.join(pref) if pref else 'unknown'}")


def load(book):
    return json.load(open(DATA / f"{book.replace(' ', '')}.json"))


def lookup(ref):
    m = re.match(r"^\s*(.+?)\s+(\d+)(?::(\d+)(?:\s*-\s*(\d+))?)?\s*$", ref)
    if not m:
        sys.exit(f"can't read reference '{ref}'")
    book = find_book(m.group(1))
    ch = int(m.group(2))
    chapters = load(book)["chapters"]
    if not 1 <= ch <= len(chapters):
        sys.exit(f"{book} has {len(chapters)} chapters")
    verses = chapters[ch - 1]["verses"]
    a = int(m.group(3)) if m.group(3) else 1
    b = int(m.group(4)) if m.group(4) else (a if m.group(3) else len(verses))
    out = [{"ref": f"{book} {ch}:{v['verse']}", "text": v["text"]}
           for v in verses if a <= int(v["verse"]) <= b]
    if not out:
        sys.exit(f"no verses {a}-{b} in {book} {ch}")
    return out


def search(q, book=None, limit=20):
    words = q.lower()
    out = []
    for bk in ([find_book(book)] if book else BOOKS):
        for c in load(bk)["chapters"]:
            for v in c["verses"]:
                if words in v["text"].lower():
                    out.append({"ref": f"{bk} {c['chapter']}:{v['verse']}", "text": v["text"]})
                    if len(out) >= limit:
                        return out
    return out


def main():
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    if not a:
        sys.exit(__doc__)
    if a[0] == "--find":
        book = a[a.index("--book") + 1] if "--book" in a else None
        limit = int(a[a.index("--limit") + 1]) if "--limit" in a else 20
        res = search(a[1], book, limit)
    else:
        res = lookup(" ".join(a))
    if as_json:
        print(json.dumps(res, indent=1))
    else:
        for r in res:
            print(f"{r['ref']}  {r['text']}")


if __name__ == "__main__":
    main()
