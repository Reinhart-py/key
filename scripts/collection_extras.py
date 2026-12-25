"""Fetch the best code that readers found missing from local copies (`missing` and upstream-only `best` files).

  python scripts/collection_extras.py [--plan]
Only for licences that allow copying. Uses the same pinned commit and the same licence, secret and hash checks
as collection_fetch.py. Packages from before the collection get their core code in <category>/vendored/<name>.
"""
import json, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from collection_common import CACHE, COLL, HOSTED, PERMISSIVE, ROOT, REVIEWED, cache_dir, load, licence
from collection_fetch import BAD_LIC, GOOD_LIC, fetch, usable
from peek import may_copy, pins, projects, tree
MAX_FILES, MAX_BYTES = 120, 1_600_000
ROOTFILES = re.compile(r"^(readme(\.\w+)?|package\.json|pyproject\.toml|setup\.py|go\.mod|cargo\.toml|composer\.json|[\w.-]+\.gemspec|requirements\.txt|pubspec\.yaml|tsconfig\.json)$", re.I)

def label(r):
    """SPDX label for a project audited before the collection existed, from its licence text."""
    if r["license"] in PERMISSIVE: return r["license"]
    f = cache_dir(r["slug"]) / "LICENSE.txt"
    t = f.read_text(encoding="utf-8")[:6000] if f.exists() else ""
    if not GOOD_LIC.search(t) or BAD_LIC.search(t[:1500]): return None
    return ("Apache-2.0" if "Apache License" in t else "MIT" if "free of charge" in t else "BSD-3-Clause" if "Neither the name" in t else "BSD-2-Clause" if "Redistribution" in t else "ISC" if "Permission to use, copy, modify" in t else None)

def jobs():
    P, pin, man = projects(), pins(), load("manifest.json")["packages"]; aud = {v["nameWithOwner"].lower(): v for v in load("audit.json").values() if v}; out, no = [], []
    taken = {p["dest"].lower() for p in man.values()}
    for f in sorted((COLL / "best-parts").glob("*.json")):
        for e in json.loads(f.read_text(encoding="utf-8"))["projects"]:
            r = P[e["slug"].lower()]; full = r["slug"]
            want = [b["file"] for b in e.get("best", []) if b["where"] == "upstream"] + e.get("missing", [])
            if not want or e["verdict"] in ("reference", "skip") or not may_copy(r): continue
            m = aud.get(full.lower()); lic, ok, excl = licence(m) if m else (label(r), label(r) is not None, REVIEWED.get(full.lower(), ("", []))[1])
            if not ok or not (cache_dir(full) / "LICENSE.txt").exists(): no.append(f"{full}: licence"); continue
            T, got, size = tree(r), [], 0; old = man.get(full); have = set(old["blobs"]) if old else set()
            rejected = tuple({d.rsplit(" (", 1)[0] for d in old["dropped"]}) if old else ()  # do not download these again
            # A package that already got its core code is only fetched again when a named best part is still missing.
            if old and old.get("added") and not any(b["where"] == "upstream" and b["file"] in T and b["file"] not in rejected and usable(b["file"], T[b["file"]], excl, 400_000) for b in e.get("best", [])): continue
            for w in want:
                w = w.rstrip("/")
                for p in ([w] if w in T else sorted((p for p in T if p.startswith(w + "/")), key=lambda p: (p.count("/"), bool(re.search(r"test|spec|fixture|mock", p, re.I)), p))):
                    if p in have or p in got or any(p == x or (x.endswith("/") and p.startswith(x)) for x in rejected) or not usable(p, T[p], excl, 400_000): continue
                    if len(got) >= MAX_FILES or size + T[p] > MAX_BYTES: break
                    got.append(p); size += T[p]
            if not got: continue
            if old: base, dest, how = [("ATTRIBUTION.md" if p == "ATTRIBUTION.upstream.md" else p) for p in have], old["dest"], old["included"].split("; plus ")[0]
            else:
                base, how = [p for p in T if ROOTFILES.match(p) and usable(p, T[p], excl)], "root manifests"; n = full.split("/")[1]
                dest = f"{r['category']}/vendored/{n}"
                if dest.lower() in taken or (ROOT / dest).exists(): dest = f"{r['category']}/vendored/{full.replace('/', '-')}"
                taken.add(dest.lower())
            before = old.get("added", 0) if old else 0
            out.append(dict(full=full, slug=old["listed_as"] if old else full, url=r["url"], sha=pin[full.lower()], dest=dest, lic=lic, excl=excl, files=list(dict.fromkeys(base + got)), new=len(got), bytes=size,
                            added=before + len(got), how=f"{how}; plus core files chosen by reading the code"))
    return out, no

def main():
    js, no = jobs(); print(len(js), "packages,", sum(j["new"] for j in js), "files,", sum(j["bytes"] for j in js) >> 10, "KiB; blocked:", no)
    if "--plan" in sys.argv:
        for j in js: print(f"{j['new']:4} {j['bytes'] >> 10:6}K {j['full']} -> {j['dest']} [{j['lic']}]")
        return
    p = COLL / "manifest.json"; man = load("manifest.json"); fails = []
    def run(j):
        for _ in range(3):
            try:
                ok = fetch(j); was = man["packages"].get(j["full"], {}).get("dropped", [])
                return dict(ok, added=j["added"], dropped=list(dict.fromkeys(was + ok["dropped"]))), None
            except Exception as e: err = f"{type(e).__name__}: {e}"
        return None, err
    with ThreadPoolExecutor(10) as ex:
        for j, (ok, err) in zip(js, ex.map(run, js)):
            if ok: man["packages"][j["full"]] = ok
            else: fails.append(f"{j['full']}: {err}")
    p.write_text(json.dumps(man, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print("done;", len(fails), "failed", *fails, sep="\n  ")
if __name__ == "__main__": main()
