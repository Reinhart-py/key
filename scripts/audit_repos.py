#!/usr/bin/env python3
"""Audit all upstream GitHub repositories for license, size, language, and status."""

import concurrent.futures
import json
import subprocess
import sys
from pathlib import Path

REPOS = {
    "awesome-indexes": [
        "sindresorhus/awesome",
        "awesome-selfhosted/awesome-selfhosted",
        "stack127labs/awesome-self-hosted-apps",
    ],
    "whatsapp": [
        "fbsamples/whatsapp-business-jaspers-market",
        "Secreto31126/whatsapp-api-js",
        "david-lev/pywa",
        "Bindambc/whatsapp-business-java-api",
        "WhiskeySockets/Baileys",
        "pedroslopez/whatsapp-web.js",
        "awelist/awesome-whatsapp",
    ],
    "facebook-meta": [
        "facebook/facebook-nodejs-business-sdk",
        "mobolic/facebook-sdk",
        "huandu/facebook",
    ],
    "instagram": [
        "amirsarhang/instagram-php-sdk",
        "Inoue-AI/Inoue-AI-Instagram-SDK",
    ],
    "telegram": [
        "grammyjs/grammY",
        "telegraf/telegraf",
        "python-telegram-bot/python-telegram-bot",
        "aiogram/aiogram",
        "ebertti/awesome-telegram",
    ],
    "discord": [
        "discordjs/discord.js",
        "Rapptz/discord.py",
        "discord-net/Discord.Net",
        "bwmarrin/discordgo",
        "jacc/awesome-discord",
    ],
    "email": [
        "resend/resend-node",
        "resend/react-email",
        "nodemailer/nodemailer",
        "axllent/mailpit",
    ],
    "sms-telephony": [
        "twilio/twilio-node",
        "Vonage/vonage-node-sdk",
        "Wireload/smsg91-php",
        "gupshup/gupshup-node",
    ],
    "payment-gateways": [
        "razorpay/razorpay-node",
        "razorpay/razorpay-python",
        "stripe/stripe-node",
        "stripe/stripe-python",
        "paypal/paypal-js",
    ],
    "ecommerce": [
        "jluterek/awesome-ecommerce",
        "medusajs/medusa",
        "medusajs/examples",
        "saleor/saleor",
        "spree/spree",
        "vendure-ecommerce/vendure",
        "bagisto/bagisto",
        "woocommerce/woocommerce",
        "shopware/shopware",
        "nopCommerce/nopCommerce",
        "vercel/commerce",
    ],
    "crm": [
        "sneg55/awesome-open-source-crm",
        "twentyhq/twenty",
        "krayin/laravel-crm",
        "salesagility/SuiteCRM",
        "espocrm/espocrm",
    ],
    "erp": [
        "frappe/erpnext",
        "odoo/odoo",
        "Dolibarr/dolibarr",
        "axelor/axelor-open-suite",
    ],
    "authentication": [
        "casdoor/awesome-auth",
        "keycloak/keycloak",
        "goauthentik/authentik",
        "casdoor/casdoor",
        "ory/kratos",
        "nextauthjs/next-auth",
        "better-auth/better-auth",
        "supabase/auth",
        "lucia-auth/lucia",
        "openfga/openfga",
        "casbin/casbin",
        "Permify/permify",
    ],
    "databases": [
        "postgres/postgres",
        "mysql/mysql-server",
        "sqlite/sqlite",
        "mongodb/mongo",
        "redis/redis",
        "valkey-io/valkey",
        "ClickHouse/ClickHouse",
        "duckdb/duckdb",
        "supabase/supabase",
        "appwrite/appwrite",
        "pocketbase/pocketbase",
        "prisma/prisma",
        "drizzle-team/drizzle-orm",
        "typeorm/typeorm",
        "sqlalchemy/sqlalchemy",
    ],
    "backend-apis": [
        "marmelab/awesome-rest",
        "chentsulin/awesome-graphql",
        "fastapi/fastapi",
        "nestjs/nest",
        "expressjs/express",
        "encode/django-rest-framework",
        "laravel/laravel",
        "spring-projects/spring-boot",
        "honojs/hono",
        "apollographql/apollo-server",
        "hasura/graphql-engine",
        "graphql-hive/graphql-yoga",
        "hayes/pothos",
        "99designs/gqlgen",
    ],
    "documentation": [
        "OAI/OpenAPI-Specification",
        "swagger-api/swagger-ui",
        "Redocly/redoc",
        "scalar/scalar",
        "facebook/docusaurus",
    ],
    "webhooks": [
        "svix/svix-webhooks",
        "standard-webhooks/standard-webhooks",
        "hookdeck/hookdeck-cli",
    ],
    "saas-billing": [
        "openstarterkit/nextjs-saas-starter-kit",
        "apptension/saas-boilerplate",
        "killbill/killbill",
        "getlago/lago",
        "calcom/cal.com",
    ],
    "frontend-ui": [
        "adamculpepper/awesome-dashboards",
        "notlmn/awesome-icons",
        "facebook/react",
        "vercel/next.js",
        "vuejs/core",
        "nuxt/nuxt",
        "sveltejs/kit",
        "withastro/astro",
        "tailwindlabs/tailwindcss",
        "shadcn-ui/ui",
        "radix-ui/primitives",
        "mui/material-ui",
        "mantinedev/mantine",
        "chakra-ui/chakra-ui",
        "saadeghi/daisyui",
        "tabler/tabler",
        "ColorlibHQ/AdminLTE",
        "coreui/coreui-free-react-admin-template",
        "ant-design/ant-design-pro",
        "tabler/tabler-icons",
        "lucide-icons/lucide",
        "tailwindlabs/heroicons",
        "simple-icons/simple-icons",
        "FortAwesome/Font-Awesome",
        "motiondivision/motion",
        "greensock/GSAP",
        "airbnb/lottie-web",
        "rive-app/rive-wasm",
        "formkit/auto-animate",
        "recharts/recharts",
        "chartjs/Chart.js",
        "apache/echarts",
        "apexcharts/apexcharts.js",
        "plouc/nivo",
        "airbnb/visx",
        "tremorlabs/tremor",
        "TanStack/table",
        "ag-grid/ag-grid",
        "mui/mui-x",
        "themesberg/flowbite",
    ],
    "mobile-files": [
        "facebook/react-native",
        "expo/expo",
        "flutter/flutter",
        "ionic-team/ionic-framework",
        "ionic-team/capacitor",
        "GoogleChrome/workbox",
        "pwa-builder/PWABuilder",
        "transloadit/uppy",
        "pqina/filepond",
        "dropzone/dropzone",
        "minio/minio",
        "seaweedfs/seaweedfs",
        "ceph/ceph",
        "nextcloud/server",
        "owncloud/core",
    ],
    "deployment": [
        "veggiemonk/awesome-docker",
        "moby/moby",
        "docker/compose",
        "containers/podman",
        "kubernetes/kubernetes",
        "k3s-io/k3s",
        "hashicorp/nomad",
        "coollabsio/coolify",
        "Dokploy/dokploy",
        "caprover/caprover",
        "actions/starter-workflows",
        "gitlabhq/gitlabhq",
        "jenkinsci/jenkins",
        "argoproj/argo-cd",
        "drone/drone",
        "nginx/nginx",
        "caddyserver/caddy",
        "traefik/traefik",
        "portainer/portainer",
        "ansible/ansible",
        "hashicorp/terraform",
        "hashicorp/vault",
        "Infisical/infisical",
        "getsops/sops",
    ],
    "security-testing-automation": [
        "atinfo/awesome-test-automation",
        "OWASP/CheatSheetSeries",
        "OWASP/Top10",
        "semgrep/semgrep",
        "aquasecurity/trivy",
        "gitleaks/gitleaks",
        "microsoft/playwright",
        "cypress-io/cypress",
        "SeleniumHQ/selenium",
        "vitest-dev/vitest",
        "jestjs/jest",
        "pytest-dev/pytest",
        "grafana/k6",
        "locustio/locust",
        "artilleryio/artillery",
        "testcontainers/testcontainers-java",
        "n8n-io/n8n",
        "activepieces/activepieces",
        "windmill-labs/windmill",
        "huginn/huginn",
    ],
    "ai-voice-chatbots": [
        "ianwieds/awesome-ai-agents",
        "whobot-ai/awesome-voice-agents",
        "langchain-ai/langchain",
        "run-llama/llama_index",
        "vercel/ai",
        "microsoft/semantic-kernel",
        "ollama/ollama",
        "vllm-project/vllm",
        "huggingface/transformers",
        "ggml-org/llama.cpp",
        "openai/openai-cookbook",
        "modelcontextprotocol/servers",
        "punkpeye/awesome-mcp-servers",
        "langgenius/dify",
        "FlowiseAI/Flowise",
        "langflow-ai/langflow",
        "livekit/agents",
        "pipecat-ai/pipecat",
        "vocodedev/vocode-core",
        "RasaHQ/rasa",
        "botpress/botpress",
        "baptisteArno/typebot.io",
        "chatwoot/chatwoot",
    ],
}


def fetch_repo(slug: str) -> dict:
    proc = subprocess.run(
        ["gh", "api", f"repos/{slug}"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if proc.returncode != 0:
        return {"slug": slug, "error": proc.stderr.strip()}
    data = json.loads(proc.stdout)
    lic = data.get("license") or {}
    return {
        "slug": slug,
        "full_name": data.get("full_name"),
        "html_url": data.get("html_url"),
        "description": data.get("description"),
        "homepage": data.get("homepage"),
        "language": data.get("language"),
        "stars": data.get("stargazers_count"),
        "size_kb": data.get("size"),
        "default_branch": data.get("default_branch"),
        "archived": data.get("archived"),
        "license_spdx": lic.get("spdx_id"),
        "license_name": lic.get("name"),
        "topics": data.get("topics", []),
    }


def main():
    tasks = [(group, slug) for group, slugs in REPOS.items() for slug in slugs]
    results = {group: {} for group in REPOS}
    total = len(tasks)
    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        future_map = {pool.submit(fetch_repo, slug): (group, slug) for group, slug in tasks}
        for fut in concurrent.futures.as_completed(future_map):
            group, slug = future_map[fut]
            done += 1
            info = fut.result()
            results[group][slug] = info
            status = info.get("license_spdx") or info.get("error", "ERR")
            print(f"[{done}/{total}] {slug}: {status} (stars={info.get('stars')})", flush=True)
    ordered = {group: [results[group][slug] for slug in slugs] for group, slugs in REPOS.items()}
    out = Path("scripts/repo_audit.json")
    out.write_text(json.dumps(ordered, indent=2), encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
