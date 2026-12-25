# Best Parts: Awesome Indexes & Machine-Readable Discovery

What to reuse from each project, found by reading its code. 3 projects: 2 reuse as is, 1 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Find self-hosted apps by category, licence and activity | **stack127labs/awesome-self-hosted-apps** [`data/apps.json`](../awesome-indexes/vendored/awesome-self-hosted-apps/data/apps.json) | The only structured data here, with status, stars and Docker support for 5,739 apps. | For a smaller hand-picked list of free software, use awesome-selfhosted/awesome-selfhosted. |
| Load an app catalogue into a spreadsheet or database | **stack127labs/awesome-self-hosted-apps** [`data/apps.csv`](../awesome-indexes/vendored/awesome-self-hosted-apps/data/apps.csv) | One row per app, matching the JSON exactly. | Use data/apps.json when you want categories as real lists. |
| Pick a free replacement for a paid online service | **awesome-selfhosted/awesome-selfhosted** [`README.md`](https://github.com/awesome-selfhosted/awesome-selfhosted/blob/8a34cbd2d7452d5afca83b02bcc9f1d5108f8078/README.md) (upstream) | 83 descriptions name the product they replace, and apps that depend on outside proprietary services are marked. | Check activity and stars for your choice in stack127labs/awesome-self-hosted-apps. |
| Find the best list for a language or topic | **sindresorhus/awesome** [`readme.md`](../awesome-indexes/vendored/sindresorhus-awesome/readme.md) | Covers topics well beyond self-hosting and points to 675 specialist lists. | If you want an app to install rather than a reading list, use stack127labs/awesome-self-hosted-apps. |

## Every project

### sindresorhus/awesome

**Reuse as is** · `CC0-1.0` · [local copy](../awesome-indexes/vendored/awesome/) · [core code](../awesome-indexes/vendored/sindresorhus-awesome/) · [upstream](https://github.com/sindresorhus/awesome)

One Markdown file that links to 675 other curated lists in 26 topic sections, plus the rules and a small CI script used to accept new lists. It holds links to lists, not to tools.

- **Directory of curated lists**: [`readme.md`](../awesome-indexes/vendored/sindresorhus-awesome/readme.md). 675 list links, at most one level of nesting, in a regular 'name, link, dash, description' format that a short regex can read. All but two contain a GitHub address, so an agent can go straight to the source.
- **CI check for a newly added list**: [`.github/workflows/repo_linter.sh`](https://github.com/sindresorhus/awesome/blob/bc98e517ddca672f55f9857d714fc3ea3c3540b2/.github/workflows/repo_linter.sh) (upstream). Takes the newly added link from the pull request's diff, clones that repository and runs awesome-lint on it, so the check covers the linked list rather than this file.
- **Quality checklist for a list**: [`pull_request_template.md`](../awesome-indexes/vendored/sindresorhus-awesome/pull_request_template.md). Clear do and don't examples for names, descriptions, headings, licence and structure; useful as a review checklist for your own catalogue.
- Use it to: find curated list for a technology; directory of awesome lists; lint an awesome list in CI; rules for a good curated list
- Copy with it: `license`
- Needs: Node.js and git, only for the CI check
- Change: Skip everything before the first '## Platforms' heading when parsing (logo, sponsors, contents). Keep the section heading as the category, and tab-indented lines as children of the line above.
- Watch out: 212 of the 675 links have no description. There are no stars, dates or status, so dead or stale lists cannot be spotted from this file. Two parent lines have no link of their own. The CI script expects exactly one new link; several at once would break the clone. It also runs an unpinned awesome-lint through npx.

### stack127labs/awesome-self-hosted-apps

**Reuse as is** · `CC-BY-4.0` · [local copy](../awesome-indexes/vendored/awesome-self-hosted-apps/) · [upstream](https://github.com/stack127labs/awesome-self-hosted-apps)

Dataset of 5,739 self-hosted apps in 48 categories, dated 2026-12-21, as JSON, CSV and Markdown tables. Each app has links, licence, source type, activity status, last commit date, Docker support, stars and a RAM range.

- **App catalogue as JSON**: [`data/apps.json`](../awesome-indexes/vendored/awesome-self-hosted-apps/data/apps.json). Unique slugs, real lists for categories and null for unknown stars, so it loads without clean-up. Lets you filter on licence, activity and Docker support together, which the Markdown lists cannot do.
- **Same catalogue as CSV**: [`data/apps.csv`](../awesome-indexes/vendored/awesome-self-hosted-apps/data/apps.csv). Compared cell by cell with the JSON and identical, with categories joined by '|'. Handy for a spreadsheet or a database import.
- Use it to: search self-hosted apps by category; compare self-hosted apps by licence and stars; JSON dataset of open source apps; find maintained apps with Docker image; estimate RAM for self-hosted app
- Copy with it: `LICENSE`
- Change: Read the 'apps' array, not the top level. Search 'summary' and 'categories'; there is no 'description' or 'category' field. Group licences yourself. Credit stack127 with a link, as CC BY 4.0 requires.
- Watch out: Licence is free text with 283 different values; 346 apps say 'None declared' and 279 are blank, so do not treat it as clean SPDX data. Blank fields: 432 Docker, 457 last commit, 507 stars. 13 source repositories appear under two slugs. RAM figures are broad ranges (1,404 apps share 256 to 2,048 MB) with no method given. The generator script is not included, so refreshing means downloading a new copy.

### awesome-selfhosted/awesome-selfhosted

**Reference only** · `CC-BY-SA-3.0` · link only · [upstream](https://github.com/awesome-selfhosted/awesome-selfhosted)

Generated Markdown list of 1,276 free server apps in 95 sections, with a second file for non-free ones. Each line gives the site, a description, demo and source links, licence and platform.

- **Curated list of free self-hosted apps**: [`README.md`](https://github.com/awesome-selfhosted/awesome-selfhosted/blob/8a34cbd2d7452d5afca83b02bcc9f1d5108f8078/README.md) (upstream). Every one of the 1,276 entries matched a single line pattern when parsed: name, link, description, optional demo and source links, licence, platform. 71 carry a warning mark for depending on an outside proprietary service, which most lists leave out. 388 have a live demo link.
- **Separate list of non-free apps**: [`non-free.md`](https://github.com/awesome-selfhosted/awesome-selfhosted/blob/8a34cbd2d7452d5afca83b02bcc9f1d5108f8078/non-free.md) (upstream). Keeps source-available and restricted software out of the main list, so a licence check starts from the right file.
- Use it to: find free self-hosted alternative to a SaaS; list of open source server software; find self-hosted app by language or licence
- Change: CC-BY-SA: read it or link to it; if you publish a changed copy, credit it and keep the same licence. For structured data and contributions, use the separate awesome-selfhosted-data repository that the README points to.
- Watch out: No stars, last update or activity status, so check each project before choosing it. 260 entries have no separate source link; for those the main link is often the repository. The README calls this Markdown version legacy and recommends the website. The generator is not in this repository.

---
[← Awesome Indexes & Machine-Readable Discovery](./README.md) · [All best parts](../BEST-PARTS.md)
