#!/usr/bin/env python3
"""Search CATALOG.json. Example: python scripts/find.py queue postgres --local --license MIT"""
import argparse, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("words", nargs="*"); ap.add_argument("--category", default=""); ap.add_argument("--license", default="")
ap.add_argument("--language", default=""); ap.add_argument("--local", action="store_true", help="only repos with code here"); ap.add_argument("--limit", type=int, default=25)
a = ap.parse_args()
cat = json.loads((Path(__file__).resolve().parent.parent / "CATALOG.json").read_text(encoding="utf-8"))
def hit(r):
    text = " ".join([r["slug"], r["category"], r["description"] or "", " ".join(r["topics"] or []), " ".join(cat["categories"][r["category"]]["tags"])]).lower()
    return (all(w.lower() in text for w in a.words) and a.category in r["category"] and a.license.lower() in (r["license"] or "").lower()
            and (not a.language or a.language.lower() == (r["language"] or "").lower()) and (r["vendored"] or not a.local))
hits = sorted(filter(hit, cat["repositories"]), key=lambda r: (not r["vendored"], -(r["stars"] or 0)))
for r in hits[:a.limit]: print(f"{r['slug']}  [{r['license']}]  {r['vendored_path'] or r['url']}\n    {(r['description'] or '')[:150]}")
print(f"{len(hits)} match(es)")
