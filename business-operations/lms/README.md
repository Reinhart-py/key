# Learning Management Systems (LMS)

> **Domain**: Business Operations · **Path**: `business-operations/lms/` · **Tags**: `lms`, `education`, `courses`, `moodle`, `canvas`, `openedx`, `frappe-lms`

Course platforms (Moodle, Canvas LMS, Open edX, Frappe Learning) and a reusable LMS enrollment & progress schema.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`schemas/lms-core.sql`](./schemas/lms-core.sql) - Courses, Modules, Lessons, Enrollments, and Progress schema

## When to Use What

| Platform | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **Frappe Learning** | Python / Frappe / Vue | AGPL-3.0 | Clean creator/cohort alternative to Teachable & Thinkific |
| **Moodle** | PHP | GPL-3.0 | Universities, schools, SCORM compliance |
| **Canvas LMS / Open edX** | Rails / Django | AGPL-3.0 | Large-scale institutional & MOOC deployments |

## How It Works (Architecture)

```mermaid
erDiagram
  LMS_COURSES ||--o{ LMS_MODULES : contains
  LMS_MODULES ||--o{ LMS_LESSONS : contains
  LMS_COURSES ||--o{ LMS_ENROLLMENTS : registers
  LMS_ENROLLMENTS ||--o{ LMS_LESSON_PROGRESS : tracks
```

## Dependencies & Prerequisites

- PostgreSQL 15+ (for `schemas/lms-core.sql`)

## Setup & Quickstart

```bash
psql "$DATABASE_URL" -f business-operations/lms/schemas/lms-core.sql
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [moodle/moodle](https://github.com/moodle/moodle) | `GPL-3.0` | PHP | 7.7k | Moodle - the world's open source learning platform |
| [instructure/canvas-lms](https://github.com/instructure/canvas-lms) | `AGPL-3.0` | Ruby | 6.9k | The open LMS by Instructure, Inc. |
| [frappe/lms](https://github.com/frappe/lms) | `AGPL-3.0` | Python | 3.5k | Easy to Use, 100% Open Source Learning Management System |
| [openedx/edx-platform](https://github.com/openedx/openedx-platform) | `AGPL-3.0` | Python | 8.3k | The Open edX LMS & Studio, powering education sites around the world! |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
