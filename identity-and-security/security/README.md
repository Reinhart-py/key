# Application & Supply-Chain Security

> **Domain**: Identity & Security · **Path**: `identity-and-security/security/` · **Tags**: `security`, `owasp`, `gitleaks`, `trivy`, `semgrep`, `sast`, `secrets-scanning`

OWASP references, secret scanning (`gitleaks`), container/dependency vulnerability scanning (`trivy`), and SAST (`semgrep`).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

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
<!-- collection:start -->
## Collected Resources

22 resources from the source collection, 15 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Rate limiting and bot protection

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [express-rate-limit/express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) | Rate limiting middleware for Express with stores, headers, and custom keys. | `MIT` | 3.3k | [`vendored/express-rate-limit`](vendored/express-rate-limit/) | **In this repo** |
| [mCaptcha/mCaptcha](https://github.com/mCaptcha/mCaptcha) | Proof-of-work CAPTCHA and bot protection without third-party tracking. | `AGPL-3.0` | 2.5k | - | Link only (licence) |

### Secrets management and encryption

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [hashicorp/vault](https://github.com/hashicorp/vault) | Secrets management, dynamic credentials, encryption as a service, PKI, and audit logging. | `BUSL-1.1` | 36.7k | - | Link only (licence) |
| [openbao/openbao](https://github.com/openbao/openbao) | Open-source fork of Vault under a permissive license. | `MPL-2.0` | 9.8k | - | Link only (licence) |
| [Infisical/infisical](https://github.com/Infisical/infisical) | Secrets, certificates, privileged access, rotation, and leak prevention with a strong UI. | `MIT` | 34.5k | [`vendored/infisical`](vendored/infisical/) | **In this repo** |
| [getsops/sops](https://github.com/getsops/sops) | Encrypts secrets in Git using KMS, age, or PGP. | `MPL-2.0` | 24.1k | - | Link only (licence) |
| [bitnami/sealed-secrets](https://github.com/bitnami/sealed-secrets) | Encrypts Kubernetes Secrets so they can be committed safely. | `Apache-2.0` | 9.4k | [`vendored/sealed-secrets`](vendored/sealed-secrets/) | **In this repo**; listed as `bitnami-labs/sealed-secrets` |
| [external-secrets/external-secrets](https://github.com/external-secrets/external-secrets) | Syncs secrets from Vault, AWS, GCP, Azure, and other providers into Kubernetes. | `Apache-2.0` | 7.0k | [`vendored/external-secrets`](vendored/external-secrets/) | **In this repo** |
| [FiloSottile/age](https://github.com/FiloSottile/age) | Modern file encryption with small keys and simple tooling. | `BSD-3-Clause` | 25.1k | [`vendored/age`](vendored/age/) | **In this repo** |
| [tink-crypto/tink](https://github.com/tink-crypto/tink) | Cryptographic library with misuse-resistant APIs for AEAD, signatures, and key management. | `Apache-2.0` | 13.5k | [`vendored/tink`](vendored/tink/) | **In this repo**; archived upstream |
| [jedisct1/libsodium](https://github.com/jedisct1/libsodium) | Audited cryptographic primitives for encryption, signatures, and password hashing. | `ISC` | 14.1k | [`vendored/libsodium`](vendored/libsodium/) | **In this repo** |
| [smallstep/certificates](https://github.com/smallstep/certificates) | Private PKI, certificate issuance, ACME, and short-lived certificates. | `Apache-2.0` | 9.2k | [`vendored/certificates`](vendored/certificates/) | **In this repo** |

### Vulnerability scanning and application security

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [semgrep/semgrep](https://github.com/semgrep/semgrep) | Lightweight static analysis with custom rules, secrets detection, and supply-chain scanning. | `LGPL-2.1` | 18.5k | - | Link only (licence) |
| [github/codeql](https://github.com/github/codeql) | Semantic code analysis for security vulnerabilities across major languages. | `MIT` | 10.6k | [`vendored/codeql`](vendored/codeql/) | **In this repo** |
| [zaproxy/zaproxy](https://github.com/zaproxy/zaproxy) | OWASP ZAP dynamic application security testing proxy and scanner. | `Apache-2.0` | 16.6k | [`vendored/zaproxy`](vendored/zaproxy/) | **In this repo** |
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | Scans containers, filesystems, repositories, IaC, and SBOMs for vulnerabilities and secrets. | `Apache-2.0` | 41.4k | [`vendored/trivy`](vendored/trivy/) | **In this repo** |
| [anchore/grype](https://github.com/anchore/grype) | Vulnerability scanning for container images and filesystems. | `Apache-2.0` | 13.5k | [`vendored/grype`](vendored/grype/) | **In this repo** |
| [renovatebot/renovate](https://github.com/renovatebot/renovate) | Automated dependency updates across many package managers and platforms. | `AGPL-3.0` | 23.6k | - | Link only (licence) |
| [dependency-check/DependencyCheck](https://github.com/dependency-check/DependencyCheck) | OWASP dependency vulnerability scanning with CPE matching. | `Apache-2.0` | 7.8k | [`vendored/DependencyCheck`](vendored/DependencyCheck/) | **In this repo** |
| [falcosecurity/falco](https://github.com/falcosecurity/falco) | Runtime security monitoring for containers and Kubernetes using syscall rules. | `Apache-2.0` | 9.7k | [`vendored/falco`](vendored/falco/) | **In this repo** |
| [crowdsecurity/crowdsec](https://github.com/crowdsecurity/crowdsec) | Collaborative intrusion detection, log parsing, and IP remediation. | `MIT` | 16.3k | [`vendored/crowdsec`](vendored/crowdsec/) | **In this repo** |
| [wazuh/wazuh](https://github.com/wazuh/wazuh) | SIEM and XDR with log analysis, file integrity monitoring, vulnerability detection, and compliance. | `GPL-2.0 (mixed)` | 18.4k | - | Link only (licence) |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
