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
<!-- collection:start -->
## Collected Resources

14 resources from the source collection, 13 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Complete admin applications and templates

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [satnaing/shadcn-admin](https://github.com/satnaing/shadcn-admin) | Complete admin UI with dashboards, tables, forms, authentication screens, settings, and responsive navigation. | `MIT` | 17.4k | [`vendored/shadcn-admin`](vendored/shadcn-admin/) | **In this repo** |
| [Qualiora/shadboard](https://github.com/Qualiora/shadboard) | Next.js admin template with authentication layouts, charts, tables, forms, and theme controls. | `MIT` | 753 | [`vendored/shadboard`](vendored/shadboard/) | **In this repo** |
| [shadcnstore/shadcn-dashboard-landing-template](https://github.com/shadcnstore/shadcn-dashboard-landing-template) | Dashboard plus marketing site with authentication pages and reusable blocks. | `MIT` | 1.3k | [`vendored/shadcn-dashboard-landing-template`](vendored/shadcn-dashboard-landing-template/) | **In this repo** |
| [arhamkhnz/next-shadcn-admin-dashboard](https://github.com/arhamkhnz/next-shadcn-admin-dashboard) | Multiple dashboards, authentication layouts, theme presets, and responsive layouts. | `MIT` | 3.4k | [`vendored/next-shadcn-admin-dashboard`](vendored/next-shadcn-admin-dashboard/) | **In this repo** |
| [bundui/shadcn-ui-kit](https://github.com/bundui/shadcn-ui-kit) | Admin dashboards, website templates, component blocks, and real-world examples. | `MIT` | 476 | [`vendored/shadcn-ui-kit`](vendored/shadcn-ui-kit/) | **In this repo** |
| [ColorlibHQ/AdminLTE](https://github.com/ColorlibHQ/AdminLTE) | Classic responsive admin template with widgets, charts, tables, forms, and authentication pages. | `MIT` | 45.7k | [`vendored/AdminLTE`](vendored/AdminLTE/) | **In this repo** |
| [ColorlibHQ/gentelella](https://github.com/ColorlibHQ/gentelella) | 58 production-ready admin pages for SaaS, CRM, and internal tools. | `MIT` | 21.6k | [`examples/gentelella`](examples/gentelella/) | **In this repo** |
| [tabler/tabler](https://github.com/tabler/tabler) | Premium-quality admin template with dark mode, charts, tables, and responsive navigation. | `MIT` | 42.3k | [`vendored/tabler`](vendored/tabler/) | **In this repo** |
| [ant-design/ant-design-pro](https://github.com/ant-design/ant-design-pro) | Enterprise React admin with layouts, permissions, tables, forms, and internationalization. | `MIT` | 39.0k | [`vendored/ant-design-pro`](vendored/ant-design-pro/) | **In this repo** |
| [PanJiaChen/vue-element-admin](https://github.com/PanJiaChen/vue-element-admin) | Vue admin dashboard with permissions, dynamic routing, charts, and rich tables. | `MIT` | 90.0k | [`vendored/vue-element-admin`](vendored/vue-element-admin/) | **In this repo** |
| [akveo/ngx-admin](https://github.com/akveo/ngx-admin) | Angular admin dashboard with charts, tables, authentication, and theme customization. | `MIT` | 25.7k | [`vendored/ngx-admin`](vendored/ngx-admin/) | **In this repo** |
| [tremorlabs/tremor](https://github.com/tremorlabs/tremor) | Dashboard components and chart primitives for analytics interfaces. | `Apache-2.0` | 3.8k | [`vendored/tremor`](vendored/tremor/) | **In this repo** |
| [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | Complete internal-tool builder with a backend, database connectors, permissions, and deployable apps. | `Apache-2.0` | 41.4k | [`vendored/appsmith`](vendored/appsmith/) | **In this repo** |
| [ToolJet/ToolJet](https://github.com/ToolJet/ToolJet) | Low-code internal tool platform with database and API connectors, RBAC, and self-hosting. | `AGPL-3.0` | 41.4k | - | Link only (licence) |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
