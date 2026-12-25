# Monitoring, Incidents & Backups

> **Domain**: DevOps & Automation · **Path**: `devops-and-automation/monitoring/` · **Tags**: `metrics`, `logs`, `tracing`, `uptime`, `backup`

Metrics, logs, traces, alerting, uptime and backups.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| Metrics and alerts | [prometheus/prometheus](https://github.com/prometheus/prometheus) ([local](vendored/prometheus/)) | De facto standard |
| Vendor-neutral collection | [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) ([local](vendored/opentelemetry-collector/)) | One pipeline |
| Logs, traces and metrics together | [SigNoz/signoz](https://github.com/SigNoz/signoz) ([local](vendored/signoz/)) | OpenTelemetry-native |
| Uptime checks | [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma) ([local](vendored/uptime-kuma/)) | Simple to host |
| Encrypted backups | [restic/restic](https://github.com/restic/restic) ([local](vendored/restic/)) | Deduplicated |

## How It Works

```mermaid
graph LR
  App --> OTel[OTel Collector]
  OTel --> Metrics[(Prometheus)]
  OTel --> Traces[(Jaeger / SigNoz)]
  Metrics --> AM[Alertmanager] --> OnCall
```

## Dependencies & Prerequisites

- Test your restores as well as your backups
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls devops-and-automation/monitoring/vendored
cat devops-and-automation/monitoring/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

14 resources from the source collection, 9 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Secrets management and encryption

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [Infisical/infisical](https://github.com/Infisical/infisical) | Secrets, certificates, privileged access, rotation, and leak prevention with a strong UI. | `MIT` | 34.5k | [`vendored/infisical`](../../identity-and-security/security/vendored/infisical/) | **In this repo** |

### Monitoring, logs, tracing and errors

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [prometheus/prometheus](https://github.com/prometheus/prometheus) | Metrics and alerting. | `Apache-2.0` | 68.4k | [`vendored/prometheus`](vendored/prometheus/) | **In this repo** |
| [grafana/grafana](https://github.com/grafana/grafana) | Dashboards. | `AGPL-3.0` | 78.6k | - | Link only (licence) |
| [grafana/loki](https://github.com/grafana/loki) | Log aggregation. | `AGPL-3.0` | 29.7k | - | Link only (licence) |
| [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | Vendor-neutral telemetry pipeline. | `Apache-2.0` | 7.9k | [`vendored/opentelemetry-collector`](vendored/opentelemetry-collector/) | **In this repo** |
| [jaegertracing/jaeger](https://github.com/jaegertracing/jaeger) | Distributed tracing. | `Apache-2.0` | 23.6k | [`vendored/jaeger`](vendored/jaeger/) | **In this repo** |
| [SigNoz/signoz](https://github.com/SigNoz/signoz) | OpenTelemetry-native logs, traces and metrics on ClickHouse. | `MIT` | 32.9k | [`vendored/signoz`](vendored/signoz/) | **In this repo** |
| [getsentry/sentry](https://github.com/getsentry/sentry) | Error and performance tracking. | `FSL-1.1` | 46.0k | - | Link only (licence) |
| [glitchtip/glitchtip-backend](https://gitlab.com/glitchtip/glitchtip-backend) | Sentry-compatible error tracking, lighter to host. | `MIT` | 373 | [`vendored/glitchtip-backend`](vendored/glitchtip-backend/) | **In this repo** |
| [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma) | Uptime and health-check monitoring with alerts. | `MIT` | 95.9k | [`vendored/uptime-kuma`](vendored/uptime-kuma/) | **In this repo** |
| [netdata/netdata](https://github.com/netdata/netdata) | Per-second host and resource monitoring. | `GPL-3.0` | 82.0k | - | Link only (licence) |

### Incidents, backups and secrets

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [prometheus/alertmanager](https://github.com/prometheus/alertmanager) | Alert routing and deduplication. | `Apache-2.0` | 8.8k | [`vendored/alertmanager`](vendored/alertmanager/) | **In this repo** |
| [grafana-cold-storage/oncall](https://github.com/grafana-cold-storage/oncall) | On-call scheduling and incident escalation. | `AGPL-3.0` | 3.9k | - | Link only (licence); archived upstream; listed as `grafana/oncall` |
| [restic/restic](https://github.com/restic/restic) | Encrypted, deduplicated backups to S3 and other backends. | `BSD-2-Clause` | 38.2k | [`vendored/restic`](vendored/restic/) | **In this repo** |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
