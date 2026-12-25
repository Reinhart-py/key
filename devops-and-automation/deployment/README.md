# Deployment, Containers, CI/CD & Reverse Proxies

> **Domain**: DevOps & Automation · **Path**: `devops-and-automation/deployment/` · **Tags**: `docker`, `kubernetes`, `caddy`, `traefik`, `nginx`, `github-actions`, `coolify`, `dokploy`, `sops`

Production Dockerfiles, Caddyfile, GitHub Actions starter workflows, self-hosted PaaS (Coolify, Dokploy), reverse proxies, and secrets management.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`workflows/github-starter-workflows/`](./workflows/github-starter-workflows/) - Official GitHub Actions CI, Deployment & Code-Scanning workflows (`MIT`)
- [`configs/Caddyfile`](./configs/Caddyfile) - Production Caddy reverse proxy with automatic HTTPS & security headers
- [`configs/Dockerfile.node-multistage`](./configs/Dockerfile.node-multistage) - Non-root multi-stage Node.js 22 production Dockerfile
- [`configs/Dockerfile.python-multistage`](./configs/Dockerfile.python-multistage) - Non-root multi-stage Python 3.12 production Dockerfile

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
| [veggiemonk/awesome-docker](https://github.com/veggiemonk/awesome-docker) | `Apache-2.0` | - | 37.4k | :whale: A curated list of Docker resources and projects |
| [moby/moby](https://github.com/moby/moby) | `Apache-2.0` | Go | 72.4k | The Moby Project - a collaborative project for the container ecosystem to assemble container-based sys... |
| [docker/compose](https://github.com/docker/compose) | `Apache-2.0` | Go | 39.4k | Define and run multi-container applications with Docker |
| [containers/podman](https://github.com/podman-container-tools/podman) | `Apache-2.0` | Go | 33.6k | Podman: A tool for managing OCI containers and pods. |
| [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) | `Apache-2.0` | Go | 127.9k | Production-Grade Container Scheduling and Management |
| [k3s-io/k3s](https://github.com/k3s-io/k3s) | `Apache-2.0` | Go | 34.8k | Lightweight Kubernetes |
| [hashicorp/nomad](https://github.com/hashicorp/nomad) | `BSL-1.1` | Go | 17.2k | Nomad is an easy-to-use, flexible, and performant workload orchestrator that can deploy a mix of micro... |
| [coollabsio/coolify](https://github.com/coollabsio/coolify) | `Apache-2.0` | PHP | 68.5k | An open-source, self-hostable PaaS alternative to Vercel, Heroku & Netlify that lets you easily deploy... |
| [Dokploy/dokploy](https://github.com/Dokploy/dokploy) | `Apache-2.0 / EE License` | TypeScript | 39.2k | Open Source Alternative to Vercel, Netlify and Heroku. |
| [caprover/caprover](https://github.com/caprover/caprover) | `Apache-2.0` | TypeScript | 15.2k | Scalable PaaS (automated Docker+nginx) - aka Heroku on Steroids |
| [actions/starter-workflows](https://github.com/actions/starter-workflows) | `MIT` | TypeScript | 12.4k | **Vendored** at [`workflows/github-starter-workflows/`](./workflows/github-starter-workflows/) - Accelerating new GitHub Actions workflows |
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
<!-- collection:start -->
## Collected Resources

36 resources from the source collection, 30 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Self-hosted deployment platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [coollabsio/coolify](https://github.com/coollabsio/coolify) | Dashboard that deploys Dockerfile, Nixpacks and Compose apps over SSH. It has a catalog of more than 280 one-click services. | `Apache-2.0` | 68.6k | [`vendored/coolify`](vendored/coolify/) | **In this repo** |
| [Dokploy/dokploy](https://github.com/Dokploy/dokploy) | Compose-first PaaS with Docker Swarm multi-node, Traefik and S3 backups. | `Apache-2.0` | 39.2k | [`vendored/dokploy`](vendored/dokploy/) | **In this repo** |
| [caprover/caprover](https://github.com/caprover/caprover) | Swarm-based PaaS with an app store of more than 100 services. Running since 2017. | `Apache-2.0` | 15.2k | [`vendored/caprover`](vendored/caprover/) | **In this repo** |
| [dokku/dokku](https://github.com/dokku/dokku) | Heroku-style git push with buildpacks on a single host, CLI-only. | `MIT` | 32.3k | [`vendored/dokku`](vendored/dokku/) | **In this repo** |
| [basecamp/kamal](https://github.com/basecamp/kamal) | Deploys from your own machine with no control plane on the server. | `MIT` | 14.8k | [`vendored/kamal`](vendored/kamal/) | **In this repo** |
| [portainer/portainer](https://github.com/portainer/portainer) | Docker and Kubernetes management UI. | `Zlib` | 39.1k | [`vendored/portainer`](vendored/portainer/) | **In this repo** |
| [gitlab-org/gitlab-foss](https://gitlab.com/gitlab-org/gitlab-foss) | Full DevOps suite with SCM, CI, registry and security scanning. | `MIT` | 7.2k | [`vendored/gitlab-foss`](vendored/gitlab-foss/) | **In this repo**; listed as `gitlab-org/gitlab` |
| [go-gitea/gitea](https://github.com/go-gitea/gitea) | Lightweight Git hosting with Actions CI. | `MIT` | 59.8k | [`vendored/gitea`](vendored/gitea/) | **In this repo** |
| [easypanel.io](https://easypanel.io/) | Polished commercial PaaS UI. | - | - | - | Hosted service or external site |

### Containers, Kubernetes and IaC

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [moby/moby](https://github.com/moby/moby) | Docker Engine. | `Apache-2.0` | 72.5k | [`vendored/moby`](vendored/moby/) | **In this repo** |
| [docker/compose](https://github.com/docker/compose) | Multi-container definitions. | `Apache-2.0` | 39.4k | [`vendored/compose`](vendored/compose/) | **In this repo** |
| [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) | Container orchestration. | `Apache-2.0` | 127.8k | [`vendored/kubernetes`](vendored/kubernetes/) | **In this repo** |
| [k3s-io/k3s](https://github.com/k3s-io/k3s) | Lightweight Kubernetes for small servers. | `Apache-2.0` | 34.8k | [`vendored/k3s`](vendored/k3s/) | **In this repo** |
| [helm/helm](https://github.com/helm/helm) | Kubernetes package manager and charts. | `Apache-2.0` | 30.8k | [`vendored/helm`](vendored/helm/) | **In this repo** |
| [argoproj/argo-cd](https://github.com/argoproj/argo-cd) | GitOps continuous delivery. | `Apache-2.0` | 24.9k | [`vendored/argo-cd`](vendored/argo-cd/) | **In this repo** |
| [fluxcd/flux2](https://github.com/fluxcd/flux2) | GitOps toolkit. | `Apache-2.0` | 8.9k | [`vendored/flux2`](vendored/flux2/) | **In this repo** |
| [argoproj/argo-rollouts](https://github.com/argoproj/argo-rollouts) | Blue-green and canary deployments. | `Apache-2.0` | 3.7k | [`vendored/argo-rollouts`](vendored/argo-rollouts/) | **In this repo** |
| [opentofu/opentofu](https://github.com/opentofu/opentofu) | Open Terraform fork under the Linux Foundation. | `MPL-2.0` | 31.3k | - | Link only (licence) |
| [hashicorp/terraform](https://github.com/hashicorp/terraform) | Infrastructure as code. | `BUSL-1.1` | 50.6k | - | Link only (licence) |
| [terraform-aws-modules](https://github.com/terraform-aws-modules) | Widely used AWS module collection. | - | - | - | Hosted service or external site |
| [ansible/ansible](https://github.com/ansible/ansible) | Agentless configuration automation. | `GPL-3.0` | 72.0k | - | Link only (licence) |
| [pulumi/pulumi](https://github.com/pulumi/pulumi) | Infrastructure as code in general-purpose languages. | `Apache-2.0` | 26.1k | [`vendored/pulumi`](vendored/pulumi/) | **In this repo** |
| [crossplane/crossplane](https://github.com/crossplane/crossplane) | Kubernetes-native cloud control plane. | `Apache-2.0` | 12.3k | [`vendored/crossplane`](vendored/crossplane/) | **In this repo** |

### CI/CD

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [actions/runner](https://github.com/actions/runner) | Self-hosted GitHub Actions runner. | `MIT` | 6.5k | [`vendored/runner`](vendored/runner/) | **In this repo** |
| [nektos/act](https://github.com/nektos/act) | Runs GitHub Actions locally. | `MIT` | 73.0k | [`vendored/act`](vendored/act/) | **In this repo** |
| [jenkinsci/jenkins](https://github.com/jenkinsci/jenkins) | Extensible CI server with a large plugin ecosystem. | `MIT` | 26.9k | [`vendored/jenkins`](vendored/jenkins/) | **In this repo** |
| [harness/harness](https://github.com/harness/harness) | Open-source successor to Drone CI, with code hosting. | `Apache-2.0` | 39.2k | [`vendored/harness`](vendored/harness/) | **In this repo** |
| [woodpecker-ci/woodpecker](https://github.com/woodpecker-ci/woodpecker) | Community fork of Drone. | `Apache-2.0` | 8.5k | [`vendored/woodpecker`](vendored/woodpecker/) | **In this repo** |
| [buildkite/agent](https://github.com/buildkite/agent) | Self-hosted agent for the Buildkite SaaS pipeline. | `MIT` | 1.1k | [`vendored/agent`](vendored/agent/) | **In this repo** |
| [dagger/dagger](https://github.com/dagger/dagger) | Portable, containerized pipelines. | `Apache-2.0` | 16.8k | [`vendored/dagger`](vendored/dagger/) | **In this repo** |

### Proxy, TLS and edge

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [traefik/traefik](https://github.com/traefik/traefik) | Dynamic reverse proxy with automatic Let's Encrypt. Dokploy uses it. | `MIT` | 66.2k | [`vendored/traefik`](vendored/traefik/) | **In this repo** |
| [caddyserver/caddy](https://github.com/caddyserver/caddy) | Automatic HTTPS and simple config. | `Apache-2.0` | 80.4k | [`vendored/caddy`](vendored/caddy/) | **In this repo** |
| [nginx/nginx](https://github.com/nginx/nginx) | Reverse proxy and web server. | `BSD-2-Clause` | 34.6k | [`vendored/nginx`](vendored/nginx/) | **In this repo** |
| [NginxProxyManager/nginx-proxy-manager](https://github.com/NginxProxyManager/nginx-proxy-manager) | Web UI for proxy hosts and certificates. | `MIT` | 35.1k | [`vendored/nginx-proxy-manager`](vendored/nginx-proxy-manager/) | **In this repo** |
| [cloudflare/cloudflared](https://github.com/cloudflare/cloudflared) | Cloudflare Tunnel client. | `Apache-2.0` | 17.1k | [`vendored/cloudflared`](vendored/cloudflared/) | **In this repo** |
| [acmesh-official/acme.sh](https://github.com/acmesh-official/acme.sh) | ACME certificate client with DNS plugins. | `GPL-3.0` | 48.1k | - | Link only (licence) |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
