# Document Collection

This is the record of what the source document listed and what happened to each item. Generated 2026-12-25 by `scripts/collection_build.py`.

| Result | Count |
| :-- | --: |
| Unique source repos listed in the document (795 on GitHub) | 798 |
| Code included in this repo | 555 |
| Linked only, because the licence does not allow copying here | 236 |
| Copy failed | 0 |
| Listed URL no longer exists | 7 |
| Hosted services and external sites (linked) | 61 |

The new local code is 607 packages, 83,751 files, 485 MB. Each file was checked against its Git blob hash at the pinned upstream commit.

## By document section

| Section | Resources | Local code | Link only | Services | Unavailable | Where it lives |
| :-- | --: | --: | --: | --: | --: | :-- |
| Android applications | 50 | 7 | 43 | 0 | 0 | [mobile-apps](../frontend-and-mobile/mobile-apps/README.md) |
| Desktop applications | 50 | 14 | 36 | 0 | 0 | [desktop-apps](../frontend-and-mobile/desktop-apps/README.md) |
| Full-stack, SaaS and architecture | 50 | 38 | 12 | 0 | 0 | [architecture-patterns](../data-and-backend/architecture-patterns/README.md), [backend](../data-and-backend/backend/README.md), [realtime-and-platform](../data-and-backend/realtime-and-platform/README.md), [saas](../saas-and-billing/saas/README.md) |
| AI agents | 50 | 46 | 4 | 0 | 0 | [ai-agents](../ai-and-agents/ai-agents/README.md), [browser-agents](../ai-and-agents/browser-agents/README.md), [coding-agents](../ai-and-agents/coding-agents/README.md), [memory-and-evals](../ai-and-agents/memory-and-evals/README.md) |
| Voice AI and telephony | 50 | 22 | 12 | 16 | 0 | [speech-models](../ai-and-agents/speech-models/README.md), [voice-agents](../ai-and-agents/voice-agents/README.md) |
| MCP servers and tooling | 55 | 42 | 5 | 5 | 3 | [mcp](../ai-and-agents/mcp/README.md), [integrations](../data-and-backend/integrations/README.md) |
| API integrations | 50 | 37 | 12 | 0 | 1 | [apis](../data-and-backend/apis/README.md), [integrations](../data-and-backend/integrations/README.md), [webhooks](../data-and-backend/webhooks/README.md), [discord](../messaging/discord/README.md), [telegram](../messaging/telegram/README.md) |
| Payments, billing and ledgers | 50 | 20 | 10 | 20 | 0 | [payment-gateways](../commerce/payment-gateways/README.md), [billing](../saas-and-billing/billing/README.md), [ledgers-and-accounting](../saas-and-billing/ledgers-and-accounting/README.md) |
| Authentication and security | 50 | 39 | 11 | 0 | 0 | [authentication](../identity-and-security/authentication/README.md), [security](../identity-and-security/security/README.md) |
| Admin and UI | 50 | 44 | 6 | 0 | 0 | [admin-dashboards](../frontend-and-mobile/admin-dashboards/README.md), [ui-components](../frontend-and-mobile/ui-components/README.md) |
| Visual resources | 50 | 43 | 7 | 0 | 0 | [motion-and-visuals](../frontend-and-mobile/motion-and-visuals/README.md), [svg-icons](../frontend-and-mobile/svg-icons/README.md) |
| Documentation | 56 | 36 | 8 | 12 | 0 | [documentation](../data-and-backend/documentation/README.md) |
| Commerce | 49 | 21 | 24 | 2 | 2 | [analytics](../business-operations/analytics/README.md), [ecommerce](../commerce/ecommerce/README.md), [inventory-and-wms](../commerce/inventory-and-wms/README.md) |
| Communication, CRM and marketing | 50 | 25 | 22 | 2 | 1 | [chatbots](../ai-and-agents/chatbots/README.md), [marketing-and-social](../business-operations/marketing-and-social/README.md), [crm](../commerce/crm/README.md), [discord](../messaging/discord/README.md), [email](../messaging/email/README.md), [sms-telephony](../messaging/sms-telephony/README.md), [telegram](../messaging/telegram/README.md), [whatsapp](../messaging/whatsapp/README.md) |
| Automation and workflows | 51 | 39 | 12 | 0 | 0 | [pdf-and-esignature](../business-operations/pdf-and-esignature/README.md), [data-pipelines](../data-and-backend/data-pipelines/README.md), [automation](../devops-and-automation/automation/README.md) |
| Databases, storage and search | 49 | 36 | 12 | 1 | 0 | [databases](../data-and-backend/databases/README.md), [search-and-vector](../data-and-backend/search-and-vector/README.md) |
| DevOps and monitoring | 50 | 39 | 9 | 2 | 0 | [deployment](../devops-and-automation/deployment/README.md), [monitoring](../devops-and-automation/monitoring/README.md) |
| Testing and code quality | 50 | 38 | 11 | 1 | 0 | [code-quality](../devops-and-automation/code-quality/README.md), [testing](../devops-and-automation/testing/README.md) |

A repo listed in several sections is counted in each one, and stored once.

## What a local copy contains

Local copies are **selections, not full mirrors**: at most about 100 files or 900 KB per repo, except three SVG sets that are kept whole. Small repos are copied whole. From large ones you get root manifests, example directories, deployment files and core source folders. `ATTRIBUTION.md` in each package names the exact commit for the rest.

Never copied: binaries, lockfiles, test directories, translation directories, `ee/` and `enterprise/` code, files with credential-like strings, files with copyleft headers, and agent instruction files such as `AGENTS.md` or `CLAUDE.md`.

The code was selected and checked by script. It was **not** built, run or security-reviewed here.

## Files

- [`resources.json`](./resources.json): every listing, with its section and notes
- [`audit.json`](./audit.json): GitHub metadata for every repo
- [`manifest.json`](./manifest.json): commit, licence, file hashes and dropped files for each package
- [`LINK-ONLY.md`](./LINK-ONLY.md): what was not copied, and why
- [`SELECTION-GUIDE.md`](./SELECTION-GUIDE.md): recommendations from the document
- [`best-parts/`](./best-parts/CONTRACT.md): what to reuse from each project, found by reading its code. Published as [`BEST-PARTS.md`](../BEST-PARTS.md)
- [`PROGRESS.md`](./PROGRESS.md): task checklist and log

## Rebuild or resume

```bash
python scripts/collection_audit.py              # refresh metadata, needs gh
python scripts/collection_audit_successors.py
python scripts/collection_fetch.py              # resumes, skips finished packages
python scripts/collection_extras.py             # core code named in the best parts records
python scripts/collection_build.py
python scripts/collection_best.py               # best parts index: checks every file, symbol and line
git add -A
python scripts/validate_repo.py
python scripts/collection_verify.py             # licences, hashes, credentials
python scripts/collection_secrets.py            # key formats that GitHub would reject
```
