"""Audit repositories that the main audit cannot see: moved ones, and projects hosted outside GitHub."""
import json, subprocess, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from collection_audit import details, meta
from collection_common import CACHE, HOSTED, SUCCESSORS, cache_dir, licence, load, save

def api(url): return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "collection-audit"}), timeout=60))
def git(d, *a): return subprocess.run(["git", "-C", str(d), *a], capture_output=True, check=True, timeout=900).stdout.decode("utf-8", "replace")

def hosted(url, spdx):
    host, path = url.removeprefix("https://").split("/", 1)
    if host == "gitlab.com":
        d = api("https://gitlab.com/api/v4/projects/" + urllib.parse.quote(path, safe="")); n, pushed = d["star_count"], d["last_activity_at"]
    else:
        d = api(f"https://{host}/api/v1/repos/{path}"); n, pushed = d["stars_count"], d["updated_at"]
    sha = git(".", "ls-remote", url + ".git", "refs/heads/" + d["default_branch"]).split()[0]
    m = dict(nameWithOwner=path, url=url, description=d["description"], stargazerCount=n, isArchived=d.get("archived", False), isDisabled=False, pushedAt=pushed,
             diskUsage=None, primaryLanguage=None, licenseInfo={"spdxId": spdx, "name": spdx}, defaultBranchRef={"name": d["default_branch"], "target": {"oid": sha}})
    base = cache_dir(path); base.mkdir(parents=True, exist_ok=True)
    if spdx == "MIT" and not (base / "tree.json").exists():  # copyable: list files with sizes from a shallow clone
        c = CACHE / "_hosted" / path.replace("/", "__"); c.mkdir(parents=True, exist_ok=True)
        git(c, "init", "-q", "--bare"); git(c, "fetch", "-q", "--depth", "1", url + ".git", sha)
        rows = [l.split("\t", 1) for l in git(c, "ls-tree", "-r", "-l", "-z", sha).split("\0") if l]
        files = [[p, int(a.split()[3])] for a, p in rows if a.split()[1] == "blob" and not a.startswith("120000")]
        (base / "LICENSE.txt").write_text("LICENSE\n" + git(c, "show", sha + ":LICENSE"), encoding="utf-8")
        (base / "tree.json").write_text(json.dumps({"sha": sha, "truncated": False, "files": files}), encoding="utf-8")
    return m

if __name__ == "__main__":
    a = load("audit.json"); new = meta(list(SUCCESSORS.values()))
    for old, cur in SUCCESSORS.items(): a[old] = new[cur]; details((cur, new[cur]))
    with ThreadPoolExecutor(4) as ex: a.update(zip(HOSTED, ex.map(lambda v: hosted(*v), HOSTED.values())))
    save("audit.json", a); print({k: a[k] and licence(a[k])[:2] for k in [*SUCCESSORS, *HOSTED]})
