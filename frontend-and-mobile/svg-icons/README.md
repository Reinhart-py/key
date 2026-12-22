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

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
