# Code Quality & Review

> **Domain**: DevOps & Automation · **Path**: `devops-and-automation/code-quality/` · **Tags**: `lint`, `format`, `static-analysis`, `code-review`

Linters, formatters, static analysis and AI code review.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| One fast JS/TS tool | [biomejs/biome](https://github.com/biomejs/biome) ([local](vendored/biome/)) | Lint and format |
| Rule ecosystem for JS | [eslint/eslint](https://github.com/eslint/eslint) ([local](vendored/eslint/)) | Most plugins |
| Python | [astral-sh/ruff](https://github.com/astral-sh/ruff) ([local](vendored/ruff/)) | Lint and format |
| PHP | [phpstan/phpstan](https://github.com/phpstan/phpstan) ([local](vendored/phpstan/)) | Static analysis |
| AI review with your own key | [The-PR-Agent/pr-agent](https://github.com/The-PR-Agent/pr-agent) ([local](vendored/pr-agent/)) | Works across Git hosts |

## How It Works

```mermaid
graph LR
  Commit --> Format --> Lint --> Types --> Tests --> AIReview[AI review] --> Human[Human review]
```

## Dependencies & Prerequisites

- Run the same versions locally and in CI
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls devops-and-automation/code-quality/vendored
cat devops-and-automation/code-quality/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

15 resources from the source collection, 7 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Vulnerability scanning and application security

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [semgrep/semgrep](https://github.com/semgrep/semgrep) | Lightweight static analysis with custom rules, secrets detection, and supply-chain scanning. | `LGPL-2.1` | 18.5k | - | Link only (licence) |
| [renovatebot/renovate](https://github.com/renovatebot/renovate) | Automated dependency updates across many package managers and platforms. | `AGPL-3.0` | 23.6k | - | Link only (licence) |

### Monitoring, logs, tracing and errors

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [getsentry/sentry](https://github.com/getsentry/sentry) | Error and performance tracking. | `FSL-1.1` | 46.0k | - | Link only (licence) |

### Linters, formatters and static analysis

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [eslint/eslint](https://github.com/eslint/eslint) | Pluggable JavaScript linter. | `MIT` | 27.8k | [`vendored/eslint`](vendored/eslint/) | **In this repo** |
| [biomejs/biome](https://github.com/biomejs/biome) | Fast combined linter and formatter. | `Apache-2.0` | 26.5k | [`vendored/biome`](vendored/biome/) | **In this repo** |
| [prettier/prettier](https://github.com/prettier/prettier) | Opinionated formatter. | `MIT` | 52.9k | [`vendored/prettier`](vendored/prettier/) | **In this repo** |
| [astral-sh/ruff](https://github.com/astral-sh/ruff) | Fast Python linter and formatter. | `MIT` | 52.1k | [`vendored/ruff`](vendored/ruff/) | **In this repo** |
| [phpstan/phpstan](https://github.com/phpstan/phpstan) | PHP static analysis. | `MIT` | 14.2k | [`vendored/phpstan`](vendored/phpstan/) | **In this repo** |
| [vimeo/psalm](https://github.com/vimeo/psalm) | PHP static analysis with taint tracking. | `MIT` | 6.0k | [`vendored/psalm`](vendored/psalm/) | **In this repo** |
| [SonarSource/sonarqube](https://github.com/SonarSource/sonarqube) | Code-quality platform with quality gates. | `LGPL-3.0` | 11.3k | - | Link only (licence) |
| [codecov/umbrella](https://github.com/codecov/umbrella) | Coverage dashboards (SaaS-first). | `Not permissive (see upstream)` | 9 | - | Link only (licence); listed as `codecov/codecov` |

### AI code review

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [The-PR-Agent/pr-agent](https://github.com/The-PR-Agent/pr-agent) | /review, /describe and /improve commands. | `MIT` | 17.3k | [`vendored/pr-agent`](vendored/pr-agent/) | **In this repo**; listed as `qodo-ai/pr-agent` |
| [kodustech/kodus-ai](https://github.com/kodustech/kodus-ai) | Self-hosted reviewer with plain-language rules and checks against .cursorrules and CLAUDE.md. | `AGPL-3.0 + Enterprise` | 1.8k | - | Link only (licence) |
| [Robin](https://www.robinreview.dev/) | Open-source, bring-your-own-key reviewer that can point at a self-hosted model endpoint. | - | - | - | Hosted service or external site |

### Debugging, profiling and dependency hygiene

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [aboutcode-org/scancode-toolkit](https://github.com/aboutcode-org/scancode-toolkit) | License auditing and provenance detection. | `Apache-2.0 + CC-BY-4.0 (mixed)` | 2.7k | - | Link only (licence) |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
