#!/usr/bin/env python3
"""Vendor Batch 2 permissive upstream repos/subpaths with LICENSE + ATTRIBUTION.md."""

import json
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT_B2 = json.loads((ROOT / "scripts" / "repo_audit_batch2.json").read_text(encoding="utf-8"))

FLAT_B2 = {}
for grp, items in AUDIT_B2.items():
    for it in items:
        FLAT_B2[it["slug"]] = it

# (dest_rel, slug, subpaths_or_None, notes)
TARGETS_B2 = [
    # WhatsApp & Meta Lead Ads
    ("messaging/whatsapp/examples/meta-openapi", "meta/openapi", None, "Official Meta / WhatsApp OpenAPI specifications (MIT)"),
    ("messaging/whatsapp/examples/whatsapp-business-sdk", "MarcosNicolau/whatsapp-business-sdk", None, "Node.js TypeScript WhatsApp Cloud API SDK with integration tests (MIT)"),
    ("messaging/facebook/examples/lead-ads-webhook-sample", "fbsamples/lead-ads-webhook-sample", None, "Official Meta Lead Ads webhook C# ASP.NET Core / AWS SAM sample (MIT)"),
    ("messaging/facebook/examples/meta-lead-ads-sync", "saizul/meta-lead-ads-sync", None, "Self-hosted Node.js Meta Lead Ads webhook service & signed test script (MIT)"),

    # Stripe Samples (MIT)
    ("commerce/payment-gateways/examples/stripe-samples/checkout-one-time-payments", "stripe-samples/checkout-one-time-payments", None, "Stripe Checkout one-time payments multi-language sample (MIT)"),
    ("commerce/payment-gateways/examples/stripe-samples/checkout-single-subscription", "stripe-samples/checkout-single-subscription", None, "Stripe Checkout single subscription + webhooks sample (MIT)"),
    ("commerce/payment-gateways/examples/stripe-samples/subscription-use-cases", "stripe-samples/subscription-use-cases", None, "Stripe Billing tiered/fixed/per-seat subscription samples (MIT)"),
    ("commerce/payment-gateways/examples/stripe-samples/cloudflare-worker-template", "stripe-samples/stripe-node-cloudflare-worker-template", None, "Stripe Node Cloudflare Worker serverless webhook template (MIT)"),
    ("commerce/payment-gateways/examples/stripe-samples/link", "stripe-samples/link", None, "Stripe Link express checkout sample (MIT)"),
    ("commerce/payment-gateways/examples/stripe-samples/agents", "stripe-samples/agents", None, "Stripe AI agents payment flows sample (MIT)"),
    ("commerce/payment-gateways/examples/stripe-samples/accept-a-payment", "stripe-samples/accept-a-payment", ["custom-payment-flow/server/node", "custom-payment-flow/server/python", "payment-element", "LICENSE", "README.md"], "Stripe accept-a-payment Node/Python & Payment Element samples (MIT)"),

    # CRM & ERP (MIT)
    ("commerce/crm/examples/atomic-crm", "marmelab/atomic-crm", ["src", "supabase", "package.json", "README.md", "LICENSE.md"], "Atomic CRM React + shadcn-admin-kit + Supabase starter (MIT)"),
    ("commerce/erp/examples/aureuserp", "aureuserp/aureuserp", ["plugins/webkul/*/database/migrations", "docker", "README.md", "LICENSE.md"], "AureusERP Laravel database migrations & Docker config (MIT)"),

    # Dashboards & UI (MIT / Apache-2.0)
    ("frontend-and-mobile/admin-dashboards/examples/tremor-dashboard", "tremorlabs/template-dashboard-oss", None, "Tremor Next.js OSS SaaS analytics dashboard template (Apache-2.0)"),
    ("frontend-and-mobile/admin-dashboards/examples/saas-dashboard-template", "Serkanbyx/saas-dashboard-template", None, "React 19 + Express 5 SaaS Dashboard with Orgs, RBAC, Swagger & Socket.io (MIT)"),
    ("frontend-and-mobile/admin-dashboards/examples/flowbite-admin-dashboard", "themesberg/flowbite-admin-dashboard", None, "Flowbite Tailwind 15-page Admin Dashboard (CRUD, auth, settings) (MIT)"),
    ("frontend-and-mobile/admin-dashboards/examples/providentia-dashboard", "rrstudioapps/providentia", None, "Providentia Angular 22 + Tailwind 4 + ECharts admin dashboard (MIT)"),
    ("frontend-and-mobile/admin-dashboards/examples/shadcn-dashboard", "shadcndashboard/shadcndashboard", None, "shadcn/ui React (Vite) & Next.js admin dashboard template (MIT)"),
    ("frontend-and-mobile/admin-dashboards/examples/adminkit", "adminkit/adminkit", ["src", "static/index.html", "package.json", "README.md", "LICENSE"], "AdminKit Bootstrap 5 admin dashboard template source (MIT)"),
    ("frontend-and-mobile/admin-dashboards/examples/gentelella", "ColorlibHQ/gentelella", ["src", "vite.config.js", "package.json", "README.md", "LICENSE"], "Gentelella v4 Vanilla JS + SCSS + Vite admin template (MIT)"),

    # Documents & PDF (MIT)
    ("business-operations/pdf-and-esignature/examples/pdfme", "pdfme/pdfme", ["packages/schemas", "packages/generator", "packages/common", "README.md", "LICENSE"], "pdfme TypeScript/React PDF template designer & generator core packages (MIT)"),
    ("business-operations/pdf-and-esignature/examples/pdfkit-examples", "foliojs/pdfkit", ["examples", "README.md", "LICENSE"], "PDFKit Node.js PDF generation examples (MIT)"),

    # Analytics (MIT)
    ("business-operations/analytics/examples/umami-schema", "umami-software/umami", ["db", "prisma", "README.md", "LICENSE"], "Umami privacy-focused web analytics Prisma & SQL schemas (MIT)"),
]


def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def vendor_one(dest_rel, slug, subpaths, notes):
    dest = ROOT / dest_rel
    if dest.exists():
        shutil.rmtree(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)

    meta = FLAT_B2.get(slug, {})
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
            shutil.copytree(
                tmp_path,
                dest,
                ignore=shutil.ignore_patterns(".git", ".github", "node_modules", "__pycache__", "dist", "build"),
            )
        else:
            p = run(["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse", "--branch", branch, url, str(tmp_path)])
            if p.returncode != 0:
                return {"dest": dest_rel, "slug": slug, "ok": False, "error": p.stderr.strip()}
            sp = run(["git", "sparse-checkout", "set", "--no-cone"] + subpaths, cwd=tmp_path)
            if sp.returncode != 0:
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
                    shutil.copytree(item, target, ignore=shutil.ignore_patterns("__pycache__", "node_modules", "dist"))
                else:
                    shutil.copy2(item, target)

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
    manifest_path = ROOT / "scripts" / "vendored_manifest.json"
    existing = json.loads(manifest_path.read_text(encoding="utf-8"))
    by_dest = {m["dest"]: m for m in existing}

    for idx, (dest_rel, slug, subpaths, notes) in enumerate(TARGETS_B2, 1):
        print(f"[{idx}/{len(TARGETS_B2)}] Vendoring {slug} -> {dest_rel} ...", flush=True)
        res = vendor_one(dest_rel, slug, subpaths, notes)
        by_dest[dest_rel] = res
        if res["ok"]:
            print(f"    OK: {res['files']} files, {res['size_kb']} KB, license={res['license']}", flush=True)
        else:
            print(f"    FAILED: {res['error']}", flush=True)

    manifest_path.write_text(json.dumps(list(by_dest.values()), indent=2), encoding="utf-8")
    print(f"Updated {manifest_path}")


if __name__ == "__main__":
    main()
