# Project & Agile Task Management

> **Domain**: Business Operations · **Path**: `business-operations/project-management/` · **Tags**: `project-management`, `openproject`, `plane`, `agile`, `gantt`, `sprints`, `issues`

Agile issue trackers, roadmaps, sprints, and Gantt planning systems (OpenProject, Plane) plus a core PM PostgreSQL schema.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`schemas/pm-core.sql`](./schemas/pm-core.sql) - Projects, Sprints, Issues, and Time Logs PostgreSQL schema

## When to Use What

| System | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **Plane** | Django, React, PostgreSQL | AGPL-3.0 | Modern Linear/Jira alternative with cycles & modules |
| **OpenProject** | Ruby on Rails, Angular | GPL-3.0 | Enterprise agile, Gantt charts, time tracking, budgeting |

## How It Works (Architecture)

```mermaid
erDiagram
  PM_PROJECTS ||--o{ PM_SPRINTS : schedules
  PM_PROJECTS ||--o{ PM_ISSUES : tracks
  PM_ISSUES ||--o{ PM_TIME_LOGS : records
```

## Dependencies & Prerequisites

- PostgreSQL 15+ (for `schemas/pm-core.sql`) or Docker (for Plane / OpenProject)

## Setup & Quickstart

```bash
psql "$DATABASE_URL" -f business-operations/project-management/schemas/pm-core.sql
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [opf/openproject](https://github.com/opf/openproject) | `GPL-3.0` | Ruby | 18.5k | OpenProject is the leading open source project management software for product, project and portfolio ... |
| [makeplane/plane](https://github.com/makeplane/plane) | `AGPL-3.0` | TypeScript | 64.5k | 🔥🔥🔥 Open-source Jira, Linear, Monday, and ClickUp alternative. Plane is a modern project management pl... |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
