#!/usr/bin/env python3
"""Search this repo.
  find.py --code verify stripe webhook          exact files and functions to reuse, by task
  find.py queue postgres --local --license MIT  projects in CATALOG.json"""
import argparse, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("words", nargs="*"); ap.add_argument("--category", default=""); ap.add_argument("--license", default="")
ap.add_argument("--code", action="store_true", help="search best parts instead of projects"); ap.add_argument("--language", default=""); ap.add_argument("--local", action="store_true", help="only repos with code here"); ap.add_argument("--limit", type=int, default=25)
a = ap.parse_args()
cat = json.loads((Path(__file__).resolve().parent.parent / "CATALOG.json").read_text(encoding="utf-8"))
if a.code:
    root = Path(__file__).resolve().parent.parent; W = [re.sub(r"(ing|ies|es|s)$", "", w.lower()) for w in a.words]; out = []
    for b in json.loads((root / "BEST-PARTS.json").read_text(encoding="utf-8"))["parts"]:
        if a.category not in b["category"] or a.license.lower() not in b["license"].lower() or (a.local and not b["path"]) or b["verdict"] == "skip": continue
        strong = f"{b['what']} {b['symbol']} {b['slug']}".lower(); weak = f"{' '.join(b['build'])} {b['category']}".lower()
        got = [2 if w in strong else 1 if w in weak else 0 for w in W]
        if sum(map(bool, got)) >= max(1, len(W) * .6): out.append((-sum(map(bool, got)), -sum(got), ["reuse", "adapt", "reference"].index(b["verdict"]), b))
    out.sort(key=lambda x: x[:3])
    for *_, b in out[:a.limit]: print(f"{b['what']}\n    {b['path'] or b['upstream']}{':' + str(b['line']) if b['path'] and b['line'] else ''}  {b['symbol'] or ''}\n    {b['slug']} [{b['license']}] {b['verdict']}")
    print(f"{len(out)} match(es)"); sys.exit()
def hit(r):
    text = " ".join([r["slug"], r["category"], r["description"] or "", " ".join(r["topics"] or []), " ".join(cat["categories"][r["category"]]["tags"])]).lower()
    return (all(w.lower() in text for w in a.words) and a.category in r["category"] and a.license.lower() in (r["license"] or "").lower()
            and (not a.language or a.language.lower() == (r["language"] or "").lower()) and (r["vendored"] or not a.local))
hits = sorted(filter(hit, cat["repositories"]), key=lambda r: (not r["vendored"], -(r["stars"] or 0)))
for r in hits[:a.limit]: print(f"{r['slug']}  [{r['license']}]  {r['vendored_path'] or r['url']}\n    {(r['description'] or '')[:150]}")
print(f"{len(hits)} match(es)")
