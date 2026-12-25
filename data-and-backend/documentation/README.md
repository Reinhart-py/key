# API Specifications & Developer Documentation

> **Domain**: Data & Backend · **Path**: `data-and-backend/documentation/` · **Tags**: `openapi`, `swagger-ui`, `redoc`, `scalar`, `docusaurus`, `docs`

OpenAPI 3.1 examples and interactive documentation generators (Scalar, Redoc, Swagger UI, Docusaurus).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/openapi-3.1/`](./examples/openapi-3.1/) - Official OpenAPI 3.1 specification examples (`Apache-2.0`)

## When to Use What

| Tool | Best For | License |
| :--- | :--- | :--- |
| `Scalar` | Modern interactive API reference & playground | MIT |
| `Redoc` | Clean three-panel OpenAPI documentation | MIT |
| `Swagger UI` | Classic interactive OpenAPI try-it-out | Apache-2.0 |
| `Docusaurus` | Full product docs, guides, versioning, MDX | MIT |

## How It Works (Architecture)

```mermaid
flowchart LR
  Spec["OpenAPI 3.1 YAML/JSON"] --> Scalar["Scalar / Redoc / Swagger UI"]
  Guides["Markdown / MDX Guides"] --> Docu["Docusaurus Static Site"]
```

## Dependencies & Prerequisites

- OpenAPI 3.0/3.1 spec file

## Setup & Quickstart

```bash
ls data-and-backend/documentation/examples/openapi-3.1/examples/v3.1
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [OAI/OpenAPI-Specification](https://github.com/OAI/OpenAPI-Specification) | `Apache-2.0` | Markdown | 31.4k | **Vendored** at [`examples/openapi-3.1/`](./examples/openapi-3.1/) - The OpenAPI Specification Repository |
| [swagger-api/swagger-ui](https://github.com/swagger-api/swagger-ui) | `Apache-2.0` | JavaScript | 29.1k | Swagger UI is a collection of HTML, JavaScript, and CSS assets that dynamically generate beautiful doc... |
| [Redocly/redoc](https://github.com/Redocly/redoc) | `MIT` | TypeScript | 26.1k | 📘  OpenAPI/Swagger-generated API Reference Documentation |
| [scalar/scalar](https://github.com/scalar/scalar) | `MIT` | TypeScript | 16.6k | Scalar is an open-source API platform:　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　🌐 Modern REST API Client　... |
| [facebook/docusaurus](https://github.com/meta/docusaurus) | `MIT` | TypeScript | 67.0k | Easy to maintain open source documentation websites. |
<!-- collection:start -->
## Collected Resources

56 resources from the source collection, 36 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Android applications

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [AppFlowy-IO/AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | Bring projects, wikis, and teams together with AI. AppFlowy is the AI collaborative workspace where you achieve more without losing control of your data. The leading open source Notion alternative. | `AGPL-3.0` | 80.9k | - | Link only (licence) |

### Desktop applications

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | There can be more than Notion and Miro. AFFiNE(pronounced [ə‘fain]) is a next-gen knowledge base that brings planning, sorting and creating all together. Privacy first, open-source, customizable and ready to use. | `MIT` | 83.3k | [`vendored/AFFiNE`](../../frontend-and-mobile/desktop-apps/vendored/AFFiNE/) | **In this repo** |

### Production applications worth studying

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [outline/outline](https://github.com/outline/outline) | Node.js, React, PostgreSQL, Redis. Team wiki with real-time collaboration, search, SSO, permissions, and API access. | `BUSL-1.1` | 41.7k | - | Link only (licence) |

### API specifications, clients, and documentation

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [swagger-api/swagger-ui](https://github.com/swagger-api/swagger-ui) | Interactive OpenAPI documentation and request testing. | `Apache-2.0` | 29.1k | [`vendored/swagger-ui`](../apis/vendored/swagger-ui/) | **In this repo** |
| [scalar/scalar](https://github.com/scalar/scalar) | Modern OpenAPI reference UI and API client. | `MIT` | 16.6k | [`vendored/scalar`](../apis/vendored/scalar/) | **In this repo** |
| [fern-api/fern](https://github.com/fern-api/fern) | Generates typed SDKs from OpenAPI or Fern definitions, with docs and mock servers. | `Apache-2.0` | 3.8k | [`vendored/fern`](../apis/vendored/fern/) | **In this repo** |

### Static documentation generators

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [meta/docusaurus](https://github.com/meta/docusaurus) | Docs, blog, versioned docs, sidebar navigation, MDX, Algolia search, and plugin ecosystem. | `MIT` | 67.0k | [`vendored/docusaurus`](vendored/docusaurus/) | **In this repo**; listed as `facebook/docusaurus` |
| [vuejs/vitepress](https://github.com/vuejs/vitepress) | Fast Markdown docs with sidebar navigation, local search, custom themes, and Vue components. | `MIT` | 18.6k | [`vendored/vitepress`](vendored/vitepress/) | **In this repo** |
| [shuding/nextra](https://github.com/shuding/nextra) | Next.js docs theme with MDX, file-system routing, sidebars, search, and i18n. | `MIT` | 14.0k | [`vendored/nextra`](vendored/nextra/) | **In this repo** |
| [fuma-nama/fumadocs](https://github.com/fuma-nama/fumadocs) | Next.js documentation framework with MDX, content collections, search, OpenAPI, and layouts. | `MIT` | 13.9k | [`vendored/fumadocs`](vendored/fumadocs/) | **In this repo** |
| [withastro/starlight](https://github.com/withastro/starlight) | Documentation theme with sidebar generation, search, i18n, versioning, and component islands. | `MIT` | 9.8k | [`vendored/starlight`](vendored/starlight/) | **In this repo** |
| [mkdocs/mkdocs](https://github.com/mkdocs/mkdocs) | Python static documentation generator with Markdown, themes, plugins, and search. | `BSD-2-Clause` | 22.6k | [`vendored/mkdocs`](vendored/mkdocs/) | **In this repo** |
| [squidfunk/mkdocs-material](https://github.com/squidfunk/mkdocs-material) | Polished MkDocs theme with navigation, search, code annotations, versioning, and blog. | `MIT` | 27.7k | [`vendored/mkdocs-material`](vendored/mkdocs-material/) | **In this repo** |
| [sphinx-doc/sphinx](https://github.com/sphinx-doc/sphinx) | Python documentation generator with cross-references, autodoc, themes, and multi-format output. | `BSD-2-Clause` | 8.1k | [`vendored/sphinx`](vendored/sphinx/) | **In this repo** |
| [docsifyjs/docsify](https://github.com/docsifyjs/docsify) | Client-side Markdown documentation with no build step, sidebar, search, and plugins. | `MIT` | 31.6k | [`vendored/docsify`](vendored/docsify/) | **In this repo** |
| [vuejs/vuepress](https://github.com/vuejs/vuepress) | Vue-powered static docs with Markdown, themes, and plugins. | `MIT` | 22.7k | [`vendored/vuepress`](vendored/vuepress/) | **In this repo** |

### API documentation and reference platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [GitBook](https://www.gitbook.com/) | Visual editor plus Git sync, OpenAPI references, interactive playground, AI search, and versioned spaces. | - | - | - | Hosted service or external site |
| [Mintlify](https://mintlify.com/) | MDX docs, OpenAPI playground, AI search, custom domains, analytics, and MCP server. | - | - | - | Hosted service or external site |
| [ReadMe](https://readme.com/) | API reference, interactive explorer, guides, changelog, metrics, and custom pages. | - | - | - | Hosted service or external site |
| [Stoplight](https://stoplight.io/) | OpenAPI design, documentation, mocking, linting, and developer portal. | - | - | - | Hosted service or external site |
| [Redocly/redoc](https://github.com/Redocly/redoc) | Three-panel OpenAPI reference with search, code samples, and responsive layouts. | `MIT` | 26.1k | [`vendored/redoc`](vendored/redoc/) | **In this repo** |
| [rapi-doc/RapiDoc](https://github.com/rapi-doc/RapiDoc) | Customizable OpenAPI documentation with themes, code samples, and try-it requests. | `MIT` | 1.9k | [`vendored/RapiDoc`](vendored/RapiDoc/) | **In this repo** |
| [Redocly/redocly-cli](https://github.com/Redocly/redocly-cli) | OpenAPI linting, bundling, preview, and documentation builds. | `MIT` | 1.6k | [`vendored/redocly-cli`](vendored/redocly-cli/) | **In this repo** |
| [bump-sh/cli](https://github.com/bump-sh/cli) | API documentation deployment with changelogs, diffing, and OpenAPI or AsyncAPI support. | `MIT` | 71 | [`vendored/cli`](vendored/cli/) | **In this repo** |

### Developer portals and internal platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [backstage/backstage](https://github.com/backstage/backstage) | Software catalog, templates, TechDocs, plugins, ownership, and self-service actions. | `Apache-2.0` | 35.1k | [`vendored/backstage`](vendored/backstage/) | **In this repo** |
| [Port](https://www.port.io/) | Configurable developer portal with catalog, scorecards, self-service actions, and AI. | - | - | - | Hosted service or external site |
| [Cortex](https://www.cortex.io/) | Service catalog, maturity scorecards, ownership, and developer workflows. | - | - | - | Hosted service or external site |
| [hoppscotch/hoppscotch](https://github.com/hoppscotch/hoppscotch) | API client and testing interface with collections, environments, and team collaboration. | `MIT` | 81.2k | [`vendored/hoppscotch`](vendored/hoppscotch/) | **In this repo** |
| [usebruno/bruno](https://github.com/usebruno/bruno) | Offline-first API client with Git-friendly collections and testing. | `MIT` | 49.0k | [`vendored/bruno`](vendored/bruno/) | **In this repo** |

### Knowledge bases and internal documentation

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [docmost/docmost](https://github.com/docmost/docmost) | Collaborative wiki with spaces, permissions, comments, diagrams, and search. | `AGPL-3.0` | 22.7k | - | Link only (licence) |
| [requarks/wiki](https://github.com/requarks/wiki) | Wiki with Markdown, visual editor, authentication, search, and localization. | `AGPL-3.0` | 29.5k | - | Link only (licence) |
| [BookStackApp/BookStack](https://github.com/BookStackApp/BookStack) | Books, chapters, and pages with roles, permissions, search, and diagrams. | `MIT` | 19.2k | [`vendored/BookStack`](vendored/BookStack/) | **In this repo** |

### Documentation search and AI retrieval

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [algolia/docsearch](https://github.com/algolia/docsearch) | Crawler and search UI for documentation sites. | `MIT` | 4.4k | [`vendored/docsearch`](vendored/docsearch/) | **In this repo** |
| [typesense/typesense](https://github.com/typesense/typesense) | Typo-tolerant search with faceting, geosearch, and vector search. | `GPL-3.0` | 27.3k | - | Link only (licence) |
| [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch) | Fast search with typo tolerance, filtering, and AI-powered hybrid search. | `MIT + BUSL-1.1` | 60.3k | - | Link only (licence) |
| [oramasearch/orama](https://github.com/oramasearch/orama) | Full-text, vector, and hybrid search for JavaScript runtimes. | `Apache-2.0` | 10.6k | [`vendored/orama`](vendored/orama/) | **In this repo** |
| [onyx-dot-app/onyx](https://github.com/onyx-dot-app/onyx) | Enterprise search and RAG assistant over docs, Slack, Drive, and other connectors. | `MIT` | 33.9k | [`vendored/onyx`](vendored/onyx/) | **In this repo** |
| [arc53/DocsGPT](https://github.com/arc53/DocsGPT) | Documentation chatbot with ingestion, RAG, citations, and embeddable widgets. | `MIT` | 18.4k | [`vendored/DocsGPT`](vendored/DocsGPT/) | **In this repo** |
| [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | RAG engine with document parsing, chunking, retrieval, and citation-grounded chat. | `Apache-2.0` | 95.9k | [`vendored/ragflow`](vendored/ragflow/) | **In this repo** |
| [khoj-ai/khoj](https://github.com/khoj-ai/khoj) | Personal and team AI search over documents, notes, and web content with scheduled agents. | `AGPL-3.0` | 38.5k | - | Link only (licence) |

### Changelogs, releases, and architecture records

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [changesets/changesets](https://github.com/changesets/changesets) | Versioning, changelog generation, and monorepo release workflows. | `MIT` | 12.6k | [`vendored/changesets`](vendored/changesets/) | **In this repo** |
| [semantic-release/semantic-release](https://github.com/semantic-release/semantic-release) | Fully automated versioning and release notes from commit messages. | `MIT` | 24.2k | [`vendored/semantic-release`](vendored/semantic-release/) | **In this repo** |
| [googleapis/release-please](https://github.com/googleapis/release-please) | Automated release PRs, changelogs, and semantic versioning. | `Apache-2.0` | 7.9k | [`vendored/release-please`](vendored/release-please/) | **In this repo** |
| [npryce/adr-tools](https://github.com/npryce/adr-tools) | Command-line management of Architecture Decision Records. | `GPL-3.0` | 5.8k | - | Link only (licence) |
| [adr/madr](https://github.com/adr/madr) | Markdown Architectural Decision Record templates and tooling. | `MIT OR CC0-1.0` | 2.8k | [`vendored/madr`](vendored/madr/) | **In this repo** |
| [thomvaill/log4brains](https://github.com/thomvaill/log4brains) | ADR knowledge base with a web UI, search, and static publishing. | `Apache-2.0` | 1.6k | [`vendored/log4brains`](vendored/log4brains/) | **In this repo** |

### MDX, component docs, and code presentation

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [mdx-js/mdx](https://github.com/mdx-js/mdx) | Markdown with embedded JSX components. | `MIT` | 19.9k | [`vendored/mdx`](vendored/mdx/) | **In this repo** |
| [Milkdown/milkdown](https://github.com/Milkdown/milkdown) | WYSIWYG Markdown editor built on ProseMirror and Remark. | `MIT` | 12.2k | [`vendored/milkdown`](vendored/milkdown/) | **In this repo** |
| [storybookjs/storybook](https://github.com/storybookjs/storybook) | Component documentation, examples, controls, testing, and visual regression. | `MIT` | 92.1k | [`vendored/storybook`](vendored/storybook/) | **In this repo** |
| [code-hike/codehike](https://github.com/code-hike/codehike) | Rich code blocks with annotations, focus, diffs, and scroll-linked explanations. | `MIT` | 5.4k | [`vendored/codehike`](vendored/codehike/) | **In this repo**; listed as `code-hike/code-hike` |

### Best documentation sites to study

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [Stripe Docs](https://docs.stripe.com/) | Stripe Docs for three-panel API references, language switching, and interactive examples. | - | - | - | Hosted service or external site |
| [Twilio Docs](https://www.twilio.com/docs) | Twilio Docs for task-oriented guides and SDK snippets. | - | - | - | Hosted service or external site |
| [Supabase Docs](https://supabase.com/docs) | Supabase Docs for framework guides, generated references, and strong search. | - | - | - | Hosted service or external site |
| [Vercel Docs](https://vercel.com/docs) | Vercel Docs for clean navigation and deployment-focused examples. | - | - | - | Hosted service or external site |
| [Astro Docs](https://docs.astro.build/) | Astro Docs for Starlight-based structure, sidebars, and internationalization. | - | - | - | Hosted service or external site |
| [Backstage TechDocs](https://backstage.io/docs/features/techdocs/) | Backstage TechDocs for docs living beside service ownership. | - | - | - | Hosted service or external site |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
