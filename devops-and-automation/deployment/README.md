# Deployment, Containers, CI/CD & Reverse Proxies

> **Domain**: DevOps & Automation · **Path**: `devops-and-automation/deployment/` · **Tags**: `docker`, `kubernetes`, `caddy`, `traefik`, `nginx`, `github-actions`, `coolify`, `dokploy`, `sops`

Production Dockerfiles, Caddyfile, GitHub Actions starter workflows, self-hosted PaaS (Coolify, Dokploy), reverse proxies, and secrets management.

## What This Category Contains

- [`workflows/github-starter-workflows/`](./workflows/github-starter-workflows/) — Official GitHub Actions CI, Deployment & Code-Scanning workflows (`MIT`)
- [`configs/Caddyfile`](./configs/Caddyfile) — Production Caddy reverse proxy with automatic HTTPS & security headers
- [`configs/Dockerfile.node-multistage`](./configs/Dockerfile.node-multistage) — Non-root multi-stage Node.js 22 production Dockerfile
- [`configs/Dockerfile.python-multistage`](./configs/Dockerfile.python-multistage) — Non-root multi-stage Python 3.12 production Dockerfile

## When to Use What

| Scale / Need | Recommended Choice | Why |
| :--- | :--- | :--- |
| **Single VPS / Self-Hosted PaaS** | `Coolify` or `Dokploy` + `Caddy`/`Traefik` | Heroku-like git push deployments on your own VPS |
| **Multi-node Orchestration** | `K3s` or `Kubernetes` + `Argo CD` | Declarative GitOps & autoscaling |
| **CI/CD Pipelines** | `GitHub Actions` | Vendored official starter workflows ready to copy |
| **Secrets Management** | `SOPS` (git-encrypted) or `Infisical` / `Vault` | Never commit plaintext `.env` secrets |

## How It Works (Architecture)

```mermaid
flowchart LR
  Git["Git Push"] --> GHA["GitHub Actions CI/CD"]
  GHA --> Reg["Container Registry"]
  Reg --> PaaS["Coolify / Dokploy / K3s"]
  Internet["HTTPS Traffic"] --> Proxy["Caddy / Traefik / Nginx"] --> PaaS
```

## Dependencies & Prerequisites

- Docker 24+ / Docker Compose v2

## Setup & Quickstart

```bash
# Browse vendored GitHub Actions CI/CD workflows
ls devops-and-automation/deployment/workflows/github-starter-workflows/ci
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [veggiemonk/awesome-docker](https://github.com/veggiemonk/awesome-docker) | `Apache-2.0` | — | 37.4k | :whale: A curated list of Docker resources and projects |
| [moby/moby](https://github.com/moby/moby) | `Apache-2.0` | Go | 72.4k | The Moby Project - a collaborative project for the container ecosystem to assemble container-based sys... |
| [docker/compose](https://github.com/docker/compose) | `Apache-2.0` | Go | 39.4k | Define and run multi-container applications with Docker |
| [containers/podman](https://github.com/podman-container-tools/podman) | `Apache-2.0` | Go | 33.6k | Podman: A tool for managing OCI containers and pods. |
| [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) | `Apache-2.0` | Go | 127.9k | Production-Grade Container Scheduling and Management |
| [k3s-io/k3s](https://github.com/k3s-io/k3s) | `Apache-2.0` | Go | 34.8k | Lightweight Kubernetes |
| [hashicorp/nomad](https://github.com/hashicorp/nomad) | `BSL-1.1` | Go | 17.2k | Nomad is an easy-to-use, flexible, and performant workload orchestrator that can deploy a mix of micro... |
| [coollabsio/coolify](https://github.com/coollabsio/coolify) | `Apache-2.0` | PHP | 68.5k | An open-source, self-hostable PaaS alternative to Vercel, Heroku & Netlify that lets you easily deploy... |
| [Dokploy/dokploy](https://github.com/Dokploy/dokploy) | `Apache-2.0 / EE License` | TypeScript | 39.2k | Open Source Alternative to Vercel, Netlify and Heroku. |
| [caprover/caprover](https://github.com/caprover/caprover) | `Apache-2.0` | TypeScript | 15.2k | Scalable PaaS (automated Docker+nginx) - aka Heroku on Steroids |
| [actions/starter-workflows](https://github.com/actions/starter-workflows) | `MIT` | TypeScript | 12.4k | **Vendored** at [`workflows/github-starter-workflows/`](./workflows/github-starter-workflows/) — Accelerating new GitHub Actions workflows |
| [gitlabhq/gitlabhq](https://github.com/gitlabhq/gitlabhq) | `MIT / EE License` | Ruby | 24.5k | GitLab CE Mirror \| Please open new issues in our issue tracker on GitLab.com |
| [jenkinsci/jenkins](https://github.com/jenkinsci/jenkins) | `MIT` | Java | 26.9k | Jenkins automation server |
| [argoproj/argo-cd](https://github.com/argoproj/argo-cd) | `Apache-2.0` | Go | 24.9k | Declarative Continuous Deployment for Kubernetes |
| [drone/drone](https://github.com/harness/harness) | `Apache-2.0` | Go | 39.1k | Harness Open Source is an end-to-end developer platform with Source Control Management, CI/CD Pipeline... |
| [nginx/nginx](https://github.com/nginx/nginx) | `BSD-2-Clause` | C | 34.6k | The official NGINX Open Source repository. |
| [caddyserver/caddy](https://github.com/caddyserver/caddy) | `Apache-2.0` | Go | 80.3k | Fast and extensible multi-platform HTTP/1-2-3 web server with automatic HTTPS |
| [traefik/traefik](https://github.com/traefik/traefik) | `MIT` | Go | 66.1k | The Cloud Native Application Proxy |
| [portainer/portainer](https://github.com/portainer/portainer) | `Zlib` | TypeScript | 39.0k | Making Docker and Kubernetes management easy. |
| [ansible/ansible](https://github.com/ansible/ansible) | `GPL-3.0` | Python | 71.9k | Ansible is a radically simple IT automation platform that makes your applications and systems easier t... |
| [hashicorp/terraform](https://github.com/hashicorp/terraform) | `BSL-1.1` | Go | 50.6k | Terraform enables you to safely and predictably create, change, and improve infrastructure. It is a so... |
| [hashicorp/vault](https://github.com/hashicorp/vault) | `BSL-1.1` | Go | 36.7k | A tool for secrets management, encryption as a service, and privileged access management |
| [Infisical/infisical](https://github.com/Infisical/infisical) | `MIT / EE License` | TypeScript | 34.4k | Infisical is the open-source platform for securing secrets, certificates, access, and AI Agents. |
| [getsops/sops](https://github.com/getsops/sops) | `MPL-2.0` | Go | 24.1k | Simple and flexible tool for managing secrets |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
