#!/usr/bin/env python3
"""Validate repository structure, CATALOG.json, vendored licenses/attributions, and internal links."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DISALLOWED_VENDOR_LICENSES = ("GPL", "AGPL", "LGPL", "SSPL", "BSL", "FSL", "CC-BY-NC", "CC-BY-SA", "Sustainable Use")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check_catalog() -> list[str]:
    errors = []
    cat_path = ROOT / "CATALOG.json"
    if not cat_path.exists():
        return ["Missing CATALOG.json"]
    catalog = json.loads(cat_path.read_text(encoding="utf-8"))

    # Check categories
    for cat_key, info in catalog.get("categories", {}).items():
        readme = ROOT / info["readme"]
        if not readme.is_file():
            errors.append(f"Missing category README: {info['readme']}")
        for art in info.get("local_artifacts", []):
            if not (ROOT / art).exists():
                errors.append(f"Missing local artifact in {cat_key}: {art}")

    # Check duplicate slugs and vendored paths
    seen = set()
    for repo in catalog.get("repositories", []):
        slug = repo["slug"]
        if slug in seen:
            errors.append(f"Duplicate repository slug in CATALOG.json: {slug}")
        seen.add(slug)
        if repo.get("vendored"):
            vp = ROOT / repo["vendored_path"]
            if not vp.is_dir():
                errors.append(f"Missing vendored directory: {repo['vendored_path']}")
                continue
            has_lic = any((vp / n).exists() for n in ["LICENSE", "LICENSE.md", "LICENSE.txt", "license", "COPYING"])
            if not has_lic:
                errors.append(f"Vendored directory missing LICENSE file: {repo['vendored_path']}")
            if not (vp / "ATTRIBUTION.md").is_file():
                errors.append(f"Vendored directory missing ATTRIBUTION.md: {repo['vendored_path']}")
            lic_str = repo.get("license", "")
            for bad in DISALLOWED_VENDOR_LICENSES:
                if bad in lic_str:
                    errors.append(f"Disallowed license '{lic_str}' in vendored repo: {slug}")
    return errors


def check_markdown_links() -> list[str]:
    errors = []
    md_files = [
        ROOT / "README.md",
        ROOT / "CATALOG.md",
        ROOT / "THIRD_PARTY_LICENSES.md",
        ROOT / "AGENTS.md",
        ROOT / "CONTRIBUTING.md",
    ]
    catalog = json.loads((ROOT / "CATALOG.json").read_text(encoding="utf-8"))
    for info in catalog.get("categories", {}).values():
        md_files.append(ROOT / info["readme"])

    for md in md_files:
        if not md.exists():
            continue
        text = md.read_text(encoding="utf-8")
        # Strip fenced code blocks to avoid false positives in bash/mermaid snippets
        text_no_code = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for match in LINK_RE.finditer(text_no_code):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_clean = target.split("#")[0]
            if not target_clean:
                continue
            resolved = (md.parent / target_clean).resolve()
            if not resolved.exists():
                errors.append(f"Broken relative link in {md.relative_to(ROOT).as_posix()}: {target}")
    return errors


def main():
    errors = []
    errors.extend(check_catalog())
    errors.extend(check_markdown_links())
    if errors:
        print(f"VALIDATION FAILED with {len(errors)} error(s):")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    catalog = json.loads((ROOT / "CATALOG.json").read_text(encoding="utf-8"))
    print(
        f"VALIDATION PASSED: {catalog['total_categories']} categories, "
        f"{catalog['total_repositories']} unique repos, "
        f"{catalog['total_vendored_packages']} vendored packages, 0 broken links, 0 license violations."
    )


if __name__ == "__main__":
    main()
