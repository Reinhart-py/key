# Admin Dashboards & Back-Office Templates

> **Domain**: Frontend & Mobile · **Path**: `frontend-and-mobile/admin-dashboards/` · **Tags**: `admin-dashboard`, `tabler`, `coreui`, `adminlte`, `ant-design-pro`, `react`

Production-ready admin templates (CoreUI React vendored, Tabler, AdminLTE, Ant Design Pro) and dashboard index.

## What This Category Contains

- [`examples/coreui-react-admin/`](./examples/coreui-react-admin/) - Complete CoreUI Free React Admin Dashboard template (`MIT`)
- [`examples/shadcn-dashboard/`](./examples/shadcn-dashboard/) - shadcn/ui React (Vite) & Next.js admin dashboard (`MIT`)
- [`examples/tremor-dashboard/`](./examples/tremor-dashboard/) - Tremor Next.js OSS SaaS analytics dashboard (`Apache-2.0`)
- [`examples/flowbite-admin-dashboard/`](./examples/flowbite-admin-dashboard/) - Flowbite Tailwind 15-page admin dashboard (`MIT`)
- [`examples/saas-dashboard-template/`](./examples/saas-dashboard-template/) - React 19 + Express 5 SaaS Dashboard with Orgs & RBAC (`MIT`)
- [`examples/providentia-dashboard/`](./examples/providentia-dashboard/) - Providentia Angular 22 + Tailwind 4 + ECharts dashboard (`MIT`)
- [`examples/adminkit/`](./examples/adminkit/) - AdminKit Bootstrap 5 dashboard source (`MIT`)
- [`examples/gentelella/`](./examples/gentelella/) - Gentelella v4 Vanilla JS + SCSS + Vite dashboard (`MIT`)

## When to Use What

| Template | Stack | License | Best For |
| :--- | :--- | :--- | :--- |
| **CoreUI React** | React + Bootstrap/CoreUI | MIT | Ready-to-run React admin portal (vendored locally) |
| **Tabler** | HTML / Bootstrap 5 | MIT | Clean, lightweight responsive admin UI |
| **AdminLTE** | HTML / Bootstrap | MIT | Classic PHP/Laravel/Rails admin panels |
| **Ant Design Pro** | React / TypeScript | MIT | Enterprise B2B data-dense internal tools |

## How It Works (Architecture)

```mermaid
flowchart LR
  Layout["Sidebar + Header Shell"] --> Views["Analytics / Tables / Forms / Settings"]
  Views --> API["Admin REST / GraphQL API + RBAC"]
```

## Dependencies & Prerequisites

- Node.js 20+ (for CoreUI React)

## Setup & Quickstart

```bash
cd frontend-and-mobile/admin-dashboards/examples/coreui-react-admin
npm install && npm start
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [adamculpepper/awesome-dashboards](https://github.com/adamculpepper/awesome-dashboards) | `CC0-1.0` | - | 4 | A list of dashboard products and projects: personal dashboards, start pages, new tab extensions, self-... |
| [tabler/tabler](https://github.com/tabler/tabler) | `MIT` | TypeScript | 42.3k | Free and open source admin dashboard UI kit built on Bootstrap: 100+ pages, 7000+ icons, dark mode, RTL. |
| [ColorlibHQ/AdminLTE](https://github.com/ColorlibHQ/AdminLTE) | `MIT` | Astro | 45.7k | AdminLTE - Free admin dashboard template based on Bootstrap 5 |
| [coreui/coreui-free-react-admin-template](https://github.com/coreui/coreui-free-react-admin-template) | `MIT` | JavaScript | 5.0k | **Vendored** at [`examples/coreui-react-admin/`](./examples/coreui-react-admin/) - Free React Admin & Dashboard Template Built for AI-Assisted Development |
| [ant-design/ant-design-pro](https://github.com/ant-design/ant-design-pro) | `MIT` | TypeScript | 39.0k | 👨🏻‍💻👩🏻‍💻 Use Ant Design like a Pro! |
| [shadcndashboard/shadcndashboard](https://github.com/shadcndashboard/shadcndashboard) | `MIT` | TypeScript | 569 | **Vendored** at [`examples/shadcn-dashboard/`](./examples/shadcn-dashboard/) - Free, open source admin dashboard built with React + vite, shadcn/ui, Tailwind CSS, and TypeScript. |
| [themesberg/flowbite-admin-dashboard](https://github.com/themesberg/flowbite-admin-dashboard) | `MIT` | HTML | 2.9k | **Vendored** at [`examples/flowbite-admin-dashboard/`](./examples/flowbite-admin-dashboard/) - Free and open-source admin dashboard template built with Tailwind CSS and Flowbite |
| [tremorlabs/template-dashboard-oss](https://github.com/tremorlabs/template-dashboard-oss) | `Apache-2.0` | TypeScript | 520 | **Vendored** at [`examples/tremor-dashboard/`](./examples/tremor-dashboard/) - Free open-source dashboard template by Tremor. |
| [rrstudioapps/providentia](https://github.com/rrstudioapps/providentia) | `MIT` | TypeScript | 2 | **Vendored** at [`examples/providentia-dashboard/`](./examples/providentia-dashboard/) - Open source (MIT) Angular 22 SaaS analytics admin dashboard template: signals, zoneless, Tailwind CSS ... |
| [Serkanbyx/saas-dashboard-template](https://github.com/Serkanbyx/saas-dashboard-template) | `MIT` | JavaScript | 2 | **Vendored** at [`examples/saas-dashboard-template/`](./examples/saas-dashboard-template/) - A full-stack multi-tenant SaaS dashboard template featuring organizations, RBAC, invitations, mock bil... |
| [adminkit/adminkit](https://github.com/adminkit/adminkit) | `MIT` | HTML | 1.7k | **Vendored** at [`examples/adminkit/`](./examples/adminkit/) - AdminKit is a free & open-source HTML dashboard & admin template based on Bootstrap 5 |
| [ColorlibHQ/gentelella](https://github.com/ColorlibHQ/gentelella) | `MIT` | HTML | 21.6k | **Vendored** at [`examples/gentelella/`](./examples/gentelella/) - Free admin dashboard template — vanilla JS, SCSS, Vite 8. No Bootstrap, no jQuery. |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
