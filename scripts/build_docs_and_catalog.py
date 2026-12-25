#!/usr/bin/env python3
"""Generate all 33 category READMEs, CATALOG.json, CATALOG.md, THIRD_PARTY_LICENSES.md, and root README.md."""

import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from category_specs_part1 import CATEGORIES_PART_1
from category_specs_part2 import CATEGORIES_PART_2
from category_specs_part3 import CATEGORIES_PART_3
from category_specs_part4 import CATEGORIES_PART_4

ROOT = Path(__file__).resolve().parent.parent
AUDIT = json.loads((ROOT / "scripts" / "repo_audit.json").read_text(encoding="utf-8"))
AUDIT_B2 = json.loads((ROOT / "scripts" / "repo_audit_batch2.json").read_text(encoding="utf-8"))
LIC_DETAILS = json.loads((ROOT / "scripts" / "license_details.json").read_text(encoding="utf-8"))
MANIFEST = json.loads((ROOT / "scripts" / "vendored_manifest.json").read_text(encoding="utf-8"))

ALL_CATEGORIES = {}
ALL_CATEGORIES.update(CATEGORIES_PART_1)
ALL_CATEGORIES.update(CATEGORIES_PART_2)
ALL_CATEGORIES.update(CATEGORIES_PART_3)
ALL_CATEGORIES.update(CATEGORIES_PART_4)

FLAT_AUDIT = {it["slug"]: it for grp in AUDIT.values() for it in grp}
for grp, items in AUDIT_B2.items():
    for it in items:
        FLAT_AUDIT[it["slug"]] = it
VENDORED_BY_SLUG = {m["slug"]: m for m in MANIFEST if m.get("ok")}

# Friendly clarified license labels for NOASSERTION / special repos verified in scripts/license_details.json
VERIFIED_LICENSE_MAP = {
    "awesome-selfhosted/awesome-selfhosted": "CC-BY-SA-3.0",
    "stack127labs/awesome-self-hosted-apps": "CC-BY-4.0",
    "facebook/facebook-nodejs-business-sdk": "Meta Platform SDK License",
    "jacc/awesome-discord": "CC-BY-NC-4.0",
    "nodemailer/nodemailer": "MIT-0",
    "medusajs/medusa": "MIT (Core) / EE License",
    "vendure-ecommerce/vendure": "GPL-3.0 / Commercial",
    "twentyhq/twenty": "AGPL-3.0",
    "odoo/odoo": "LGPL-3.0",
    "axelor/axelor-open-suite": "AGPL-3.0",
    "goauthentik/authentik": "MIT / Custom Enterprise",
    "postgres/postgres": "PostgreSQL License",
    "mysql/mysql-server": "GPL-2.0 / Commercial",
    "sqlite/sqlite": "Public Domain",
    "mongodb/mongo": "SSPL-1.0",
    "redis/redis": "RSALv2 / SSPLv1 / AGPLv3",
    "encode/django-rest-framework": "BSD-3-Clause",
    "withastro/astro": "MIT",
    "lucide-icons/lucide": "ISC",
    "FortAwesome/Font-Awesome": "Font Awesome Free / Custom",
    "apexcharts/apexcharts.js": "MIT / Commercial Dual",
    "ag-grid/ag-grid": "MIT / Commercial Dual",
    "pwa-builder/PWABuilder": "MIT",
    "dropzone/dropzone": "MIT",
    "ceph/ceph": "LGPL-2.1 / LGPL-3.0",
    "hashicorp/nomad": "BSL-1.1",
    "Dokploy/dokploy": "Apache-2.0 / EE License",
    "caprover/caprover": "Apache-2.0",
    "actions/starter-workflows": "MIT",
    "gitlabhq/gitlabhq": "MIT / EE License",
    "hashicorp/terraform": "BSL-1.1",
    "hashicorp/vault": "BSL-1.1",
    "Infisical/infisical": "MIT / EE License",
    "OWASP/Top10": "CC-BY-SA-4.0",
    "n8n-io/n8n": "Sustainable Use License",
    "activepieces/activepieces": "MIT (Core) / EE License",
    "windmill-labs/windmill": "AGPL-3.0 / Apache-2.0",
    "vercel/ai": "Apache-2.0",
    "modelcontextprotocol/servers": "MIT / Apache-2.0",
    "langgenius/dify": "Dify Open Source (Modified Apache-2.0)",
    "FlowiseAI/Flowise": "Apache-2.0 / EE License",
    "baptisteArno/typebot.io": "FSL-1.1-Apache-2.0",
    "chatwoot/chatwoot": "MIT / EE License",
    "ledgersmb/LedgerSMB": "GPL-2.0",
    "ledger/ledger": "BSD-3-Clause",
    "Open-HelpDesk/open-helpdesk": "AGPL-3.0 / EE License",
    "Notifuse/notifuse": "Multi-License (AGPL-3.0 / MIT SDK)",
    "mautic/mautic": "GPL-3.0",
    "LibrePDF/OpenPDF": "LGPL-3.0 / MPL-2.0",
    "OpenSignLabs/OpenSign": "AGPL-3.0 / Custom EE",
    "kazimshah39/facebook-leads-to-crm-forwarder": "No License Declared",
}


def resolve_license(slug: str) -> str:
    if slug in VERIFIED_LICENSE_MAP:
        return VERIFIED_LICENSE_MAP[slug]
    it = FLAT_AUDIT.get(slug, {})
    if it.get("error"):
        return f"Unavailable ({it['error']})"
    spdx = it.get("license_spdx")
    return spdx or "Unlicensed / Check Upstream"


def format_stars(stars) -> str:
    if stars is None:
        return "-"
    if stars >= 1000:
        return f"{stars/1000:.1f}k"
    return str(stars)


def build_category_readme(cat_path: str, spec: dict) -> str:
    lines = [
        f"# {spec['title']}",
        "",
        f"> **Domain**: {spec['domain']} · **Path**: `{cat_path}/` · **Tags**: `{'`, `'.join(spec['tags'])}`",
        "",
        spec["summary"],
        "",
        "## What This Category Contains",
        "",
    ]
    for rel, desc in spec["local_artifacts"]:
        lines.append(f"- [`{rel}`](./{rel}) - {desc}")

    lines.extend([
        "",
        "## When to Use What",
        "",
        spec["when_to_use"],
        "",
        "## How It Works (Architecture)",
        "",
        "```mermaid",
        spec["diagram"],
        "```",
        "",
        "## Dependencies & Prerequisites",
        "",
    ])
    for dep in spec["dependencies"]:
        lines.append(f"- {dep}")

    lines.extend([
        "",
        "## Setup & Quickstart",
        "",
        spec["quickstart"],
        "",
        "## Curated Upstream Repositories",
        "",
        "| Repository | License | Language | Stars | Status / Notes |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ])

    for slug in spec["repos"]:
        it = FLAT_AUDIT.get(slug, {})
        lic = resolve_license(slug)
        lang = it.get("language") or "-"
        stars = format_stars(it.get("stars"))
        url = it.get("html_url") or f"https://github.com/{slug}"
        desc = (it.get("description") or "").replace("|", "\\|").replace("\n", " ").strip()
        if len(desc) > 105:
            desc = desc[:102] + "..."
        if it.get("error"):
            note = f"Upstream check failed: `{it['error']}`"
        elif slug in VENDORED_BY_SLUG:
            v = VENDORED_BY_SLUG[slug]
            rel_v = Path(v["dest"]).relative_to(cat_path).as_posix()
            note = f"**Vendored** at [`{rel_v}/`](./{rel_v}/) - {desc}"
        else:
            note = desc or "Upstream reference"
        lines.append(f"| [{slug}]({url}) | `{lic}` | {lang} | {stars} | {note} |")

    if spec["external_links"]:
        lines.extend([
            "",
            "## Official Docs & Design Resources",
            "",
        ])
        for name, url in spec["external_links"]:
            lines.append(f"- [{name}]({url})")

    lines.extend([
        "",
        "---",
        "[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)"
        if "/" in cat_path
        else "---\n[← Back to Master Index](../README.md) · [Machine Catalog](../CATALOG.json)",
        "",
    ])
    return "\n".join(lines)


def main():
    # 1. Verify no duplicate repos and full coverage of FLAT_AUDIT
    seen = {}
    for cat_path, spec in ALL_CATEGORIES.items():
        for slug in spec["repos"]:
            if slug in seen:
                raise ValueError(f"Duplicate repo '{slug}' in {seen[slug]} and {cat_path}")
            seen[slug] = cat_path

    missing = set(FLAT_AUDIT.keys()) - set(seen.keys())
    if missing:
        raise ValueError(f"Unmapped audited repos: {sorted(missing)}")

    # 2. Write each category README.md
    for cat_path, spec in ALL_CATEGORIES.items():
        cat_dir = ROOT / cat_path
        cat_dir.mkdir(parents=True, exist_ok=True)
        (cat_dir / "README.md").write_text(build_category_readme(cat_path, spec), encoding="utf-8")

    # 3. Build CATALOG.json
    catalog = {
        "schema_version": "1.0.0",
        "repository_name": "Universal Developer Resource Library",
        "total_categories": len(ALL_CATEGORIES),
        "total_repositories": len(seen),
        "total_vendored_packages": len(VENDORED_BY_SLUG),
        "categories": {},
        "repositories": [],
    }
    for cat_path, spec in ALL_CATEGORIES.items():
        catalog["categories"][cat_path] = {
            "title": spec["title"],
            "domain": spec["domain"],
            "tags": spec["tags"],
            "summary": spec["summary"],
            "readme": f"{cat_path}/README.md",
            "local_artifacts": [f"{cat_path}/{rel}" for rel, _ in spec["local_artifacts"]],
            "external_links": [{"name": n, "url": u} for n, u in spec["external_links"]],
            "repository_count": len(spec["repos"]),
        }
        for slug in spec["repos"]:
            it = FLAT_AUDIT.get(slug, {})
            v = VENDORED_BY_SLUG.get(slug)
            catalog["repositories"].append({
                "slug": slug,
                "category": cat_path,
                "domain": spec["domain"],
                "url": it.get("html_url") or f"https://github.com/{slug}",
                "license": resolve_license(slug),
                "language": it.get("language"),
                "stars": it.get("stars"),
                "description": it.get("description"),
                "topics": it.get("topics", []),
                "vendored": bool(v),
                "vendored_path": v["dest"] if v else None,
                "error": it.get("error"),
            })

    (ROOT / "CATALOG.json").write_text(json.dumps(catalog, indent=2), encoding="utf-8")

    # 4. Build CATALOG.md
    cat_md = [
        "# Complete Resource Catalog",
        "",
        f"Total Categories: **{len(ALL_CATEGORIES)}** · Total Upstream Repositories: **{len(seen)}** · Vendored Packages: **{len(VENDORED_BY_SLUG)}**",
        "",
        "> AI Agents: Read [`CATALOG.json`](./CATALOG.json) for programmatic filtering by tag, category, license, or vendored path.",
        "",
        "| Repository | Category | License | Language | Stars | Vendored |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for r in catalog["repositories"]:
        v_cell = f"[`{r['vendored_path']}`](./{r['vendored_path']})" if r["vendored"] else "Link only"
        cat_cell = f"[{r['category']}](./{r['category']}/README.md)"
        cat_md.append(
            f"| [{r['slug']}]({r['url']}) | {cat_cell} | `{r['license']}` | {r['language'] or '-'} | {format_stars(r['stars'])} | {v_cell} |"
        )
    (ROOT / "CATALOG.md").write_text("\n".join(cat_md) + "\n", encoding="utf-8")

    # 5. Build THIRD_PARTY_LICENSES.md
    tpl = [
        "# Third-Party Licenses & Attribution Ledger",
        "",
        "All third-party source code, example projects, schemas, workflows, and SVG icons vendored in this repository are strictly permissive (`MIT`, `Apache-2.0`, `BSD-*`, `ISC`, `CC0-1.0`, `CC-BY-4.0`) and retain their original `LICENSE` and `ATTRIBUTION.md` files inside each vendored directory.",
        "",
        "Copyleft (`GPL-*`, `AGPL-*`, `LGPL-*`), source-available (`BSL-*`, `SSPL`, `FSL-*`, `Sustainable Use`), `CC-BY-NC`, `CC-BY-SA`, and unlicensed upstream repositories are **documented and linked only**-never copied into this repository.",
        "",
        "| Vendored Path | Upstream Repository | License | Pinned Commit | Files | Notes |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for m in sorted(MANIFEST, key=lambda x: x["dest"]):
        if not m.get("ok"):
            continue
        lic = resolve_license(m["slug"])
        sha_short = (m.get("sha") or "")[:10]
        tpl.append(
            f"| [`{m['dest']}`](./{m['dest']}) | [{m['slug']}](https://github.com/{m['slug']}) | `{lic}` | `{sha_short}` | {m['files']} | {m['notes']} |"
        )
    (ROOT / "THIRD_PARTY_LICENSES.md").write_text("\n".join(tpl) + "\n", encoding="utf-8")

    # 6. Build Master README.md
    by_domain = defaultdict(list)
    for cat_path, spec in ALL_CATEGORIES.items():
        by_domain[spec["domain"]].append((cat_path, spec))

    all_tags = defaultdict(list)
    for cat_path, spec in ALL_CATEGORIES.items():
        for t in spec["tags"]:
            all_tags[t].append(cat_path)

    readme = [
        "# key - Universal Developer Resource Library",
        "",
        "I got tired of hunting through old bookmarks, dead repos, and random blog posts every time",
        "I needed to build something new - a WhatsApp bot, a payment webhook, an admin dashboard,",
        "an auth setup, a Docker file, or a database schema.",
        "",
        "So I put the best open-source building blocks in **one clean folder**.",
        "Working code where the license lets us copy it. Clear guides, SQL schemas, and Docker",
        "setups where it doesn't. Every repo is checked for its real license before anything gets added.",
        "",
        "If you're **building an app**: pick a folder, grab the working example, and start shipping.",
        "If you're using an **AI coding agent**: point it at [`CATALOG.json`](./CATALOG.json) and",
        "[`AGENTS.md`](./AGENTS.md) so it finds real, tested code in one pass instead of guessing.",
        "",
        "---",
        "",
        "## What you get",
        "",
        f"- **{len(ALL_CATEGORIES)} organized categories** across 10 everyday domains - messaging, payments, CRM/ERP, auth, databases, SaaS, UI, DevOps, AI, and business ops",
        f"- **{len(seen)} checked GitHub repos** - every repo audited for its real license, language, stars, and status ([`CATALOG.md`](./CATALOG.md))",
        f"- **{len(VENDORED_BY_SLUG)} ready-to-use local packages** copied with their original `LICENSE` and `ATTRIBUTION.md` ([`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md))",
        "- **5,739+ searchable self-hosted apps** offline via `python awesome-indexes/scripts/search_apps.py <word>`",
        "- **Drop-in database schemas** for CRM, ERP, HR & India payroll, WMS, India GST POS, billing, project management, LMS, helpdesk, and booking",
        "- **Ready Docker Compose & config files** - Mailpit, PostgreSQL + Valkey + ClickHouse, SeaweedFS, Paperless-ngx, Umami, Ollama, Caddyfile, multi-stage Dockerfiles, and GitHub Actions workflows",
        "- **Working payment & webhook verifiers** - tested TypeScript HMAC helpers for Meta/WhatsApp, Razorpay, and Stripe",
        "- **1,290+ MIT SVG icons** (Heroicons) and **8 admin dashboard templates** ready to drop into your frontend",
        "- **Strict license rules** - copyleft (`GPL`, `AGPL`, `LGPL`), source-available (`BSL`, `SSPL`, `FSL`), and unlicensed repos are **linked only**, never copied",
        "- **AI agent friendly** - clean paths, Mermaid diagrams, and a machine-readable [`CATALOG.json`](./CATALOG.json)",
        "",
        "---",
        "",
        "## Quick start",
        "",
        "You don't need to install anything just to browse. For the helper scripts, you only need Python 3.10+.",
        "",
        "```bash",
        "# Search 5,739+ self-hosted apps offline",
        "python awesome-indexes/scripts/search_apps.py invoice --license MIT",
        "",
        "# Check that all links, licenses, and catalog entries are healthy",
        "python scripts/validate_repo.py",
        "```",
        "",
        "> **Using an AI coding agent?** Tell it to read [`AGENTS.md`](./AGENTS.md) and [`CATALOG.json`](./CATALOG.json) first.",
        "> It will reuse proven code from this warehouse instead of writing boilerplate from scratch.",
        "",
        "---",
        "",
        "## Browse by domain",
        "",
        "| Domain | Folders | Good for |",
        "| :-- | :-- | :-- |",
        "| **Awesome Indexes** | [`awesome-indexes/`](./awesome-indexes/README.md) | Finding open-source tools across 5,739+ apps |",
        "| **Messaging & Social** | [`messaging/`](./messaging/whatsapp/README.md) | WhatsApp, Meta, Facebook, Instagram, Telegram, Discord, Email, SMS |",
        "| **Commerce & Business** | [`commerce/`](./commerce/payment-gateways/README.md) | Stripe, Razorpay, E-commerce, CRM, ERP, HR & Payroll, WMS, India GST POS |",
        "| **Business Operations** | [`business-operations/`](./business-operations/project-management/README.md) | Project management, LMS, docs, PDF & e-sign, helpdesk, marketing, analytics, booking |",
        "| **Identity & Security** | [`identity-and-security/`](./identity-and-security/authentication/README.md) | Auth, SSO, RBAC/ReBAC, secret scanning, security checks |",
        "| **Data & Backend** | [`data-and-backend/`](./data-and-backend/databases/README.md) | Databases, FastAPI, Hono, REST/GraphQL, webhooks, OpenAPI docs |",
        "| **SaaS & Billing** | [`saas-and-billing/`](./saas-and-billing/saas/README.md) | Multi-tenant SaaS starters, subscriptions, usage metering |",
        "| **Frontend & Mobile** | [`frontend-and-mobile/`](./frontend-and-mobile/frontend/README.md) | Next.js, Tailwind, UI tables, 8 admin dashboards, Heroicons, PWA/S3 |",
        "| **DevOps & Automation** | [`devops-and-automation/`](./devops-and-automation/deployment/README.md) | Docker, Caddy, GitHub Actions, testing, load tests, workflows |",
        "| **AI, Voice & Chatbots** | [`ai-and-agents/`](./ai-and-agents/ai-agents/README.md) | AI agents, MCP servers, Ollama, LiveKit/Pipecat voice agents, Rasa |",
        "",
        "---",
        "",
        "## All categories",
        "",
    ]

    for domain, items in by_domain.items():
        readme.append(f"### {domain}")
        readme.append("")
        readme.append("| Category | Included locally | Guide |")
        readme.append("| :-- | :-- | :-- |")
        for cat_path, spec in items:
            artifacts = ", ".join(f"`{rel}`" for rel, _ in spec["local_artifacts"][:3])
            readme.append(f"| **{spec['title']}** | {artifacts} | [{cat_path}](./{cat_path}/README.md) |")
        readme.append("")

    readme.extend([
        "---",
        "",
        "## Ready-made stack ideas",
        "",
        "Not sure what to pair together? Here are three practical stacks you can build straight from this repo:",
        "",
        "| Goal | Recommended stack |",
        "| :-- | :-- |",
        "| **Indian SaaS / Marketplace** | [Next.js Commerce](./commerce/ecommerce/examples/nextjs-commerce/) + [Razorpay & Webhook Verifier](./commerce/payment-gateways/README.md) + [CRM/ERP schemas](./commerce/crm/schemas/crm-core.sql) + [WhatsApp Cloud API](./messaging/whatsapp/examples/jaspers-market/) + [Mailpit / Resend](./messaging/email/README.md) |",
        "| **B2B Multi-Tenant SaaS** | [Next.js SaaS Starter Kit](./saas-and-billing/saas/examples/nextjs-saas-starter-kit/) + [Casbin](./identity-and-security/authentication/examples/casbin-models/) / [OpenFGA](./identity-and-security/authentication/README.md) + [Subscription & Metering SQL](./saas-and-billing/billing/schemas/subscription-metering.sql) + [Standard Webhooks](./data-and-backend/webhooks/examples/standard-webhooks/) |",
        "| **AI & Voice Agent App** | [MCP Reference Servers](./ai-and-agents/ai-agents/examples/mcp-reference-servers/) + [Vercel AI Tool Agent](./ai-and-agents/ai-agents/examples/vercel-ai-tool-agent.ts) + [Ollama Docker Compose](./ai-and-agents/ai-agents/configs/docker-compose.ollama.yml) + [LiveKit Agents](./ai-and-agents/voice-agents/examples/livekit-agents-examples/) / [Pipecat](./ai-and-agents/voice-agents/examples/pipecat-quickstart/) |",
        "",
        "---",
        "",
        "## How the folder stays clean",
        "",
        "| Script | What it does |",
        "| :-- | :-- |",
        "| `scripts/audit_repos.py` & `scripts/audit_repos_batch2.py` | Checks every upstream repo's license, size, language, and stars via the GitHub API |",
        "| `scripts/build_docs_and_catalog.py` | Rebuilds all category READMEs, `CATALOG.json`, `CATALOG.md`, `THIRD_PARTY_LICENSES.md`, and this README |",
        "| `scripts/validate_repo.py` | Checks for broken links, duplicate entries, missing `LICENSE` / `ATTRIBUTION.md`, and disallowed vendored licenses |",
        "",
        "---",
        "",
        "## Quick tag finder",
        "",
    ])
    for tag in sorted(all_tags.keys()):
        links = ", ".join(f"[{p.split('/')[-1]}](./{p}/README.md)" for p in all_tags[tag])
        readme.append(f"- **`{tag}`**: {links}")

    readme.extend([
        "",
        "---",
        "",
        "## Credits",
        "",
        "Everything **original** in this repository (guides, scripts, SQL schemas, Docker configs, and clean-room helpers)",
        "is **MIT** (see [LICENSE](./LICENSE)). In short: use it, change it, share it - just keep the credit.",
        "",
        "Everything **copied into `*/examples/` or `*/vendored/`** stays under its own upstream license,",
        "with the original `LICENSE` file and an `ATTRIBUTION.md` right beside it.",
        "See [`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md) for all **61 vendored packages** and pinned commit SHAs.",
        "",
        "- **Awesome lists & catalogs:** [sindresorhus/awesome](https://github.com/sindresorhus/awesome) (CC0-1.0), [stack127labs/awesome-self-hosted-apps](https://github.com/stack127labs/awesome-self-hosted-apps) (CC-BY-4.0), [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) (linked only, CC-BY-SA-3.0)",
        "- **Messaging & Meta:** [Meta Jasper's Market](https://github.com/fbsamples/whatsapp-business-jaspers-market) (Apache-2.0), [meta/openapi](https://github.com/meta/openapi) (MIT), [Meta Lead Ads sample](https://github.com/fbsamples/lead-ads-webhook-sample) (MIT), [PyWa](https://github.com/david-lev/pywa) (MIT), [whatsapp-api-js](https://github.com/Secreto31126/whatsapp-api-js) (MIT), [whatsapp-business-sdk](https://github.com/MarcosNicolau/whatsapp-business-sdk) (MIT), [aiogram](https://github.com/aiogram/aiogram) (MIT), [Telegraf](https://github.com/telegraf/telegraf) (MIT), [discord.py](https://github.com/Rapptz/discord.py) (MIT), [discordgo](https://github.com/bwmarrin/discordgo) (BSD-3-Clause), [React Email](https://github.com/resend/react-email) (MIT), [Nodemailer](https://github.com/nodemailer/nodemailer) (MIT-0), [Twilio Node](https://github.com/twilio/twilio-node) (MIT)",
        "- **Payments, Commerce, CRM & ERP:** [Stripe Samples](https://github.com/stripe-samples) & [stripe-node](https://github.com/stripe/stripe-node) (MIT), [Razorpay Node](https://github.com/razorpay/razorpay-node) & [Python](https://github.com/razorpay/razorpay-python) (MIT), [Next.js Commerce](https://github.com/vercel/commerce) (MIT), [Atomic CRM](https://github.com/marmelab/atomic-crm) (MIT), [AureusERP](https://github.com/aureuserp/aureuserp) (MIT)",
        "- **Auth, Data, Backend & SaaS:** [Casbin](https://github.com/casbin/casbin) (Apache-2.0), [OpenFGA](https://github.com/openfga/openfga) (Apache-2.0), [Ory Kratos](https://github.com/ory/kratos) (Apache-2.0), [Gitleaks](https://github.com/gitleaks/gitleaks) (MIT), [Supabase](https://github.com/supabase/supabase) (Apache-2.0), [Hono](https://github.com/honojs/hono) (MIT), [Standard Webhooks](https://github.com/standard-webhooks/standard-webhooks) (Apache-2.0), [OpenAPI Specification](https://github.com/OAI/OpenAPI-Specification) (Apache-2.0), [Next.js SaaS Starter Kit](https://github.com/openstarterkit/nextjs-saas-starter-kit) (MIT)",
        "- **Dashboards, UI, Icons & PDF:** [Heroicons](https://github.com/tailwindlabs/heroicons) (MIT), [TanStack Table](https://github.com/TanStack/table) (MIT), [CoreUI React](https://github.com/coreui/coreui-free-react-admin-template) (MIT), [shadcn dashboard](https://github.com/shadcndashboard/shadcndashboard) (MIT), [Flowbite Admin](https://github.com/themesberg/flowbite-admin-dashboard) (MIT), [Tremor](https://github.com/tremorlabs/template-dashboard-oss) (Apache-2.0), [Providentia](https://github.com/rrstudioapps/providentia) (MIT), [SaaS Dashboard Template](https://github.com/Serkanbyx/saas-dashboard-template) (MIT), [AdminKit](https://github.com/adminkit/adminkit) (MIT), [Gentelella](https://github.com/ColorlibHQ/gentelella) (MIT), [pdfme](https://github.com/pdfme/pdfme) (MIT), [PDFKit](https://github.com/foliojs/pdfkit) (MIT), [Umami](https://github.com/umami-software/umami) (MIT)",
        "- **DevOps, Testing & AI:** [GitHub starter-workflows](https://github.com/actions/starter-workflows) (MIT), [Vitest](https://github.com/vitest-dev/vitest) (MIT), [Locust](https://github.com/locustio/locust) (MIT), [MCP Servers](https://github.com/modelcontextprotocol/servers) (MIT / Apache-2.0), [LiveKit Agents](https://github.com/livekit/agents) (Apache-2.0), [Pipecat](https://github.com/pipecat-ai/pipecat) (BSD-2-Clause), [Rasa](https://github.com/RasaHQ/rasa) (Apache-2.0)",
        "- **Everything else** (copyleft `GPL`/`AGPL`/`LGPL`, source-available `BSL`/`SSPL`/`FSL`, `CC-BY-NC`/`CC-BY-SA`, or unlicensed repos) is **linked and documented only** - all rights belong to their original authors, and you should check their own license before using them.",
        "",
        "Respect to the open-source community.",
        "",
    ])

    (ROOT / "README.md").write_text("\n".join(readme), encoding="utf-8")
    print(f"Generated {len(ALL_CATEGORIES)} category READMEs, CATALOG.json ({len(seen)} repos), CATALOG.md, THIRD_PARTY_LICENSES.md, and README.md.")


if __name__ == "__main__":
    main()
