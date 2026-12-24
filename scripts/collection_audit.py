"""Audit every GitHub repo in collection/resources.json: metadata, licence text and file tree.

Needs an authenticated `gh` CLI. Resumable: trees and licences are cached in .cache/ (git-ignored).
"""
import base64, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache"
OUT = ROOT / "collection" / "audit.json"

def gh(*a):
    for _ in range(3):
        r = subprocess.run(["gh", "api", *a], capture_output=True, encoding="utf-8", errors="replace")
        if r.returncode == 0 or "404" in r.stderr or "NOT_FOUND" in r.stderr: break
    return r

FIELDS = """nameWithOwner url description stargazerCount isArchived isDisabled pushedAt diskUsage
 primaryLanguage{name} licenseInfo{spdxId name} defaultBranchRef{name target{oid}}"""

def meta(slugs):
    q = "query{" + "".join(
        f'r{i}:repository(owner:"{s.split("/")[0]}",name:"{s.split("/")[1]}"){{{FIELDS}}}' for i, s in enumerate(slugs)) + "}"
    r = gh("graphql", "-f", "query=" + q)
    d = (json.loads(r.stdout or "{}").get("data") or {})
    if not d: sys.exit("GraphQL failed: " + r.stderr[:500])
    return {s: d.get(f"r{i}") for i, s in enumerate(slugs)}

def details(item):
    slug, m = item
    if not m or not m["defaultBranchRef"]: return
    full, sha = m["nameWithOwner"], m["defaultBranchRef"]["target"]["oid"]
    base = CACHE / full.replace("/", "__")
    base.mkdir(parents=True, exist_ok=True)
    if not (base / "tree.json").exists():
        r = gh(f"repos/{full}/git/trees/{sha}?recursive=1")
        if r.returncode == 0:
            t = json.loads(r.stdout)
            (base / "tree.json").write_text(json.dumps({"sha": sha, "truncated": t["truncated"],
                "files": [[e["path"], e.get("size", 0)] for e in t["tree"] if e["type"] == "blob" and e["mode"] != "120000"]}), encoding="utf-8")
    if not (base / "LICENSE.txt").exists():
        r = gh(f"repos/{full}/license")
        if r.returncode == 0:
            j = json.loads(r.stdout)
            (base / "LICENSE.txt").write_text(j["path"] + "\n" + base64.b64decode(j["content"]).decode("utf-8", "replace"), encoding="utf-8")

def main():
    slugs = sorted({r["slug"].lower(): r["slug"] for r in json.loads((ROOT/"collection/resources.json").read_text(encoding="utf-8")) if r["slug"]}.values(), key=str.lower)
    chunks = [slugs[i:i+40] for i in range(0, len(slugs), 40)]
    audit = {}
    with ThreadPoolExecutor(4) as ex:
        for d in ex.map(meta, chunks): audit.update(d)
    OUT.write_text(json.dumps(audit, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("repos", len(audit), "missing", [s for s, m in audit.items() if not m])
    with ThreadPoolExecutor(12) as ex: list(ex.map(details, audit.items()))
    print("trees", len(list(CACHE.glob("*/tree.json"))), "licences", len(list(CACHE.glob("*/LICENSE.txt"))))
if __name__ == "__main__": main()
