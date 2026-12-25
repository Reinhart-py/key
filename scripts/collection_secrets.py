"""List secret-shaped strings in files that are new or changed since a commit (default origin/main).

Run it before pushing: GitHub push protection knows more key formats than the filter in collection_fetch.py.
Usage: python scripts/collection_secrets.py [BASE]     compares BASE with the staged files
"""
import re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from collection_common import ROOT
from collection_fetch import SECRET
MORE = re.compile(r"\bsgp_\w{20,}|\bslk_[a-f0-9]{64}|\bdapi[a-h0-9]{32}|\bAPI-[A-Z0-9]{25,}|\b[A-Za-z0-9]{6}_[A-Za-z0-9]{29}_mmk|\bgls?[ac]_[\w+/=]{32,}|\bPMAK-[a-f0-9]{24}-\w+|\bpul-[a-f0-9]{40}|\bdp\.[a-z]{2,4}\.\w{40,}"
    r"|\bATATT3[\w=-]{50,}|\bNRAK-\w{27}|\bnfp_\w{36,}|\bsntry[su]_[\w=+/-]{40,}|\brubygems_[a-f0-9]{48}|\bEZ[AT]K\w{54}|\bfio-u-\w{40,}|\bduffel_(?:test|live)_\w{40,}|\bpplx-\w{48}|\bgsk_\w{50,}|\bxai-\w{70,}"
    r"|\bAGE-SECRET-KEY-1\w{50,}|\bLTAI\w{16,}|\bdt0c01\.\w{24}\.\w{60,}|\b[0-9a-f]{32}-us\d{1,2}\b|\btskey-\w+-\w+-\w+|\brdme_\w{70}|\bshippo_(?:live|test)_[a-f0-9]{40}|\bcio\w{32}\b|\bA3-[A-Z0-9]{6}-")

def scan(ids):
    data = subprocess.run(["git", "-C", str(ROOT), "cat-file", "--batch"], input=("\n".join(ids) + "\n").encode(), capture_output=True, check=True).stdout; i, out = 0, {}
    while i < len(data):
        j = data.index(b"\n", i); sha, _, n = data[i:j].decode().split(); b = data[j + 1:j + 1 + int(n)]; i = j + 2 + int(n)
        if b"\0" in b[:4000]: continue
        t = b.decode("utf-8", "replace"); h = {m.group()[:8] for r in (SECRET, MORE) for m in r.finditer(t)}
        if h: out[sha] = sorted(h)[:4]
    return out

def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
    raw = subprocess.run(["git", "-C", str(ROOT), "diff", "--cached", "--raw", "--no-abbrev", "--no-renames", "--diff-filter=AM", "-z", base], capture_output=True, check=True).stdout.decode().split("\0")
    P = {raw[i + 1]: raw[i].split()[3] for i in range(0, len(raw) - 1, 2)}; ids = list(dict.fromkeys(P.values())); hits = {}
    with ProcessPoolExecutor(6) as ex:
        for h in ex.map(scan, [ids[k::48] for k in range(48) if ids[k::48]]): hits.update(h)
    bad = [(p, hits[s]) for p, s in P.items() if s in hits]
    for p, h in bad: print(p, *h)
    print(f"{'FAILED' if bad else 'PASSED'}: {len(P)} new or changed files, {len(bad)} with secret-shaped strings"); sys.exit(bool(bad))
if __name__ == "__main__": main()
