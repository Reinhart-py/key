#!/usr/bin/env python3
"""Audit Batch 2 GitHub repositories + stripe-samples & openedx orgs."""

import base64
import concurrent.futures
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

BATCH2_REPOS = {
    "accounting-erp-hr-wms": [
        "ledgersmb/LedgerSMB",
        "simonmichael/hledger",
        "ledger/ledger",
        "frappe/hrms",
        "devag7/jantahr",
        "horilla-opensource/horilla",
        "inventree/InvenTree",
        "Inventoros/Inventoros",
        "fjykTec/ModernWMS",
        "GreaterWMS/GreaterWMS",
        "openboxes/openboxes",
        "aureuserp/aureuserp",
    ],
    "crm": [
        "frappe/crm",
        "marmelab/atomic-crm",
    ],
    "project-management": [
        "opf/openproject",
        "makeplane/plane",
    ],
    "lms": [
        "moodle/moodle",
        "instructure/canvas-lms",
        "frappe/lms",
        "openedx/edx-platform",
    ],
    "document-management": [
        "paperless-ngx/paperless-ngx",
        "sismics/docs",
    ],
    "helpdesk": [
        "zammad/zammad",
        "abhinavxd/libredesk",
        "frappe/helpdesk",
        "helpyio/helpy",
        "Open-HelpDesk/open-helpdesk",
    ],
    "marketing-social": [
        "mautic/mautic",
        "Notifuse/notifuse",
        "aaPanel/BillionMail",
        "gitroomhq/postiz-app",
        "inovector/mixpost",
        "postmill-ai/postmill-app",
    ],
    "analytics-booking-pos": [
        "plausible/analytics",
        "matomo-org/matomo",
        "umami-software/umami",
        "alextselegidis/easyappointments",
        "posnic/pos",
        "CRIZA-LABS/crizavoise",
    ],
    "dashboards": [
        "shadcndashboard/shadcndashboard",
        "themesberg/flowbite-admin-dashboard",
        "tremorlabs/template-dashboard-oss",
        "rrstudioapps/providentia",
        "Serkanbyx/saas-dashboard-template",
        "adminkit/adminkit",
        "ColorlibHQ/gentelella",
    ],
    "documents-pdf-esign": [
        "pdfme/pdfme",
        "VladSez/easy-invoice-pdf",
        "foliojs/pdfkit",
        "LibrePDF/OpenPDF",
        "docusealco/docuseal",
        "OpenSignLabs/OpenSign",
        "documenso/documenso",
        "LibreSign/libresign",
    ],
    "whatsapp-meta": [
        "meta/openapi",
        "MarcosNicolau/whatsapp-business-sdk",
        "check-ai/receevi",
        "fbsamples/lead-ads-webhook-sample",
        "saizul/meta-lead-ads-sync",
        "kazimshah39/facebook-leads-to-crm-forwarder",
    ],
}


def fetch_repo(slug: str) -> dict:
    p = subprocess.run(["gh", "api", f"repos/{slug}"], capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0:
        return {"slug": slug, "error": p.stderr.strip()}
    d = json.loads(p.stdout)
    lic = d.get("license") or {}
    spdx = lic.get("spdx_id")
    lic_head = ""
    if spdx in (None, "NOASSERTION"):
        lp = subprocess.run(["gh", "api", f"repos/{slug}/license"], capture_output=True, text=True, encoding="utf-8")
        if lp.returncode == 0 and lp.stdout.strip():
            ld = json.loads(lp.stdout)
            spdx = ld.get("license", {}).get("spdx_id") or spdx
            if ld.get("content"):
                try:
                    raw = base64.b64decode(ld["content"]).decode("utf-8", errors="replace")
                    lic_head = " / ".join([ln.strip() for ln in raw.splitlines() if ln.strip()][:4])[:140]
                except Exception:
                    pass
    return {
        "slug": slug,
        "full_name": d.get("full_name"),
        "html_url": d.get("html_url"),
        "description": d.get("description"),
        "homepage": d.get("homepage"),
        "language": d.get("language"),
        "stars": d.get("stargazers_count"),
        "size_kb": d.get("size"),
        "default_branch": d.get("default_branch"),
        "archived": d.get("archived"),
        "pushed_at": d.get("pushed_at"),
        "license_spdx": spdx,
        "license_name": lic.get("name"),
        "license_head": lic_head,
        "topics": d.get("topics", []),
    }


def fetch_stripe_samples() -> list[dict]:
    p = subprocess.run(
        ["gh", "api", "orgs/stripe-samples/repos?per_page=30&sort=updated"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if p.returncode != 0:
        return []
    repos = json.loads(p.stdout)
    out = []
    for d in repos:
        if d.get("archived"):
            continue
        lic = d.get("license") or {}
        out.append({
            "slug": d["full_name"],
            "full_name": d["full_name"],
            "html_url": d["html_url"],
            "description": d.get("description"),
            "homepage": d.get("homepage"),
            "language": d.get("language"),
            "stars": d.get("stargazers_count"),
            "size_kb": d.get("size"),
            "default_branch": d.get("default_branch"),
            "archived": d.get("archived"),
            "pushed_at": d.get("pushed_at"),
            "license_spdx": lic.get("spdx_id"),
            "license_name": lic.get("name"),
            "license_head": "",
            "topics": d.get("topics", []),
        })
    return out


def main():
    tasks = [(grp, slug) for grp, slugs in BATCH2_REPOS.items() for slug in slugs]
    results = {grp: {} for grp in BATCH2_REPOS}
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        fmap = {pool.submit(fetch_repo, slug): (grp, slug) for grp, slug in tasks}
        for i, fut in enumerate(concurrent.futures.as_completed(fmap), 1):
            grp, slug = fmap[fut]
            info = fut.result()
            results[grp][slug] = info
            lic = info.get("license_spdx") or info.get("error", "ERR")
            print(f"[{i}/{len(tasks)}] {slug:45} | {str(lic):14} | {str(info.get('size_kb')):8} KB | {info.get('pushed_at', '')[:10]} | {info.get('license_head', '')[:60]}", flush=True)

    ordered = {grp: [results[grp][s] for s in slugs] for grp, slugs in BATCH2_REPOS.items()}
    stripe_repos = fetch_stripe_samples()
    ordered["stripe-samples"] = stripe_repos
    print(f"\nFetched {len(stripe_repos)} active repos from org stripe-samples")

    out = ROOT / "scripts" / "repo_audit_batch2.json"
    out.write_text(json.dumps(ordered, indent=2), encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
