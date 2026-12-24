"""Parse the source document (converted to Markdown) into collection/resources.json.

Usage: python scripts/collection_extract.py path/to/document.md
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BATCHES = [  # (marker in the document, batch id, title)
    ("Here are 50 strong open-source Android", "android-apps", "Android applications"),
    ("Here are 50 strong open-source desktop", "desktop-apps", "Desktop applications"),
    ("shortlist of 50 repositories for Batch 01", "fullstack-saas", "Full-stack, SaaS and architecture"),
    ("50 working repositories for Batch 02", "ai-agents", "AI agents"),
    ("Below are 50 voice AI", "voice-ai", "Voice AI and telephony"),
    ("Below are 50 MCP repositories", "mcp", "MCP servers and tooling"),
    ("Below are 50 integration repositories", "integrations", "API integrations"),
    ("Below are 20 payment gateways", "payments", "Payments, billing and ledgers"),
    ("Below are 50 mature authentication", "auth-security", "Authentication and security"),
    ("Below are 50 repositories covering complete admin", "admin-ui", "Admin and UI"),
    ("Below are 50 visual resources", "visual-assets", "Visual resources"),
    ("Below are 50 documentation generators", "documentation", "Documentation"),
    ("Below are 50 commerce platforms", "commerce", "Commerce"),
    ("Below are 50 communication, messaging", "communication", "Communication, CRM and marketing"),
    ("Below are 50 automation and workflow", "automation", "Automation and workflows"),
    ("Below are 50 database, storage", "databases", "Databases, storage and search"),
    ("Below are 50 DevOps", "devops", "DevOps and monitoring"),
    ("Below are 50 testing", "testing", "Testing and code quality"),
]
LINK = re.compile(r"\[([^\]\[]+)\]\((https?://[^)\s]+)\)")
CITE = re.compile(r"\s*\[+[^\]\[]+\]\(https?://[^)]+\)\]+")

def clean(s):
    s = CITE.sub("", s)
    s = LINK.sub(r"\1", s)
    return re.sub(r"\s+([.,;])(?=\s|$)", r"\1", re.sub(r"\s+", " ", s)).strip()

def guide(lines):
    """Keep the document's prose recommendations (everything that is not a table row or list entry)."""
    md, head, title = ["# Selection Guide", "", "Recommendations from the source document, lightly cleaned. They are the document's opinions and were not tested here.",
          "Its licence and star claims can be out of date: use [LINK-ONLY.md](./LINK-ONLY.md) and the category tables for checked licences."], "", ""
    shown = None
    for l in lines:
        for m, _, t in BATCHES:
            if m in l: title, head = t, ""
        if l.startswith("## "): head = l[3:].strip(); continue
        if not l.strip() or l.startswith("|") or not head or re.match(r"^(- )?(\d+\. )?\[", l) or l.startswith("Below are"): continue
        if (title, head) != shown:
            if not shown or shown[0] != title: md += ["", f"## {title}"]
            md += ["", f"### {head}", ""]; shown = (title, head)
        md.append(clean(l) if l.startswith("- ") else clean(l) + "\n")
    (ROOT / "collection" / "SELECTION-GUIDE.md").write_text("\n".join(md).rstrip() + "\n", encoding="utf-8", newline="\n")

def main(src):
    batch, section, out, seen = None, "", [], [m for m, _, _ in BATCHES]
    for line in Path(src).read_text(encoding="utf-8").splitlines():
        for marker, bid, _ in BATCHES:
            if marker in line:
                batch, section = bid, ""
                seen.remove(marker)
        if line.startswith("## "):
            section = line[3:].strip(); continue
        body = CITE.sub("", line)
        links = LINK.findall(body)
        if not links or not batch: continue
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")] if line.startswith("|") else []
        links = [l for l in links if l[0] != "jaredrummler"]  # citation, not a resource
        for i, (name, url) in enumerate(links):
            row = i == 0 and len(cells) >= 3
            gh = re.match(r"https://github\.com/([\w.-]+)/([\w.-]+)", url)
            out.append({
                "batch": batch, "section": section, "name": name, "url": url,
                "slug": f"{gh[1]}/{gh[2]}" if gh else None,
                "summary": clean(cells[2]) if row else ("" if cells or not section else clean(body.lstrip("- "))),
                "notes": clean(" ".join(cells[3:])) if row else "",
            })
    assert not seen, f"batch markers not found: {seen}"
    guide(Path(src).read_text(encoding="utf-8").splitlines())
    p = ROOT / "collection" / "resources.json"
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    slugs = {r["slug"].lower() for r in out if r["slug"]}
    print(len(out), "listings;", len(slugs), "unique GitHub repos;", sum(not r["slug"] for r in out), "non-repo listings")
    from collections import Counter
    for k, v in Counter(r["batch"] for r in out).items(): print(f"  {k}: {v}")
    return out
if __name__ == "__main__": main(sys.argv[1])
