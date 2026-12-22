# Application & Supply-Chain Security

> **Domain**: Identity & Security · **Path**: `identity-and-security/security/` · **Tags**: `security`, `owasp`, `gitleaks`, `trivy`, `semgrep`, `sast`, `secrets-scanning`

OWASP references, secret scanning (`gitleaks`), container/dependency vulnerability scanning (`trivy`), and SAST (`semgrep`).

## What This Category Contains

- [`configs/gitleaks-default/`](./configs/gitleaks-default/) - Gitleaks default secret-detection rules (`MIT`)

## When to Use What

| Check Type | Tool | License | When to Run |
| :--- | :--- | :--- | :--- |
| **Secret Scanning** | `Gitleaks` | MIT | Pre-commit hook & every PR |
| **Container & SCA Scan** | `Trivy` | Apache-2.0 | CI/CD image & lockfile scan |
| **SAST Code Rules** | `Semgrep` | LGPL-2.1 | Every PR for injection / auth flaws |
| **Secure Coding Baseline** | `OWASP Top 10 / Cheat Sheets` | CC-BY-SA-4.0 | Architecture & code review |

## How It Works (Architecture)

```mermaid
flowchart LR
  Commit["Git Push / PR"] --> GL["Gitleaks (Secrets)"]
  Commit --> SG["Semgrep (SAST)"]
  Build["Container Build"] --> TV["Trivy (CVEs & SBOM)"]
  GL & SG & TV --> Gate{"Pass CI Gate?"}
```

## Dependencies & Prerequisites

- `gitleaks`, `trivy`, or `semgrep` CLI / GitHub Action

## Setup & Quickstart

```bash
# Run Gitleaks locally using the vendored default config
gitleaks detect --source . --config identity-and-security/security/configs/gitleaks-default/config/gitleaks.toml
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [OWASP/CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) | `CC-BY-SA-4.0` | JavaScript | 34.6k | The OWASP Cheat Sheet Series was created to provide a concise collection of high value information on ... |
| [OWASP/Top10](https://github.com/OWASP/Top10) | `CC-BY-SA-4.0` | HTML | 6.8k | Official OWASP Top 10 Document Repository |
| [semgrep/semgrep](https://github.com/semgrep/semgrep) | `LGPL-2.1` | C | 18.4k | Lightweight static analysis for many languages. Find bug variants with patterns that look like source ... |
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | `Apache-2.0` | Go | 41.3k | Find vulnerabilities, misconfigurations, secrets, SBOM in containers, Kubernetes, code repositories, c... |
| [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) | `MIT` | Go | 32.0k | **Vendored** at [`configs/gitleaks-default/`](./configs/gitleaks-default/) - Find secrets with Gitleaks 🔑 |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
