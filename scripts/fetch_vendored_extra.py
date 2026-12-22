#!/usr/bin/env python3
"""Fetch a second targeted batch of permissive examples (backend, ui, testing, chatbots, openfga)."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_vendored as fv

EXTRA_TARGETS = [
    ("identity-and-security/authentication/examples/openfga-models", "openfga/openfga", ["assets", "LICENSE", "README.md"], "OpenFGA ReBAC authorization engine assets & docs (Apache-2.0)"),
    ("data-and-backend/backend/examples/hono-examples", "honojs/hono", ["examples", "LICENSE", "README.md"], "Hono edge/Node TypeScript web framework examples (MIT)"),
    ("frontend-and-mobile/ui-components/examples/tanstack-table-examples", "TanStack/table", ["examples/react/basic", "examples/react/filters", "examples/react/pagination", "LICENSE", "README.md"], "TanStack Table React basic, filter, and pagination examples (MIT)"),
    ("devops-and-automation/testing/examples/vitest-examples", "vitest-dev/vitest", ["examples/basic", "examples/react-testing-lib", "LICENSE.md", "README.md"], "Vitest unit & React Testing Library examples (MIT)"),
    ("ai-and-agents/chatbots/examples/rasa-examples", "RasaHQ/rasa", ["examples/concertbot", "examples/formbot", "LICENSE.txt", "README.md"], "Rasa conversational chatbot & form slot-filling examples (Apache-2.0)"),
]


def main():
    manifest_path = fv.ROOT / "scripts" / "vendored_manifest.json"
    existing = json.loads(manifest_path.read_text(encoding="utf-8"))
    by_dest = {item["dest"]: item for item in existing}
    for idx, (dest_rel, slug, subpaths, notes) in enumerate(EXTRA_TARGETS, 1):
        print(f"[{idx}/{len(EXTRA_TARGETS)}] Vendoring {slug} -> {dest_rel} ...", flush=True)
        res = fv.vendor_one(dest_rel, slug, subpaths, notes)
        by_dest[dest_rel] = res
        if res["ok"]:
            print(f"    OK: {res['files']} files, {res['size_kb']} KB, license={res['license']}", flush=True)
        else:
            print(f"    FAILED: {res['error']}", flush=True)
    manifest_path.write_text(json.dumps(list(by_dest.values()), indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
