#!/usr/bin/env python3
"""Inspect actual LICENSE files for NOASSERTION / error repos in scripts/repo_audit.json."""

import base64
import concurrent.futures
import json
import subprocess
from pathlib import Path


def inspect_one(item):
    grp, info = item
    slug = info["slug"]
    lic = info.get("license_spdx")
    err = info.get("error")
    if err:
        return (grp, slug, f"ERR:{err}", "")
    p = subprocess.run(
        ["gh", "api", f"repos/{slug}/license"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if p.returncode == 0 and p.stdout.strip():
        d = json.loads(p.stdout)
        content = ""
        if d.get("content"):
            try:
                raw = base64.b64decode(d["content"]).decode("utf-8", errors="replace")
                lines = [ln.strip() for ln in raw.splitlines() if ln.strip()][:6]
                content = " / ".join(lines)[:140]
            except Exception:
                pass
        return (grp, slug, d.get("license", {}).get("spdx_id") or "NOASSERTION", content)
    return (grp, slug, lic or "NONE", "No license file via /license endpoint")


def main():
    data = json.loads(Path("scripts/repo_audit.json").read_text(encoding="utf-8"))
    targets = []
    for grp, items in data.items():
        for it in items:
            if it.get("license_spdx") in (None, "NOASSERTION") or "error" in it:
                targets.append((grp, it))
    print(f"Inspecting {len(targets)} repos...", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(inspect_one, targets))
    out = {}
    for grp, slug, spdx, head in results:
        print(f"{grp:28} | {slug:40} | {spdx:12} | {head}")
        out[slug] = {"group": grp, "spdx": spdx, "head": head}
    Path("scripts/license_details.json").write_text(json.dumps(out, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
