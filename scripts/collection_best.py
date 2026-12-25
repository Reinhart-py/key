"""Build the BEST-PARTS indexes from the code-reading records in collection/best-parts/*.json.

  python scripts/collection_best.py [--merge DIR]    merge new records from DIR first, then rebuild
Lines and local/upstream status are recomputed from the files every time, so links cannot go stale silently.
"""
import datetime, json, re, sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from peek import ROOT, check_entry, home, pin, projects
BP = ROOT / "collection" / "best-parts"
A, Z = "<!-- best:start -->", "<!-- best:end -->"
KEYS = ("slug", "verdict", "build", "does", "best", "copy_with", "deps", "change", "risks", "readme_gap", "read")
NAMES = {"reuse": "Reuse as is", "adapt": "Adapt", "reference": "Reference only", "skip": "Skip"}

def write(p, s): p.write_text(s.rstrip("\n") + "\n", encoding="utf-8", newline="\n")
def cell(s): return re.sub(r"\s+", " ", str(s or "")).replace("|", "\\|").replace("<", "&lt;").replace("—", "-").strip()
def prose(s): return re.sub(r"\s+", " ", str(s or "")).replace("<", "&lt;").replace("—", "-").strip()
def enc(p): return p.replace(" ", "%20").replace("(", "%28").replace(")", "%29").replace("[", "%5B").replace("]", "%5D")
def load_all(): return {p.stem.replace("__", "/"): json.loads(p.read_text(encoding="utf-8")) for p in sorted(BP.glob("*.json"))}

def link(r, b, up):
    ln = f"#L{b['line']}" if b.get("line") else ""; label = f"`{b['file']}{':' + str(b['line']) if b.get('line') else ''}`"
    if b["where"] == "local": return f"[{label}]({up}{enc(home(r, b['file']) + '/' + b['file'])}{ln})"
    host = r["url"].split("/")[2]; sha = pin(r) or b.get("sha") or "HEAD"
    mid = "/blob/" if host == "github.com" else "/-/blob/" if host == "gitlab.com" else "/src/commit/"
    return f"[{label}]({r['url']}{mid}{sha}/{enc(b['file'])}{ln}) (upstream)"

# Categories read in two halves got some tasks twice. The first is kept and the second becomes its alternative.
SAME = {
    "commerce/ecommerce": [("Hold stock during checkout without overselling", "Hold stock while a shopper pays"), ("Turn a Stripe payment into exactly one order", "Settle orders from payment webhooks without double processing")],
    "ai-and-agents/mcp": [("Fetch a URL given by a user or model without SSRF", "Fetch URLs that a user or server supplied"), ("Let MCP clients log in through GitHub, Google or Azure", "Add login to a remote MCP server")],
    "ai-and-agents/ai-agents": [("Fetch a URL that a user or model supplied", "Fetch URLs that users or models supply"), ("Shorten a long agent history without breaking tool calls", "Shorten long agent history"),
                                ("Build a deep web research agent", "Deep research agent"), ("Run untrusted agent code in isolation", "Run code written by a model")],
    "data-and-backend/documentation": [("Add search to a docs site without a search server", "Search for a docs site"), ("Filter pages by inherited permissions", "Page permissions in a wiki")],
    "devops-and-automation/deployment": [("Replace a container on one server without downtime", "Deploy containers to your own servers without downtime")],
    "devops-and-automation/testing": [("Use a real database or service in tests", "Real database in integration tests"), ("Run tests or jobs in a pool of worker processes", "Run work in parallel child processes")],
    "frontend-and-mobile/ui-components": [("Accessible dialogs, menus and focus", "Accessible dialog, menu or popover")],
}
def fold(D):
    for c, pairs in SAME.items():
        t = {x["task"]: x for x in D.get(c, {}).get("picks", [])}
        for keep, other in pairs:
            if keep in t and other in t:
                k, o = t[keep], t[other]; k["also"] = [{x: o[x] for x in ("start", "file", "why", "otherwise") if o.get(x)}]; D[c]["picks"].remove(o)
    return D

def merge(src, P):
    D = load_all()
    for f in sorted(Path(src).glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for e in d["projects"]:
            r = P[e["slug"].lower()]; e["slug"] = r["slug"]; c = D.setdefault(r["category"], {"projects": [], "picks": []})
            c["projects"] = [x for x in c["projects"] if x["slug"] != r["slug"]] + [e]
        for t in d.get("picks", []):
            c = D[P[t["start"].lower()]["category"]]; t["category"] = P[t["start"].lower()]["category"]
            if t["task"] not in [x["task"] for x in c["picks"]] and not any(t["task"] == o for k, o in SAME.get(t["category"], []) if any(x["task"] == k and x.get("also") for x in c["picks"])) and not c.get("picks_final"): c["picks"].append(t)
    return D

def main():
    P = projects(); D = merge(sys.argv[2], P) if sys.argv[1:2] == ["--merge"] else load_all()
    fold(D)
    BP.mkdir(parents=True, exist_ok=True); bad = []
    jobs = [(c, e) for c, d in D.items() for e in d["projects"]]
    with ThreadPoolExecutor(16) as ex:
        for (c, e), err in zip(jobs, ex.map(lambda j: check_entry(j[1], P), jobs)): bad += [f"{e['slug']}: {x}" for x in err if not x.startswith("missing:")]
    if bad: print("\n".join(bad[:40])); sys.exit(f"FAILED: {len(bad)} problem(s)")
    cat = json.loads((ROOT / "CATALOG.json").read_text(encoding="utf-8")); tot = Counter(); rootrows, flat = [], []
    for c, d in D.items():
        d["projects"].sort(key=lambda e: (list(NAMES).index(e["verdict"]), e["slug"].lower()))
        for e in d["projects"]:
            for b in e.get("best", []):
                if b["where"] == "upstream": b["sha"] = pin(P[e["slug"].lower()]) or b.get("sha")
                else: b.pop("sha", None)
        write(BP / (c.replace("/", "__") + ".json"), json.dumps(d, indent=1, ensure_ascii=False))
        by = {e["slug"]: e for e in d["projects"]}; n = Counter(e["verdict"] for e in d["projects"]); tot += n; up = "../" * (c.count("/") + 1)
        def start(t, up):
            r = P[t["start"].lower()]; b = next(b for b in by[r["slug"]]["best"] if b["file"] == t["file"]); return f"**{r['slug']}** {link(r, b, up)}"
        o = [f"# Best Parts: {cat['categories'][c]['title']}", "", f"What to reuse from each project, found by reading its code. {len(by)} projects: " + ", ".join(f"{n[v]} {NAMES[v].lower()}" for v in NAMES if n[v]) + ".", "",
             "Read, not run: these notes say what the code does on the page. Test it before you ship it.", ""]
        if d["picks"]:
            o += ["## Start here", "", "| To build | Start from | Why this one | Choose another when |", "| :-- | :-- | :-- | :-- |"]
            alt = lambda t: "".join(f" Or: {start(a, up)}. {cell(a['why'])}" for a in t.get("also", []))
            o += [f"| {cell(t['task'])} | {start(t, up)} | {cell(t['why'])} | {(cell(t.get('otherwise')) + alt(t)).strip() or '-'} |" for t in d["picks"]] + [""]
        o += ["## Every project", ""]
        for e in d["projects"]:
            r = P[e["slug"].lower()]
            o += [f"### {r['slug']}", "", f"**{NAMES[e['verdict']]}** · `{r['license']}` · " + (f"[local copy]({up}{r['vendored_path']}/)" + (f" · [core code]({up}{r['core_path']}/)" if r.get("core_path") else "") if r["vendored"] else "link only") + f" · [upstream]({r['url']})", "", prose(e["does"]), ""]
            for b in e.get("best", []):
                o.append(f"- **{prose(b['what'])}**: {link(r, b, up)}" + (f" `{b['symbol']}`" if b.get("symbol") else "") + f". {prose(b['why'])}")
                flat.append(dict(category=c, slug=r["slug"], license=r["license"], verdict=e["verdict"], what=b["what"], symbol=b.get("symbol"), line=b.get("line"),
                    path=(home(r, b["file"]) + "/" + b["file"]) if b["where"] == "local" else None, upstream=None if b["where"] == "local" else link(r, b, "").split("](")[1].split(") (")[0], build=e.get("build", [])))
            for k, t in (("build", "Use it to"), ("copy_with", "Copy with it"), ("deps", "Needs"), ("change", "Change"), ("risks", "Watch out"), ("readme_gap", "README says otherwise")):
                v = e.get(k)
                if v: o.append(f"- {t}: " + ("; ".join(f"`{x}`" if k == "copy_with" else prose(x) for x in v) if isinstance(v, list) else prose(v)))
            o.append("")
        o += ["---", f"[← {cat['categories'][c]['title']}](./README.md) · [All best parts]({up}BEST-PARTS.md)"]
        write(ROOT / c / "BEST-PARTS.md", "\n".join(o))
        s = (ROOT / c / "README.md").read_text(encoding="utf-8"); s = re.sub(re.escape(A) + r".*?" + re.escape(Z) + r"\n*", "", s, flags=re.S); i = s.index("\n## ") + 1
        write(ROOT / c / "README.md", s[:i] + f"{A}\n**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.\n{Z}\n\n" + s[i:])
        for t in d["picks"]: rootrows.append((c, f"| {cell(t['task'])} | {start(t, './')} | {cell(t['why'])} |"))
    g = defaultdict(list)
    for c, x in rootrows: g[c].append(x)
    N = sum(tot.values()); full = len(P)
    write(ROOT / "BEST-PARTS.md", f"""# Best Parts Index

**Do not build it from scratch.** Find your task below, open the file named there, and reuse it. Each entry was written after reading the project's code, not its README.

{N} of {full} projects read: {tot['reuse']} reuse as is, {tot['adapt']} adapt, {tot['reference']} reference only, {tot['skip']} skip.

```bash
python scripts/find.py --code verify webhook signature     # search every best part by task
```

- **Reuse as is**: copy or import it nearly unchanged. **Adapt**: good core that needs untangling. **Reference only**: learn from it, do not copy, usually because of its licence. **Skip**: nothing worth taking.
- Line numbers and symbols are checked against the files by `scripts/collection_best.py`. The code was read, **not run**: test what you take.
- Keep each package's `LICENSE` with the code you copy.
- Machine-readable: [`BEST-PARTS.json`](./BEST-PARTS.json). How entries are written: [contract](./collection/best-parts/CONTRACT.md).

""" + "\n".join(f"## [{cat['categories'][c]['title']}](./{c}/BEST-PARTS.md)\n\n| To build | Start from | Why |\n| :-- | :-- | :-- |\n" + "\n".join(v) + "\n" for c, v in g.items()))
    write(ROOT / "BEST-PARTS.json", json.dumps(dict(projects_read=N, projects_total=full, parts=flat), indent=1, ensure_ascii=False))
    print(f"OK: {N}/{full} projects, {len(flat)} best parts, {len(rootrows)} picks, {dict(tot)}; {sum(b['path'] is None for b in flat)} parts upstream only")
if __name__ == "__main__": main()
