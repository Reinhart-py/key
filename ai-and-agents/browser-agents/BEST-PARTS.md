# Best Parts: Browser & Computer-Use Agents

What to reuse from each project, found by reading its code. 5 projects: 4 adapt, 1 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Let a Python agent use a browser | **browser-use/browser-use** [`browser_use/ax.py:260`](../../ai-and-agents/browser-agents/vendored/browser-use/browser_use/ax.py#L260) | Acts by element id with clear refusals, and most of the project's code is in the local copy. | Use browserbase/stagehand for TypeScript or when each step is a plain-English instruction. |
| Limit which sites an agent can open | **browser-use/browser-use** [`browser_use/domains.py:198`](../../ai-and-agents/browser-agents/vendored/browser-use/browser_use/domains.py#L198) | Careful URL matching plus a guard that covers every tab. | Add network-level blocking if iframes and fetch calls must be limited too. |
| Click an element that may be covered | **browserbase/stagehand** [`packages/extension/dom/locatorScripts/scripts.ts:112`](../../ai-and-agents/browser-agents/vendored/stagehand/packages/extension/dom/locatorScripts/scripts.ts#L112) | One page function with no imports that tries many points and scroll positions. | Use browser-use/browser-use ax.py when a covered target must be refused instead of clicked. |
| Give an LLM a page with iframes | **browserbase/stagehand** [`packages/extension/understudy/a11y/snapshot/capture.ts:42`](../../ai-and-agents/browser-agents/vendored/stagehand/packages/extension/understudy/a11y/snapshot/capture.ts#L42) | Joins all frames into one outline with ids that map to XPaths. | Read Skyvern-AI/skyvern domUtils.js for ideas when sites have poor accessibility data; its licence rules out copying. |
| Check that a desktop action worked | **trycua/cua** [`libs/cua-driver/rust/crates/cua-driver-core/src/expectation.rs:422`](../../ai-and-agents/browser-agents/vendored/cua/libs/cua-driver/rust/crates/cua-driver-core/src/expectation.rs#L422) | Keeps unknown apart from failed and needs stable samples. | Use simular-ai/Agent-S worker.py when there are only screenshots to judge from. |
| Control a desktop from screenshots only | **simular-ai/Agent-S** [`gui_agents/s3/agents/grounding.py:180`](../../ai-and-agents/browser-agents/vendored/Agent-S/gui_agents/s3/agents/grounding.py#L180) | Separate pointing model and OCR text targeting need no accessibility tree. | Use trycua/cua when the app exposes accessibility data. |

## Every project

### browser-use/browser-use

**Adapt** · `MIT` · [local copy](../../ai-and-agents/browser-agents/vendored/browser-use/) · [upstream](https://github.com/browser-use/browser-use)

An agent that controls Chrome over the DevTools protocol by writing Python in a live session. It prints the page as an accessibility list with ids, acts on those ids, and can limit which sites open.

- **Domain allow and block rules**: [`browser_use/domains.py:198`](../../ai-and-agents/browser-agents/vendored/browser-use/browser_use/domains.py#L198) `DomainRules`. Reads URLs the way a browser does: punycode, odd IPv4 forms, backslashes, encoded dot segments. Tricks such as example.com@evil.com or example.com.evil.com do not match.
- **Blocks bad navigation in every tab**: [`browser_use/domains.py:281`](../../ai-and-agents/browser-agents/vendored/browser-use/browser_use/domains.py#L281) `Guard`. Uses its own DevTools connection, so the agent cannot switch it off from its own. Covers redirects, popups and script navigation, and reconnects if dropped.
- **Click and type by element id**: [`browser_use/ax.py:260`](../../ai-and-agents/browser-agents/vendored/browser-use/browser_use/ax.py#L260) `AxHelpers`. Refuses hidden, disabled or covered targets and names what covers them. Sets selects and dates directly, follows focus into overlay inputs, hides passwords from the log, and waits for the page to settle rather than sleeping.
- **Start and stop Chrome cleanly**: [`browser_use/browser/local.py:379`](../../ai-and-agents/browser-agents/vendored/browser-use/browser_use/browser/local.py#L379) `LocalBrowser`. Finds the DevTools address, copies a profile without caches, closes Chrome so cookies are saved, and runs a watchdog that cleans up if the parent process is killed.
- Use it to: let an AI agent drive a browser; restrict which sites an agent may open; launch and clean up Chrome; click and type by accessibility id; AI browser automation in Python
- Copy with it: `browser_use/exceptions.py`; `browser_use/utils.py`
- Needs: Chrome or Chromium; browser-harness; websockets; idna; pydantic-ai-slim for the agent loop
- Change: domains.py lifts out with one import to replace (the TLS helper). In ax.py and local.py, swap the browser-harness calls for your own DevTools client.
- Watch out: Guard covers page navigation only; iframes, images and fetch calls pass, and its own notes say it is not a sandbox. The agent runs Python it writes. Chrome starts with --no-sandbox as root, in containers, or when no sandbox is available. AxHelpers sends no mouse-move event. Dependencies are pinned to exact versions.

### browserbase/stagehand

**Adapt** · `MIT` · [local copy](../../ai-and-agents/browser-agents/vendored/stagehand/) · [upstream](https://github.com/browserbase/stagehand)

Turns an instruction into a browser action: it snapshots the page as an accessibility tree with ids, asks a model for one action, and performs it over the DevTools protocol. The core runs inside a Chrome extension.

- **Find a point a click will really reach**: [`packages/extension/dom/locatorScripts/scripts.ts:112`](../../ai-and-agents/browser-agents/vendored/stagehand/packages/extension/dom/locatorScripts/scripts.ts#L112) `findClickablePoint`. Self-contained page function. Handles wrapped links, labels, shadow DOM and sticky headers by scrolling and trying other points, and reports what covers the element.
- **One page snapshot across iframes**: [`packages/extension/understudy/a11y/snapshot/capture.ts:42`](../../ai-and-agents/browser-agents/vendored/stagehand/packages/extension/understudy/a11y/snapshot/capture.ts#L42) `captureHybridSnapshot`. Joins the trees of all frames, including those in other processes, into one outline, with ids that map to full XPaths. Can focus on or ignore parts of the page.
- **Act, replay from cache, and self-heal**: [`packages/extension/services/actService.ts:69`](../../ai-and-agents/browser-agents/vendored/stagehand/packages/extension/services/actService.ts#L69) `actWithProgress`. Replays saved actions without a model call. For two-step actions such as dropdowns it sends the model only what changed. Can take a new snapshot and retry once when an action fails.
- **Fill any input**: [`packages/extension/understudy/locator.ts:454`](../../ai-and-agents/browser-agents/vendored/stagehand/packages/extension/understudy/locator.ts#L454) `fill`. Sets the value in the page when possible and falls back to real typing, resolving the element again first so text does not go to the wrong field.
- Use it to: browser automation from plain English; find a clickable point on an element; page snapshot for an LLM with iframes; self-healing browser actions
- Copy with it: `packages/extension/understudy/a11y/snapshot/a11yTree.ts`; `packages/extension/understudy/a11y/snapshot/domTree.ts`; `packages/extension/understudy/selectorResolver.ts`
- Needs: Chrome; an LLM; zod
- Change: Copy findClickablePoint alone; it is sent to the page as text and imports nothing. The snapshot and act code need the project's Page, Frame and Progress classes.
- Watch out: When every point is covered, click still presses the centre and only logs a warning, so it can hit the overlay. If an iframe's owner cannot be found, its XPaths get the parent's prefix. Self-heal is off by default inside the act service.

### simular-ai/Agent-S

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/browser-agents/vendored/Agent-S/) · [upstream](https://github.com/simular-ai/Agent-S)

A desktop agent that sees screenshots only. One model plans the next step and a second model turns the described target into coordinates for pyautogui. Agent S4 is research code that evolves the agent's tools on cloud machines.

- **Plan, reflect and act loop**: [`gui_agents/s3/agents/worker.py:178`](../../ai-and-agents/browser-agents/vendored/Agent-S/gui_agents/s3/agents/worker.py#L178) `generate_next_action`. Adds a review of the last step before planning the next, passes on results from the code agent, and waits a turn when the plan is not valid.
- **Turn words into screen coordinates**: [`gui_agents/s3/agents/grounding.py:180`](../../ai-and-agents/browser-agents/vendored/Agent-S/gui_agents/s3/agents/grounding.py#L180) `OSWorldACI`. Keeps planning and pointing in separate models, and uses OCR word boxes to find the start or end of a text phrase.
- **Ask again until the format is valid**: [`gui_agents/s3/utils/common_utils.py:61`](../../ai-and-agents/browser-agents/vendored/Agent-S/gui_agents/s3/utils/common_utils.py#L61) `call_llm_formatted`. Runs several checks and sends all the failures back to the model at once, on a copy of the message list.
- **Recover leaked cloud machines**: [`agent_s4/scratch_vm.py:281`](../../ai-and-agents/browser-agents/vendored/Agent-S/agent_s4/scratch_vm.py#L281) `_recover_v2_scratch_records`. Checks host, boot id and process start time as well as the process id, so a reused id is not mistaken for the old owner. Leaves records from other hosts alone.
- Use it to: computer-use agent from screenshots; turn a description into screen coordinates; retry LLM output until the format is right; clean up cloud VMs after a crash
- Copy with it: `gui_agents/s3/memory/procedural_memory.py`; `gui_agents/s3/core/mllm.py`; `gui_agents/s3/utils/formatters.py`; `agent_s4/harness/ubuntu_vm.py`
- Needs: a planning model; a separate grounding model; pyautogui; pytesseract and Tesseract; AWS for agent_s4 machines
- Change: Take worker.py and grounding.py with the prompt and model files, and replace the exec call in cli_app.py with your own approved action runner.
- Watch out: cli_app.py runs model output with exec. generate_coords reads the first two numbers in the reply and asserts, so a bad reply raises. OCR grounding falls back to word 0 when the model gives no id. Errors go to print. The recovery code uses fcntl and /proc, so it is Linux only.

### trycua/cua

**Adapt** · `MIT` · [local copy](../../ai-and-agents/browser-agents/vendored/cua/) · [upstream](https://github.com/trycua/cua)

Tools for agents that use a desktop. The Rust driver exposes windows, screenshots, clicks and typing as tools on macOS, Windows and Linux; separate parts run virtual machines and benchmarks.

- **Check that the screen reached a state**: [`libs/cua-driver/rust/crates/cua-driver-core/src/expectation.rs:422`](../../ai-and-agents/browser-agents/vendored/cua/libs/cua-driver/rust/crates/cua-driver-core/src/expectation.rs#L422) `evaluate_predicates`. Answers satisfied, unsatisfied or unknown. Never treats a cut-off read as proof that something is missing, and does not trust web page content or unclear matches.
- **Wait until the state is stable**: [`libs/cua-driver/rust/crates/cua-driver-core/src/expectation.rs:234`](../../ai-and-agents/browser-agents/vendored/cua/libs/cua-driver/rust/crates/cua-driver-core/src/expectation.rs#L234) `VerifyStateTool`. Polls with a time limit and needs several good samples in a row, so a brief flash does not count as success.
- **Fix clicks from a resized screenshot**: [`libs/cua-driver/rust/crates/cua-driver-core/src/coordinate_space.rs:363`](../../ai-and-agents/browser-agents/vendored/cua/libs/cua-driver/rust/crates/cua-driver-core/src/coordinate_space.rs#L363) `map_args`. Scales points from the image the model saw back to the real screenshot, keeps edge points in bounds, and refuses when it has no matching screenshot.
- Use it to: desktop control for AI agents; check that a computer-use action worked; map clicks from a resized screenshot; computer-use MCP server
- Copy with it: `libs/cua-driver/rust/crates/cua-driver-core/src/protocol.rs`; `libs/cua-driver/rust/crates/cua-driver-core/src/tool.rs`; `libs/cua-driver/rust/crates/cua-driver-core/src/tool_args.rs`
- Needs: Rust; tokio; serde_json; the cua_driver_contract crate
- Change: The rules are small but use the driver's tool and session types. For another language, port evaluate_predicates and the scaling step; both are plain logic with tests in the same file.
- Watch out: Core files are very large; tool.rs is about 347 KB and was not read. State is matched on JSON field names. Platform input code, the Lume virtual machines and the benchmark were not read. The local real-matrix.py says it is a temporary file that should not be committed.

### Skyvern-AI/skyvern

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/Skyvern-AI/skyvern)

Browser automation driven by an LLM. An injected script turns the page into a tree of usable elements, and Python code connects to local or remote browsers and performs the actions.

- **Decide what is clickable**: [`skyvern/webeye/scraper/domUtils.js:1251`](https://github.com/Skyvern-AI/skyvern/blob/616f6eb35ae39ac58aa490bd2e188a7884a89141/skyvern/webeye/scraper/domUtils.js#L1251) (upstream) `isInteractable`. Goes past tags and roles: hover-only buttons, pointer cursors, jQuery and Angular click handlers, Google address suggestions, and date picker, DataTables and Kendo widgets.
- **Remote browser connection with retry**: [`skyvern/webeye/cdp_retry.py:241`](https://github.com/Skyvern-AI/skyvern/blob/616f6eb35ae39ac58aa490bd2e188a7884a89141/skyvern/webeye/cdp_retry.py#L241) (upstream) `connect_over_cdp_with_retry`. Checks the address, connects to the exact IP it checked, tries other IPs on later attempts, and retries only transport failures inside a deadline for each attempt.
- Use it to: automate web forms with AI; find clickable elements on any page; connect to a remote browser reliably
- Needs: Playwright; websockets
- Change: AGPL-3.0: do not copy into closed code. Learn the list of cases and write your own version.
- Watch out: domUtils.js is over 4,200 lines and many rules match class names of particular widgets, so they need upkeep. The tree stops at 15,000 elements. The connection code depends on Skyvern settings and address checks.

---
[← Browser & Computer-Use Agents](./README.md) · [All best parts](../../BEST-PARTS.md)
