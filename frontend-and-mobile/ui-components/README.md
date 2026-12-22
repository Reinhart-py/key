# UI Component Systems, Charts & Data Tables

> **Domain**: Frontend & Mobile · **Path**: `frontend-and-mobile/ui-components/` · **Tags**: `shadcn-ui`, `radix-ui`, `mui`, `mantine`, `chakra`, `daisyui`, `recharts`, `tanstack-table`, `charts`

Accessible component primitives (shadcn/ui, Radix, Mantine, MUI), data visualization charts (Recharts, ECharts, Chart.js), and TanStack Table examples.

## What This Category Contains

- [`examples/tanstack-table-examples/`](./examples/tanstack-table-examples/) - TanStack Table React basic, filter, and pagination examples (`MIT`)

## When to Use What

| Layer | Top Picks | License |
| :--- | :--- | :--- |
| **Copy-paste Tailwind Components** | `shadcn/ui` + `Radix UI` | MIT |
| **Full Component Suites** | `Mantine` / `MUI` / `Chakra UI` / `Flowbite` | MIT |
| **Data Tables** | `TanStack Table` (headless) / `AG Grid` (enterprise) | MIT / Dual |
| **Charts** | `Recharts` / `Apache ECharts` / `Chart.js` / `Visx` | MIT / Apache-2.0 |

## How It Works (Architecture)

```mermaid
flowchart TB
  Primitives["Radix UI / Headless Logic"] --> Components["shadcn/ui / Mantine / Flowbite"]
  Data["API JSON"] --> Table["TanStack Table (Sort/Filter/Paginate)"]
  Data --> Charts["Recharts / ECharts / Visx"]
```

## Dependencies & Prerequisites

- React 18/19 + Node.js 20+

## Setup & Quickstart

```bash
# Explore vendored TanStack Table React examples (basic, filters, pagination)
ls frontend-and-mobile/ui-components/examples/tanstack-table-examples/examples/react
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | `MIT` | TypeScript | 131.3k | Composable, accessible components with thoughtful defaults. Build your own component library with code... |
| [radix-ui/primitives](https://github.com/radix-ui/primitives) | `MIT` | TypeScript | 19.9k | Radix Primitives is an open-source UI component library for building high-quality, accessible design s... |
| [mui/material-ui](https://github.com/mui/material-ui) | `MIT` | JavaScript | 99.5k | Material UI: Comprehensive React component library that implements Google's Material Design. Free fore... |
| [mantinedev/mantine](https://github.com/mantinedev/mantine) | `MIT` | TypeScript | 32.1k | A fully featured React components library |
| [chakra-ui/chakra-ui](https://github.com/chakra-ui/chakra-ui) | `MIT` | TypeScript | 40.8k | Chakra UI is a component system for building SaaS products with speed ⚡️ |
| [saadeghi/daisyui](https://github.com/saadeghi/daisyui) | `MIT` | JavaScript | 43.2k | 🌼 🌼 🌼 🌼 🌼  The most popular, free and open-source Tailwind CSS component library |
| [themesberg/flowbite](https://github.com/themesberg/flowbite) | `MIT` | HTML | 9.4k | Open-source UI component library and front-end development framework based on Tailwind CSS |
| [recharts/recharts](https://github.com/recharts/recharts) | `MIT` | TypeScript | 27.9k | Redefined chart library built with React and D3 |
| [chartjs/Chart.js](https://github.com/chartjs/Chart.js) | `MIT` | JavaScript | 67.9k | Simple HTML5 Charts using the <canvas> tag |
| [apache/echarts](https://github.com/apache/echarts) | `Apache-2.0` | TypeScript | 68.0k | Apache ECharts is a powerful, interactive charting and data visualization library for browser |
| [apexcharts/apexcharts.js](https://github.com/apexcharts/apexcharts.js) | `MIT / Commercial Dual` | JavaScript | 15.2k | 📊 Interactive JavaScript Charts built on SVG |
| [plouc/nivo](https://github.com/plouc/nivo) | `MIT` | TypeScript | 14.2k | nivo provides a rich set of dataviz components, built on top of the awesome d3 and React libraries |
| [airbnb/visx](https://github.com/airbnb/visx) | `MIT` | TypeScript | 21.1k | 🐯 visx \| visualization components |
| [tremorlabs/tremor](https://github.com/tremorlabs/tremor) | `Apache-2.0` | TypeScript | 3.8k | Copy & Paste React components to build modern web applications. |
| [TanStack/table](https://github.com/TanStack/table) | `MIT` | TypeScript | 28.7k | **Vendored** at [`examples/tanstack-table-examples/`](./examples/tanstack-table-examples/) - 🤖 Headless UI for building powerful tables & datagrids for TS/JS -  React-Table, Vue-Table, Solid-Tabl... |
| [ag-grid/ag-grid](https://github.com/ag-grid/ag-grid) | `MIT / Commercial Dual` | TypeScript | 15.7k | The best JavaScript Data Table for building Enterprise Applications. Supports React / Angular / Vue / ... |
| [mui/mui-x](https://github.com/mui/mui-x) | `Unlicensed / Check Upstream` | TypeScript | 5.9k | MUI X: Build complex and data-rich applications using a growing list of advanced React components, lik... |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
