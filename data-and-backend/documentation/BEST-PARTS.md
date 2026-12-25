# Best Parts: API Specifications & Developer Documentation

What to reuse from each project, found by reading its code. 41 projects: 14 reuse as is, 18 adapt, 9 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Show API docs from an OpenAPI file | **swagger-api/swagger-ui** [`src/core/system.js:33`](../../data-and-backend/apis/vendored/swagger-ui/src/core/system.js#L33) | Widely understood layout, many login flows, and a plugin system for replacing any part. | Choose RapiDoc if you also want an AI agent to call the API through MCP or a mock server in the page; take only OpenAPI-Specification for schema rules and test files. |
| Start a docs site from Markdown | **squidfunk/mkdocs-material** [`material/plugins/privacy/plugin.py:71`](../../data-and-backend/documentation/vendored/mkdocs-material/material/plugins/privacy/plugin.py#L71) | Ready theme with search and navigation on top of MkDocs, and it can host outside fonts and scripts itself. | Choose docsify when you want no build step, sphinx for Python API docs with cross-references, and mdx when pages need React components. Avoid vuepress 1 for new sites. |
| Add search to a docs site without a search server | **docsifyjs/docsify** [`src/plugins/search/search.js:235`](../../data-and-backend/documentation/vendored/docsify/src/plugins/search/search.js#L235) | Readable browser code that indexes by heading and scores titles above body text. | Choose sphinx for a prebuilt index with stemming, mkdocs for an index built from finished HTML, docsearch if you pay for or qualify for Algolia, and typesense or meilisearch as a separate server for typo tolerance on large content. |
| Show source links in AI answers | **onyx-dot-app/onyx** [`backend/onyx/chat/citation_processor.py:187`](../../data-and-backend/documentation/vendored/onyx/backend/onyx/chat/citation_processor.py#L187) | Works while the answer is still streaming and drops source numbers that do not exist. | Choose ragflow when you need to check citations against the retrieved chunks after the answer is written. |
| Split documents and rank results for RAG | **arc53/DocsGPT** [`docsgpt/parser/chunking_strategies.py:184`](../../data-and-backend/documentation/vendored/DocsGPT/docsgpt/parser/chunking_strategies.py#L184) | Keeps chunks under the token limit even after joining, and has rank fusion in the same project. | Choose ragflow for large tables. Read khoj for re-embedding only changed text and meilisearch for weighted keyword and vector merging, but do not copy khoj code. |
| Fetch a URL that a user typed in | **arc53/DocsGPT** [`docsgpt/security/safe_url.py:700`](../../data-and-backend/documentation/vendored/DocsGPT/docsgpt/security/safe_url.py#L700) | Checks every resolved address and connects to that same address, so a DNS change cannot get around it. | Choose BookStack if you only need a small allow-list of URL patterns in PHP; it does not check DNS. |
| Record architecture decisions | **adr/madr** [`template/adr-template.md`](../../data-and-backend/documentation/vendored/madr/template/adr-template.md) | Templates may be copied freely and cover options, reasons and how to confirm the decision. | Install adr-tools when you want commands for numbering and linking; its status edits expect its own heading style. |
| Filter pages by inherited permissions | **BookStackApp/BookStack** [`app/Permissions/PermissionApplicator.php:97`](../../data-and-backend/documentation/vendored/BookStack/app/Permissions/PermissionApplicator.php#L97) | Applies the check inside the SQL query, so lists, counts and search agree. | Choose onyx when documents come from other systems and access is a set of tags matched in a search index. |
| Release many packages from one repo | **changesets/changesets** [`packages/assemble-release-plan/src/index.ts:123`](../../data-and-backend/documentation/vendored/changesets/packages/assemble-release-plan/src/index.ts#L123) | Its solver handles dependents, fixed groups and prereleases, and people choose the bump in a small file. | Use googleapis/release-please when commits already follow the conventional format or packages are not all npm. |
| Docs navigation from files | **fuma-nama/fumadocs** [`packages/core/src/source/page-tree/builder.ts:89`](../../data-and-backend/documentation/vendored/fumadocs/packages/core/src/source/page-tree/builder.ts#L89) | It is separate from any page design and stops a page appearing twice. | Use withastro/starlight on Astro, or facebook/docusaurus for a ready React site. |
| Search for a docs site | **vuejs/vitepress** [`src/node/plugins/localSearchPlugin.ts:38`](../../data-and-backend/documentation/vendored/vitepress/src/node/plugins/localSearchPlugin.ts#L38) | Shows the full path from Markdown to a small index per language with no server. | Use oramasearch/orama for filters, typo tolerance or vector search, or Redocly/redoc for API operations. |
| Bundle and lint OpenAPI files | **Redocly/redocly-cli** [`packages/core/src/bundle/bundle-visitor.ts:142`](../../data-and-backend/documentation/vendored/redocly-cli/packages/core/src/bundle/bundle-visitor.ts#L142) | Handles name clashes, circular references and discriminators, on the same walker its lint rules use. | Use scalar/scalar when you need a mock server or a JSON merge. |
| Markdown editor | **Milkdown/milkdown** [`packages/transformer/src/source/preserve.ts:82`](../../data-and-backend/documentation/vendored/milkdown/packages/transformer/src/source/preserve.ts#L82) | Keeps untouched text as the author wrote it and has streaming and live editing plugins. | Use thomvaill/log4brains to change single lines from code with no editor. |
| Check broken links and anchors | **facebook/docusaurus** [`packages/docusaurus/src/server/brokenLinks.ts:70`](../../data-and-backend/documentation/vendored/facebook-docusaurus/packages/docusaurus/src/server/brokenLinks.ts#L70) | The only one read that checks both pages and #anchors and groups links repeated by the layout. | - |
| Last updated dates from git | **withastro/starlight** [`packages/starlight/src/utils/git.ts:58`](../../data-and-backend/documentation/vendored/starlight/packages/starlight/src/utils/git.ts#L58) | One git call covers every page. | Use facebook/docusaurus when you need the oldest commit with renames. |
| Page permissions in a wiki | **docmost/docmost** [`apps/server/src/database/repos/page/page-permission.repo.ts:547`](https://github.com/docmost/docmost/blob/b2157aeb82430f4ebc21abcef5cf147b97b945d0/apps/server/src/database/repos/page/page-permission.repo.ts#L547) (upstream) | Shows inherited restrictions done in SQL. AGPL-3.0, so read it and write your own. | Read requarks/wiki for rules by path and tag. It is AGPL-3.0 too. |

## Every project

### adr/madr

**Reuse as is** · `MIT OR CC0-1.0` · [local copy](../../data-and-backend/documentation/vendored/madr/) · [upstream](https://github.com/adr/madr)

Markdown templates for writing down architecture decisions, plus the project's own decisions as examples. There is no program in it.

- **Full decision template**: [`template/adr-template.md`](../../data-and-backend/documentation/vendored/madr/template/adr-template.md). Has status and people in YAML metadata, then drivers, options, the outcome with its reason, consequences, how to confirm the decision is followed, and pros and cons per option. Comments mark which parts are optional.
- **Shortest template with no hints**: [`template/adr-template-bare-minimal.md`](../../data-and-backend/documentation/vendored/madr/template/adr-template-bare-minimal.md). Only the headings that are always needed, so small decisions still get written down.
- Use it to: architecture decision record template; short decision template for small choices; decision log folder in a repo
- Copy with it: `template/adr-template-minimal.md`; `template/adr-template-bare.md`
- Change: Copy template/ into docs/decisions, number files 0000-title.md, and delete the optional sections your team will not fill in.
- Watch out: docs/decisions/adr-template.md has older wording than template/, so copy from template/. Nothing here checks numbering, links or status changes; that needs another tool.
- README says otherwise: The catalogue text says "templates and tooling", but the repo holds templates and docs only.

### changesets/changesets

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/changesets/) · [upstream](https://github.com/changesets/changesets)

Monorepo release tool. Small Markdown files record the intended bump per package; the code turns them into a release plan, rewrites package.json ranges and changelogs, then publishes what the registry does not have yet.

- **Release plan solver**: [`packages/assemble-release-plan/src/index.ts:123`](../../data-and-backend/documentation/vendored/changesets/packages/assemble-release-plan/src/index.ts#L123) `assembleReleasePlan`. Repeats dependent bumps, fixed groups and linked groups until nothing changes, so the rules can trigger each other. Also handles prerelease mode, leaving prerelease, and snapshot versions based on 0.0.0 so they never satisfy real prerelease ranges.
- **Dependent bump rules**: [`packages/assemble-release-plan/src/determine-dependents.ts:28`](../../data-and-backend/documentation/vendored/changesets/packages/assemble-release-plan/src/determine-dependents.ts#L28) `determineDependents`. Bumps a dependent only when the new version falls outside its range, understands workspace:*, workspace:^ and workspace paths, and gives devDependencies-only users type none so ranges update without a release.
- **Commit lookup in shallow CI clones**: [`packages/git/src/index.ts:145`](../../data-and-backend/documentation/vendored/changesets/packages/git/src/index.ts#L145) `getCommitsThatAddFiles`. Tells a real root commit from a shallow boundary, deepens the clone by 50 and retries only the unresolved paths, and follows renames with one diff per commit instead of the slow git log --follow.
- **Publish plan in dependency order**: [`packages/cli/src/commands/publish-plan/getPublishPlan.ts:273`](../../data-and-backend/documentation/vendored/changesets/packages/cli/src/commands/publish-plan/getPublishPlan.ts#L273) `getPublishPlan`. Compares each local version with the registry so a half-finished publish can be rerun, sends the first ever release to latest even in prerelease mode, and groups packages into dependency-ordered chunks with a warning on cycles.
- Use it to: work out version bumps in a monorepo; bump dependents when a range breaks; publish only packages missing from npm; find the commit that added a file in a shallow clone; update package.json dependency ranges
- Copy with it: `packages/assemble-release-plan/src`; `packages/get-dependents-graph/src`; `packages/apply-release-plan/src`
- Needs: semver; @manypkg/get-packages; git; npm, pnpm or yarn
- Change: Use the published packages: @changesets/assemble-release-plan, @changesets/git and @changesets/cli. Copy the solver only if your packages are not npm packages, and then replace the package.json shapes and range parsing.
- Watch out: When it rewrites ranges, getVersionRangeType has no case for a plain '&lt;' range, so that turns into an exact version. The option that forces dependents to update is named ___experimentalUnsafeOptions_WILL_CHANGE_IN_PATCH. A changeset mixing ignored and normal packages throws. Finding commits may run git fetch --deepen, so CI needs remote access.

### code-hike/codehike

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/codehike/) · [upstream](https://github.com/code-hike/codehike)

MDX plugins and React components for code-heavy pages. It reads annotations out of code comments, turns marked headings, code and images into structured props, and gives helpers for token animation and scroll tracking.

- **Token-by-token code animation**: [`packages/codehike/src/utils/token-transitions.tsx:47`](../../data-and-backend/documentation/vendored/codehike/packages/codehike/src/utils/token-transitions.tsx#L47) `calculateTransitions`. Framework-free: snapshot the old tokens, diff them by text against the new ones, then get Web Animations keyframes. Groups neighbouring tokens that move the same way, staggers groups with a capped total time, and fades in new tokens after the moves.
- **Annotations from code comments**: [`packages/codehike/src/code/extract-annotations.tsx:6`](../../data-and-backend/documentation/vendored/codehike/packages/codehike/src/code/extract-annotations.tsx#L6) `splitAnnotationsAndCode`. Strips annotation comments from the shown code and returns names, ranges and arguments. Supports regex ranges and nested (start)/(end) pairs using one stack per name, with warnings for unmatched or empty pairs.
- **Markdown to structured sections**: [`packages/codehike/src/mdx/1.1.remark-list-to-section.ts:64`](../../data-and-backend/documentation/vendored/codehike/packages/codehike/src/mdx/1.1.remark-list-to-section.ts#L64) `listToSection`. Builds a nested tree from headings starting with ! or !! by depth, with single and list items, named code, images and values, so authors write plain Markdown and components get data.
- **Scroll position tracker**: [`packages/codehike/src/utils/scroller.tsx:11`](../../data-and-backend/documentation/vendored/codehike/packages/codehike/src/utils/scroller.tsx#L11) `Scroller`. Shrinks IntersectionObserver to a thin line at any chosen height, picks the most visible step when leaving one, and rebuilds the observer when the window height changes.
- Use it to: animate between two code snippets; annotate code from comments; scroll-linked code walkthrough; turn Markdown sections into typed React props
- Copy with it: `packages/codehike/src/mdx`; `packages/codehike/src/code`
- Needs: react; diff; @code-hike/lighter; @mdx-js/mdx for the MDX plugins
- Change: Install codehike and import codehike/utils/token-transitions or codehike/utils/selection. The animation file can also be copied alone with the diff package. See apps/web/components/smooth-pre.tsx for how a React component takes the snapshot before an update.
- Watch out: Move and fade durations are fixed fractions of 1, so you must scale them yourself, and prefers-reduced-motion is not checked in the animation file. The Scroller effect only depends on window height, so later changes to its other props are ignored. No removal animation: old tokens just vanish.

### docsifyjs/docsify

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/docsify/) · [upstream](https://github.com/docsifyjs/docsify)

Browser-only docs site: it fetches Markdown, renders it with marked, builds sidebar and routes on the fly. The search plugin fetches every sidebar page, indexes it by heading and stores the index in IndexedDB.

- **Search index builder**: [`src/plugins/search/search.js:235`](../../data-and-backend/documentation/vendored/docsify/src/plugins/search/search.js#L235) `genIndex`. Makes one record per heading, using the same slug order as the renderer so result links land on the right anchor even after skipped or repeated headings. Strips Markdown, keeps code and table text, and remembers the page title.
- **Search over the index**: [`src/plugins/search/search.js:47`](../../data-and-backend/documentation/vendored/docsify/src/plugins/search/search.js#L47) `search`. Escapes the query for both HTML and regex, ignores accents, scores title 3 and body 2, and returns a marked excerpt. Prepared text is cached in a WeakMap so repeat searches do not redo the escaping.
- **File and fragment includes**: [`src/core/render/embed.js:135`](../../data-and-backend/documentation/vendored/docsify/src/core/render/embed.js#L135) `prerenderEmbed`. Works on Markdown tokens instead of raw text, so includes work in paragraphs and table cells, keeps insert positions right when several includes expand, and caches per folder because relative paths differ.
- **SPA link-click test**: [`src/core/router/util.js:73`](../../data-and-backend/documentation/vendored/docsify/src/core/router/util.js#L73) `isCurrentContextNavigation`. Leaves modified clicks, non-left buttons, download links and target=_blank to the browser; small and free of docsify code.
- Use it to: docs site from Markdown without a build step; client-side full-text search over Markdown; include a file or code fragment inside a Markdown page; decide whether a link click should be handled by a SPA router
- Copy with it: `src/plugins/search/markdown-to-txt.js`; `src/core/render/utils.js`; `src/core/router/util.js`; `src/core/util/core.js`
- Needs: marked 18; dexie 4 for search storage; common-tags for includes
- Change: For a site, load the published package and configure it. To lift the search, replace window.marked, Docsify.slugify, Docsify.get and router.toURL with your own functions, and pass INDEXES in instead of using the module variable.
- Watch out: Search loops over all records with regular expressions, so large sites slow down; there is no stemming or typo tolerance. Records without a title are skipped, and excerpts for several keywords are simply joined together. Include fragment names go into a RegExp unescaped. Includes load one after another. Content appears only after JavaScript runs, which hurts SEO.

### fuma-nama/fumadocs

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/fumadocs/) · [upstream](https://github.com/fuma-nama/fumadocs)

Documentation framework for React apps. Its core package holds UI-free pieces: page tree, table of contents tracking and search index building.

- **Page tree builder**: [`packages/core/src/source/page-tree/builder.ts:89`](../../data-and-backend/documentation/vendored/fumadocs/packages/core/src/source/page-tree/builder.ts#L89) `createPageTreeBuilder`. Combines files with meta files that can order, exclude, flatten and link items. Ownership priorities keep a page from appearing twice, and it handles index pages, folder groups and locales.
- **Active heading tracker**: [`packages/core/src/toc.tsx:38`](../../data-and-backend/documentation/vendored/fumadocs/packages/core/src/toc.tsx#L38) `Observer`. Uses IntersectionObserver, falls back to the nearest heading above when none is visible, and re-renders only the components that subscribe.
- **Markdown to search sections**: [`packages/core/src/mdx-plugins/remark-structure.ts:108`](../../data-and-backend/documentation/vendored/fumadocs/packages/core/src/mdx-plugins/remark-structure.ts#L108) `remarkStructure`. Collects headings and the text under each one, ready to index.
- **Search documents with breadcrumbs**: [`packages/core/src/search/server/build-index.ts:54`](../../data-and-backend/documentation/vendored/fumadocs/packages/core/src/search/server/build-index.ts#L54) `buildDocuments`. Turns pages into index records and adds breadcrumbs from the page tree, cached per tree.
- Use it to: build a docs navigation tree from files; highlight the current heading while scrolling; split Markdown into searchable sections; add docs pages to a Next.js app
- Copy with it: `packages/core/src/source`; `packages/core/src/toc.tsx`; `packages/core/src/mdx-plugins/remark-structure.ts`
- Needs: react; unified/remark
- Change: Install fumadocs-core and keep your own UI. If you copy files instead, replace the @/ path alias.
- Watch out: toc.tsx uses React's useEffectEvent, so it needs a very recent React 19. The OpenAPI package was not read.

### googleapis/release-please

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/documentation/vendored/release-please/) · [upstream](https://github.com/googleapis/release-please)

Reads conventional commits on GitHub, keeps a release pull request up to date with version bumps and changelog, then tags and publishes a GitHub release once it is merged.

- **Monorepo release flow**: [`src/manifest.ts:318`](../../data-and-backend/documentation/vendored/release-please/src/manifest.ts#L318) `Manifest`. Builds one candidate per path, runs plugins, merges them into one pull request unless told otherwise, stops while an earlier merged release is untagged, and fills missing releases from tags.
- **Conventional commit parser**: [`src/commit.ts:449`](../../data-and-backend/documentation/vendored/release-please/src/commit.ts#L449) `parseConventionalCommits`. Handles squash commits holding several headers, nested commit blocks, and breaking-change notes with several paragraphs.
- **Version updater for any file**: [`src/updaters/generic.ts:77`](../../data-and-backend/documentation/vendored/release-please/src/updaters/generic.ts#L77) `Generic`. Finds marker comments on a line or around a block and rewrites the version, one part of it, or a date, so any file type can take part.
- Use it to: open release pull requests automatically; parse conventional commits; bump version numbers in any text file; release many packages from one repo
- Copy with it: `src/manifest.ts`; `src/commit.ts`; `src/updaters`
- Needs: @octokit/rest; @conventional-commits/parser; GitHub token
- Change: Run it as the CLI or GitHub Action. Import the parser or the Generic updater when you only need that part.
- Watch out: GitHub only in the code read. Commits that do not parse are skipped with only a debug log. The generic updater turns CRLF line endings into LF and replaces only the first version on each marked line.

### mdx-js/mdx

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/mdx/) · [upstream](https://github.com/mdx-js/mdx)

Compiler built as a unified pipeline: Markdown tree, then HTML tree, then JavaScript tree, then code. It runs plugins at each stage and has thin adapters for esbuild, Rollup, webpack, Node and React/Preact/Vue.

- **Compiler pipeline**: [`packages/mdx/lib/core.js:161`](../../data-and-backend/documentation/vendored/mdx/packages/mdx/lib/core.js#L161) `createProcessor`. Shows the exact order that works: parse, unravel, your remark plugins, HTML, your rehype plugins, JSX rewrite, stringify. Plain Markdown mode drops raw HTML instead of passing it through, and removed options fail with a migration link.
- **Component override rewrite**: [`packages/mdx/lib/plugin/recma-jsx-rewrite.js:62`](../../data-and-backend/documentation/vendored/mdx/packages/mdx/lib/plugin/recma-jsx-rewrite.js#L62) `recmaJsxRewrite`. Turns generated tags into lookups in props.components with the plain tag as default, tracks scope so locally defined components win, handles member names like &lt;a.b.c>, dashed tags, and adds clear errors for missing components.
- **Paragraph unwrapping**: [`packages/mdx/lib/plugin/remark-mark-and-unravel.js:19`](../../data-and-backend/documentation/vendored/mdx/packages/mdx/lib/plugin/remark-mark-and-unravel.js#L19) `remarkMarkAndUnravel`. Removes the paragraph around a lone component, which would otherwise give invalid nesting, and marks JSX the author wrote so a custom h1 affects # headings but not a literal &lt;h1>.
- **esbuild adapter with source positions**: [`packages/esbuild/lib/index.js:54`](../../data-and-backend/documentation/vendored/mdx/packages/esbuild/lib/index.js#L54) `esbuild`. Converts compiler messages into esbuild errors with line, column, length and line text, and inlines the source map.
- Use it to: compile MDX to JavaScript; let users override HTML tags with components in Markdown; render MDX from a database at run time; show MDX errors in an esbuild build
- Copy with it: `packages/mdx/lib`; `packages/remark-mdx/lib`
- Needs: unified 11; remark-parse; remark-rehype; remark-mdx; recma-build-jsx; rehype-recma; estree-walker; source-map
- Change: Install @mdx-js/mdx and the adapter for your bundler; copy a plugin only to change its behaviour. To run stored MDX, compile on the server with outputFormat function-body and call run in the client.
- Watch out: MDX is code: evaluate and run execute whatever is in the document, so never use them on text from untrusted users. evaluate builds a new component each time, so React remounts it; the source itself advises calling MDXContent(props) as a function. No tests in the local copy.

### Milkdown/milkdown

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/milkdown/) · [upstream](https://github.com/Milkdown/milkdown)

Plugin-based WYSIWYG Markdown editor built on ProseMirror and remark.

- **Keep the author's formatting on save**: [`packages/transformer/src/source/preserve.ts:82`](../../data-and-backend/documentation/vendored/milkdown/packages/transformer/src/source/preserve.ts#L82) `preserveSource`. Reuses the original text of blocks that did not change and serialises only edited ones, then checks the result and falls back when it does not match.
- **Stream Markdown into the editor**: [`packages/plugins/plugin-streaming/src/flush.ts:24`](../../data-and-backend/documentation/vendored/milkdown/packages/plugins/plugin-streaming/src/flush.ts#L24) `flushBuffer`. Parses the text so far and applies only the difference to the document, with insert rules for code blocks, tables and paragraphs. Half-written Markdown that fails to parse is skipped instead of throwing.
- **Real-time editing**: [`packages/plugins/plugin-collab/src/collab-service.ts:96`](../../data-and-backend/documentation/vendored/milkdown/packages/plugins/plugin-collab/src/collab-service.ts#L96) `CollabService`. Connects Yjs, keeps undo history across reconnects, and fills a template only when the shared document is empty.
- Use it to: add a WYSIWYG Markdown editor; stream AI text into an editor; edit Markdown together in real time; save Markdown without reformatting untouched parts
- Copy with it: `packages/transformer/src/source`; `packages/plugins/plugin-streaming/src`; `packages/plugins/plugin-collab/src`
- Needs: prosemirror; remark; yjs; y-prosemirror
- Change: Install the @milkdown packages and add the plugins you need. The preserve and streaming ideas can be ported to another ProseMirror editor by replacing the parser and serialiser calls.
- Watch out: Streaming parses the whole text again on each flush, so cost grows with length.

### mkdocs/mkdocs

**Reuse as is** · `BSD-2-Clause` · [local copy](../../data-and-backend/documentation/vendored/mkdocs/) · [upstream](https://github.com/mkdocs/mkdocs)

Python static docs generator with themes and plugins. It includes a small development server and a search index builder based on the standard HTML parser.

- **Live reload server**: [`mkdocs/livereload/__init__.py:94`](../../data-and-backend/documentation/vendored/mkdocs/mkdocs/livereload/__init__.py#L94) `LiveReloadServer`. Waits for edits to settle before rebuilding, holds page requests while a rebuild runs so half-built pages are not served, and tells the browser through a long poll instead of websockets.
- **Search index builder**: [`mkdocs/contrib/search/search_index.py:25`](../../data-and-backend/documentation/vendored/mkdocs/mkdocs/contrib/search/search_index.py#L25) `SearchIndex`. Makes one entry per page and one per heading so results link to the right section, and can prebuild the lunr index to save work in the browser.
- Use it to: docs site from a folder of Markdown; local preview server that reloads on change; build a search index from HTML pages
- Copy with it: `mkdocs/contrib/search/prebuild-index.js`
- Needs: watchdog; lunr (optional, for prebuilding); Node (optional)
- Change: For a docs site, install the package and write mkdocs.yml. To reuse the server, pass your own builder function and watched folders; the module imports nothing else from MkDocs.
- Watch out: After a failed rebuild, page requests keep waiting until the source is fixed. The server is for local use only, and its path clean-up does not treat backslashes, which may matter on Windows (not tested). Prebuilding with Node treats any stderr output as failure. The plugin system and navigation code were not read.

### oramasearch/orama

**Reuse as is** · `Apache-2.0` · [local copy](../../data-and-backend/documentation/vendored/orama/) · [upstream](https://github.com/oramasearch/orama)

In-memory search engine in TypeScript with keyword, vector and hybrid search.

- **Prefix and typo-tolerant word tree**: [`packages/orama/src/trees/radix.ts:14`](../../data-and-backend/documentation/vendored/orama/packages/orama/src/trees/radix.ts#L14) `RadixNode`. Stores words in a compact tree and supports exact, prefix and edit-distance lookup.
- **Keyword scoring and filters**: [`packages/orama/src/components/index.ts:594`](../../data-and-backend/documentation/vendored/orama/packages/orama/src/components/index.ts#L594) `searchByWhereClause`. Same file holds the ranked search with field boosts and the and, or and not filters.
- **Hybrid result merging**: [`packages/orama/src/methods/search-hybrid.ts:124`](../../data-and-backend/documentation/vendored/orama/packages/orama/src/methods/search-hybrid.ts#L124) `mergeAndRankResults`. Small function that scales text and vector scores by their maximum and adds them with weights, 0.5 each by default.
- **Vector lookup**: [`packages/orama/src/trees/vector.ts:38`](../../data-and-backend/documentation/vendored/orama/packages/orama/src/trees/vector.ts#L38) `findSimilarVectors`. Short cosine search with stored magnitudes and a similarity cut-off, enough for small sets.
- Use it to: add search that runs in the browser; typo-tolerant search; combine keyword and vector search; filter search results by field
- Copy with it: `packages/orama/src`
- Change: Install @orama/orama. Copy only the hybrid merge or the vector search if you already have an index.
- Watch out: Everything lives in memory. Vector search checks every item, and an all-zero vector divides by zero. With threshold 0 all words must match within one field. A hybrid weight of 0 is ignored and the default is used.

### Redocly/redocly-cli

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/redocly-cli/) · [upstream](https://github.com/Redocly/redocly-cli)

Command line tool and core library that lints, resolves and bundles OpenAPI, AsyncAPI and Arazzo files.

- **Typed document walker**: [`packages/core/src/walk.ts:142`](../../data-and-backend/documentation/vendored/redocly-cli/packages/core/src/walk.ts#L142) `walkDocument`. Visits each node once per type, follows $ref, supports nested visitors, and reports exact locations. Lint rules and the bundler both sit on it.
- **Reference resolver**: [`packages/core/src/resolve.ts:105`](../../data-and-backend/documentation/vendored/redocly-cli/packages/core/src/resolve.ts#L105) `BaseResolver`. Caches files, stops a remote document from reading local files, and checks the letter case of paths. resolveDocument in the same file loads all references in parallel.
- **Bundler rules**: [`packages/core/src/bundle/bundle-visitor.ts:142`](../../data-and-backend/documentation/vendored/redocly-cli/packages/core/src/bundle/bundle-visitor.ts#L142) `makeBundleVisitor`. Moves outside references into components, solves name clashes, and handles circular references, discriminators and security schemes.
- Use it to: bundle a split OpenAPI file into one; write custom API lint rules; resolve $ref links across files
- Copy with it: `packages/core/src`
- Needs: @redocly/openapi-core
- Change: Use @redocly/openapi-core as a dependency and write rules as plugins. The parts depend on each other, so copying one file is not practical.
- Watch out: In the discriminator mapping step, the first reference that cannot be resolved ends the loop, so later ones are not rewritten.

### scalar/scalar

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/apis/vendored/scalar/) · [upstream](https://github.com/scalar/scalar)

API platform monorepo: reference pages, API client, mock server and many small OpenAPI and JSON packages. The local copy lacks the packages read here.

- **Guard for fetching user-supplied URLs**: [`packages/json-magic/src/bundle/plugins/fetch-urls/fetch-public-url.ts:6`](../../data-and-backend/apis/vendored/scalar/packages/json-magic/src/bundle/plugins/fetch-urls/fetch-public-url.ts#L6) `fetchPublicUrl`. Resolves the host first, refuses private, loopback, link-local and tunnelled addresses, then connects only to the addresses it checked, so DNS cannot change in between. Redirects are refused.
- **Three-way JSON merge**: [`packages/json-magic/src/diff/merge.ts:49`](../../data-and-backend/apis/vendored/scalar/packages/json-magic/src/diff/merge.ts#L49) `merge`. Compares two change lists made from the same base, returns the changes that fit together and groups the ones that clash. The diff and apply files next to it are short and block prototype pollution.
- **Mock response builder**: [`packages/mock-server/src/routes/mock-any-response.ts:41`](../../data-and-backend/apis/vendored/scalar/packages/mock-server/src/routes/mock-any-response.ts#L41) `mockAnyResponse`. Picks status, content type and example from the OpenAPI document, honours the Prefer header, and covers JSON, XML and event streams.
- **Mock server setup**: [`packages/mock-server/src/create-openapi-mock-server.ts:111`](../../data-and-backend/apis/vendored/scalar/packages/mock-server/src/create-openapi-mock-server.ts#L111) `createOpenApiMockServer`. Builds a Hono app from the document with login checks, request validation, seed data and response hooks, trying more specific paths first.
- Use it to: run a mock API from an OpenAPI file; three-way merge of JSON documents; fetch user-supplied URLs safely; show an API reference page
- Copy with it: `packages/json-magic/src/diff`; `packages/json-magic/src/bundle/plugins/fetch-urls`
- Needs: hono; undici; @scalar/helpers
- Change: Install @scalar/mock-server or @scalar/json-magic. The two URL guard files are small enough to copy with undici; the diff folder also needs isPollutionKey from @scalar/helpers.
- Watch out: The block list does not name multicast, 198.18.0.0/15 or 240.0.0.0/4, so add them if they matter to you. The guard reads the whole body with no size limit. merge edits the change objects you pass in. Arrays are compared by position, so an insert near the start shows as many changes.

### semantic-release/semantic-release

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/semantic-release/) · [upstream](https://github.com/semantic-release/semantic-release)

Command-line shell for automated releases. It loads config, detects the CI system, refuses to release from pull requests, falls back to dry run outside CI, and hands the real work to the separate @semantic-release/core package.

- **Secret masking for logs**: [`lib/hide-sensitive.js:5`](../../data-and-backend/documentation/vendored/semantic-release/lib/hide-sensitive.js#L5) `toReplace`. Finds environment variables with names like token, key or webhook and masks each value in plain, encodeURI, encodeURIComponent and git-URL form, so a token inside a push URL is caught too. Skips values under 5 characters and GOPRIVATE.
- **Release safety checks**: [`index.js:22`](../../data-and-backend/documentation/vendored/semantic-release/index.js#L22) `resolveEnvCi`. Uses the PR branch for config on pull requests but never publishes from one, and turns on dry run when no CI is detected, so running it on a laptop is harmless.
- **Error catalogue**: [`lib/definitions/errors.js:60`](../../data-and-backend/documentation/vendored/semantic-release/lib/definitions/errors.js#L60) `EGITNOPERMISSION`. Every failure has a code, a short message and a details text with the fix and a docs link; a good pattern for any CLI.
- Use it to: automatic version and release notes in CI; hide secrets in log output; stop releases from running on pull requests; write helpful CLI error messages
- Copy with it: `lib/definitions/constants.js`
- Needs: @semantic-release/core; env-ci (through core); lodash-es; marked; marked-terminal; Node and Git on the CI machine
- Change: Use it as a dev dependency in CI with a release config. Copy only hide-sensitive.js for your own tools; drop lodash with three one-line replacements.
- Watch out: Version calculation, git tags, branches and plugin running are not here: they moved to @semantic-release/core, which is not in this library and was not read. hide-sensitive does not sort secrets by length, so if one secret is the start of another, the end of the longer one can stay visible. Secrets that go through a different encoding such as base64 are not masked.

### squidfunk/mkdocs-material

**Reuse as is** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/mkdocs-material/) · [upstream](https://github.com/squidfunk/mkdocs-material)

Theme and plugin set for MkDocs with search, navigation, blog, tags and privacy features. The front end is TypeScript with RxJS.

- **Self-host external assets**: [`material/plugins/privacy/plugin.py:71`](../../data-and-backend/documentation/vendored/mkdocs-material/material/plugins/privacy/plugin.py#L71) `PrivacyPlugin`. Finds outside styles, scripts and images in pages, CSS and JS, downloads them in parallel with a cache, and rewrites the links. Redirects are checked too, and saved .netrc passwords are never sent.
- **Navigation without reload**: [`src/templates/assets/javascripts/integrations/instant/index.ts:264`](../../data-and-backend/documentation/vendored/mkdocs-material/src/templates/assets/javascripts/integrations/instant/index.ts#L264) `setupInstantNavigation`. Uses the sitemap to decide which links it may take over, swaps only named page parts, cancels older requests, restores scroll on back, and falls back to a normal load on errors.
- Use it to: polished docs site theme; download outside fonts and scripts so the site makes no third-party requests; page changes without full reload on a static site
- Copy with it: `material/plugins/privacy/config.py`; `material/plugins/privacy/parser.py`
- Needs: mkdocs; requests; rxjs for the front end
- Change: Normally install the package and turn features on in mkdocs.yml. To lift the privacy step, keep the URL checks and rewriting and replace the MkDocs File and event hooks with your own build steps.
- Watch out: The local copy lacks the TypeScript and several plugins. The address check covers local names and IP addresses written in the URL; from the code read, a public name that resolves to a private address is not caught. Links starting with // are fetched over plain http. Failed downloads only log a warning, so the page keeps the outside link. Prefetching is off by default.

### algolia/docsearch

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/docsearch/) · [upstream](https://github.com/algolia/docsearch)

React search popup and chat panel for docs sites that use Algolia, with a plain JavaScript wrapper and adapters for Docusaurus and Starlight.

- **Merge facet filters**: [`packages/docsearch-react/src/utils/mergeFacetFilters.ts:119`](../../data-and-backend/documentation/vendored/docsearch/packages/docsearch-react/src/utils/mergeFacetFilters.ts#L119) `mergeFacetFilters`. Joins values of the same facet with OR and different facets with AND, while leaving exclusions and rules written as AND alone. Nearly standalone.
- **Recent items store**: [`packages/docsearch-react/src/stored-searches.ts:33`](../../data-and-backend/documentation/vendored/docsearch/packages/docsearch-react/src/stored-searches.ts#L33) `createStoredSearches`. Keeps a short newest-first list without duplicates and drops highlight data before saving; the storage helper under it frees space when the browser quota is full.
- **Keyboard shortcuts**: [`packages/docsearch-core/src/useDocSearchKeyboardEvents.ts:42`](../../data-and-backend/documentation/vendored/docsearch/packages/docsearch-core/src/useDocSearchKeyboardEvents.ts#L42) `useDocSearchKeyboardEvents`. Handles Ctrl or Cmd+K, / and Escape, ignores / while someone is typing, and looks inside shadow DOM to know that.
- Use it to: search popup for a docs site with Ctrl+K; remember recent searches in the browser; combine facet filters from the page and the user
- Copy with it: `packages/docsearch-react/src/utils/facets.ts`; `packages/docsearch-react/src/utils/storage.ts`; `packages/docsearch-core/src/useKeyboardShortcuts.ts`
- Needs: React; algoliasearch with an Algolia account
- Change: If you use Algolia, install the published package. Otherwise take the three small parts and write your own popup; the main popup is tied to Algolia queries.
- Watch out: The local copy has only the website, examples and adapter setup, not the packages. When storage is full, the clean-up removes the largest DocSearch entries first, which can be saved chats. The popup component itself was not read.
- README says otherwise: The catalogue text says "Crawler and search UI", but no crawler was found in the file list of this repo; crawling is separate.

### arc53/DocsGPT

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/DocsGPT/) · [upstream](https://github.com/arc53/DocsGPT)

Python document chatbot with ingestion, several chunkers, keyword and vector retrieval, and agent workflows. Its safe URL fetcher and ranking code are useful outside the app.

- **Safe outgoing request**: [`docsgpt/security/safe_url.py:700`](../../data-and-backend/documentation/vendored/DocsGPT/docsgpt/security/safe_url.py#L700) `pinned_request`. Resolves the name once, checks every address, then connects to the checked address while keeping the original host name, so DNS cannot change in between. Redirects are off, and size and total time are capped.
- **Rank fusion with a per-document cap**: [`docsgpt/retriever/lexical_rank.py:249`](../../data-and-backend/documentation/vendored/DocsGPT/docsgpt/retriever/lexical_rank.py#L249) `rrf`. Merges ranked lists by position instead of raw score, and soft_cap beside it stops one long document from taking all the slots while still filling them.
- **Token-limited chunker**: [`docsgpt/parser/chunking_strategies.py:184`](../../data-and-backend/documentation/vendored/DocsGPT/docsgpt/parser/chunking_strategies.py#L184) `RecursiveChunker`. Cuts at paragraph, line, sentence, then word, keeps source offsets, and checks the joined chunk again because token counts can grow at the seams.
- **Retry decision for LLM errors**: [`docsgpt/agents/workflows/retry.py:242`](../../data-and-backend/documentation/vendored/DocsGPT/docsgpt/agents/workflows/retry.py#L242) `classify_failure`. Retries rate limits, timeouts and server errors but never quota or context-length errors; the same file reads retry-after headers in ms, seconds or date form.
- Use it to: fetch user-supplied URLs without reaching the private network; split documents into chunks by token count; combine keyword and vector search results; decide whether an LLM error should be retried
- Copy with it: `docsgpt/parser/tokenization.py`; `docsgpt/error.py`
- Needs: requests; urllib3; httpx2; anyio; pydantic
- Change: safe_url and rrf are the easiest to lift. The chunkers use the app's Document class and token counter, so pass in your own. Rename error classes in retry.py, since it matches on exception class names.
- Watch out: The local copy has only the app shell and agents, not retrieval, parsing or security. Keyword ranking needs an index inside the vector store and returns nothing until it is ready. Retry waits are fixed (2, 10, 30 seconds) with no random spread. No code was run.

### backstage/backstage

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/documentation/vendored/backstage/) · [upstream](https://github.com/backstage/backstage)

Developer portal in TypeScript. The reusable backend code is a Knex-based distributed scheduler, a polling pipeline that claims database rows and processes them, and a permission layer whose policies return conditions that each plugin turns into either a database filter or an in-memory check.

- **Distributed task scheduler worker**: [`packages/backend-defaults/src/entrypoints/scheduler/lib/TaskWorker.ts:49`](../../data-and-backend/documentation/vendored/backstage/packages/backend-defaults/src/entrypoints/scheduler/lib/TaskWorker.ts#L49) `TaskWorker`. Claims a run with one UPDATE where current_run_ticket is null, so only one host runs it. Re-reads the ticket while running and aborts if it was lost, releases only with its own ticket, separates shutdown, timeout and lost-ticket aborts, and does interval, cron and manual cadences on Postgres, MySQL and SQLite.
- **Low/high watermark task pipeline**: [`plugins/catalog-backend/src/processing/TaskPipeline.ts:66`](../../data-and-backend/documentation/vendored/backstage/plugins/catalog-backend/src/processing/TaskPipeline.ts#L66) `startTaskPipeline`. Small generic loop: tops up work when in-flight items fall to the low mark, wakes as soon as a task finishes through a barrier instead of waiting for the poll timer, survives loader and task errors, and returns a stop function.
- **Batch claim of due rows**: [`plugins/catalog-backend/src/database/DefaultProcessingDatabase.ts:185`](../../data-and-backend/documentation/vendored/backstage/plugins/catalog-backend/src/database/DefaultProcessingDatabase.ts#L185) `getProcessableEntities`. Selects due rows FOR UPDATE SKIP LOCKED and pushes next_update_at forward in the same transaction, so parallel workers do not take the same rows and a crashed worker's rows come back by themselves.
- **Permission conditions to query filter**: [`plugins/permission-node/src/integration/createConditionTransformer.ts:75`](../../data-and-backend/documentation/vendored/backstage/plugins/permission-node/src/integration/createConditionTransformer.ts#L75) `createConditionTransformer`. Walks nested allOf/anyOf/not conditions, validates each rule's parameters and maps it to a query fragment, so list endpoints filter in the database while single items use the same rules in memory.
- Use it to: run a scheduled job once across many server instances; database-backed work queue with SKIP LOCKED; row-level permissions as conditional decisions; keep N background tasks in flight; software catalog ingestion loop
- Copy with it: `packages/backend-defaults/src/entrypoints/scheduler/lib/TaskStatePoller.ts`; `packages/backend-defaults/src/entrypoints/scheduler/lib/PluginTaskSchedulerJanitor.ts`; `packages/backend-defaults/src/entrypoints/scheduler/lib/util.ts`; `packages/backend-defaults/src/entrypoints/scheduler/lib/types.ts`; `packages/backend-defaults/migrations/scheduler`; `plugins/permission-node/src/integration/createPermissionIntegrationRouter.ts`; `plugins/permission-node/src/integration/util.ts`; `plugins/permission-node/src/integration/permissionRuleParams.ts`
- Needs: knex; luxon; cron; uuid; PostgreSQL, MySQL or SQLite
- Change: Take TaskPipeline.ts first: drop the withActiveSpan tracing call and it stands alone. For the scheduler, copy the lib folder with its three migrations and replace LoggerService and the @backstage/errors classes. Inside Backstage, use the published packages instead.
- Watch out: The pipeline swallows errors from both callbacks on purpose, so log inside them. SQLite skips row locking in getProcessableEntities, so use it with one process only. Cron times come from the host's local time zone in CronTime. A run that outlives its timeout is only signalled through AbortSignal; a function that ignores the signal keeps running.

### BookStackApp/BookStack

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/BookStack/) · [upstream](https://github.com/BookStackApp/BookStack)

Laravel wiki with books, chapters and pages. Permissions are worked out ahead of time into one table, so lists, search and pages can all be filtered inside the query.

- **Permission filter for list queries**: [`app/Permissions/PermissionApplicator.php:97`](../../data-and-backend/documentation/vendored/BookStack/app/Permissions/PermissionApplicator.php#L97) `restrictEntityQuery`. Adds one condition to any query using a precomputed permission table, so counts and paging stay right; sibling methods cover drafts and records linked to a page.
- **Precomputed permission table**: [`app/Permissions/JointPermissionBuilder.php:21`](../../data-and-backend/documentation/vendored/BookStack/app/Permissions/JointPermissionBuilder.php#L21) `JointPermissionBuilder`. Rebuilds rows for one item, one role or everything in chunks, which moves the slow inheritance work from read time to write time.
- **Outgoing URL allow-list**: [`app/Util/SsrUrlValidator.php:51`](../../data-and-backend/documentation/vendored/BookStack/app/Util/SsrUrlValidator.php#L51) `urlMatchesPattern`. Matches scheme, host and path with wildcards, rejects encoded slashes in the host, and ignores user info, query and fragment. Small and nearly framework-free.
- **HTML clean-up**: [`app/Util/HtmlContentFilter.php:51`](../../data-and-backend/documentation/vendored/BookStack/app/Util/HtmlContentFilter.php#L51) `filterOutScriptsFromDocument`. Removes scripts, event attributes, script and data links and risky SVG attributes with XPath before an HTML Purifier allow-list runs, so there are two layers.
- Use it to: wiki with inherited page permissions; filter list queries by permission in SQL; allow-list for outgoing URLs; clean user HTML before showing it; map login-provider groups to app roles
- Copy with it: `app/Permissions/EntityPermissionEvaluator.php`; `app/Permissions/MassEntityPermissionEvaluator.php`; `app/Util/HtmlPurifier`
- Needs: PHP and Laravel; ezyang/htmlpurifier; a SQL database
- Change: Copy the idea of one row per item and role with a status column, then rename the book, chapter and page levels to your own parent types. Call the rebuild whenever a parent, role or owner changes.
- Watch out: The local copy lacks the whole permissions, search and entity code. In the part read, the full rebuild empties the table first and no transaction was seen, so readers may briefly lose access. The URL check does not look at DNS results or redirects, so an allowed host can still point to a private address.

### bump-sh/cli

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/cli/) · [upstream](https://github.com/bump-sh/cli)

oclif command line client for the bump.sh service. Locally it loads API definitions with their $ref files and applies overlays; diffing, changelogs and hosting are HTTP calls to bump.sh.

- **OpenAPI Overlay engine**: [`src/core/overlay.ts:8`](../../data-and-backend/documentation/vendored/cli/src/core/overlay.ts#L8) `Overlay`. Resolves each action's JSONPath target to concrete paths, deletes matches in reverse order so array indexes stay right, appends arrays, removes duplicate enum values after a merge, and warns when a target matches nothing.
- **API definition loader**: [`src/definition.ts:57`](../../data-and-backend/documentation/vendored/cli/src/definition.ts#L57) `API`. Loads a file or URL with every external reference while keeping the raw text beside the parsed form, treats Markdown references as text, checks the version against bundled schemas, and keeps YAML comments when it writes an overlaid file.
- Use it to: apply an OpenAPI Overlay file; load an API spec with all external references; detect OpenAPI, AsyncAPI or Arazzo version; patch an OpenAPI file without editing it
- Copy with it: `src/core/schemas`
- Needs: jsonpathly; mergician; @apidevtools/json-schema-ref-parser; @stoplight/yaml; @oclif/core
- Change: Take src/core/overlay.ts alone if you only need overlays: replace the debug calls and the two types imported from definition.ts, and collect warnings instead of writing to stderr. Clone the spec first, because it is edited in place.
- Watch out: A failed update is only printed to stderr and the run continues, so a broken overlay can look successful. Object merges append arrays, so running the same overlay twice duplicates entries other than enum. Diff polls the service and gives up when its counter runs out.
- README says otherwise: The diff and changelog features are not computed here: src/core/diff.ts posts both files to the bump.sh API and polls for the answer.

### facebook/docusaurus

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/docusaurus/) · [core code](../../data-and-backend/documentation/vendored/facebook-docusaurus/) · [upstream](https://github.com/meta/docusaurus)

React static site generator for documentation. The reusable logic is in the link checker, the sidebar generator and the git date helpers.

- **Broken link and anchor checker**: [`packages/docusaurus/src/server/brokenLinks.ts:70`](../../data-and-backend/documentation/vendored/facebook-docusaurus/packages/docusaurus/src/server/brokenLinks.ts#L70) `createBrokenLinksHelper`. Tries decoded, encoded and trailing-slash forms, checks a fast set before slow route matching, caches matches, checks #anchors too, and points out links broken on many pages as probably coming from the layout.
- **Sidebar from a folder tree**: [`packages/docusaurus-plugin-content-docs/src/sidebars/generator.ts:48`](../../data-and-backend/documentation/vendored/facebook-docusaurus/packages/docusaurus-plugin-content-docs/src/sidebars/generator.ts#L48) `DefaultSidebarItemsGenerator`. Turns docs into nested categories, reads _category_ files, picks a folder's index page by convention, and sorts by position and then by file name.
- **Git dates for a file**: [`packages/docusaurus-utils/src/vcs/gitUtils.ts:59`](../../data-and-backend/documentation/vendored/facebook-docusaurus/packages/docusaurus-utils/src/vcs/gitUtils.ts#L59) `getFileCommitDate`. Runs git log through a queue, switches signature output off, follows renames for the oldest commit, and handles untracked files.
- Use it to: check broken links and anchors in a static site; build a docs sidebar from folders; show last updated dates from git
- Copy with it: `packages/docusaurus/src/server/brokenLinks.ts`; `packages/docusaurus-plugin-content-docs/src/sidebars/generator.ts`; `packages/docusaurus-utils/src/vcs/gitUtils.ts`
- Needs: lodash; react-router-config; @docusaurus/utils; @docusaurus/logger; git
- Change: For a full docs site, install Docusaurus. To reuse the link checker, replace matchRoutes with your router's matcher and pass in the links and anchors collected from each page.
- Watch out: The date helper starts one git process per file, which is slow on big sites. The link checker only sees links the renderer reports to it.

### hoppscotch/hoppscotch

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/hoppscotch/) · [upstream](https://github.com/hoppscotch/hoppscotch)

Open-source API client with web app, backend and CLI. The useful parts are the cURL importer, variable expansion and the ordered collection tree.

- **cURL command importer**: [`packages/hoppscotch-common/src/helpers/curl/curlparser.ts:43`](../../data-and-backend/documentation/vendored/hoppscotch/packages/hoppscotch-common/src/helpers/curl/curlparser.ts#L43) `parseCurlCommand`. Reads method, headers, auth, cookies, form data and -G queries. A first pass lifts balanced JSON out of the data arguments so quotes and spaces in it survive. It has a large test file.
- **Nested ordered tree in Postgres**: [`packages/hoppscotch-backend/src/team-collection/team-collection.service.ts:761`](../../data-and-backend/documentation/vendored/hoppscotch/packages/hoppscotch-backend/src/team-collection/team-collection.service.ts#L761) `changeParentAndUpdateOrderIndex`. Moves folders between parents while keeping sibling order, with row locks, a check against moving a folder into itself, and retries on deadlocks.
- **Variable expansion**: [`packages/hoppscotch-data/src/environment/index.ts:121`](../../data-and-backend/documentation/vendored/hoppscotch/packages/hoppscotch-data/src/environment/index.ts#L121) `parseTemplateStringE`. Expands &lt;&lt;name>> variables, including variables inside variables, with a loop limit, secret masking and an error value instead of a throw.
- Use it to: import a cURL command as a request; expand variables inside requests; reorder nested folders safely in a database; build an API client
- Copy with it: `packages/hoppscotch-common/src/helpers/curl`
- Needs: fp-ts; yargs-parser; @hoppscotch/data; Prisma; PostgreSQL
- Change: Copy the curl folder, fix the ~ import alias and map its result to your own request type. For the tree, take the locking and order logic and rewrite the Prisma calls for your tables.
- Watch out: The cURL parser does not decode escapes in $'...' strings, never marks a form part as a file, and may throw on bad percent encoding. The backend file is large and tied to its own error codes and events.

### infiniflow/ragflow

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/documentation/vendored/ragflow/) · [upstream](https://github.com/infiniflow/ragflow)

RAG platform whose backend is now Go. The model sees every passage with a number, and Go code turns the numbers it writes back into a clean reference list. Separate packages parse PDFs, chunk text and tables, and search several engines.

- **Citation resolver**: [`internal/agentic_rag/citations.go:502`](../../data-and-backend/documentation/vendored/ragflow/internal/agentic_rag/citations.go#L502) `ResolveCitations`. Drops [ID:n] markers for passages the model was never shown, renumbers the rest to the list you ship, and leaves [1] inside URLs alone. ExpandCommaCitations in the same file splits merged markers such as [ID:4, ID:9], which otherwise show up as plain text.
- **Registry of passages shown to the model**: [`internal/agentic_rag/evidence_registry.go:38`](../../data-and-backend/documentation/vendored/ragflow/internal/agentic_rag/evidence_registry.go#L38) `EvidenceRegistry`. Gives each chunk one stable number in first-seen order, behind a mutex. ServeText hashes the text so an agent loop can avoid resending a passage it already has, while a different snippet of the same chunk still counts as new.
- **Table splitter for chunking**: [`internal/ingestion/component/chunker/table_split.go:57`](../../data-and-backend/documentation/vendored/ragflow/internal/ingestion/component/chunker/table_split.go#L57) `splitLargeTable`. Splits only between whole rows, never through a merged cell (it repeats the check because spans can chain), copies header and caption into each part and recalculates header rowspans. Returns row ranges so page positions stay aligned.
- **MCP HTTP handler**: [`internal/mcp/http.go:72`](../../data-and-backend/documentation/vendored/ragflow/internal/mcp/http.go#L72) `NewHandler`. Checks loopback Host and Origin before authentication on both transports, ties each SSE session to the user who opened it, limits bodies to 1 MB, and ends all requests when the handler closes.
- Use it to: make LLM citations checkable against retrieved chunks; split a large table into chunks for RAG; join PDF tables that continue on the next page; host an MCP server over HTTP and SSE in Go
- Copy with it: `internal/mcp/server.go`; `internal/mcp/connector.go`
- Needs: Go (version in go.mod, README says 1.27); github.com/modelcontextprotocol/go-sdk for the MCP part; zap for the table splitter
- Change: Take citations.go together with evidence_registry.go; they need only the standard library plus the WebResult type from the same package. For the table splitter, supply your own TableData/TableCell types, RenderTableHTML and a token counter. In the MCP handler replace permission.UserIDFromContext and permission.WithIdentity with your own identity helpers.
- Watch out: The local copy has only deployment files, templates and internal/mcp. A table row larger than the token budget is still kept whole, and the repeated header is not counted, so a chunk can exceed the limit. The MCP handler keeps SSE sessions in memory, so it needs sticky routing with several servers. The full backend needs CGO and native libraries. Older guides describing rag/nlp Python files no longer match this repo.

### onyx-dot-app/onyx

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/onyx/) · [upstream](https://github.com/onyx-dot-app/onyx)

Enterprise search and chat over company sources, with a Python backend and a web app. Folders named ee use a separate paid licence; the rest is MIT.

- **Streaming citations**: [`backend/onyx/chat/citation_processor.py:187`](../../data-and-backend/documentation/vendored/onyx/backend/onyx/chat/citation_processor.py#L187) `DynamicCitationProcessor`. Holds back half-finished markers, skips code blocks, handles full-width brackets, and gives the same text however the stream is cut. Unknown numbers are dropped and each source is announced once, before its link.
- **Connector loop**: [`backend/onyx/connectors/connector_runner.py:76`](../../data-and-backend/documentation/vendored/onyx/backend/onyx/connectors/connector_runner.py#L76) `ConnectorRunner`. Gives all source types one output shape: batches of documents, parent folders before children, single failures reported without stopping, and one checkpoint at the end.
- **Access list for a user**: [`backend/onyx/access/access.py:125`](../../data-and-backend/documentation/vendored/onyx/backend/onyx/access/access.py#L125) `_get_acl_for_user`. Returns the set of tags a user matches, including old email addresses and the public tag, so search can filter by simple overlap.
- **Widget proxy with exact origins**: [`examples/widget-proxy/src/server.ts:48`](../../data-and-backend/documentation/vendored/onyx/examples/widget-proxy/src/server.ts#L48) `applyCors`. Answers only listed origins, while the same server caps the body at 1 MB, keeps the API key server-side and forwards only two response headers.
- Use it to: turn [1] markers into links while an answer streams; pull documents from outside sources in batches with checkpoints; limit search results to what a user may see; keep an API key off the page behind a small proxy
- Copy with it: `backend/onyx/connectors/interfaces.py`; `examples/widget-proxy/src/routes.ts`; `examples/widget-proxy/src/config.ts`
- Needs: pydantic models from the backend; Node for the proxy
- Change: For citations, replace SearchDoc and CitationInfo with your own types and pass a number-to-document map per turn. For the proxy, write the authenticate hook before exposing it.
- Watch out: The local copy has no backend code. Group-based access and filtering after the query live in the ee folders, so do not copy those. A connector that raises an error ends the whole run. Requests without an Origin header pass the origin check and rely on authentication.

### rapi-doc/RapiDoc

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/RapiDoc/) · [upstream](https://github.com/rapi-doc/RapiDoc)

OpenAPI and Arazzo viewer as Lit web components. The reusable part is its plain JavaScript utilities: schema merging and samples, an in-browser mock, and a small runtime that sends OpenAPI operations as agent tools.

- **OpenAPI request builder and tool runner**: [`packages/rapidoc/src/utils/mcp/runtime.js:363`](../../data-and-backend/documentation/vendored/RapiDoc/packages/rapidoc/src/utils/mcp/runtime.js#L363) `buildRequest`. Imports nothing and needs only fetch. Refuses "." and ".." as path values, reports missing path parameters by name, handles allowReserved, cookies and form bodies, and limits URLs computed at run time to known hosts, which blocks a common SSRF route. createMcpRuntime wraps it for tool calls.
- **allOf merge**: [`packages/rapidoc/src/utils/schema-utils.js:829`](../../data-and-backend/documentation/vendored/RapiDoc/packages/rapidoc/src/utils/schema-utils.js#L829) `flattenAllOf`. Handles nested and circular allOf, joins required lists, merges a property defined twice, keeps oneOf/anyOf as choices, lets the schema own title win, and caches results.
- **Sample generator with limits**: [`packages/rapidoc/src/utils/schema-utils.js:676`](../../data-and-backend/documentation/vendored/RapiDoc/packages/rapidoc/src/utils/schema-utils.js#L676) `schemaToSampleObj`. Always goes 8 levels deep, then continues only while there is no cycle and under 1000 visited schemas, so very connected specs such as Stripe do not blow up.
- **In-browser mock server**: [`packages/rapidoc/src/utils/mock-interceptor.js:459`](../../data-and-backend/documentation/vendored/RapiDoc/packages/rapidoc/src/utils/mock-interceptor.js#L459) `enableMockServer`. Patches both fetch and XMLHttpRequest, passes unmatched calls through, supports delays and streamed responses, and restores the originals when the last mock is off.
- Use it to: call any OpenAPI operation from an AI agent; turn an OpenAPI spec into an MCP server; merge allOf in a JSON Schema; generate an example body from an OpenAPI schema; mock an API in the browser from its spec
- Needs: none for runtime.js; common-utils.js next to schema-utils.js; lit 3 and marked 18 for the full viewer
- Change: Copy runtime.js alone and build its manifest with manifest.js from the same folder, or write a small manifest of your own. For the viewer, install the rapidoc package.
- Watch out: src/utils is missing from the local copy, so the local templates and components cannot be used by themselves. runtime.js has no timeout or retry unless you pass your own fetch, sends multipart bodies as JSON, and puts structured query objects in as JSON text rather than following OpenAPI style and explode. The XHR mock calls the original open first and does not fire every event a real request does.

### Redocly/redoc

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/redoc/) · [upstream](https://github.com/Redocly/redoc)

React component and standalone script that renders API reference pages. The local copy holds only the entry components; search and parsing are upstream.

- **Search over API operations**: [`src/services/search/engine/index.ts:21`](../../data-and-backend/documentation/vendored/redoc/src/services/search/engine/index.ts#L21) `SearchEngine`. Gets candidates from FlexSearch, then ranks them itself, looks inside schema fields, merges repeated shared fields, links straight to the match, and falls back to a scan.
- **Match scoring**: [`src/services/search/engine/score.ts:73`](../../data-and-backend/documentation/vendored/redoc/src/services/search/engine/score.ts#L73) `scoreMatch`. Clear tiers for exact, prefix and partial title matches plus how many query words are covered.
- **Protobuf loader with imports**: [`src/services/proto/parse-proto.ts:53`](../../data-and-backend/documentation/vendored/redoc/src/services/proto/parse-proto.ts#L53) `parseProto`. Resolves imports through a callback, includes the common Google types, and reports missing or ambiguous imports.
- Use it to: show API reference docs from OpenAPI; search inside API docs; load protobuf files in JavaScript
- Copy with it: `src/services/search/engine`; `src/services/proto`
- Needs: react; flexsearch; protobufjs; @redocly/theme
- Change: To show docs, embed the published redoc package. To reuse search, feed the engine your own operation records in place of Redoc's.
- Watch out: @redocly/theme is a separate package whose licence was not checked.

### shuding/nextra

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/nextra/) · [upstream](https://github.com/shuding/nextra)

Next.js framework for MDX docs and blogs. The reusable parts are the type documentation generator and the page map code.

- **API tables from TypeScript**: [`packages/nextra/src/server/tsdoc/base.ts:69`](../../data-and-backend/documentation/vendored/nextra/packages/nextra/src/server/tsdoc/base.ts#L69) `generateDefinition`. Takes a snippet of TypeScript and returns its fields or function signatures with types, descriptions, tags and optional flags. It can flatten nested objects and explains itself when a type resolves to any.
- **Sidebar order from _meta**: [`packages/nextra/src/server/page-map/normalize.ts:12`](../../data-and-backend/documentation/vendored/nextra/packages/nextra/src/server/page-map/normalize.ts#L12) `normalizePageMap`. Applies _meta order and titles, adds separators, menus and outside links, and fails with a clear message when a key points to a missing page.
- **Table of contents with rich headings**: [`packages/nextra/src/server/rehype-plugins/rehype-extract-toc-content.ts:149`](../../data-and-backend/documentation/vendored/nextra/packages/nextra/src/server/rehype-plugins/rehype-extract-toc-content.ts#L149) `rehypeExtractTocContent`. Exports heading content as JSX, so code and formatting survive in the table of contents and the page reuses the same nodes.
- Use it to: generate props tables from TypeScript types; build a sidebar from files and _meta settings; make a docs site with Next.js
- Copy with it: `packages/nextra/src/server/tsdoc`; `packages/nextra/src/server/page-map`
- Needs: ts-morph; typescript; zod; next
- Change: Install nextra for a site. For props tables alone, copy the tsdoc folder and render the returned objects with your own table.
- Watch out: The generator expects tsconfig.json in the working directory and reuses one virtual file, so treat it as build-time code. The page map code uses an internal Next.js path helper that may move between versions.

### sphinx-doc/sphinx

**Adapt** · `BSD-2-Clause` · [local copy](../../data-and-backend/documentation/vendored/sphinx/) · [upstream](https://github.com/sphinx-doc/sphinx)

Python documentation generator with cross-references, API docs from code, and a built-in search that runs in the browser without a server.

- **Link checker**: [`sphinx/builders/linkcheck.py:366`](../../data-and-backend/documentation/vendored/sphinx/sphinx/builders/linkcheck.py#L366) `HyperlinkAvailabilityCheckWorker`. Tries HEAD then a streamed GET, checks that the anchor exists while downloading as little as possible, and slows down per host after a 429 using Retry-After or doubling waits. A 503 is not reported as broken.
- **Static search index**: [`sphinx/search/__init__.py:262`](../../data-and-backend/documentation/vendored/sphinx/sphinx/search/__init__.py#L262) `IndexBuilder`. Maps stemmed words to page numbers, stores a single number instead of a list for words on one page, keeps title words apart, and can update page by page. Falls back to the unstemmed word when stemming would lose it.
- Use it to: check all links in a site or document set; respect rate limits when checking many URLs; build a compact static search index with stemming
- Copy with it: `sphinx/util/requests.py`; `sphinx/search/en.py`
- Needs: requests; docutils; snowballstemmer
- Change: For links, use the linkcheck builder if you already use Sphinx; otherwise lift the worker with its queue and replace Config with a small settings object. For search, replace the docutils node visitor with your own text extractor.
- Watch out: The local copy has the top-level and search modules but not the link checker. A Retry-After value is obeyed however long it is; the timeout setting limits only the doubling waits. The index stores no word positions, so there is no phrase search.

### swagger-api/swagger-ui

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/apis/vendored/swagger-ui/) · [upstream](https://github.com/swagger-api/swagger-ui)

React and Redux app that renders OpenAPI specs and sends test requests. Everything, including core features, is a plugin that can add or wrap state, actions, selectors and components.

- **Plugin system**: [`src/core/system.js:33`](../../data-and-backend/apis/vendored/swagger-ui/src/core/system.js#L33) `Store`. Plugins can wrap an existing action, selector or React component and call the original, or be loaded later with register; errors in plugin actions become state instead of crashing the page.
- **URL sanitiser**: [`src/core/utils/url.js:41`](../../data-and-backend/apis/vendored/swagger-ui/src/core/utils/url.js#L41) `sanitizeUrl`. Parses with the URL class instead of a regex, blocks javascript:, data: and vbscript:, keeps relative paths relative, and has no dependencies.
- **Schema sample generator**: [`src/core/plugins/json-schema-2020-12-samples/fn/main.js:18`](../../data-and-backend/apis/vendored/swagger-ui/src/core/plugins/json-schema-2020-12-samples/fn/main.js#L18) `sampleFromSchemaGeneric`. Produces JSON or XML samples from modern schemas, keeps room for required properties when maxProperties is set, and handles XML names, attributes and namespaces.
- **OAuth2 request start**: [`src/core/oauth2-authorize.js:6`](../../data-and-backend/apis/vendored/swagger-ui/src/core/oauth2-authorize.js#L6) `authorize`. Covers all OAuth2 flows for both Swagger 2 and OpenAPI 3 names, relative authorization URLs, extra query parameters and PKCE.
- Use it to: interactive API docs from an OpenAPI file; plugin system for a React app; clean untrusted URLs before using them in links; example value from JSON Schema 2020-12; OAuth2 login flows in API docs
- Copy with it: `src/core/utils/index.js`; `src/core/utils/combine-reducers.ts`; `src/core/window.js`
- Needs: react 16.8 to 19; redux; immutable; swagger-client; url-parse; lodash
- Change: Embed the published swagger-ui-dist or swagger-ui-react and extend it with plugins. Copy only url.js and the samples folder on their own.
- Watch out: The local copy lacks most components and plugins, including auth actions and the 2020-12 sample code. The OAuth state value is only the base64 of the current date, so it can be guessed; do not copy that for a real login. persistAuthorization writes tokens to localStorage in plain text. PKCE is off unless configured.

### thomvaill/log4brains

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/documentation/vendored/log4brains/) · [upstream](https://github.com/thomvaill/log4brains)

Tool that manages architecture decision records as Markdown files and publishes them as a website.

- **Edit Markdown in place**: [`packages/core/src/lib/cheerio-markdown/CheerioMarkdown.ts:18`](../../data-and-backend/documentation/vendored/log4brains/packages/core/src/lib/cheerio-markdown/CheerioMarkdown.ts#L18) `CheerioMarkdown`. Finds elements with CSS-style queries on the rendered page, then changes only the matching source lines, so the rest of the file stays as written.
- **Read and set header fields**: [`packages/core/src/adr/domain/MarkdownBody.ts:101`](../../data-and-backend/documentation/vendored/log4brains/packages/core/src/adr/domain/MarkdownBody.ts#L101) `setHeaderMetadata`. Reads and writes a title and 'Status: x' list items in plain Markdown, adding the list or item when it is missing.
- **Guess the web link of a repository**: [`packages/core/src/infrastructure/config/guessGitRepositoryConfig.ts:19`](../../data-and-backend/documentation/vendored/log4brains/packages/core/src/infrastructure/config/guessGitRepositoryConfig.ts#L19) `guessGitRepositoryConfig`. Reads the git remote, turns SSH addresses into https and picks the right file link pattern for each host.
- Use it to: keep architecture decision records in git; edit one line of Markdown without reformatting the file; link a file to its page on GitHub, GitLab or Bitbucket
- Copy with it: `packages/core/src/lib/cheerio-markdown`
- Needs: cheerio 1.0.0-rc.3; markdown-it; git-url-parse; parse-git-config
- Change: Copy the cheerio-markdown folder for line edits. Use the published CLI if you want the whole record tool.
- Watch out: replaceText works on the first line of an element each time round its loop, so text over several lines is not handled properly. Sub-lists are not supported. Decision dates run git log once per file. It pins an old cheerio release candidate.

### usebruno/bruno

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/bruno/) · [upstream](https://github.com/usebruno/bruno)

Desktop and CLI API client that stores requests as text files. The valuable packages are its converters between API formats, the .bru parser written as an Ohm grammar, and the request helpers.

- **Postman script translator**: [`packages/bruno-converters/src/utils/postman-to-bruno-translator.js:733`](../../data-and-backend/documentation/vendored/bruno/packages/bruno-converters/src/utils/postman-to-bruno-translator.js#L733) `translateCode`. Rewrites the syntax tree with jscodeshift rather than text replacement, resolves aliases such as const r = pm.response, respects local scopes, and adds the require lines Postman scripts leave out.
- **OpenAPI example body builder**: [`packages/bruno-converters/src/openapi/openapi-common.js:542`](../../data-and-backend/documentation/vendored/bruno/packages/bruno-converters/src/openapi/openapi-common.js#L542) `getExampleFromSchema`. Tries composition depths from 32 down to 1 until the body has under 5000 values, so huge linked schemas still give a usable example; guards against cycles and remembers the depth that worked.
- **.bru grammar and parser**: [`packages/bruno-lang/v2/src/bruToJson.js:43`](../../data-and-backend/documentation/vendored/bruno/packages/bruno-lang/v2/src/bruToJson.js#L43) `grammar`. Complete example of defining a readable, Git-friendly request format as a grammar plus a mapping to JSON.
- **Digest auth retry**: [`packages/bruno-requests/src/auth/digestauth-helper.js:35`](../../data-and-backend/documentation/vendored/bruno/packages/bruno-requests/src/auth/digestauth-helper.js#L35) `addDigestInterceptor`. Answers a 401 Digest challenge once, includes the query string in the signed path, handles servers with and without qop, and sends nc and qop unquoted as the RFC requires.
- Use it to: convert Postman scripts to another test API; import OpenAPI, Postman, Insomnia or WSDL collections; generate a request body from an OpenAPI schema; HTTP Digest authentication for axios; parse a custom text file format in JavaScript
- Needs: jscodeshift; lodash; markdown-it; js-yaml; ohm-js for the .bru parser; axios for digest auth
- Change: Install @usebruno/converters for imports. If you copy the translator, replace its two mapping tables with your target API. For digest auth, copy the one file and remove the debug logging.
- Watch out: The local copy has configs and four small example parsers, none of the core. translateCode first replaces the word postman everywhere with a regex, so a string such as "https://postman-echo.com" is changed too. Alias clean-up overwrites its "something changed" flag, so chains of aliases can stop early. Digest auth supports only MD5, splits the challenge on every comma (a realm or qop="auth,auth-int" containing commas is cut), and logs the Authorization header with console.debug.

### vuejs/vitepress

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/vitepress/) · [upstream](https://github.com/vuejs/vitepress)

Static site generator for Markdown docs, built on Vite and Vue.

- **Offline search index at build time**: [`src/node/plugins/localSearchPlugin.ts:38`](../../data-and-backend/documentation/vendored/vitepress/src/node/plugins/localSearchPlugin.ts#L38) `localSearchPlugin`. Splits each page at its headings, builds one MiniSearch index per language, loads each only when needed, and refreshes in development. A page that fails to render is skipped with a warning.
- **List of pages from Markdown**: [`src/node/contentLoader.ts:79`](../../data-and-backend/documentation/vendored/vitepress/src/node/contentLoader.ts#L79) `createContentLoader`. Reads front matter, optional HTML and excerpts for matching files, caches by modified time and limits how many run at once. Good for blog lists and feeds.
- **Page outline and active heading**: [`src/client/theme-default/composables/outline.ts:79`](../../data-and-backend/documentation/vendored/vitepress/src/client/theme-default/composables/outline.ts#L79) `useActiveAnchor`. Handles the top and bottom of the page, scroll margins and clicks, and moves a marker beside the active link.
- Use it to: add offline search to a static site; list posts from Markdown files; highlight the current heading in Vue; make a docs site with Vue
- Copy with it: `src/node/contentLoader.ts`; `src/node/plugins/localSearchPlugin.ts`
- Needs: vite; vue; minisearch; gray-matter; p-map; @vueuse/core
- Change: Install VitePress for a site. For search elsewhere, keep the split-by-heading and per-language index idea and replace the Markdown renderer and site config.
- Watch out: The pinned version is 2.0.0-alpha.21, a prerelease. The search splitter finds headings in HTML with a regular expression that expects a link inside each heading. The content loader only runs inside VitePress.

### withastro/starlight

**Adapt** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/starlight/) · [upstream](https://github.com/withastro/starlight)

Documentation theme for Astro. The local copy has only the Markdoc package; the theme code is upstream.

- **Last updated dates in one git call**: [`packages/starlight/src/utils/git.ts:58`](../../data-and-backend/documentation/vendored/starlight/packages/starlight/src/utils/git.ts#L58) `getAllNewestCommitDate`. Reads the whole folder's history with a single git log and handles unusual file names, in place of one process per page. The file has no outside dependencies.
- **Sidebar from settings and folders**: [`packages/starlight/src/utils/navigation.ts:383`](../../data-and-backend/documentation/vendored/starlight/packages/starlight/src/utils/navigation.ts#L383) `getSidebar`. Mixes hand-written links, groups and folders filled automatically, with translated labels. Builds the sidebar once per language and then only moves the current-page mark.
- **Pages for missing translations**: [`packages/starlight/src/utils/routing/index.ts:43`](../../data-and-backend/documentation/vendored/starlight/packages/starlight/src/utils/routing/index.ts#L43) `getRoutes`. Adds a route in each language that shows the default-language page and marks it as a fallback.
- **Interface text in many languages**: [`packages/starlight/src/utils/createTranslationSystem.ts:16`](../../data-and-backend/documentation/vendored/starlight/packages/starlight/src/utils/createTranslationSystem.ts#L16) `createTranslationSystem`. Layers built-in, plugin and user text, and matches close language codes by script so regional variants still find a translation.
- Use it to: build a docs sidebar with translations; show last updated dates for every page quickly; fall back to the default language for missing pages; make a docs site with Astro
- Copy with it: `packages/starlight/src/utils/git.ts`
- Needs: astro; i18next; git
- Change: Install @astrojs/starlight for a site. Copy git.ts as it is. The other files import Astro virtual modules, so pass in your own pages and settings.
- Watch out: The shared sidebar object is changed on every call, so do not keep an old one. Git output over 10 MB makes the date function return an empty list with no message.

### docmost/docmost

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/docmost/docmost)

Collaborative wiki server in NestJS with nested pages, spaces, live editing and per-page restrictions stored in PostgreSQL.

- **Inherited page permissions in SQL**: [`apps/server/src/database/repos/page/page-permission.repo.ts:547`](https://github.com/docmost/docmost/blob/b2157aeb82430f4ebc21abcef5cf147b97b945d0/apps/server/src/database/repos/page/page-permission.repo.ts#L547) (upstream) `canUserEditPage`. Walks all ancestors in one recursive query. A user must be granted on every restricted ancestor, and the nearest restricted one decides whether they can edit. A companion method filters many page ids in one query and exits early when a space has no restrictions.
- **Saving live documents**: [`apps/server/src/collaboration/extensions/persistence.extension.ts:49`](https://github.com/docmost/docmost/blob/b2157aeb82430f4ebc21abcef5cf147b97b945d0/apps/server/src/collaboration/extensions/persistence.extension.ts#L49) (upstream) `PersistenceExtension`. Locks the row, stores the Yjs state plus JSON and plain text, keeps the raw state if conversion fails, puts the save back in the queue when the database fails, and overwrites the user id clients send in presence data so it cannot be faked.
- Use it to: page permissions inherited through a page tree; save live collaborative documents to Postgres; filter lists down to pages a user may see
- Needs: NestJS; Kysely; PostgreSQL; Hocuspocus; Yjs; Redis
- Change: AGPL-3.0, so do not copy code into a closed project. Run Docmost as a separate service, or read the permission rules and write your own version.
- Watch out: AGPL-3.0, and the ee folder has its own licence file. Some ancestor queries use UNION ALL without a cycle guard, so a parent loop in the data would not end. Permission results are cached for a time, so a change may take a moment to apply.

### khoj-ai/khoj

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/khoj-ai/khoj)

Self-hosted personal search and chat over notes and files, built on Django and Postgres.

- **Incremental embedding update**: [`src/khoj/processor/content/text_to_entries.py:152`](https://github.com/khoj-ai/khoj/blob/df727c9994dabfe12139b5bbcb55bf05280306e9/src/khoj/processor/content/text_to_entries.py#L152) (upstream) `update_embeddings`. Hashes each chunk and compares it with the stored hashes per file, so only new chunks are embedded and vanished ones are deleted. Chunks also keep their heading and source line.
- **Date filter**: [`src/khoj/search_filter/date_filter.py:18`](https://github.com/khoj-ai/khoj/blob/df727c9994dabfe12139b5bbcb55bf05280306e9/src/khoj/search_filter/date_filter.py#L18) (upstream) `DateFilter`. Finds dates in many written forms while indexing and accepts filters such as "last week" in the query, turning them into a start and end range.
- Use it to: re-embed only the notes that changed; search notes by date written in plain words
- Needs: Django with Postgres; langchain text splitter; dateparser
- Change: AGPL-3.0: do not copy the code into closed software. Run it as a separate service, or write your own version of the hash-and-compare idea.
- Watch out: A failed database batch is logged and skipped, so some chunks can be missing without an error to the caller. The model call embeds all new chunks in one go before anything is saved. Day-first order is preferred for numeric dates, which misreads US dates.

### meilisearch/meilisearch

**Reference only** · `MIT + BUSL-1.1` · link only · [upstream](https://github.com/meilisearch/meilisearch)

Search server in Rust with typo tolerance, filters and combined keyword and vector search over an HTTP API.

- **Combined keyword and vector search**: [`crates/milli/src/search/hybrid.rs:283`](https://github.com/meilisearch/meilisearch/blob/0c7f8f472f1ab978256a83c4825899bd53cba075/crates/milli/src/search/hybrid.rs#L283) (upstream) `execute_hybrid`. Runs keywords first and skips the vector search when every result already scores well, which saves an embedding call. If embedding fails, it returns the keyword results instead of an error.
- **Batching of queued jobs**: [`crates/index-scheduler/src/scheduler/autobatcher.rs:570`](https://github.com/meilisearch/meilisearch/blob/0c7f8f472f1ab978256a83c4825899bd53cba075/crates/index-scheduler/src/scheduler/autobatcher.rs#L570) (upstream) `autobatch`. Walks queued jobs in order and joins the ones that can safely run together, stopping with a recorded reason at the first conflict. A clear model for any job queue that rebuilds an index.
- Use it to: merge keyword and vector results with a weight; group queued index jobs into one batch
- Needs: runs as its own server; use an official client library
- Change: Run the server and call its API. If you only need the ideas, write your own weighted merge and job grouping. Files in enterprise_edition folders are under BUSL-1.1, so leave those out.
- Watch out: The licence is mixed, MIT plus BUSL-1.1, so check the folder before copying anything. The skip rule needs a full page of results that all score well, so rare queries still pay for the vector search. Merged scores come from two different scales multiplied by a weight.

### npryce/adr-tools

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/npryce/adr-tools)

Small set of Bash scripts that create, list and link Markdown decision records.

- **Create and link a record**: [`src/adr-new:24`](https://github.com/npryce/adr-tools/blob/b3279baf9be2207d1a4f4bbd608fd0b591c72aee/src/adr-new#L24) (upstream) `superceded`. Picks the next number, fills a template, and when a record replaces another it writes links in both files and removes the old Accepted status, so the log stays consistent.
- **Decision graph**: [`src/_adr_generate_graph:53`](https://github.com/npryce/adr-tools/blob/b3279baf9be2207d1a4f4bbd608fd0b591c72aee/src/_adr_generate_graph#L53) (upstream) `index`. Prints Graphviz text from the links already in the files, with dotted lines for order and labelled lines for real links; no separate database is needed.
- Use it to: create numbered decision records from the command line; mark an old decision as replaced and link both; draw a graph of linked decisions
- Needs: bash, awk, sed; graphviz (optional)
- Change: GPL-3.0: install it as a command-line tool instead of copying the scripts. It can use your own template from templates/template.md inside the decision folder.
- Watch out: Variables are often unquoted, so folder names with spaces can break. A title with a | or & character can upset the sed step. Two people creating records on separate branches can get the same number. Status edits rely on an exact "## Status" heading, which the MADR template does not use.

### OAI/OpenAPI-Specification

**Reference only** · `Apache-2.0` · [local copy](../../data-and-backend/documentation/examples/openapi-3.1/) · [upstream](https://github.com/OAI/OpenAPI-Specification)

The official text of the OpenAPI Specification with archived JSON Schemas and small valid example documents. It is a standard, not a library.

- **OpenAPI 3.0 JSON Schema**: [`_archive_/schemas/v3.0/schema.yaml`](https://github.com/OAI/OpenAPI-Specification/blob/4f86429f134f7e48b6351563549b4502fc69de52/_archive_/schemas/v3.0/schema.yaml) (upstream). Machine-readable rules for a 3.0 document: unknown fields are rejected while x- extensions are allowed. Useful for a validator or for editor completion.
- **Example document with callbacks**: [`_archive_/schemas/v3.0/pass/callback-example.yaml`](https://github.com/OAI/OpenAPI-Specification/blob/4f86429f134f7e48b6351563549b4502fc69de52/_archive_/schemas/v3.0/pass/callback-example.yaml) (upstream). Covers callbacks, which importers often skip. The same folder has petstore, USPTO and link examples; good test files for your own importer or docs page.
- Use it to: check what an OpenAPI field means; validate an OpenAPI 3.0 document with JSON Schema; example OpenAPI files for tests
- Change: Load the schema with a validator that supports JSON Schema draft-04. For 3.1 and later, read the text in versions/ and get the matching schema from the OpenAPI Initiative site, since this branch has none.
- Watch out: The 3.0 schema is in an archive folder and its id still says work in progress. JSON Schema alone does not catch broken references or duplicate operation ids. Only the start of the schema was read, not the whole file or the specification text.

### requarks/wiki

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/requarks/wiki)

Self-hosted wiki. The pinned tree is a TypeScript backend with page rules, live editing, a job scheduler, importers from other wikis and several storage and login modules.

- **Page rule resolver**: [`backend/helpers/pageRules.ts:306`](https://github.com/requarks/wiki/blob/e9d02e9a58a87962fc9eaab2adf9f4b89c848cc9/backend/helpers/pageRules.ts#L306) (upstream) `resolvePageRule`. Pure functions with no database. Each rule matches by exact path, prefix, suffix, branch, pattern or tags, and a fixed ranking picks one winner, so the order rules were added in rarely matters. No matching rule means no access.
- **Link rewriting in page source**: [`backend/helpers/linkRewrite.ts:169`](https://github.com/requarks/wiki/blob/e9d02e9a58a87962fc9eaab2adf9f4b89c848cc9/backend/helpers/linkRewrite.ts#L169) (upstream) `rewriteSourceLinks`. Changes link targets in Markdown and AsciiDoc text while leaving code blocks and inline code alone.
- Use it to: page access rules by path, tag or pattern; rewrite links in Markdown after a page moves; self-host a wiki
- Needs: Node.js; PostgreSQL
- Change: AGPL-3.0, so do not copy code into a closed project. Run Wiki.js as its own service, or read the ranking idea and write your own rules.
- Watch out: AGPL-3.0. Pattern rules compile a regular expression an admin typed, with no time limit. Only the two helper files were read closely; the scheduler and live editing files were not.

### storybookjs/storybook

**Reference only** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/storybook/) · [upstream](https://github.com/storybookjs/storybook)

Workshop for building, documenting and testing UI components. The local copy lacks the core; it is a large tool meant to be installed.

- **Host check for a dev server**: [`code/core/src/core-server/utils/getHostValidationMiddleware.ts:65`](https://github.com/storybookjs/storybook/blob/6d462d75cebc8b5cd281d6315a50a397437de03e/code/core/src/core-server/utils/getHostValidationMiddleware.ts#L65) (upstream) `isValidHost`. Short middleware that rejects unknown Host headers, always allows loopback, compares IP addresses in one normal form and accepts the machine's own addresses.
- **Save UI changes back to source**: [`code/core/src/core-server/utils/save-story/save-story.ts:24`](https://github.com/storybookjs/storybook/blob/6d462d75cebc8b5cd281d6315a50a397437de03e/code/core/src/core-server/utils/save-story/save-story.ts#L24) (upstream) `duplicateStoryWithNewName`. Shows the whole path: check the file is inside the project, parse it, copy or update a story, format it, write it, then answer the browser.
- **File index with per-file errors**: [`code/core/src/core-server/utils/StoryIndexGenerator.ts:139`](https://github.com/storybookjs/storybook/blob/6d462d75cebc8b5cd281d6315a50a397437de03e/code/core/src/core-server/utils/StoryIndexGenerator.ts#L139) (upstream) `StoryIndexGenerator`. Keeps one cached result per file and turns a broken file into an error entry, so the rest of the index still loads.
- Use it to: document and preview UI components; protect a local dev server from DNS rebinding; edit source files from a browser panel
- Copy with it: `code/core/src/core-server/utils/getHostValidationMiddleware.ts`
- Needs: host-validation-middleware
- Change: Install Storybook as a development dependency. The licence is MIT, so the host check can be copied; replace its two helper imports for loopback names and network interfaces.
- Watch out: With the host set to 0.0.0.0 and no allowed list, the check lets every host through. The index and save code are tied to Storybook's own types. Only the first part of the index generator was read.

### typesense/typesense

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/typesense/typesense)

In-memory search server in C++ with typo tolerance, facets, grouping and vector search over an HTTP API.

- **Typo-tolerant tree search**: [`src/art.cpp:1745`](https://github.com/typesense/typesense/blob/107fca9068542f5abc12c524b359c4a9d7389b1a/src/art.cpp#L1745) (upstream) `art_fuzzy_search`. Walks a prefix tree once and updates the edit-distance row letter by letter, so whole branches are dropped early. Swapped letters count as one typo, and prefix search uses the same walk.
- **Best K without duplicates**: [`include/topster.h:248`](https://github.com/typesense/typesense/blob/107fca9068542f5abc12c524b359c4a9d7389b1a/include/topster.h#L248) (upstream) `Topster`. A fixed-size heap with a map from key to position, so a better score for a known document replaces the old one in place. Grouped search runs in two passes, with estimated counts in the first.
- Use it to: typo-tolerant lookup in a word index; keep the best K results while removing duplicates
- Needs: runs as its own server; use an official client library
- Change: GPL-3.0: run it as a separate server and call the API. Do not copy the source; the heap-plus-map idea is easy to write yourself.
- Watch out: Edit distance is counted in bytes, so one wrong accented or non-Latin letter can cost more than one typo. The index is kept in memory, so size the machine for the data. Only these two files were read, in part.

### vuejs/vuepress

**Reference only** · `MIT` · [local copy](../../data-and-backend/documentation/vendored/vuepress/) · [upstream](https://github.com/vuejs/vuepress)

Static site generator on Vue 2 and webpack: Markdown pages become Vue components, rendered once to HTML and then hydrated. The README says version 1 is in maintenance mode and points to VitePress.

- **Snippet import with regions**: [`packages/@vuepress/markdown/lib/snippet.js:41`](../../data-and-backend/documentation/vendored/vuepress/packages/@vuepress/markdown/lib/snippet.js#L41) `findRegion`. Supports region markers in seven comment styles, so one import line can pull a named part of a file. The same file removes shared indentation and registers the source file so edits reload the page.
- **Markdown links to router links**: [`packages/@vuepress/markdown/lib/link.js:37`](../../data-and-backend/documentation/vendored/vuepress/packages/@vuepress/markdown/lib/link.js#L37) `toRouterLink`. Rewrites .md, README and index links to clean routes, treats external links separately, and collects every internal link so a later step can report dead ones.
- **Component tags as block HTML**: [`packages/@vuepress/markdown/lib/component.js:27`](../../data-and-backend/documentation/vendored/vuepress/packages/@vuepress/markdown/lib/component.js#L27) `htmlBlock`. Replaces the markdown-it block rule so PascalCase and hyphenated tags count as blocks; otherwise custom components get wrapped in paragraphs.
- **Batched static rendering**: [`packages/@vuepress/core/lib/node/build/index.js:103`](https://github.com/vuejs/vuepress/blob/9fb4bb00925d9409e6732118e996411c6a82c85d/packages/@vuepress/core/lib/node/build/index.js#L103) (upstream) `renderPage`. Renders pages in groups with a maxConcurrency setting to avoid running out of memory, and refuses to use the current folder as output before it empties that folder.
- Use it to: include a code region from a source file in Markdown; turn Markdown links into router links and collect them for a dead-link check; use Vue components as block HTML in markdown-it; render static pages in batches to limit memory
- Needs: markdown-it; @vuepress/shared-utils; Vue 2 and webpack for the build part
- Change: Do not start a new site on this; use VitePress. The markdown-it rules can be lifted: replace the webpack loader dependency hook in snippet.js with your own file watcher.
- Watch out: A missing snippet file throws instead of showing the "not found" message, because the file is stat-ed before the existence check. The Visual Basic and batch region patterns do not look able to match a start marker. The default batch size is 100000, so in practice all pages render at once unless you lower it.
- README says otherwise: None on status: the README itself says version 1 is in maintenance mode.

---
[← API Specifications & Developer Documentation](./README.md) · [All best parts](../../BEST-PARTS.md)
