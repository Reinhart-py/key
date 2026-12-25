"""Rebuild every index from collection/*.json: category and domain READMEs, CATALOG, licence ledger, root README.

Safe to run repeatedly: generated text lives between collection markers and is replaced in place.
"""
import datetime, json, os, re, subprocess
from collections import Counter, defaultdict
from collection_common import *
from collection_extract import BATCHES
from collection_guides import G

A, Z = "<!-- collection:start -->", "<!-- collection:end -->"
DOMAINS = {"messaging": "Messaging & Social Platforms", "commerce": "Commerce & Business Apps", "business-operations": "Business Operations",
    "identity-and-security": "Identity & Security", "data-and-backend": "Data & Backend", "saas-and-billing": "SaaS & Billing",
    "frontend-and-mobile": "Frontend & Mobile", "devops-and-automation": "DevOps & Automation", "ai-and-agents": "AI, Voice & Chatbots"}
BT = {b: t for _, b, t in BATCHES}

def write(p, s): (ROOT / p).parent.mkdir(parents=True, exist_ok=True); (ROOT / p).write_text(s.rstrip("\n") + "\n", encoding="utf-8", newline="\n")
def read(p): return (ROOT / p).read_text(encoding="utf-8")
def stars(n): return "-" if n is None else f"{n/1000:.1f}k" if n >= 1000 else str(n)
def cell(s, n=230):
    s = re.sub(r"\s+", " ", s or "").replace("|", "\\|").replace("<", "&lt;").replace("—", "-").strip()
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " ..."
def block(path, text, before=None):
    s = read(path); new = f"{A}\n{text.strip()}\n{Z}"
    if A in s: s = s[:s.index(A)] + new + s[s.index(Z) + len(Z):]
    elif before and before in s: i = s.rindex(before); s = s[:i] + new + "\n\n" + s[i:]
    else: s = s.rstrip() + "\n\n" + new
    write(path, s)

def main():
    res, audit, man = resources(), load("audit.json"), load("manifest.json")
    low = {k.lower(): v for k, v in audit.items()}
    cat = json.loads(read("CATALOG.json"))
    # restore the original entries, then layer the collection on top
    repos = [r for r in cat["repositories"] if r.get("collection") != "added"]
    for r in repos:
        r.pop("core_path", None)
        if r.pop("collection", None): r["vendored"] = False; r["vendored_path"] = None
    base = {}
    for r in repos: base[r["slug"].lower()] = r; base.setdefault(r["url"].split("github.com/")[-1].lower(), r)
    for r in repos:
        if r["slug"].lower() in CORRECTED: r["description"] = CORRECTED[r["slug"].lower()]
    entries, by_full = [], {}
    for r in res:
        m = low.get((r["slug"] or "").lower()); full = m["nameWithOwner"] if m else None
        fix = CORRECTED.get((full or r["slug"] or "").lower())
        if fix: r = dict(r, summary=fix)
        key = (full or r["slug"] or r["url"]).lower(); c = category(r)
        if key in by_full: by_full[key]["also"].append(r); by_full[key]["cats"].add(c); continue
        e = dict(r=r, m=m, full=full, cat=c, cats={c}, also=[], path=None, pkg=None)
        if m:
            e["lic"], e["ok"], _ = licence(m); e["pkg"] = man["packages"].get(full)
            o = base.get(r["slug"].lower()) or base.get(full.lower())
            if e["pkg"]: e["path"] = e["pkg"]["dest"]
            elif o and o.get("vendored"): e["path"] = o["vendored_path"]
            if e["path"] and not (ROOT / e["path"]).is_dir(): raise SystemExit("missing " + e["path"])
            if o:
                if e["pkg"] and o["vendored"]: o["core_path"] = e["path"]
                elif e["pkg"]: o.update(vendored=True, vendored_path=e["path"], license=e["lic"], collection="vendored")
            else:
                repos.append(dict(slug=full, category=c, domain=DOMAINS[c.split("/")[0]], url=m["url"], license=e["lic"],
                    language=(m["primaryLanguage"] or {}).get("name"), stars=m["stargazerCount"], description=cell(r["summary"] or m["description"], 300),
                    topics=[], vendored=bool(e["path"]), vendored_path=e["path"], error=None, collection="added", archived=m["isArchived"],
                    **({"listed_as": r["slug"]} if r["slug"].lower() != full.lower() else {})))
        entries.append(e); by_full[key] = e

    # packages fetched for projects that the document does not list
    used = {e["pkg"]["slug"] for e in entries if e["pkg"]}
    for s, p in man["packages"].items():
        if s in used: continue
        o = base[s.lower()]
        if o["vendored"]: o["core_path"] = p["dest"]
        else: o.update(vendored=True, vendored_path=p["dest"], license=p["license"], collection="vendored")

    def status(e):
        if not e["r"]["slug"]: return "Hosted service or external site"
        if not e["m"]: return "**Unavailable**: the listed repo returns 404" + ("; link goes to the official source" if e["r"]["slug"] in OFFICIAL_HOMES else "")
        s = []
        if e["path"]: s.append("**In this repo**")
        elif e["ok"]: s.append("Link only (copy failed)")
        else: s.append("Link only (licence)")
        if e["m"]["isArchived"]: s.append("archived upstream")
        if e["r"]["slug"].lower() != e["full"].lower(): s.append(f"listed as `{e['r']['slug']}`")
        return "; ".join(s)
    def row(e, here):
        r, m = e["r"], e["m"]; url = m["url"] if m else OFFICIAL_HOMES.get(r["slug"], [r["url"]])[0]
        what = cell(r["summary"] or (m or {}).get("description"))
        local = f"[`{e['path'].split('/', 2)[-1]}`]({os.path.relpath(e['path'], here).replace(os.sep, '/')}/)" if e["path"] else "-"
        return f"| [{cell(e['full'] or r['name'])}]({url}) | {what} | {'`' + e['lic'] + '`' if m else '-'} | {stars(m['stargazerCount']) if m else '-'} | {local} | {status(e)} |"
    HEAD = "| Project | What it provides | Checked licence | Stars | Local copy | Status |\n| :-- | :-- | :-- | :-- | :-- | :-- |"

    # category READMEs
    per = defaultdict(lambda: defaultdict(list))
    for e in entries:
        for c in e["cats"]: per[c][(e["r"]["batch"], e["r"]["section"])].append(e)
    for c, secs in per.items():
        if c in NEW_CATEGORIES:
            t, dom, tags, summ = NEW_CATEGORIES[c]; rows, mer, pre = G[c]
            cat["categories"][c] = dict(title=t, domain=DOMAINS[c.split("/")[0]], tags=tags, summary=summ, readme=f"{c}/README.md", local_artifacts=[], external_links=[], repository_count=0)
            pick = "\n".join(f"| {n} | [{s}](https://github.com/{s})" + (f" ([local]({os.path.relpath(by_full[s.lower()]['path'], c).replace(os.sep, '/')}/))" if by_full[s.lower()]["path"] else "") + f" | {w} |" for n, s, w in rows)
            write(f"{c}/README.md", f"""# {t}

> **Domain**: {DOMAINS[c.split('/')[0]]} · **Path**: `{c}/` · **Tags**: {', '.join(f'`{x}`' for x in tags)}

{summ}

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
{pick}

## How It Works

```mermaid
{mer}
```

## Dependencies & Prerequisites

{chr(10).join('- ' + p for p in pre)}
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls {c}/vendored
cat {c}/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

{A}
{Z}

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)""")
        n = sum(len(v) for v in secs.values()); loc = sum(bool(e["path"]) for v in secs.values() for e in v)
        out = [f"## Collected Resources", "", f"{n} resources from the source collection, {loc} with code in this repo. Licences were read from each repo's licence file, not from its description.", ""]
        for (b, s), es in secs.items(): out += [f"### {s or BT[b]}", "", HEAD, *[row(e, c) for e in es], ""]
        block(f"{c}/README.md", "\n".join(out), "\n---\n")
        info = cat["categories"][c]
        info["local_artifacts"] = [x for x in info["local_artifacts"] if not x.startswith(f"{c}/vendored/") ] + ([f"{c}/vendored/"] if (ROOT / c / "vendored").is_dir() else [])

    # catalog
    cnt = Counter(r["category"] for r in repos)
    for k, v in cat["categories"].items(): v["repository_count"] = cnt[k]
    old_vend = json.loads(read("scripts/vendored_manifest.json"))
    cat["repositories"] = repos; cat["total_categories"] = len(cat["categories"]); cat["total_repositories"] = len(repos)
    cat["total_vendored_packages"] = len(old_vend) + len(man["packages"])
    cat["external_services"] = [dict(name=e["r"]["name"], url=e["r"]["url"], category=e["cat"], summary=cell(e["r"]["summary"], 300)) for e in entries if not e["r"]["slug"]]
    write("CATALOG.json", json.dumps(cat, indent=2, ensure_ascii=False))
    lines = [f"| [{r['slug']}]({r['url']}) | [{r['category']}](./{r['category']}/README.md) | `{r['license']}` | {r['language'] or '-'} | {stars(r['stars'])} | " + (f"[`{r['vendored_path']}`](./{r['vendored_path']})" if r["vendored"] else "Link only") + " |" for r in repos]
    write("CATALOG.md", f"""# Complete Resource Catalog

Total Categories: **{len(cat['categories'])}** · Total Upstream Repositories: **{len(repos)}** · Vendored Packages: **{cat['total_vendored_packages']}**

> AI Agents: Read [`CATALOG.json`](./CATALOG.json) for programmatic filtering by tag, category, license, or vendored path.

| Repository | Category | License | Language | Stars | Vendored |
| :--- | :--- | :--- | :--- | :--- | :--- |
""" + "\n".join(lines))
    P = sorted(man["packages"].values(), key=lambda p: p["dest"].lower())
    block("THIRD_PARTY_LICENSES.md", "## Document Collection\n\nAdded from the source document. Also accepted here, as permissive: `PostgreSQL`, `MIT-0` and public domain.\n\n| Vendored Path | Upstream Repository | License | Pinned Commit | Files | Included |\n| :--- | :--- | :--- | :--- | :--- | :--- |\n" +
        "\n".join(f"| [`{p['dest']}`](./{p['dest']}) | [{p['slug']}]({p.get('url') or 'https://github.com/' + p['slug']}) | `{p['license']}` | `{p['sha'][:10]}` | {p['files']} | {p['included']} |" for p in P))

    # department READMEs
    for d, t in DOMAINS.items():
        rows = []
        for k, v in sorted(cat["categories"].items()):
            if k.startswith(d + "/"):
                rs = [r for r in repos if r["category"] == k]
                rows.append(f"| [{v['title']}](./{k.split('/', 1)[1]}/README.md) | {cell(v['summary'])} | {len(rs)} | {sum(r['vendored'] for r in rs)} |")
        write(f"{d}/README.md", f"# {t}\n\nDepartment index. Each category README has a selection guide, architecture notes and links to local code.\n\n| Category | What it covers | Repos | With local code |\n| :-- | :-- | --: | --: |\n" + "\n".join(rows) + "\n\n---\n[← Back to Master Index](../README.md) · [Full catalog](../CATALOG.md) · [Collection status](../collection/README.md)")

    # collection status pages
    git = [e for e in entries if e["r"]["slug"]]; have = [e for e in git if e["path"]]; gone = [e for e in git if not e["m"]]
    link = [e for e in git if e["m"] and not e["path"] and not e["ok"]]; failed = [e for e in git if e["m"] and not e["path"] and e["ok"]]
    svc = [e for e in entries if not e["r"]["slug"]]
    files = sum(p["files"] for p in P); mb = sum(p["bytes"] for p in P) / 1e6
    bt = []
    for b, t in BT.items():
        es = {id(e): e for e in entries if any(x["batch"] == b for x in [e["r"], *e["also"]])}.values()
        cs = sorted({category(x) for e in es for x in [e["r"], *e["also"]] if x["batch"] == b})
        bt.append(f"| {t} | {len(es)} | {sum(bool(e['path']) for e in es)} | {sum(bool(e['m']) and not e['path'] for e in es)} | {sum(not e['r']['slug'] for e in es)} | {sum(bool(e['r']['slug']) and not e['m'] for e in es)} | " + ", ".join(f"[{c.split('/')[1]}](../{c}/README.md)" for c in cs) + " |")
    perm = re.compile(r"\b(MIT|Apache-2\.0|BSD|ISC|CC0)\b")
    wrong = [e for e in link if perm.search(e["r"]["notes"][:60]) ]
    moved = [e for e in git if e["m"] and e["r"]["slug"].lower() != e["full"].lower()]
    summary = f"""| Result | Count |
| :-- | --: |
| Unique source repos listed in the document ({sum('github.com/' in e['r']['url'] for e in git)} on GitHub) | {len(git)} |
| Code included in this repo | {len(have)} |
| Linked only, because the licence does not allow copying here | {len(link)} |
| Copy failed | {len(failed)} |
| Listed URL no longer exists | {len(gone)} |
| Hosted services and external sites (linked) | {len(svc)} |"""
    write("collection/README.md", f"""# Document Collection

This is the record of what the source document listed and what happened to each item. Generated {datetime.date.today()} by `scripts/collection_build.py`.

{summary}

The new local code is {len(P)} packages, {files:,} files, {mb:.0f} MB. Each file was checked against its Git blob hash at the pinned upstream commit.

## By document section

| Section | Resources | Local code | Link only | Services | Unavailable | Where it lives |
| :-- | --: | --: | --: | --: | --: | :-- |
{chr(10).join(bt)}

A repo listed in several sections is counted in each one, and stored once.

## What a local copy contains

Local copies are **selections, not full mirrors**: at most about {100} files or 900 KB per repo, except three SVG sets that are kept whole. Small repos are copied whole. From large ones you get root manifests, example directories, deployment files and core source folders. `ATTRIBUTION.md` in each package names the exact commit for the rest.

Never copied: binaries, lockfiles, test directories, translation directories, `ee/` and `enterprise/` code, files with credential-like strings, files with copyleft headers, and agent instruction files such as `AGENTS.md` or `CLAUDE.md`.

The code was selected and checked by script. It was **not** built, run or security-reviewed here.

## Files

- [`resources.json`](./resources.json): every listing, with its section and notes
- [`audit.json`](./audit.json): GitHub metadata for every repo
- [`manifest.json`](./manifest.json): commit, licence, file hashes and dropped files for each package
- [`LINK-ONLY.md`](./LINK-ONLY.md): what was not copied, and why
- [`SELECTION-GUIDE.md`](./SELECTION-GUIDE.md): recommendations from the document
- [`best-parts/`](./best-parts/CONTRACT.md): what to reuse from each project, found by reading its code. Published as [`BEST-PARTS.md`](../BEST-PARTS.md)
- [`PROGRESS.md`](./PROGRESS.md): task checklist and log

## Rebuild or resume

```bash
python scripts/collection_audit.py              # refresh metadata, needs gh
python scripts/collection_audit_successors.py
python scripts/collection_fetch.py              # resumes, skips finished packages
python scripts/collection_extras.py             # core code named in the best parts records
python scripts/collection_build.py
python scripts/collection_best.py               # best parts index: checks every file, symbol and line
git add -A
python scripts/validate_repo.py
python scripts/collection_verify.py             # licences, hashes, credentials
python scripts/collection_secrets.py            # key formats that GitHub would reject
```""")
    def tbl(es, f, h): return h + "\n" + "\n".join(f(e) for e in es) if es else "None."
    write("collection/LINK-ONLY.md", f"""# Not Copied, and Why

## Listed URL no longer exists ({len(gone)})

No public source repo of the same project was found. The official source is given where there is one.

{tbl(gone, lambda e: f"| {e['r']['slug']} | {cell(e['r']['summary'] or e['r']['notes'])} | [{OFFICIAL_HOMES[e['r']['slug']][1]}]({OFFICIAL_HOMES[e['r']['slug']][0]}) |", "| Listed repo | Described as | Where it is now |" + chr(10) + "| :-- | :-- | :-- |")}

## Copy failed ({len(failed)})

{tbl(failed, lambda e: f"| [{e['full']}]({e['m']['url']}) | {cell(man['failures'].get(e['full'], 'not attempted'))} |", "| Repo | Error |" + chr(10) + "| :-- | :-- |")}

## The document calls it permissive, but the licence file does not ({len(wrong)})

Check these before you rely on the document's licence notes.

{tbl(wrong, lambda e: f"| [{e['full']}]({e['m']['url']}) | {cell(e['r']['notes'], 90)} | `{e['lic']}` |", "| Repo | Document says | Licence found |" + chr(10) + "| :-- | :-- | :-- |")}

## Moved or renamed ({len(moved)})

{tbl(moved, lambda e: f"| {e['r']['slug']} | [{e['full']}]({e['m']['url']}) |", "| Listed as | Now at |" + chr(10) + "| :-- | :-- |")}

## All link-only repos ({len(link)})

{tbl(sorted(link, key=lambda e: e['lic']), lambda e: f"| [{e['full']}]({e['m']['url']}) | `{e['lic']}` | [{e['cat']}](../{e['cat']}/README.md) |", "| Repo | Licence | Category |" + chr(10) + "| :-- | :-- | :-- |")}""")

    # root README + AGENTS
    idx = "\n".join(f"| **[{t}](./{d}/README.md)** | " + ", ".join(f"[{k.split('/')[1]}](./{k}/README.md)" for k in sorted(cat["categories"]) if k.startswith(d + "/")) + f" | {sum(r['vendored'] for r in repos if r['category'].startswith(d + '/'))} |" for d, t in DOMAINS.items())
    s = read("README.md")
    s = re.sub(r"\*\*\d+ organized categories\*\*", f"**{len(cat['categories'])} organized categories**", s)
    s = re.sub(r"\*\*\d+ checked GitHub repos\*\*", f"**{len(repos)} checked GitHub repos**", s)
    s = re.sub(r"\*\*\d+ ready-to-use local packages\*\*", f"**{cat['total_vendored_packages']} local packages**", s)
    for c, (t, _, _, summ) in NEW_CATEGORIES.items():  # rows in the per-domain category tables
        h = f"### {DOMAINS[c.split('/')[0]]}\n"; n = sum(r["vendored"] for r in repos if r["category"] == c)
        s = re.sub(r"\| \*\*\[?" + re.escape(t) + r"(\]\([^)]*\))?\*\* \| \d+ packages.*\n", "", s)
        i = s.index(h) + len(h); j = re.search(r"(?m)^\|(?:.*\n\|)*.*\n", s[i:]).end() + i
        s = s[:j] + f"| **{t}** | {n} packages in `vendored/` | [{c}](./{c}/README.md) |\n" + s[j:]
    write("README.md", s)
    block("README.md", f"""## Department index

| Department | Categories | Repos with local code |
| :-- | :-- | --: |
{idx}
| **[Awesome Indexes](./awesome-indexes/README.md)** | Offline search over 5,739+ self-hosted apps | {sum(r['vendored'] for r in repos if r['category'] == 'awesome-indexes')} |

## Folder structure

```text
<department>/README.md                    department index
<department>/<category>/README.md         selection guide, diagram, resource tables
<department>/<category>/examples|vendored upstream code, each with LICENSE and ATTRIBUTION.md
<department>/<category>/configs|schemas   ready-made configs and database schemas
collection/                               what was collected, what was not, and why
CATALOG.json / CATALOG.md                 master index for machines / for people
scripts/                                  audit, fetch, build and validation tools
```

## Integration guides

| Task | Guide |
| :-- | :-- |
| Connect SaaS APIs with OAuth and per-tenant tokens | [integrations](./data-and-backend/integrations/README.md) |
| Receive and verify webhooks | [webhooks](./data-and-backend/webhooks/README.md) |
| Take payments | [payment-gateways](./commerce/payment-gateways/README.md) |
| Send WhatsApp messages | [whatsapp](./messaging/whatsapp/README.md) |
| Give an AI agent tools through MCP | [mcp](./ai-and-agents/mcp/README.md) |
| Build a voice agent | [voice-agents](./ai-and-agents/voice-agents/README.md) |
| Add login and access control | [authentication](./identity-and-security/authentication/README.md) |
| Add search or RAG | [search-and-vector](./data-and-backend/search-and-vector/README.md) |

## Find and reuse code

```bash
# Search the master index: words, then optional filters
python scripts/find.py queue postgres --local
python scripts/find.py --category ai-and-agents/mcp --license MIT

# On Windows, allow long paths when you clone
git clone -c core.longpaths=true https://github.com/Reinhart-py/key.git
```

1. Find a package, then open its `README.md` and `ATTRIBUTION.md`.
2. Copy what you need, and keep its `LICENSE` file with it.
3. For the full project, clone upstream at the pinned commit.

Local copies are selections of upstream code. They have not been built or security-reviewed here. See [collection status](./collection/README.md).""", "\n## Browse by domain\n")
    n = len(P) + len(json.loads(read("scripts/vendored_manifest.json")))
    write("README.md", re.sub(r"\*\*[\d,]+ local packages\*\*", f"**{n} local packages**", read("README.md")))
    print(summary); print(f"packages {len(P)} files {files} MB {mb:.0f}; categories {len(cat['categories'])}; repos {len(repos)}")
if __name__ == "__main__": main()
