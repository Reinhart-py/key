#!/usr/bin/env python3
"""Read real code, here or upstream at a pinned commit, and check best-parts entries against it.

  peek.py list CATEGORY                 projects in a category, with local path and pinned commit
  peek.py tree SLUG [REGEX]             upstream file list with sizes (works for link-only repos too)
  peek.py outline SLUG [REGEX]          definitions with line numbers in the local copy
  peek.py cat SLUG PATH [FROM-TO]       print one file with line numbers: local copy if present, else upstream
  peek.py check FILE.json               validate best-parts entries: files exist, symbols are in them
Upstream files are cached in .cache/ (git-ignored) for reading and are not added to this repo.
"""
import hashlib, json, os, re, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; CACHE = ROOT / ".cache"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
J = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))
VERDICTS = ("reuse", "adapt", "reference", "skip")
CODE = re.compile(r"\.(py|tsx?|jsx?|mjs|cjs|go|rs|java|kt|swift|cs|php|rb|exs?|c|h|cc|cpp|dart|vue|svelte|scala|sql|prisma|sh)$", re.I)
DEF = re.compile(r"^\s*(export\s|pub\s|public\s|private\s|protected\s|static\s|async\s|abstract\s|final\s|default\s|override\s|suspend\s|internal\s)*(def|class|func|function|fn|interface|struct|trait|impl|enum|type|const|object|module|protocol|model|create table)\s+[\w(`\"$*]", re.I)

def lp(p): return Path("\\\\?\\" + str(p.resolve())) if os.name == "nt" else p
def projects(): return {r["slug"].lower(): r for r in J("CATALOG.json")["repositories"]}
def pins():
    p = CACHE / "pins.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
def pin(r, _P={}):
    if not _P: _P.update(pins())
    return _P.get(r["slug"].lower())
def tree(r):
    p = CACHE / r["slug"].replace("/", "__") / "tree.json"
    return dict(json.loads(p.read_text(encoding="utf-8"))["files"]) if p.exists() else {}
def upstream(r, path):
    sha = pin(r) or "HEAD"; f = CACHE / "_peek" / (hashlib.sha1(f"{r['slug']}@{sha}:{path}".encode()).hexdigest())
    if f.exists(): return f.read_text(encoding="utf-8", errors="replace")
    q = urllib.parse.quote(path); host = r["url"].split("/")[2]
    u = (f"https://raw.githubusercontent.com/{r['slug']}/{sha}/{q}" if host == "github.com" else f"{r['url']}/-/raw/{sha}/{q}" if host == "gitlab.com" else f"{r['url']}/raw/commit/{sha}/{q}")
    try: b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "collection-peek"}), timeout=40).read(3_000_000)
    except Exception as e: return None
    f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(b); return b.decode("utf-8", "replace")
def local(r, path):
    if not r["vendored"]: return None
    h = home(r, path)
    return lp(ROOT / h / path).read_text(encoding="utf-8", errors="replace") if h else None
def home(r, path):
    """The local folder that holds this file: the package itself, or its separately fetched core code."""
    if ".." in Path(path).parts: return None
    return next((b for b in (r.get("core_path"), r["vendored_path"]) if b and lp(ROOT / b / path).is_file()), None)
def locate(text, symbol):
    """Line of the symbol, preferring where it is defined."""
    ls = text.splitlines(); w = re.compile(r"(?<![\w$])" + re.escape(symbol) + r"(?![\w$])"); hits = [i for i, l in enumerate(ls) if w.search(l)]
    if not hits: return None
    return next((i for i in hits if DEF.search(ls[i])), hits[0]) + 1

def may_copy(r):
    l = r["license"] or ""
    return r["vendored"] or bool(re.search(r"\b(MIT|Apache|BSD|ISC|CC0|CC-BY-4|Unlicense\b|Zlib|PostgreSQL|0BSD|WTFPL)", l)) and not re.search(r"GPL|BUSL|BSL|SSPL|FSL|Elastic|Commercial|Enterprise|extra conditions|OneSignal|OSL|MPL|mixed|OFL|Modified|Unavailable", l)

def check_entry(e, P):
    err, r = [], P.get(str(e.get("slug", "")).lower())
    if not r: return [f"unknown slug {e.get('slug')}"]
    if e.get("verdict") not in VERDICTS: err.append("verdict must be one of " + "/".join(VERDICTS))
    if e.get("verdict") in ("reuse", "adapt") and not may_copy(r): err.append(f"licence '{r['license']}' does not allow copying: verdict must be reference (say in 'change' how to use it as a dependency)")
    for k in ("does", "read"):
        if not e.get(k): err.append(f"'{k}' is empty")
    if not e.get("best") and e.get("verdict") != "skip": err.append("no best parts")
    for b in e.get("best", []):
        if not all(b.get(k) for k in ("what", "file", "why")): err.append(f"best part needs what, file, why: {str(b)[:80]}"); continue
        t = local(r, b["file"]); b["where"] = "local" if t is not None else "upstream"
        if t is None: t = upstream(r, b["file"])
        if t is None: err.append(f"file not found here or upstream: {b['file']}"); continue
        if b.get("symbol"):
            b["line"] = locate(t, b["symbol"])
            if not b["line"]: err.append(f"symbol {b['symbol']!r} is not in {b['file']}")
        elif CODE.search(b["file"]) and not re.search(r"\.(sql|prisma|sh)$", b["file"]): err.append(f"name a symbol for {b['file']}")
    T = tree(r)
    for k in ("copy_with", "missing"):
        for p in e.get(k, []):
            q = p.rstrip("/")
            base = ROOT / (r["vendored_path"] or ".cache/none") / q
            if not (lp(base).exists() or lp(ROOT / (r.get("core_path") or ".cache/none") / q).exists() or q in T or any(x.startswith(q + "/") for x in T)): err.append(f"{k}: {p} does not exist")
    return err

def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    P = projects()
    if a[0] == "list":
        for r in P.values():
            if r["category"] == a[1]: print(r["slug"], "|", r["license"], "|", r["vendored_path"] or "LINK ONLY", "|", len(tree(r)), "upstream files |", (r["description"] or "")[:110])
        return
    if a[0] == "check":
        d = json.loads(Path(a[1]).read_text(encoding="utf-8")); bad = 0
        for e in d["projects"]:
            for x in check_entry(e, P): bad += 1; print(f"{e.get('slug')}: {x}")
        have = {str(e.get("slug")).lower() for e in d["projects"]}
        want = CACHE / "assign" / (Path(a[1]).stem + ".txt")  # reading assignment, if there is one
        if want.exists():
            w = {l.split(" | ")[0].lower() for l in want.read_text(encoding="utf-8").splitlines() if " | " in l}
            for x in sorted(w - have): bad += 1; print("assigned project not covered:", x)
            for x in sorted(have - w): bad += 1; print("project belongs to another assignment (shared helper script?), remove it:", x)
        for t in d.get("picks", []):
            e = next((e for e in d["projects"] if str(e.get("slug")).lower() == str(t.get("start", "")).lower()), None)
            if not e: bad += 1; print("pick starts from a project not in this file:", t.get("start"))
            elif t.get("file") not in [b.get("file") for b in e.get("best", [])]: bad += 1; print(f"pick file is not a best part of {t['start']}: {t.get('file')}")
            if not all(t.get(k) for k in ("category", "task", "why")): bad += 1; print("pick needs category, task, why:", t.get("task"))
        Path(a[1]).write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"{'FAILED' if bad else 'OK'}: {len(have)} projects, {bad} problem(s)"); sys.exit(bool(bad))
    r = P.get(a[1].lower()) or sys.exit("unknown slug")
    if a[0] == "tree":
        rx = re.compile(a[2] if len(a) > 2 else ".", re.I); fs = [(p, s) for p, s in tree(r).items() if rx.search(p)]
        for p, s in fs[:250]: print(f"{s:8} {p}")
        if len(fs) > 250: print(f"... {len(fs) - 250} more, narrow the regex")
    elif a[0] == "outline":
        if not r["vendored"]: sys.exit("link only: use tree and cat")
        rx = re.compile(a[2] if len(a) > 2 else ".", re.I); base = ROOT / r["vendored_path"]; n = 0
        for d, _, fs in os.walk(lp(base)):
            for f in sorted(fs):
                rel = os.path.relpath(os.path.join(d, f), lp(base)).replace("\\", "/")
                if not rx.search(rel) or re.search(r"\.(webp|png|jpe?g|gif|ico|svg|woff2?|ttf|pdf|mp[34]|zip)$", f, re.I): continue
                t = Path(d, f).read_text(encoding="utf-8", errors="replace").splitlines(); ds = [f"{i}:{l.strip()[:90]}" for i, l in enumerate(t, 1) if DEF.search(l) and len(l) - len(l.lstrip()) <= 4] if CODE.search(f) else []
                print(f"{rel} ({len(t)} lines)" + "".join("\n    " + x for x in ds[:25])); n += 1 + min(25, len(ds))
                if n > 400: print("... cut, narrow the regex"); return
    elif a[0] == "cat":
        t = local(r, a[2]); src = "local"
        if t is None: t, src = upstream(r, a[2]), "upstream"
        if t is None: sys.exit("not found")
        ls = t.splitlines(); x, y = (map(int, a[3].split("-")) if len(a) > 3 else (1, 260))
        print(f"[{src}] {a[2]}: {len(ls)} lines"); print("\n".join(f"{i}\t{l[:240]}" for i, l in enumerate(ls[x - 1:y], x)))
if __name__ == "__main__": main()
