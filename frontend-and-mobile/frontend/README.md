# Frontend Frameworks, Animations & Templates

> **Domain**: Frontend & Mobile · **Path**: `frontend-and-mobile/frontend/` · **Tags**: `react`, `nextjs`, `vue`, `nuxt`, `sveltekit`, `astro`, `tailwind`, `motion`, `templates`

Core web frameworks (React, Next.js, Vue, Nuxt, SvelteKit, Astro), Tailwind CSS, animations, illustrations, and landing page templates.

## What This Category Contains

- [`configs/nextjs-tailwind-layout.tsx`](./configs/nextjs-tailwind-layout.tsx) - Minimal Next.js App Router + Tailwind CSS root layout

## When to Use What

| Need | Recommended Stack | Why |
| :--- | :--- | :--- |
| **Full-stack SaaS / App** | `Next.js` + `React` + `Tailwind CSS` | Largest ecosystem, SSR/RSC, App Router |
| **Content / Docs / Marketing** | `Astro` | Zero-JS by default, ultra-fast SEO pages |
| **Vue / Svelte Ecosystems** | `Nuxt` / `SvelteKit` | Great DX with built-in routing & SSR |
| **Animations** | `Motion` / `AutoAnimate` / `Lottie` / `Rive` | Declarative UI transitions or vector animations |

## How It Works (Architecture)

```mermaid
flowchart LR
  User["Browser"] --> Framework["Next.js / Astro / Nuxt / SvelteKit"]
  Framework --> Styling["Tailwind CSS + Design Tokens"]
  Framework --> Motion["Motion / Lottie / Rive"]
```

## Dependencies & Prerequisites

- Node.js 20+

## Setup & Quickstart

```bash
# Inspect starter Next.js + Tailwind root layout
cat frontend-and-mobile/frontend/configs/nextjs-tailwind-layout.tsx
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [facebook/react](https://github.com/react/react) | `MIT` | JavaScript | 251.5k | The library for web and native user interfaces. |
| [vercel/next.js](https://github.com/vercel/next.js) | `MIT` | JavaScript | 144.1k | The React Framework |
| [vuejs/core](https://github.com/vuejs/core) | `MIT` | TypeScript | 55.3k | 🖖 Vue.js is a progressive, incrementally-adoptable JavaScript framework for building UI on the web. |
| [nuxt/nuxt](https://github.com/nuxt/nuxt) | `MIT` | TypeScript | 61.2k | The full-stack Vue framework. |
| [sveltejs/kit](https://github.com/sveltejs/kit) | `MIT` | JavaScript | 21.0k | web development, streamlined |
| [withastro/astro](https://github.com/withastro/astro) | `MIT` | TypeScript | 64.8k | The web framework for content-driven websites. |
| [tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss) | `MIT` | TypeScript | 99.2k | A utility-first CSS framework for rapid UI development. |
| [motiondivision/motion](https://github.com/motiondivision/motion) | `MIT` | TypeScript | 37.1k | A modern animation library for React and JavaScript |
| [greensock/GSAP](https://github.com/greensock/GSAP) | `Unlicensed / Check Upstream` | JavaScript | 32.8k | GSAP (GreenSock Animation Platform): high-performance JavaScript animation for anything JavaScript can... |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | `MIT` | JavaScript | 33.3k | Render After Effects animations natively on Web, Android and iOS, and React Native. http://airbnb.io/l... |
| [rive-app/rive-wasm](https://github.com/rive-app/rive-wasm) | `MIT` | TypeScript | 1.1k | Web runtime (JS/WASM) for Rive, the agent-native 2D and 3D engine for games, apps, and interactive UI. |
| [formkit/auto-animate](https://github.com/formkit/auto-animate) | `MIT` | TypeScript | 14.0k | A zero-config, drop-in animation utility that adds smooth transitions to your web app. You can use it ... |

## Official Docs & Design Resources

- [unDraw Illustrations](https://undraw.co/)
- [Open Peeps](https://www.openpeeps.com/)
- [Humaaans](https://www.humaaans.com/)
- [Storyset](https://storyset.com/)
- [Tailwind UI](https://tailwindui.com/)
- [HTML5 UP](https://html5up.net/)
- [Start Bootstrap](https://startbootstrap.com/)
- [Astro Themes](https://astro.build/themes/)

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
