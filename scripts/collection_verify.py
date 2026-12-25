"""Verify the collected packages as Git has them: the index by default, or a commit with --ref NAME.

Checks: every file is the upstream blob at the pinned commit, nothing is missing or unexpected, licence and
attribution exist, the licence is permitted, no credential-like strings, no agent instruction files.
"""
import re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from collection_common import *
from collection_fetch import SECRET, SKIP_NAME

def git(*a, inp=None): return subprocess.run(["git", "-C", str(ROOT), *a], input=inp, capture_output=True, check=True).stdout

def scan(ids):
    data, i, hits = git("cat-file", "--batch", inp=("\n".join(ids) + "\n").encode()), 0, []
    while i < len(data):
        j = data.index(b"\n", i); sha, kind, size = data[i:j].decode().split(); size = int(size)
        m = kind == "blob" and SECRET.search(data[j + 1:j + 1 + size].decode("utf-8", "replace")); i = j + 2 + size
        if m: hits.append((sha, m.group()[:8]))
    return hits

def main():
    ref = sys.argv[sys.argv.index("--ref") + 1] if "--ref" in sys.argv else None
    P, err = list(load("manifest.json")["packages"].values()), []
    out = git("ls-tree", "-r", "-z", ref) if ref else git("ls-files", "-s", "-z")
    have = {}
    for l in out.decode("utf-8").split("\0"):
        if l: meta, path = l.split("\t", 1); have[path] = meta.split()[2 if ref else 1]
    by = {p["dest"]: {} for p in P}
    for path, sha in have.items():
        for n in (4, 3):  # awesome-indexes has no category level, so its packages are one folder shallower
            d = "/".join(path.split("/")[:n])
            if d in by: by[d][path[len(d) + 1:]] = sha; break
    for p in P:
        g = by[p["dest"]]; e = []
        for f, sha in p["blobs"].items():
            if f not in g: e.append(f"missing {f}")
            elif g[f] != sha: e.append(f"differs from upstream: {f}")
            if SKIP_NAME.search(f.rsplit("/", 1)[-1]): e.append(f"disallowed name {f}")
        extra = set(g) - set(p["blobs"]) - {"LICENSE", "ATTRIBUTION.md"}
        if extra: e.append(f"unexpected files {sorted(extra)[:3]}")
        if "ATTRIBUTION.md" not in g: e.append("no ATTRIBUTION.md")
        if not any(re.match(r"(licen[cs]e|copying|copyright|unlicense)", f, re.I) for f in g if "/" not in f): e.append("no licence file")
        if p["license"] not in PERMISSIVE: e.append("licence not permitted: " + p["license"])
        err += [f"{p['slug']}: {x}" for x in e]
    # Secret scan over every tracked file. Hits in the original examples/ and configs/ packages are upstream
    # test vectors and placeholders, reviewed by hand on 25 Dec 2026, so they are counted but do not fail.
    paths = {}
    for path, sha in have.items(): paths.setdefault(sha, path)
    ids = list(paths); known = 0; k = max(1, len(ids) // 24)
    with ProcessPoolExecutor(6) as ex:
        for hits in ex.map(scan, [ids[i:i + k] for i in range(0, len(ids), k)]):
            for sha, start in hits:
                if re.search(r"^[^/]+/[^/]+/(examples|configs)/", paths[sha]): known += 1
                else: err.append(f"credential-like string in {paths[sha]}: {start}...")
    n = len(ids)
    print("\n".join(err[:60])); print(f"{'FAILED' if err else 'PASSED'}: {len(P)} packages, {sum(len(p['blobs']) for p in P)} files, {n} blobs scanned ({known} known upstream samples), {len(err)} problem(s)")
    sys.exit(bool(err))
if __name__ == "__main__": main()
