"""Copy the reusable parts of every permissively licensed repo into its department folder.

  python scripts/collection_fetch.py --plan          show what would be copied
  python scripts/collection_fetch.py [--limit N]     fetch (resumable: finished packages are skipped)

Selection: small repos are copied whole. From large ones we take the root manifests, complete example
directories, deployment configs, then core source directories, up to a per-repo budget.
"""
import argparse, datetime, json, os, re, shutil, subprocess, sys, threading
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from collection_common import *

MAX_FILES, MAX_BYTES, MAX_FILE = 100, 900_000, 120_000
WORK = CACHE / "_work"
BIG = {"lucide-icons/lucide": (6000, 4_000_000), "lipis/flag-icons": (700, 5_000_000), "aaronfagan/svg-credit-card-payment-icons": (400, 3_000_000)}
# Very large repos where only one area is reusable on its own
FOCUS = {"gitlab-org/gitlab-foss": re.compile(r"(README\.md|LICENSE)$|lib/gitlab/ci/templates/")}

# Agent instruction files are never copied: tools would load them as live instructions for this repo.
SKIP_NAME = re.compile(r"^(agents|claude|gemini|copilot-instructions|skill|warp|conventions)(\..*)?\.md$|^\.(cursorrules|windsurfrules|clinerules|gitattributes|gitmodules|npmrc|pypirc|netrc|mcp\.json)$"
    r"|^\.env(\.(local|production|development|test|staging|prod|dev))?$|^(package-lock\.json|npm-shrinkwrap\.json|pnpm-lock\.yaml|bun\.lockb?|composer\.lock|poetry\.lock|uv\.lock|cargo\.lock|gemfile\.lock|go\.sum|yarn\.lock|flake\.lock)$"
    r"|\.(min\.(js|css)|map|snap|lock|pem|key|p12|pfx|crt|cer|der|jks|keystore|pub|asc|gpg)$|^id_(rsa|ed25519)|^(changelog|history|releases?)(\..*)?$|\.ee\.", re.I)
SKIP_DIR = re.compile(r"^(node_modules|vendor|vendored|third[-_]?party|3rdparty|external|dist|build|out|target|coverage|__pycache__|__snapshots__|snapshots|\.git.*|\.agents?|\.claude|\.cursor|\.codex|\.gemini|\.windsurf|\.cline.*|\.roo|\.kiro|\.idea|\.vscode|\.yarn|\.husky|\.changeset"
    r"|ee|enterprise|proprietary|commercial|locales?|i18n|translations?|lang|testdata|fixtures?|__fixtures__|__tests__|tests?|e2e|spec|specs|benchmarks?|benches|bench|deps|certs?|secrets?|keys|licenses)$", re.I)
OK_EXT = set("""py ts tsx js jsx mjs cjs mts cts vue svelte astro go rs java kt kts swift dart cs fs php rb ex exs erl lua c h cc cpp hpp m mm scala clj groovy r jl zig sh bash zsh fish ps1 bat
 sql prisma graphql gql proto yaml yml toml json jsonc json5 ini cfg conf properties xml gradle tf tfvars hcl rego cue nix cedar polar fga zed md mdx rst adoc txt html css scss sass less styl svg hbs ejs jinja j2 tpl tmpl liquid mjml njk twig pug erb haml
 csproj sln fsproj props targets cmake mk bru http rest rdoc gemspec ipynb example sample template dist dockerfile service caddyfile qml ui glsl wgsl frag vert bpmn robot feature po""".split())
OK_NAME = re.compile(r"^(dockerfile.*|containerfile|makefile|procfile|justfile|rakefile|gemfile|caddyfile|jenkinsfile|vagrantfile|.*\.env\.(example|sample|template)|\.env[._-](example|sample|template|dist)|env\.example|\.editorconfig|\.prettierrc|\.eslintrc|\.dockerignore|\.gitignore|\.nvmrc|cmakelists\.txt|go\.mod|notice|authors|copying|licen[cs]e.*)$", re.I)
CODE = re.compile(r"\.(py|tsx?|jsx?|mjs|go|rs|java|kt|swift|cs|fs|php|rb|exs?|c|h|cc|cpp|m|dart|vue|svelte|scala|zig)$", re.I)
EXAMPLES = re.compile(r"^(examples?|samples?|demos?|templates?|starters?|recipes?|cookbooks?|quick-?starts?|playgrounds?|tutorials?|getting[-_]?started|sample[-_]apps?|usecases|use-cases|reference|snippets|blueprints|workflows|playbooks?|[\w.-]+[-_](examples?|samples?|demos?|starters?|templates?))$", re.I)
CONFIG = re.compile(r"(^|/)(docker-compose[\w.-]*\.ya?ml|compose[\w.-]*\.ya?ml|dockerfile[\w.-]*|caddyfile[\w.-]*|chart\.yaml|values\.yaml|schema\.(prisma|sql|graphql)|openapi\.(ya?ml|json)|[^/]*\.env\.(example|sample)|\.env[._-](example|sample|template))$", re.I)
SOURCE = re.compile(r"^(src|lib|libs|backend|frontend|web|ui|crates|extensions|integrations|adapters|connectors|providers|services?|engine|framework|app_?dir|packages|apps?|core|components?|server|client|cmd|internal|pkg|api|include|python|js|ts|go|sdk|sdks|contrib|plugins?|modules?|servers?|deploy|deployments?|docker|kubernetes|k8s|helm|charts?|infra|configs?|scripts?|schemas?|docs?|documentation|icons?|svg|css|flags|assets|rules|queries|policies|agents?|tools?)$", re.I)

def usable(path, size, excluded, limit=MAX_FILE):
    if size > limit or len(path) > 150 or any(path.startswith(e) for e in excluded) or re.search(r'[<>:"|?*\\]|[. ](/|$)', path): return False
    *dirs, name = path.split("/")
    if any(SKIP_DIR.match(d) for d in (dirs[2:] if path.startswith("packages/node_modules/") else dirs)) or SKIP_NAME.search(name): return False
    if re.match(r"(con|prn|aux|nul|com\d|lpt\d)(\.|$)", name, re.I) or any(re.match(r"(con|prn|aux|nul)$", d, re.I) for d in dirs): return False
    if OK_NAME.match(name): return True
    ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""
    if ext in ("json", "txt", "xml", "svg", "html", "po") and size > 60_000: return False
    return ext in OK_EXT

def choose(full, files, excluded):
    mf, mb = BIG.get(full.lower(), (MAX_FILES, MAX_BYTES))
    if full in FOCUS: files = [(p, s) for p, s in files if FOCUS[full].match(p)]
    good = {p: s for p, s in files if usable(p, s, excluded)}
    picked, used, note = {}, 0, []
    def add(group, cap=1.0):
        nonlocal used
        new = [p for p in group if p not in picked]; b = sum(good[p] for p in new)
        if not new or len(picked) + len(new) > mf * cap or used + b > mb * cap: return False
        for p in new: picked[p] = 1
        used += b; return True
    if len(good) <= mf * 1.6 and sum(good.values()) <= mb * 1.3:
        return list(good), "one self-contained area of a very large repo" if full in FOCUS else "complete source (reusable text files)"
    if full.lower() in BIG:
        add([p for p in good if p.endswith(".svg") or "/" not in p]); return list(picked), "full SVG set"
    for p in sorted((p for p in good if "/" not in p), key=lambda p: (not p.lower().startswith(("readme", "licen", "notice")), good[p])): add([p], .25)
    units = defaultdict(list)
    for p in good:
        parts = p.split("/")
        for i, d in enumerate(parts[:-1]):
            if EXAMPLES.match(d):
                units["/".join(parts[:i + 2]) if len(parts) > i + 2 else "/".join(parts[:i + 1]) + "/*"].append(p); break
    def rank(u):
        names = {p.rsplit("/", 1)[-1].lower() for p in units[u]}
        ready = any(n.startswith("readme") for n in names) + bool(names & {"package.json", "pyproject.toml", "go.mod", "cargo.toml", "requirements.txt", "docker-compose.yml", "main.py", "pom.xml"})
        return (u.count("/") > 3, -ready, sum(good[p] for p in units[u]))
    ex = sum(add(units[u], .75) for u in sorted(units, key=rank))
    if ex: note.append(f"{ex} example group(s)")
    n = sum(add([p], .85) for p in sorted((p for p in good if CONFIG.search(p)), key=lambda p: (p.count("/"), good[p])))
    if n: note.append("deployment and schema files")
    dirs = defaultdict(list)
    for p in good:
        if "/" in p: dirs[p.rsplit("/", 1)[0]].append(p)
    norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower()); name = norm(full.split("/")[1])
    def main_dir(d): t = d.split("/")[0]; return bool(SOURCE.match(t)) or (len(norm(t)) > 2 and (norm(t) in name or name in norm(t)))
    codey = {d: sum(bool(CODE.search(p)) for p in ps) >= max(1, len(ps) / 2) for d, ps in dirs.items()}
    if sum(bool(CODE.search(p)) for p in picked) < 10:  # config-heavy repo: take core code before anything else
        for p in [p for p in picked if "/" in p and not CODE.search(p)][20:]: used -= good[p]; del picked[p]
    def srank(d): return (not codey[d], not main_dir(d), d.split("/")[0].lower() in ("docs", "doc", "documentation", "scripts"), d.count("/"), -len(dirs[d]) if len(dirs[d]) < 25 else 0)
    src = sum(add(dirs[d]) for d in sorted(dirs, key=srank)[:400])
    if src: note.append(f"{src} core source folder(s)")
    if len(picked) < .6 * mf and used < .6 * mb:  # split example groups that were too big, then loose source files
        split = defaultdict(list)
        for u, ps in units.items():
            if not all(p in picked for p in ps):
                for p in ps: split[p.rsplit("/", 1)[0]].append(p)
        k = sum(add(split[d]) for d in sorted(split, key=lambda d: (d.count("/"), len(split[d]))))
        if k: note.append(f"{k} example subfolder(s)")
        for p in sorted((p for p in good if "/" in p and main_dir(p)), key=lambda p: (p.count("/"), good[p]))[:400]: add([p])
    if len(picked) < 12:
        for p in sorted(good, key=lambda p: (p.count("/"), good[p])): add([p])
        note.append("top-level source")
    return list(picked), ", ".join(note)

def plan():
    """Selection for every repo, cached in .cache/plan.json (delete it after changing the rules)."""
    c = CACHE / "plan.json"
    if not c.exists(): c.write_text(json.dumps(make_plan()), encoding="utf-8")
    return json.loads(c.read_text(encoding="utf-8"))

def select(j):
    t = json.loads((cache_dir(j["full"]) / "tree.json").read_text(encoding="utf-8")); sizes = {p: n for p, n in t["files"]}
    files, how = choose(j["full"], t["files"], j["excl"])
    return dict(j, sha=t["sha"], files=files, how=how, bytes=sum(sizes[p] for p in files))

def make_plan():
    audit, cat = load("audit.json"), json.loads((ROOT / "CATALOG.json").read_text(encoding="utf-8"))
    base = {r["slug"].lower(): r for r in cat["repositories"] if not r.get("collection")}
    jobs, seen = [], set()
    for r in resources():
        m = audit.get(r["slug"] or "") or next((v for k, v in audit.items() if v and r["slug"] and k.lower() == r["slug"].lower()), None)
        if not m or m["nameWithOwner"].lower() in seen: continue
        full = m["nameWithOwner"]; seen.add(full.lower())
        lic, ok, excl = licence(m)
        if not ok: continue
        old = base.get(r["slug"].lower()) or base.get(full.lower())
        jobs.append(dict(full=full, url=m["url"], slug=r["slug"], cat=category(r), lic=lic, excl=excl, already=(old or {}).get("vendored_path") if (old or {}).get("vendored") else None))
    with ProcessPoolExecutor(8) as ex: jobs = list(ex.map(select, jobs, chunksize=8))
    names = defaultdict(list)
    for j in jobs: names[(j["cat"], j["full"].split("/")[1].lower())].append(j)
    for (c, n), js in names.items():
        for j in js: j["dest"] = f"{c}/vendored/" + (j["full"].split("/")[1] if len(js) == 1 else j["full"].replace("/", "-"))
    return jobs

def git(d, *a, inp=None):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_LFS_SKIP_SMUDGE="1")
    r = subprocess.run(["git", "-C", str(d), "-c", "core.autocrlf=false", "-c", "core.longpaths=true", "-c", "core.symlinks=false", "-c", "filter.lfs.smudge=", "-c", "filter.lfs.process=", "-c", "filter.lfs.required=false", *a],
                       input=None if inp is None else inp.encode(), capture_output=True, env=env, timeout=240)
    if r.returncode: raise RuntimeError(f"git {a[0]}: {r.stderr.decode('utf-8', 'replace').strip()[-300:]}")
    return r.stdout.decode("utf-8", "replace")

SECRET = re.compile(r"(?<![A-Za-z0-9])(?:AKIA[0-9A-Z]{16}|ASIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{36}|github_pat_\w{60,}|glpat-[\w-]{20}|xox[abeoprs]-[\w-]{10,}|xapp-\d-\w+-\d+-\w+|hooks\.slack\.com/(services|workflows|triggers)/[A-Z]\w{6,}|[sr]k_(live|test)_[A-Za-z0-9]{16,}"
    r"|whsec_[A-Za-z0-9+/]{24,}|sk-(proj-|ant-|or-v1-|svcacct-)?[A-Za-z0-9_-]{32,}|AIza[\w-]{35}|ya29\.[\w-]{30,}|GOCSPX-[\w-]{20,}|SG\.[\w-]{16,}\.[\w-]{20,}|key-[0-9a-f]{32}|(AC|SK)[0-9a-f]{32}|npm_[A-Za-z0-9]{36}|pypi-[\w-]{50,}|dop_v1_\w{60,}"
    r"|rzp_(live|test)_[A-Za-z0-9]{14}|sq0(atp|csp)-[\w-]{22,}|shp(at|ca|pa|ss)_[a-fA-F0-9]{32}|hf_[A-Za-z]{34}|r8_\w{37}|re_[A-Za-z0-9]{8}_[A-Za-z0-9]{20,}|lin_api_\w{40}|(ntn|secret)_[A-Za-z0-9]{43,}|figd_[\w-]{40}|sbp_[a-f0-9]{40}|pscale_\w+_[\w.-]{32,}|dckr_pat_[\w-]{27}|hv[sb]\.[\w-]{24,}|EAA[A-Za-z0-9]{80,}"
    r"|-----BEGIN (RSA |EC |OPENSSH |DSA |PGP |ENCRYPTED )?PRIVATE KEY|\b\d{8,10}:AA[\w-]{33}\b|discord(app)?\.com/api/webhooks/\d+/[\w-]{30,}|AccountKey=[A-Za-z0-9+/=]{60,}|[MN][A-Za-z\d]{23,}\.[\w-]{6}\.[\w-]{27,}"
    r"|(mongodb(\+srv)?|postgres(ql)?|mysql|redis|amqp)://[^\s:/@]+:[^\s@$<{]{8,}@[\w-]+\.[\w.-]*(mongodb\.net|amazonaws\.com|supabase\.co|neon\.tech|upstash\.io|rds\.|cloud))")
BAD_LIC = re.compile(r"GNU (AFFERO |LESSER |LIBRARY )?GENERAL PUBLIC|Business Source License|Elastic License|Server Side Public|Functional Source|Commons Clause|enterprise (edition )?license|commercial (license|use)|NonCommercial|ShareAlike|all rights reserved\.?\s*$|proprietary", re.I)
GOOD_LIC = re.compile(r"Permission is hereby granted, free of charge|Apache License|Redistribution and use in source and binary|Permission to use, copy, modify|CC0|public domain|Attribution 4\.0", re.I)

def onerr(f, p, e):
    try: os.chmod(p, 0o700); f(p)
    except OSError: pass
def wipe(p):
    s = "\\\\?\\" + str(p) if os.name == "nt" else str(p)
    if os.path.exists(s): shutil.rmtree(s, onexc=onerr)

def fetch(j):
    dest, work = ROOT / j["dest"], WORK / j["full"].replace("/", "__")
    wipe(work); work.mkdir(parents=True)
    git(work, "init", "-q")
    git(work, "remote", "add", "origin", j["url"] + ".git")
    git(work, "config", "remote.origin.promisor", "true"); git(work, "config", "remote.origin.partialclonefilter", "blob:none")
    git(work, "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", j["sha"])
    tree = {l.split("\t", 1)[1]: l.split()[2] for l in git(work, "ls-tree", "-r", "-z", j["sha"]).split("\0") if l and l.split()[1] == "blob" and not l.startswith("120000")}
    want = [p for p in j["files"] if p in tree]
    dirs = {"/".join(p.split("/")[:i]) for p in want for i in range(1, p.count("/") + 1)}
    lics = [p for p in tree if re.match(r"(licen[cs]e|copying|notice|unlicense|copyright|patents)", p.rsplit("/", 1)[-1], re.I) and (("/" not in p) or p.rsplit("/", 1)[0] in dirs)
            and not re.search(r"\.(py|ts|tsx|js|go|java|rs|php|rb|cs|kt|json|svg|png)$", p, re.I)][:60]
    allp = sorted(set(want) | set(lics))
    # Ask for every wanted blob in one batch; the lazy fetch would request them one at a time.
    git(work, "-c", "fetch.negotiationAlgorithm=noop", "fetch", "-q", "--no-tags", "--no-write-fetch-head", "--filter=blob:none", "--stdin", "origin",
        inp="\n".join(sorted({tree[p] for p in allp})) + "\n")
    git(work, "--literal-pathspecs", "checkout", j["sha"], "--pathspec-from-file=-", "--pathspec-file-nul", inp="\0".join(allp))
    dropped = []
    # A nested licence that is not clearly permissive removes its whole folder.
    for p in [p for p in lics if "/" in p and re.match(r"(licen[cs]e|copying)", p.rsplit("/", 1)[-1], re.I)]:
        txt = (work / p).read_text(encoding="utf-8", errors="replace")
        if not GOOD_LIC.search(txt) or (BAD_LIC.search(txt[:1500])):
            d = p.rsplit("/", 1)[0] + "/"; allp = [q for q in allp if not q.startswith(d)]; dropped.append(f"{d} (separate licence)")
    keep = []
    for p in allp:
        f = work / p
        if not f.is_file() or f.is_symlink(): continue
        b = f.read_bytes()
        isl = p in lics
        if not isl and (b.startswith(b"version https://git-lfs") or b"\0" in b[:4000]): dropped.append(f"{p} (binary)"); continue
        s = b.decode("utf-8", "replace")
        if SECRET.search(s): dropped.append(f"{p} (credential-like string)"); continue
        if not isl and re.search(r"SPDX-License-Identifier:\s*\(?(A?GPL|LGPL|BUSL|SSPL|Elastic|FSL)|GNU (Affero |Lesser )?General Public License", s[:3000]): dropped.append(f"{p} (copyleft header)"); continue
        keep.append(p)
    # integrity: every kept file must hash to the blob in the pinned upstream commit
    h = git(work, "hash-object", "--no-filters", "--stdin-paths", inp="\n".join(keep) + "\n").split()
    bad = [p for p, x in zip(keep, h) if tree[p] != x]
    if bad or len(h) != len(keep): raise RuntimeError(f"hash mismatch: {bad[:3]}")
    code = [p for p in keep if p not in lics]
    if not code: raise RuntimeError("nothing reusable left after filtering")
    tmp = dest.with_name(dest.name + ".tmp"); wipe(tmp)
    lp = lambda x: "\\\\?\\" + str(x) if os.name == "nt" else str(x)
    size = 0
    for p in keep:
        q = tmp / ("ATTRIBUTION.upstream.md" if p == "ATTRIBUTION.md" else p); os.makedirs(lp(q.parent), exist_ok=True); shutil.copyfile(lp(work / p), lp(q)); size += os.path.getsize(lp(q))
    cached = (cache_dir(j["full"]) / "LICENSE.txt").read_text(encoding="utf-8").split("\n", 1)
    if not any(n.lower().startswith(("license", "licence", "copying")) and (tmp / n).is_file() for n in os.listdir(lp(tmp))) or not any((tmp / n).exists() for n in ("LICENSE", "LICENSE.md", "LICENSE.txt", "license", "COPYING")):
        (tmp / "LICENSE").write_text(cached[1], encoding="utf-8", newline="\n")
    (tmp / "ATTRIBUTION.md").write_text(f"""# Attribution & License Notice

- **Source Repository**: [{j['full']}]({j['url']})
- **Upstream URL**: {j['url']}
- **Pinned Commit**: `{j['sha']}`
- **License**: `{j['lic']}`
- **Fetched On**: {datetime.date.today()}
- **Included**: {len(keep)} unmodified files ({j['how']}). This is a selection, not the full project: get everything at the pinned commit above.
{('- **Left out**: ' + '; '.join(f'`{e}` (not copied: other licence terms or sample keys)' for e in j['excl']) + chr(10)) if j['excl'] else ''}{('- **Credit**: ' + CREDITS[j['full']] + chr(10)) if j['full'] in CREDITS else ''}
All files in this directory come from the upstream repository above and remain subject to its original license (preserved here).
""", encoding="utf-8", newline="\n")
    wipe(dest); os.rename(lp(tmp), lp(dest))
    wipe(work)
    return dict(dest=j["dest"], slug=j["full"], url=j["url"], listed_as=j["slug"], sha=j["sha"], license=j["lic"], files=len(keep), bytes=size, included=j["how"], dropped=dropped,
                blobs={"ATTRIBUTION.upstream.md" if p == "ATTRIBUTION.md" else p: tree[p] for p in keep})

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--plan", action="store_true"); ap.add_argument("--limit", type=int); ap.add_argument("--only"); a = ap.parse_args()
    jobs = plan()
    if a.only: jobs = [j for j in jobs if re.search(a.only, j["full"], re.I)]
    new = [j for j in jobs if not j["already"]]
    if a.plan:
        print(len(jobs), "copyable;", len(jobs) - len(new), "already in the library;", len(new), "to fetch;", sum(len(j["files"]) for j in new), "files;", sum(j["bytes"] for j in new) >> 20, "MiB")
        for j in new: print(f"{len(j['files']):5} {j['bytes']>>10:6}K {j['full']}  -> {j['dest']}  [{j['how']}]")
        return
    p = COLL / "manifest.json"; man = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"packages": {}, "failures": {}}
    todo = [j for j in new if j["full"] not in man["packages"]][:a.limit]
    lock = threading.Lock()
    def flush():
        t = p.with_suffix(".tmp"); t.write_text(json.dumps(man, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8", newline="\n"); os.replace(t, p)
    def run(j):
        for n in range(3):
            try: return fetch(j), None
            except Exception as e: err = f"{type(e).__name__}: {e}"
        return None, err
    with ThreadPoolExecutor(10) as ex:
        fs = {ex.submit(run, j): j for j in todo}
        for n, f in enumerate(as_completed(fs), 1):
            j = fs[f]; ok, err = f.result()
            with lock:
                if ok: man["packages"][j["full"]] = ok; man["failures"].pop(j["full"], None)
                else: man["failures"][j["full"]] = err
                if n % 10 == 0: flush()
            print(f"[{n}/{len(todo)}] {j['full']}: " + (f"{ok['files']} files" + (f", {len(ok['dropped'])} dropped" if ok["dropped"] else "") if ok else "FAILED " + err), flush=True)
    flush(); print("done:", len(man["packages"]), "packages;", len(man["failures"]), "failures")
if __name__ == "__main__": main()
