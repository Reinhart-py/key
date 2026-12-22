# Eve Agent App

This project uses the Eve framework. Before writing code, read the relevant guide
from the installed Eve package docs at `node_modules/eve/docs/`. If those docs are
unavailable, use https://eve.dev/docs as a fallback.

The Link integration is mounted in `agent/extensions/link.ts`. Its tools and skills
come from `@stripe/link-integrations-eve`; read that package's README before changing
the mount or authorization. Preserve its default purchase approval policy.

Keep Eve and the Link extension compatible. Link `0.6.0` is built with Eve
`1.0.0-rc.5` and requires Eve 1.x. Check the extension's generated compatibility
metadata and build the sample when upgrading either package.

Kernel uses a direct MCP connection in `agent/connections/kernel.ts` because the
published Kernel extension has an incompatible pre-1.0 manifest. Preserve its
tool allowlist and the browser guidance in `agent/skills/kernel-browse/`.
