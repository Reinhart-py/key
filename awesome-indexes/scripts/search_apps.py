#!/usr/bin/env python3
"""Search the vendored awesome-self-hosted-apps JSON catalog by keyword, category, or license."""

import argparse
import json
from pathlib import Path

DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "vendored"
    / "awesome-self-hosted-apps"
    / "data"
    / "apps.json"
)


def main():
    parser = argparse.ArgumentParser(description="Search 5,739+ self-hosted apps.")
    parser.add_argument("query", nargs="?", default="", help="Keyword to match in name/description")
    parser.add_argument("--category", default="", help="Filter by category substring")
    parser.add_argument("--license", default="", help="Filter by SPDX license substring")
    parser.add_argument("--limit", type=int, default=20, help="Max results to display")
    args = parser.parse_args()

    raw = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    items = raw if isinstance(raw, list) else raw.get("apps", raw.get("items", []))
    q = args.query.lower()
    cat_q = args.category.lower()
    lic_q = args.license.lower()

    matches = []
    for app in items:
        text = f"{app.get('name', '')} {app.get('summary', '')} {' '.join(app.get('categories', []))}".lower()
        cat = " ".join(app.get("categories", [])).lower()
        lic = str(app.get("license", "")).lower()
        if q and q not in text:
            continue
        if cat_q and cat_q not in cat:
            continue
        if lic_q and lic_q not in lic:
            continue
        matches.append(app)
        if len(matches) >= args.limit:
            break

    print(f"Found {len(matches)} matches (limit={args.limit}):\n")
    for app in matches:
        print(f"- {app.get('name')} [{app.get('license', '?')}] ({', '.join(app.get('categories', [])) or '?'})")
        if app.get("summary"):
            print(f"  {app['summary'][:120]}")
        print(f"  URL: {app.get('source_code_url') or app.get('website_url') or app.get('url', '')}")


if __name__ == "__main__":
    main()
