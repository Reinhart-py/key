# SVG Icons & Icon Libraries

> **Domain**: Frontend & Mobile · **Path**: `frontend-and-mobile/svg-icons/` · **Tags**: `svg`, `icons`, `heroicons`, `tabler-icons`, `lucide`, `simple-icons`

Complete Heroicons MIT SVG library vendored locally, plus Tabler Icons (7,000+ MIT), Lucide (ISC), and Simple Icons (CC0-1.0).

## What This Category Contains

- [`vendored/heroicons/`](./vendored/heroicons/) - Complete Heroicons optimized SVG pack (16/20/24px solid & outline, `MIT`)

## When to Use What

| Icon Set | License | Best For |
| :--- | :--- | :--- |
| **Heroicons** (vendored) | MIT | Tailwind UI / crisp 16px, 20px, 24px outline & solid icons |
| **Lucide** | ISC | React/Vue/Svelte tree-shakable modern UI icons |
| **Tabler Icons** | MIT | Massive 7,000+ consistent stroke icons |
| **Simple Icons** | CC0-1.0 | Brand & technology logos (GitHub, Stripe, WhatsApp, etc.) |

## How It Works (Architecture)

```mermaid
flowchart LR
  SVG["vendored/heroicons/optimized/24/outline/*.svg"] --> App["Inline SVG / React / Next.js"]
```

## Dependencies & Prerequisites

- None for raw SVGs; optional `@heroicons/react` or `lucide-react`

## Setup & Quickstart

```bash
# Browse 1,290+ vendored Heroicons SVG files
ls frontend-and-mobile/svg-icons/vendored/heroicons/optimized/24/outline
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [notlmn/awesome-icons](https://github.com/notlmn/awesome-icons) | `CC0-1.0` | - | 1.0k | A curated list of awesome downloadable SVG/PNG/Font icon projects |
| [tabler/tabler-icons](https://github.com/tabler/tabler-icons) | `MIT` | JavaScript | 23.1k | A set of over 7000 free MIT-licensed high-quality SVG icons for you to use in your web projects. |
| [lucide-icons/lucide](https://github.com/lucide-icons/lucide) | `ISC` | TypeScript | 26.7k | Beautiful & consistent icon toolkit made by the community. Lucide is an open-source icon library that ... |
| [tailwindlabs/heroicons](https://github.com/tailwindlabs/heroicons) | `MIT` | JavaScript | 24.0k | **Vendored** at [`vendored/heroicons/`](./vendored/heroicons/) - A set of free MIT-licensed high-quality SVG icons for UI development. |
| [simple-icons/simple-icons](https://github.com/simple-icons/simple-icons) | `CC0-1.0` | JavaScript | 26.4k | SVG icons for popular brands |
| [FortAwesome/Font-Awesome](https://github.com/FortAwesome/Font-Awesome) | `Font Awesome Free / Custom` | JavaScript | 77.1k | The iconic SVG, font, and CSS toolkit |
<!-- collection:start -->
## Collected Resources

16 resources from the source collection, 14 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Icon libraries

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [lucide-icons/lucide](https://github.com/lucide-icons/lucide) | SVG, React, Vue, Svelte, and web components. Install lucide-react or copy SVGs. About 2,000 outline icons with adjustable stroke. | `ISC` | 26.7k | [`vendored/lucide`](vendored/lucide/) | **In this repo** |
| [tailwindlabs/heroicons](https://github.com/tailwindlabs/heroicons) | SVG and React/Vue packages. Outline, solid, and mini styles. Install @heroicons/react. | `MIT` | 24.0k | [`vendored/heroicons`](vendored/heroicons/) | **In this repo** |
| [tabler/tabler-icons](https://github.com/tabler/tabler-icons) | SVG, React, Vue, and icon font. About 6,000–7,000 icons. Install @tabler/icons-react. | `MIT` | 23.1k | [`vendored/tabler-icons`](vendored/tabler-icons/) | **In this repo** |
| [phosphor-icons/react](https://github.com/phosphor-icons/react) | SVG, React, Vue, and font. Six weights including duotone. | `MIT` | 1.8k | [`vendored/react`](vendored/react/) | **In this repo** |
| [google/material-design-icons](https://github.com/google/material-design-icons) | SVG, font, React, and Android. Variable font axes for weight, fill, and grade. | `Apache-2.0` | 54.6k | [`vendored/material-design-icons`](vendored/material-design-icons/) | **In this repo** |
| [microsoft/fluentui-system-icons](https://github.com/microsoft/fluentui-system-icons) | SVG, React, and font. Regular and filled styles. | `MIT` | 11.1k | [`vendored/fluentui-system-icons`](vendored/fluentui-system-icons/) | **In this repo** |
| [twbs/icons](https://github.com/twbs/icons) | SVG, font, and npm package. Install bootstrap-icons. | `MIT` | 8.2k | [`vendored/icons`](vendored/icons/) | **In this repo** |
| [Remix-Design/RemixIcon](https://github.com/Remix-Design/RemixIcon) | SVG, font, React, and Vue. Line and filled variants. | `Remix Icon License 1.0` | 8.5k | - | Link only (licence) |
| [hugeicons/hugeicons-react](https://github.com/hugeicons/hugeicons-react) | SVG and React. About 6,000 free stroke icons. | `MIT` | 55 | [`vendored/hugeicons-react`](vendored/hugeicons-react/) | **In this repo**; archived upstream |
| [iconoir-icons/iconoir](https://github.com/iconoir-icons/iconoir) | SVG, React, Vue, and font. Clean outline style. | `MIT` | 4.8k | [`vendored/iconoir`](vendored/iconoir/) | **In this repo** |
| [simple-icons/simple-icons](https://github.com/simple-icons/simple-icons) | SVG brand logos and npm package. About 3,000 brand marks. | `CC0-1.0` | 26.4k | [`vendored/simple-icons`](vendored/simple-icons/) | **In this repo** |
| [gilbarbara/logos](https://github.com/gilbarbara/logos) | SVG brand and technology logos with React components. | `CC0-1.0` | 6.9k | [`vendored/logos`](vendored/logos/) | **In this repo** |
| [lipis/flag-icons](https://github.com/lipis/flag-icons) | SVG and CSS country flags. Install flag-icons. | `MIT` | 12.6k | [`vendored/flag-icons`](vendored/flag-icons/) | **In this repo** |
| [aaronfagan/svg-credit-card-payment-icons](https://github.com/aaronfagan/svg-credit-card-payment-icons) | SVG payment-network and card marks. | `Apache-2.0` | 644 | [`vendored/svg-credit-card-payment-icons`](vendored/svg-credit-card-payment-icons/) | **In this repo** |
| [devicons/devicon](https://github.com/devicons/devicon) | SVG technology and programming-language logos. | `MIT` | 11.9k | [`vendored/devicon`](vendored/devicon/) | **In this repo** |
| [FortAwesome/Font-Awesome](https://github.com/FortAwesome/Font-Awesome) | SVG, font, and React. Free solid, regular, and brand sets. | `CC-BY-4.0 / OFL / MIT` | 77.1k | - | Link only (licence) |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
