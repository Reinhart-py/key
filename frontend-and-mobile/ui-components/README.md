# UI Component Systems, Charts & Data Tables

> **Domain**: Frontend & Mobile · **Path**: `frontend-and-mobile/ui-components/` · **Tags**: `shadcn-ui`, `radix-ui`, `mui`, `mantine`, `chakra`, `daisyui`, `recharts`, `tanstack-table`, `charts`

Accessible component primitives (shadcn/ui, Radix, Mantine, MUI), data visualization charts (Recharts, ECharts, Chart.js), and TanStack Table examples.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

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
<!-- collection:start -->
## Collected Resources

36 resources from the source collection, 31 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Data grids, tables, and filtering

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [TanStack/table](https://github.com/TanStack/table) | Headless table and datagrid logic with sorting, filtering, grouping, pagination, and virtualization support. | `MIT` | 28.8k | [`vendored/table`](vendored/table/) | **In this repo** |
| [ag-grid/ag-grid](https://github.com/ag-grid/ag-grid) | Enterprise data grid with filtering, grouping, pivoting, editing, and server-side row models. | `MIT + Commercial` | 15.7k | - | Link only (licence) |
| [handsontable/handsontable](https://github.com/handsontable/handsontable) | Spreadsheet-style data grid with formulas, validation, and cell editing. | `Commercial / non-commercial` | 22.1k | - | Link only (licence) |
| [mui/mui-x](https://github.com/mui/mui-x) | Advanced React data grid, date pickers, charts, and tree views. | `MIT + Commercial` | 5.9k | - | Link only (licence) |
| [glideapps/glide-data-grid](https://github.com/glideapps/glide-data-grid) | High-performance canvas data grid for large datasets. | `MIT` | 5.5k | [`vendored/glide-data-grid`](vendored/glide-data-grid/) | **In this repo** |
| [Comcast/react-data-grid](https://github.com/Comcast/react-data-grid) | Excel-like React grid with editing, virtualization, and custom cells. | `MIT` | 7.7k | [`vendored/react-data-grid`](vendored/react-data-grid/) | **In this repo**; listed as `adazzle/react-data-grid` |
| [wekan/wekan](https://github.com/wekan/wekan) | Complete open-source Kanban board with boards, swimlanes, users, and real-time updates. | `MIT` | 21.2k | [`vendored/wekan`](vendored/wekan/) | **In this repo** |
| [fullcalendar/fullcalendar](https://github.com/fullcalendar/fullcalendar) | Calendar UI with month, week, day, timeline, and resource views. | `MIT` | 20.9k | [`vendored/fullcalendar`](vendored/fullcalendar/) | **In this repo** |
| [frappe/gantt](https://github.com/frappe/gantt) | Lightweight Gantt chart with drag-and-drop tasks and dependencies. | `MIT` | 6.2k | [`vendored/gantt`](vendored/gantt/) | **In this repo**; listed as `frappe/frappe-gantt` |

### Forms, builders, and drag-and-drop

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [react-hook-form/react-hook-form](https://github.com/react-hook-form/react-hook-form) | Performant React forms with validation, field arrays, and schema integration. | `MIT` | 45.0k | [`vendored/react-hook-form`](vendored/react-hook-form/) | **In this repo** |
| [jaredpalmer/formik](https://github.com/jaredpalmer/formik) | React form state and validation library. | `Apache-2.0` | 34.3k | [`vendored/formik`](vendored/formik/) | **In this repo** |
| [rjsf-team/react-jsonschema-form](https://github.com/rjsf-team/react-jsonschema-form) | Generates forms from JSON Schema with validation and custom widgets. | `Apache-2.0` | 16.0k | [`vendored/react-jsonschema-form`](vendored/react-jsonschema-form/) | **In this repo** |
| [surveyjs/survey-library](https://github.com/surveyjs/survey-library) | JSON-driven surveys, quizzes, and forms with a complete builder and backend options. | `MIT` | 5.0k | [`vendored/survey-library`](vendored/survey-library/) | **In this repo** |
| [formbricks/formbricks](https://github.com/formbricks/formbricks) | Complete open-source survey and form platform with targeting, analytics, and self-hosting. | `AGPL-3.0 + Enterprise` | 13.4k | - | Link only (licence) |
| [GrapesJS/grapesjs](https://github.com/GrapesJS/grapesjs) | Drag-and-drop web page and template builder with reusable blocks. | `BSD-3-Clause` | 26.5k | [`vendored/grapesjs`](vendored/grapesjs/) | **In this repo** |
| [clauderic/dnd-kit](https://github.com/clauderic/dnd-kit) | Accessible drag-and-drop primitives for sortable lists, boards, and builders. | `MIT` | 18.0k | [`vendored/dnd-kit`](vendored/dnd-kit/) | **In this repo** |

### Charts and data visualization

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [recharts/recharts](https://github.com/recharts/recharts) | Composable React charts built on D3. | `MIT` | 28.0k | [`vendored/recharts`](vendored/recharts/) | **In this repo** |
| [apache/echarts](https://github.com/apache/echarts) | Powerful charting and visualization library with large-data support. | `Apache-2.0` | 68.0k | [`vendored/echarts`](vendored/echarts/) | **In this repo** |
| [chartjs/Chart.js](https://github.com/chartjs/Chart.js) | Canvas-based charts with responsive defaults and many chart types. | `MIT` | 67.9k | [`vendored/Chart.js`](vendored/Chart.js/) | **In this repo** |
| [airbnb/visx](https://github.com/airbnb/visx) | Low-level React visualization primitives built on D3. | `MIT` | 21.1k | [`vendored/visx`](vendored/visx/) | **In this repo** |
| [plouc/nivo](https://github.com/plouc/nivo) | React chart and dataviz components with responsive themes. | `MIT` | 14.2k | [`vendored/nivo`](vendored/nivo/) | **In this repo** |
| [observablehq/plot](https://github.com/observablehq/plot) | Concise grammar-of-graphics charting library. | `ISC` | 5.5k | [`vendored/plot`](vendored/plot/) | **In this repo** |
| [d3/d3](https://github.com/d3/d3) | Foundational visualization toolkit for scales, axes, shapes, and transitions. | `ISC` | 114.3k | [`vendored/d3`](vendored/d3/) | **In this repo** |
| [leeoniya/uPlot](https://github.com/leeoniya/uPlot) | Tiny, fast time-series charting library. | `MIT` | 10.8k | [`vendored/uPlot`](vendored/uPlot/) | **In this repo** |

### Editors, terminal, and command interfaces

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [ueberdosis/tiptap](https://github.com/ueberdosis/tiptap) | Headless rich-text editor with collaboration, extensions, and custom nodes. | `MIT` | 39.4k | [`vendored/tiptap`](vendored/tiptap/) | **In this repo** |
| [meta/lexical](https://github.com/meta/lexical) | Extensible rich-text editor framework with strong accessibility and collaboration foundations. | `MIT` | 24.1k | [`vendored/lexical`](vendored/lexical/) | **In this repo**; listed as `facebook/lexical` |
| [codemirror/dev](https://github.com/codemirror/dev) | Modular code editor with language support, linting, and collaborative editing. | `MIT` | 7.8k | [`vendored/dev`](vendored/dev/) | **In this repo**; archived upstream |
| [microsoft/monaco-editor](https://github.com/microsoft/monaco-editor) | VS Code’s editor component with IntelliSense, diff views, and language services. | `MIT` | 47.1k | [`vendored/monaco-editor`](vendored/monaco-editor/) | **In this repo** |
| [xtermjs/xterm.js](https://github.com/xtermjs/xterm.js) | Terminal emulator for the browser with addons for links, search, and WebGL. | `MIT` | 21.5k | [`vendored/xterm.js`](vendored/xterm.js/) | **In this repo** |
| [dip/cmdk](https://github.com/dip/cmdk) | Fast, accessible command palette component for React. | `MIT` | 13.5k | [`vendored/cmdk`](vendored/cmdk/) | **In this repo**; listed as `pacocoursey/cmdk` |

### File managers and document viewers

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [mickael-kerjean/filestash](https://github.com/mickael-kerjean/filestash) | Web file manager supporting S3, FTP, SFTP, WebDAV, Git, and cloud storage. | `AGPL-3.0` | 15.0k | - | Link only (licence) |
| [filebrowser/filebrowser](https://github.com/filebrowser/filebrowser) | Web-based file manager with users, permissions, sharing, and previews. | `Apache-2.0` | 35.8k | [`vendored/filebrowser`](vendored/filebrowser/) | **In this repo**; archived upstream |
| [mozilla/pdf.js](https://github.com/mozilla/pdf.js) | PDF renderer and viewer for the browser, with text layer and annotation support. | `Apache-2.0` | 54.3k | [`vendored/pdf.js`](vendored/pdf.js/) | **In this repo** |

### Design systems and accessible primitives

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | Copy-owned React components built on Radix and Tailwind, with excellent composition patterns. | `MIT` | 131.5k | [`vendored/ui`](vendored/ui/) | **In this repo** |
| [radix-ui/primitives](https://github.com/radix-ui/primitives) | Unstyled, accessible React primitives for dialogs, menus, popovers, and forms. | `MIT` | 19.9k | [`vendored/primitives`](vendored/primitives/) | **In this repo** |
| [adobe/react-spectrum](https://github.com/adobe/react-spectrum) | Accessible component library and React Aria hooks with strong keyboard and screen-reader support. | `Apache-2.0` | 16.2k | [`vendored/react-spectrum`](vendored/react-spectrum/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
