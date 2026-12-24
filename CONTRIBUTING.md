# Contributing to the Universal Developer Resource Library

This repository is designed as a continuously expandable, license-compliant engineering knowledge base and reusable code warehouse.

## Directory & File Standards

Every category lives at `<domain>/<category>/` and must contain:

1. `README.md` with:
   - What the category contains
   - When to use it (selection matrix / tradeoffs)
   - How it works (including a Mermaid architecture or sequence diagram)
   - Dependencies & prerequisites
   - Setup & quickstart steps
   - Local reusable code, schemas, configs, and workflows
   - Curated upstream repositories table (repo, verified SPDX license, language, stars, purpose, link)
2. Reusable artifacts organized in predictable subfolders where applicable:
   - `examples/` or `vendored/` - permissive upstream code/examples with `LICENSE` and `ATTRIBUTION.md`
   - `configs/` - Docker Compose, proxy, CI/CD, or tool configurations
   - `schemas/` - SQL, Prisma, Drizzle, OpenAPI, or policy models
   - `workflows/` - automation or integration workflow blueprints

## License Compliance Policy

**Never vendor code without checking its license first.**

- **Permissive (OK to vendor with `LICENSE` + `ATTRIBUTION.md`)**: `MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `CC0-1.0`, `CC-BY-4.0`, `Zlib`, `MIT-0`, `PostgreSQL`, Public Domain.
- **Copyleft / Source-Available / Unlicensed (Link & Document Only)**: `GPL-*`, `AGPL-*`, `LGPL-*`, `SSPL`, `BSL-*`, `FSL-*`, `CC-BY-NC-*`, `CC-BY-SA-*`, `NOASSERTION` with custom restrictions, or repositories with no `LICENSE` file.

## Avoiding Duplicates

- Every upstream repository has one canonical home category in `CATALOG.json`.
- Cross-cutting references in other category READMEs link back to that canonical category or upstream URL rather than duplicating vendored files.

## Validation

Before committing changes, run:

```bash
python scripts/validate_repo.py
python scripts/collection_verify.py
```

This verifies that all required category READMEs exist, all vendored directories contain `LICENSE` and `ATTRIBUTION.md`, no duplicate repository slugs exist in `CATALOG.json`, and internal Markdown links resolve cleanly.

## Generated files

After `scripts/build_docs_and_catalog.py`, always run `scripts/collection_build.py`: the first script writes the original 44 categories, the second adds the document collection on top. See [collection/README.md](./collection/README.md).
