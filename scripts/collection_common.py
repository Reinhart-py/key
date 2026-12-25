"""Shared rules for the document collection: departments, successors and licence policy."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache"
COLL = ROOT / "collection"

def load(name): return json.loads((COLL / name).read_text(encoding="utf-8"))
def save(name, obj):
    (COLL / name).write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
def cache_dir(full): return CACHE / full.replace("/", "__")

# Document URLs that return 404, mapped to the same project's current repository (checked by hand).
SUCCESSORS = {
    "frappe/frappe-gantt": "frappe/gantt", "goshippo/shippo-python": "goshippo/shippo-python-sdk",
    "keila-io/keila": "pentacent/keila", "postalsys/wildduck": "zone-eu/wildduck",
    "vatstack/valvat": "yolk/valvat", "wedevs/dokan": "getdokan/dokan",
    "woonuxt/woonuxt": "scottyzen/woonuxt", "yeoman/otplib": "yeojz/otplib",
    "drupal-commerce/drupal-commerce": "drupalcommerce/commerce", "codecov/codecov": "codecov/umbrella",
    "code-hike/code-hike": "code-hike/codehike",
    "steveschoger/hero-patterns": "lowmess/hero-patterns",  # npm package of the same patterns, by another author
}

# Projects whose source is not on GitHub: listed name -> (repo URL, SPDX id read from the licence file)
HOSTED = {
    "gitlab-org/gitlab": ("https://gitlab.com/gitlab-org/gitlab-foss", "MIT"),  # GitLab's own mirror without proprietary code
    "glitchtip/glitchtip-backend": ("https://gitlab.com/glitchtip/glitchtip-backend", "MIT"),
    "deuxfleurs-org/garage": ("https://git.deuxfleurs.fr/Deuxfleurs/garage", "AGPL-3.0"),
    "inputmice/Conversations": ("https://codeberg.org/iNPUTmice/Conversations", "GPL-3.0"),
}

# Listed repos with no public source repo today: where the project can be found instead (checked 25 Dec 2026).
OFFICIAL_HOMES = {
    "smithery-ai/cli": ("https://www.npmjs.com/package/@smithery/cli", "Published on npm; the package states no licence"),
    "gitlab-org/gitlab-mcp": ("https://docs.gitlab.com/user/model_context_protocol/mcp_server/", "The MCP server is a feature of GitLab itself"),
    "Shopify/dev-mcp": ("https://www.npmjs.com/package/@shopify/dev-mcp", "Published on npm under ISC, without a source repo link"),
    "unkeyed/unkey": ("https://github.com/unkeyed/sdks", "Server repo is not public; the official MIT client SDKs are"),
    "WCfM/WCfM": ("https://wordpress.org/plugins/wc-multivendor-marketplace/", "Distributed through the WordPress plugin directory"),
    "cs-cart/cs-cart": ("https://www.cs-cart.com/", "Commercial product"),
    "kannel/kannel": ("https://www.kannel.org/download.shtml", "Source is in the project's own Subversion server"),
}

# Extra credit lines for ATTRIBUTION.md
CREDITS = {"lowmess/hero-patterns": "The patterns are by Steve Schoger, from https://heropatterns.com/, licensed CC BY 4.0. The MIT licence covers this package's code."}

def resources():
    """Listings, with a slug for the projects hosted outside GitHub."""
    res = load("resources.json")
    for r in res:
        if not r["slug"] and r["name"] in HOSTED: r["slug"] = r["name"]
    return res

PERMISSIVE = {"MIT", "MIT-0", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "CC0-1.0", "CC-BY-4.0",
              "Zlib", "PostgreSQL", "Public-Domain", "MIT OR CC0-1.0", "MIT AND Apache-2.0"}

# GitHub reports NOASSERTION for these; the licence text was read by hand.
# full_name (lower case) -> (licence, path prefixes under other terms)
REVIEWED = {k.lower(): v for k, v in {
    "microsoft/autogen": ("MIT", ["docs/"]),  # LICENSE covers docs (CC-BY-4.0), LICENSE-CODE covers code
    "gitleaks/gitleaks": ("MIT", ["cmd/generate/config/rules/"]),  # sample keys for its own detectors; GitHub push protection rejects them
    "gitlab-org/gitlab-foss": ("MIT", ["doc/", "doc-locale/", "ee/", "jh/"]),
    "Comcast/react-data-grid": ("MIT", []), "adr/madr": ("MIT OR CC0-1.0", []), "codemirror/dev": ("MIT", []),
    "caprover/caprover": ("Apache-2.0", []), "celery/celery": ("BSD-3-Clause", ["docs/"]), "faker-js/faker": ("MIT", []),
    "firebase/firebase-js-sdk": ("Apache-2.0", []), "golang-migrate/migrate": ("MIT", []),
    "GrapesJS/grapesjs": ("BSD-3-Clause", []), "jedisct1/libsodium": ("ISC", []), "jookies/jasmin": ("Apache-2.0", []),
    "konvajs/konva": ("MIT", []), "ledger/ledger": ("BSD-3-Clause", []), "lucide-icons/lucide": ("ISC", []),
    "maplibre/maplibre-gl-js": ("BSD-3-Clause", []), "nodemailer/nodemailer": ("MIT-0", []),
    "oramasearch/orama": ("Apache-2.0", []), "pact-foundation/pact-js": ("MIT", []),
    "pgbackrest/pgbackrest": ("MIT", []), "pgbouncer/pgbouncer": ("ISC", []), "pgvector/pgvector": ("PostgreSQL", []),
    "postgres/postgres": ("PostgreSQL", []), "pgadmin-org/pgadmin4": ("PostgreSQL", []), "pyauth/pyotp": ("MIT", []),
    "rq/rq": ("BSD-2-Clause", []), "rxhanson/Rectangle": ("MIT", []), "sphinx-doc/sphinx": ("BSD-2-Clause", []),
    "sqlite/sqlite": ("Public-Domain", []), "vercel/ai": ("Apache-2.0", []), "wezterm/wezterm": ("MIT", []),
    "organicmaps/organicmaps": ("Apache-2.0", []), "frePPLe/frepple": ("MIT", []), "oven-sh/bun": ("MIT", []),
    **{f"modelcontextprotocol/{n}": ("MIT AND Apache-2.0", []) for n in
       ("csharp-sdk", "go-sdk", "inspector", "registry", "rust-sdk", "servers", "typescript-sdk")},
    # Permissive outside the listed directories (every ee/, enterprise/ and proprietary/ folder is skipped anyway)
    "activepieces/activepieces": ("MIT", ["packages/ee/"]), "BerriAI/litellm": ("MIT", ["enterprise/", "litellm/enterprise/"]),
    "chatwoot/chatwoot": ("MIT", ["enterprise/"]), "goauthentik/authentik": ("MIT", ["website/", "authentik/enterprise/"]),
    "Infisical/infisical": ("MIT", ["ee/"]), "langfuse/langfuse": ("MIT", ["ee/"]), "mastra-ai/mastra": ("Apache-2.0", ["ee/"]),
    "novuhq/novu": ("MIT", ["enterprise/"]), "onyx-dot-app/onyx": ("MIT", ["backend/ee/"]), "PostHog/posthog": ("MIT", ["ee/"]),
    "SigNoz/signoz": ("MIT", ["ee/", "cmd/enterprise/"]), "supertokens/supertokens-core": ("Apache-2.0", ["ee/"]),
    "Stirling-Tools/Stirling-PDF": ("MIT", ["app/proprietary/", "app/saas/", "engine/", "frontend/"]),
    "toeverything/AFFiNE": ("MIT", ["packages/backend/", "packages/common/native/"]),
    "Dokploy/dokploy": ("Apache-2.0", ["proprietary/"]), "weaviate/weaviate": ("BSD-3-Clause", ["wl/"]),
}.items()}

# What GitHub calls NOASSERTION/none, as read in the actual licence file.
OTHER_TERMS = {k.lower(): v for k, v in {
    "ag-grid/ag-grid": "MIT + Commercial", "airbytehq/airbyte": "Elastic-2.0", "akaunting/akaunting": "BUSL-1.1",
    "akeneo/pim-community-dev": "OSL-3.0", "animate-css/animate.css": "Hippocratic-2.1", "Arize-ai/phoenix": "Elastic-2.0",
    "asterisk/asterisk": "GPL-2.0", "audacity/audacity": "GPL-3.0", "automatisch/automatisch": "AGPL-3.0 + Enterprise",
    "beekeeper-studio/beekeeper-studio": "GPL-3.0", "bitwarden/clients": "GPL-3.0 + Bitwarden", "blender/blender": "GPL",
    "briar/briar": "GPL-3.0", "ceph/ceph": "LGPL (mixed)", "directus/directus": "MSCL-1.0-GPL",
    "elastic/elasticsearch": "AGPL-3.0 / SSPL / Elastic-2.0", "event-catalog/eventcatalog": "BUSL-1.1",
    "evolution-foundation/evolution-api": "Apache-2.0 + extra conditions", "meta/facebook-nodejs-business-sdk": "Meta Platform licence",
    "meta/facebook-python-business-sdk": "Meta Platform licence", "fishaudio/fish-speech": "Fish Audio Community licence",
    "formbricks/formbricks": "AGPL-3.0 + Enterprise", "FortAwesome/Font-Awesome": "CC-BY-4.0 / OFL / MIT",
    "frain-dev/convoy": "Elastic-style proprietary", "convex/convex-backend": "FSL-1.1", "getsentry/sentry": "FSL-1.1",
    "getsentry/toolkit": "FSL-1.1", "gitbutlerapp/gitbutler": "FSL-1.1", "GNOME/gimp": "GPL-3.0", "Gnucash/gnucash": "GPL-2.0",
    "HandBrake/HandBrake": "GPL-2.0", "handsontable/handsontable": "Commercial / non-commercial", "hashicorp/terraform": "BUSL-1.1",
    "hashicorp/vault": "BUSL-1.1", "HypothesisWorks/hypothesis": "MPL-2.0", "inngest/inngest": "SSPL-1.0",
    "invoiceninja/invoiceninja": "Elastic-2.0", "kamailio/kamailio": "GPL-2.0", "keepassxreboot/keepassxc": "GPL",
    "kodustech/kodus-ai": "AGPL-3.0 + Enterprise", "langgenius/dify": "Apache-2.0 + extra conditions",
    "laurent22/joplin": "AGPL-3.0", "LawnchairLauncher/lawnchair": "Apache-2.0 / GPL-3.0 (mixed)", "liquibase/liquibase": "FSL-1.1",
    "mautic/mautic": "GPL-3.0", "medusajs/medusa": "MIT + Enterprise", "meilisearch/meilisearch": "MIT + BUSL-1.1",
    "merge-api/merge-python-client": "Merge SDK licence", "metabase/metabase": "AGPL-3.0 + Commercial", "mongodb/mongo": "SSPL-1.0",
    "mozilla-firefox/firefox": "MPL-2.0 (mixed)", "mpv-player/mpv": "GPL-2.0", "mysql/mysql-server": "GPL-2.0",
    "n8n-io/n8n": "Sustainable Use", "nangohq/nango": "Elastic-2.0", "nopSolutions/nopCommerce": "nopCommerce Public (GPL-3.0 based)",
    "notepad-plus-plus/notepad-plus-plus": "GPL-3.0", "npryce/adr-tools": "GPL-3.0", "odoo/odoo": "LGPL-3.0",
    "OneSignal/onesignal-node-api": "Modified MIT (OneSignal use only)", "open-webui/open-webui": "Open WebUI licence",
    "opencart/opencart": "GPL-3.0", "oroinc/orocommerce": "OSL-3.0", "outline/outline": "BUSL-1.1",
    "percona/percona-xtrabackup": "GPL-2.0", "pimcore/pimcore": "Pimcore Open Core licence", "PipedreamHQ/pipedream": "Pipedream Source Available",
    "PrestaShop/PrestaShop": "OSL-3.0", "python-gitlab/python-gitlab": "LGPL-3.0", "qbittorrent/qBittorrent": "GPL",
    "redis/redis": "RSALv2 / SSPL / AGPL-3.0", "Remix-Design/RemixIcon": "Remix Icon License 1.0", "restatedev/restate": "BUSL-1.1",
    "serverless/serverless": "Serverless customer agreement", "sharetribe/sharetribe": "Sharetribe Community licence",
    "sidekiq/sidekiq": "LGPL-3.0", "signalwire/freeswitch": "MPL-1.1", "speakeasy-api/speakeasy": "Elastic-2.0",
    "TEN-framework/ten-framework": "Apache-2.0 + extra conditions", "termux/termux-app": "GPL-3.0", "tldraw/tldraw": "tldraw licence",
    "twentyhq/twenty": "AGPL-3.0 + Commercial", "vendurehq/vendure": "GPL-3.0 / Commercial", "wazuh/wazuh": "GPL-2.0 (mixed)",
    "web-push-libs/web-push": "MPL-2.0", "windmill-labs/windmill": "AGPL-3.0 / Apache-2.0 / proprietary",
    "wppconnect-team/wppconnect": "LGPL-3.0", "zapier/zapier-platform": "Zapier Platform terms", "zed-industries/zed": "GPL / AGPL / Apache (mixed)",
    "aboutcode-org/scancode-toolkit": "Apache-2.0 + CC-BY-4.0 (mixed)", "google/fonts": "Per-font (OFL / Apache-2.0)",
    "mui/mui-x": "MIT + Commercial", "codecov/umbrella": "Not permissive (see upstream)",
}.items()}

def licence(m):
    """-> (licence label, may_copy, excluded path prefixes) for one audit record."""
    full = m["nameWithOwner"].lower()
    if full in REVIEWED: return REVIEWED[full][0], True, REVIEWED[full][1]
    if full in OTHER_TERMS: return OTHER_TERMS[full], False, []
    spdx = (m["licenseInfo"] or {}).get("spdxId")
    if spdx is None: return "No licence file", False, []
    if spdx == "NOASSERTION": return "Custom (see upstream)", False, []
    return spdx, spdx in PERMISSIVE and (cache_dir(m["nameWithOwner"]) / "LICENSE.txt").exists(), []

# ---- departments ---------------------------------------------------------------------------
_S = {  # (batch, start of section) -> category folder; first match wins
    "android-apps": {"": "frontend-and-mobile/mobile-apps"},
    "desktop-apps": {"": "frontend-and-mobile/desktop-apps"},
    "fullstack-saas": {"Full-stack": "saas-and-billing/saas", "Production": "saas-and-billing/saas", "Backend": "data-and-backend/backend",
        "Clean": "data-and-backend/architecture-patterns", "Event": "data-and-backend/architecture-patterns",
        "Real-time": "data-and-backend/realtime-and-platform", "": "saas-and-billing/saas"},
    "ai-agents": {"Coding": "ai-and-agents/coding-agents", "Browser": "ai-and-agents/browser-agents", "Memory": "ai-and-agents/memory-and-evals",
        "Evaluation": "ai-and-agents/memory-and-evals", "": "ai-and-agents/ai-agents"},
    "voice-ai": {"Speech": "ai-and-agents/speech-models", "": "ai-and-agents/voice-agents"},
    "mcp": {"Complete": "data-and-backend/integrations", "Non-MCP": "data-and-backend/integrations", "": "ai-and-agents/mcp"},
    "integrations": {"API spec": "data-and-backend/apis", "Gateways": "data-and-backend/apis", "Webhooks": "data-and-backend/webhooks",
        "": "data-and-backend/integrations"},
    "payments": {"Subscription": "saas-and-billing/billing", "Invoicing": "saas-and-billing/billing",
        "Ledgers": "saas-and-billing/ledgers-and-accounting", "": "commerce/payment-gateways"},
    "auth-security": {"Identity": "identity-and-security/authentication", "WebAuthn": "identity-and-security/authentication",
        "Authorization": "identity-and-security/authentication", "": "identity-and-security/security"},
    "admin-ui": {"Complete": "frontend-and-mobile/admin-dashboards", "": "frontend-and-mobile/ui-components"},
    "visual-assets": {"Icon": "frontend-and-mobile/svg-icons", "": "frontend-and-mobile/motion-and-visuals"},
    "documentation": {"": "data-and-backend/documentation"},
    "commerce": {"PIM": "commerce/inventory-and-wms", "Commerce analytics": "business-operations/analytics", "": "commerce/ecommerce"},
    "communication": {"Email": "messaging/email", "Mail": "messaging/email", "WhatsApp": "messaging/whatsapp", "Slack": "ai-and-agents/chatbots",
        "SMS": "messaging/sms-telephony", "Social": "business-operations/marketing-and-social", "CRM": "commerce/crm", "": "business-operations/marketing-and-social"},
    "automation": {"Data": "data-and-backend/data-pipelines", "Documents": "business-operations/pdf-and-esignature", "": "devops-and-automation/automation"},
    "databases": {"Search": "data-and-backend/search-and-vector", "Vector": "data-and-backend/search-and-vector", "": "data-and-backend/databases"},
    "devops": {"Monitoring": "devops-and-automation/monitoring", "Incidents": "devops-and-automation/monitoring", "": "devops-and-automation/deployment"},
    "testing": {"Linters": "devops-and-automation/code-quality", "AI code": "devops-and-automation/code-quality",
        "Debugging": "devops-and-automation/code-quality", "": "devops-and-automation/testing"},
}
_BY_SLUG = {"telegraf/telegraf": "messaging/telegram", "grammyjs/grammy": "messaging/telegram", "botpress/botpress": "ai-and-agents/chatbots",
            "discordjs/discord.js": "messaging/discord", "python-telegram-bot/python-telegram-bot": "messaging/telegram",
            "novuhq/novu": "messaging/sms-telephony"}
NEW_CATEGORIES = {  # folder -> (title, domain label, tags, summary)
    "frontend-and-mobile/desktop-apps": ("Desktop Applications", "Frontend & Mobile", ["desktop", "electron", "tauri", "native"], "Open-source desktop apps to study for architecture, UX and packaging."),
    "frontend-and-mobile/motion-and-visuals": ("Animation, Diagrams & Visual Assets", "Frontend & Mobile", ["animation", "lottie", "diagrams", "3d", "maps", "images"], "Motion, skeletons, node editors, image tooling, patterns, 3D and maps."),
    "data-and-backend/architecture-patterns": ("Architecture Patterns", "Data & Backend", ["ddd", "clean-architecture", "cqrs", "event-driven", "multi-tenant"], "Clean architecture, DDD, modular monoliths, event-driven and multi-tenant references."),
    "data-and-backend/realtime-and-platform": ("Realtime & Platform Infrastructure", "Data & Backend", ["websocket", "graphql", "grpc", "queues", "feature-flags", "i18n"], "Realtime servers, RPC, queues, feature flags and internationalization."),
    "data-and-backend/integrations": ("SaaS Integrations & Connectors", "Data & Backend", ["sdk", "oauth", "connectors", "google", "microsoft", "slack"], "Official SDKs and embedded integration platforms."),
    "data-and-backend/data-pipelines": ("Data Pipelines & ETL", "Data & Backend", ["etl", "elt", "orchestration", "airflow", "dbt"], "Data orchestration, ELT connectors and transformation."),
    "data-and-backend/search-and-vector": ("Search Engines & Vector Databases", "Data & Backend", ["search", "vector", "rag", "hybrid-search"], "Full-text search and vector retrieval."),
    "ai-and-agents/coding-agents": ("Coding Agents", "AI, Voice & Chatbots", ["coding-agent", "cli", "swe-bench"], "Terminal, IDE and autonomous software-engineering agents."),
    "ai-and-agents/browser-agents": ("Browser & Computer-Use Agents", "AI, Voice & Chatbots", ["browser", "computer-use", "playwright"], "Agents that drive browsers and desktops."),
    "ai-and-agents/memory-and-evals": ("Agent Memory, Evaluation & Tracing", "AI, Voice & Chatbots", ["memory", "evals", "tracing", "observability"], "Long-term memory, evaluation suites and LLM tracing."),
    "ai-and-agents/speech-models": ("Speech Models (ASR, TTS, S2S)", "AI, Voice & Chatbots", ["asr", "tts", "vad", "diarization", "indic"], "Speech recognition, synthesis and speech-to-speech, including Indian languages."),
    "ai-and-agents/mcp": ("MCP Servers, SDKs & Gateways", "AI, Voice & Chatbots", ["mcp", "tools", "gateway", "registry"], "Model Context Protocol SDKs, servers, gateways and security tools."),
    "saas-and-billing/ledgers-and-accounting": ("Ledgers & Accounting", "SaaS & Billing", ["ledger", "double-entry", "accounting"], "Double-entry ledgers and accounting systems."),
    "devops-and-automation/monitoring": ("Monitoring, Incidents & Backups", "DevOps & Automation", ["metrics", "logs", "tracing", "uptime", "backup"], "Metrics, logs, traces, alerting, uptime and backups."),
    "devops-and-automation/code-quality": ("Code Quality & Review", "DevOps & Automation", ["lint", "format", "static-analysis", "code-review"], "Linters, formatters, static analysis and AI code review."),
}
def category(r):
    if r["slug"] and r["slug"].lower() in _BY_SLUG: return _BY_SLUG[r["slug"].lower()]
    return next(c for p, c in _S[r["batch"]].items() if r["section"].startswith(p))

# Descriptions that reading the code showed to be wrong (25 Dec 2026). They replace the source document's text.
CORRECTED = {
    "vendurehq/storefront": "Empty Next.js monorepo scaffold. No catalog, cart or checkout code.",
    "bagisto/bagisto": "Laravel shop with multi-store, inventory, taxes, REST and GraphQL APIs. The multi-vendor marketplace is a separate product.",
    "cocolabs-sas/cocorico": "Symfony marketplace for time-based services: bookings, fees and refund rules. No Stripe code; payment is left to you.",
    "a2aproject/a2a": "Agent2Agent protocol: the specification and docs. The SDKs are in separate repos.",
    "humanlayer/humanlayer": "Platform for running coding agents with a daemon, API and web UI, where a person can approve tool calls.",
    "openhands/openhands": "Web and desktop control screen for coding agents. The agent itself is in the separate openhands.sdk package.",
}
