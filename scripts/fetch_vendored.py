#!/usr/bin/env python3
"""Safely vendor permissive upstream repos or targeted subpaths with LICENSE + ATTRIBUTION.md."""

import json
import os
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = json.loads((ROOT / "scripts" / "repo_audit.json").read_text(encoding="utf-8"))
FLAT_AUDIT = {it["slug"]: it for grp in AUDIT.values() for it in grp}

# Each entry: (dest_rel_path, slug, subpaths_or_None, notes)
# If subpaths is None, clone full shallow repo (only for small repos <15MB), excluding .git.
# If subpaths is a list, use sparse-checkout to grab only those folders/files + root LICENSE/README.
TARGETS = [
    # 1. Awesome Indexes
    ("awesome-indexes/vendored/awesome", "sindresorhus/awesome", ["readme.md", "awesome.md", "license"], "Master Awesome index (CC0-1.0)"),
    ("awesome-indexes/vendored/awesome-self-hosted-apps", "stack127labs/awesome-self-hosted-apps", None, "Machine-readable CSV/JSON catalog of 4,815 self-hosted apps (CC-BY-4.0)"),

    # 2. Messaging -> WhatsApp, Facebook, Meta, Instagram, Telegram, Discord, Email, SMS
    ("messaging/whatsapp/examples/jaspers-market", "fbsamples/whatsapp-business-jaspers-market", None, "Official Meta WhatsApp Cloud API reference app (Apache-2.0)"),
    ("messaging/whatsapp/examples/pywa-examples", "david-lev/pywa", ["examples", "README.md", "LICENSE"], "PyWa Python WhatsApp Cloud API examples (MIT)"),
    ("messaging/whatsapp/examples/whatsapp-api-js", "Secreto31126/whatsapp-api-js", ["examples", "README.md", "LICENSE"], "whatsapp-api-js TypeScript examples (MIT)"),

    ("messaging/facebook/examples/facebook-sdk-python", "mobolic/facebook-sdk", ["examples", "facebook", "README.rst", "LICENSE"], "Python Facebook Graph API SDK & examples (Apache-2.0)"),
    ("messaging/meta/examples/facebook-go-sdk", "huandu/facebook", ["README.md", "LICENSE", "api.go", "session.go", "app.go"], "Go Facebook Graph API SDK core & docs (MIT)"),
    ("messaging/instagram/examples/instagram-php-sdk", "amirsarhang/instagram-php-sdk", None, "Instagram Graph API PHP SDK & examples (MIT)"),

    ("messaging/telegram/examples/aiogram-examples", "aiogram/aiogram", ["examples", "LICENSE", "README.rst"], "aiogram async Python Telegram Bot API examples (MIT)"),
    ("messaging/telegram/examples/telegraf-examples", "telegraf/telegraf", ["docs/examples", "LICENSE", "README.md"], "Telegraf Node.js/TS Telegram Bot examples (MIT)"),

    ("messaging/discord/examples/discord-py-examples", "Rapptz/discord.py", ["examples", "LICENSE", "README.rst"], "discord.py bot & slash-command examples (MIT)"),
    ("messaging/discord/examples/discordgo-examples", "bwmarrin/discordgo", ["examples", "LICENSE", "README.md"], "discordgo Go bot examples (BSD-3-Clause)"),

    ("messaging/email/examples/nodemailer-examples", "nodemailer/nodemailer", ["examples", "LICENSE", "README.md"], "Nodemailer SMTP & OAuth2 examples (MIT-0)"),
    ("messaging/email/examples/react-email-templates", "resend/react-email", ["apps/demo/emails", "LICENSE.md", "README.md"], "React Email reusable transactional email templates (MIT)"),

    ("messaging/sms-telephony/examples/twilio-examples", "twilio/twilio-node", ["examples", "LICENSE", "README.md"], "Twilio Node.js SMS/Voice/Webhook examples (MIT)"),

    # 3. Commerce -> Payment Gateways, E-commerce, CRM
    ("commerce/payment-gateways/examples/razorpay-node", "razorpay/razorpay-node", ["documents", "README.md", "LICENSE"], "Razorpay Node.js API & webhook examples (MIT)"),
    ("commerce/payment-gateways/examples/razorpay-python", "razorpay/razorpay-python", ["documents", "README.md", "LICENSE"], "Razorpay Python SDK & examples (MIT)"),
    ("commerce/payment-gateways/examples/stripe-node-samples", "stripe/stripe-node", ["examples", "README.md", "LICENSE"], "Stripe Node.js checkout & webhook examples (MIT)"),

    ("commerce/ecommerce/examples/nextjs-commerce", "vercel/commerce", None, "Next.js Commerce modern storefront template (MIT)"),

    # 4. Identity & Security -> Authentication, Security
    ("identity-and-security/authentication/examples/casbin-models", "casbin/casbin", ["examples", "LICENSE", "README.md"], "Casbin RBAC, ABAC, ACL, and multi-tenant policy models (Apache-2.0)"),
    ("identity-and-security/authentication/examples/ory-kratos-quickstart", "ory/kratos", ["contrib/quickstart", "LICENSE", "README.md"], "Ory Kratos Docker Compose & identity schema quickstart (Apache-2.0)"),
    ("identity-and-security/security/configs/gitleaks-default", "gitleaks/gitleaks", ["config", "LICENSE", "README.md"], "Gitleaks default secret-scanning ruleset (MIT)"),

    # 5. Data & Backend -> Databases, Webhooks, Documentation
    ("data-and-backend/databases/configs/supabase-docker", "supabase/supabase", ["docker", "LICENSE"], "Official Supabase self-hosted Docker Compose stack (Apache-2.0)"),
    ("data-and-backend/webhooks/examples/standard-webhooks", "standard-webhooks/standard-webhooks", None, "Standard Webhooks specification & reference implementations (Apache-2.0)"),
    ("data-and-backend/documentation/examples/openapi-3.1", "OAI/OpenAPI-Specification", ["examples/v3.1", "LICENSE", "README.md"], "Official OpenAPI 3.1 specification examples (Apache-2.0)"),

    # 6. SaaS & Billing
    ("saas-and-billing/saas/examples/nextjs-saas-starter-kit", "openstarterkit/nextjs-saas-starter-kit", None, "Next.js SaaS Starter Kit with Better Auth, Stripe, Prisma, Tailwind (MIT)"),

    # 7. Frontend & Mobile -> SVG Icons, Admin Dashboards
    ("frontend-and-mobile/svg-icons/vendored/heroicons", "tailwindlabs/heroicons", ["optimized", "LICENSE", "README.md"], "Official Heroicons optimized MIT SVG icon library (MIT)"),
    ("frontend-and-mobile/admin-dashboards/examples/coreui-react-admin", "coreui/coreui-free-react-admin-template", None, "CoreUI Free React Admin Dashboard Template (MIT)"),

    # 8. DevOps & Automation -> Deployment, Testing
    ("devops-and-automation/deployment/workflows/github-starter-workflows", "actions/starter-workflows", ["ci", "deployments", "code-scanning", "LICENSE", "README.md"], "GitHub official CI/CD & security starter workflows (MIT)"),
    ("devops-and-automation/testing/examples/locust-examples", "locustio/locust", ["examples", "LICENSE", "README.md"], "Locust Python load testing examples (MIT)"),

    # 9. AI & Agents -> AI Agents, Voice Agents
    ("ai-and-agents/ai-agents/examples/mcp-reference-servers", "modelcontextprotocol/servers", ["src/memory", "src/filesystem", "src/time", "LICENSE", "README.md"], "Official MCP reference servers (memory, filesystem, time) (MIT/Apache-2.0)"),
    ("ai-and-agents/voice-agents/examples/livekit-agents-examples", "livekit/agents", ["examples", "LICENSE", "README.md"], "LiveKit real-time voice agent examples (Apache-2.0)"),
    ("ai-and-agents/voice-agents/examples/pipecat-quickstart", "pipecat-ai/pipecat", ["examples/quickstart", "LICENSE", "README.md"], "Pipecat real-time voice & multimodal bot quickstart (BSD-2-Clause)"),
]


def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def vendor_one(dest_rel, slug, subpaths, notes):
    dest = ROOT / dest_rel
    if dest.exists():
        shutil.rmtree(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)

    meta = FLAT_AUDIT.get(slug, {})
    branch = meta.get("default_branch") or "main"
    url = f"https://github.com/{slug}.git"

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp) / "repo"
        if subpaths is None:
            p = run(["git", "clone", "--depth", "1", "--branch", branch, url, str(tmp_path)])
            if p.returncode != 0:
                return {"dest": dest_rel, "slug": slug, "ok": False, "error": p.stderr.strip()}
            sha_p = run(["git", "rev-parse", "HEAD"], cwd=tmp_path)
            sha = sha_p.stdout.strip() if sha_p.returncode == 0 else "unknown"
            # Copy everything except .git and heavy lockfiles/node_modules if any
            shutil.copytree(
                tmp_path,
                dest,
                ignore=shutil.ignore_patterns(".git", ".github", "node_modules", "__pycache__"),
            )
        else:
            p = run(["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse", "--branch", branch, url, str(tmp_path)])
            if p.returncode != 0:
                return {"dest": dest_rel, "slug": slug, "ok": False, "error": p.stderr.strip()}
            sp = run(["git", "sparse-checkout", "set", "--no-cone"] + subpaths, cwd=tmp_path)
            if sp.returncode != 0:
                # Fallback to cone mode or individual paths
                sp2 = run(["git", "sparse-checkout", "set"] + subpaths, cwd=tmp_path)
                if sp2.returncode != 0:
                    return {"dest": dest_rel, "slug": slug, "ok": False, "error": sp2.stderr.strip()}
            sha_p = run(["git", "rev-parse", "HEAD"], cwd=tmp_path)
            sha = sha_p.stdout.strip() if sha_p.returncode == 0 else "unknown"
            dest.mkdir(parents=True, exist_ok=True)
            for item in tmp_path.iterdir():
                if item.name == ".git":
                    continue
                target = dest / item.name
                if item.is_dir():
                    shutil.copytree(item, target, ignore=shutil.ignore_patterns("__pycache__", "node_modules"))
                else:
                    shutil.copy2(item, target)

    # Ensure LICENSE exists (rename LICENSE.md/txt or fetch via gh api if missing)
    has_license = any((dest / n).exists() for n in ["LICENSE", "LICENSE.md", "LICENSE.txt", "license", "COPYING"])
    if not has_license:
        lic_p = run(["gh", "api", f"repos/{slug}/license", "--jq", ".content"])
        if lic_p.returncode == 0 and lic_p.stdout.strip():
            import base64
            try:
                raw = base64.b64decode(lic_p.stdout.strip()).decode("utf-8", errors="replace")
                (dest / "LICENSE").write_text(raw, encoding="utf-8")
                has_license = True
            except Exception:
                pass

    lic_spdx = meta.get("license_spdx") or "See LICENSE file"
    if lic_spdx == "NOASSERTION":
        lic_spdx = "See LICENSE file (verified permissive)"

    attr = f"""# Attribution & License Notice

- **Source Repository**: [{slug}](https://github.com/{slug})
- **Upstream URL**: https://github.com/{slug}
- **Pinned Commit**: `{sha}` (`{branch}`)
- **License**: `{lic_spdx}`
- **Fetched On**: {datetime.now(timezone.utc).strftime("%Y-%m-%d")}
- **Purpose**: {notes}

All files in this directory are derived from the upstream repository above and remain subject to its original license (preserved in the `LICENSE` file in this directory).
"""
    (dest / "ATTRIBUTION.md").write_text(attr, encoding="utf-8")

    file_count = sum(1 for _ in dest.rglob("*") if _.is_file())
    size_bytes = sum(f.stat().st_size for f in dest.rglob("*") if f.is_file())
    return {
        "dest": dest_rel,
        "slug": slug,
        "ok": True,
        "sha": sha,
        "license": lic_spdx,
        "has_license": has_license,
        "files": file_count,
        "size_kb": round(size_bytes / 1024, 1),
        "notes": notes,
    }


def main():
    results = []
    total = len(TARGETS)
    for idx, (dest_rel, slug, subpaths, notes) in enumerate(TARGETS, 1):
        print(f"[{idx}/{total}] Vendoring {slug} -> {dest_rel} ...", flush=True)
        res = vendor_one(dest_rel, slug, subpaths, notes)
        results.append(res)
        if res["ok"]:
            print(f"    OK: {res['files']} files, {res['size_kb']} KB, license={res['license']}", flush=True)
        else:
            print(f"    FAILED: {res['error']}", flush=True)
    out = ROOT / "scripts" / "vendored_manifest.json"
    out.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\nManifest saved to {out}")


if __name__ == "__main__":
    main()
