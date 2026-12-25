# Best Parts: Coding Agents

What to reuse from each project, found by reading its code. 9 projects: 9 adapt.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Edit tool that applies find-and-replace from a model | **anomalyco/opencode** [`packages/core/src/tool/plugin/edit.ts:182`](../../ai-and-agents/coding-agents/vendored/opencode/packages/core/src/tool/plugin/edit.ts#L182) | Refuses unclear matches, keeps line endings and gives the model a useful hint on a miss. | Use editblock_coder.py in Aider-AI/aider for Python or for models without tool calls. |
| Apply multi-line patches written by a model | **openai/codex** [`codex-rs/apply-patch/src/seek_sequence.rs:12`](../../ai-and-agents/coding-agents/vendored/codex/codex-rs/apply-patch/src/seek_sequence.rs#L12) | Short, no dependencies, and gets looser only when stricter matching fails. | Use deterministic.ts in continuedev/continue when the model leaves out unchanged code. |
| Give an AI agent an overview of a large repository | **Aider-AI/aider** [`aider/repomap.py:42`](../../ai-and-agents/coding-agents/vendored/aider/aider/repomap.py#L42) | Ranks symbols by use and fits the result to a token budget. | Use refreshIndex.ts in continuedev/continue as the base for a search index that updates per branch. |
| Undo changes made by a coding agent | **cline/cline** [`sdk/packages/core/src/hooks/checkpoint-hooks.ts:497`](../../ai-and-agents/coding-agents/vendored/cline/sdk/packages/core/src/hooks/checkpoint-hooks.ts#L497) | Saves untracked files too, without touching the user's index or stash list. | Follow snapshot.ts in anomalyco/opencode to keep snapshots outside the user's repository. |
| Stop an agent that repeats itself | **google-gemini/gemini-cli** [`packages/core/src/services/loopDetectionService.ts:133`](../../ai-and-agents/coding-agents/vendored/gemini-cli/packages/core/src/services/loopDetectionService.ts#L133) | Finds repeating tool cycles and repeated text without a model call. | Use history_processors.py in SWE-agent/SWE-agent if the real problem is too much old output in context. |
| Run agent commands on Linux without network access | **openai/codex** [`codex-rs/linux-sandbox/src/seccomp.rs:101`](../../ai-and-agents/coding-agents/vendored/codex/codex-rs/linux-sandbox/src/seccomp.rs#L101) | Enforced by the kernel and covers common ways around a simple socket block. | Add the pattern list in aaif-goose/goose for warnings; it is not a sandbox. |

## Every project

### aaif-goose/goose

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/coding-agents/vendored/goose/) · [upstream](https://github.com/aaif-goose/goose)

Rust agent with desktop and command line apps. The parts read check tool calls for dangerous commands and network destinations, and decide when a conversation should be shortened.

- **List of dangerous command patterns**: [`crates/goose/src/security/patterns.rs:47`](../../ai-and-agents/coding-agents/vendored/goose/crates/goose/src/security/patterns.rs#L47) `THREAT_PATTERNS`. Named regular expressions with a risk level and category, covering disk wiping, downloads piped to a shell, data theft and more. It is a data table, so it is easy to move to another language.
- **Find network destinations in a command**: [`crates/goose/src/security/egress_inspector.rs:49`](../../ai-and-agents/coding-agents/vendored/goose/crates/goose/src/security/egress_inspector.rs#L49) `extract_destinations`. Pulls hosts from URLs, git, S3, Google storage, scp, ssh, docker, netcat and package publishing. A companion function guesses whether data goes out or comes in.
- **Batching rule for summarising old tool calls**: [`crates/goose/src/context_mgmt/mod.rs:239`](../../ai-and-agents/coding-agents/vendored/goose/crates/goose/src/context_mgmt/mod.rs#L239) `tool_ids_to_summarize`. Leaves the latest tool calls alone and acts only once a full batch is waiting, with a cutoff that grows with the model's context size, so history is not rewritten at every step.
- Use it to: flag dangerous shell commands from an AI agent; log where agent commands send data; decide when to compact a long chat
- Needs: Rust; regex; rmcp
- Change: patterns.rs needs only regex. For egress, copy extract_destinations and detect_direction and add your own allow or block decision.
- Watch out: The egress inspector only logs: it always returns Allow. Patterns match text, so quoting tricks or scripts written to a file get past them; use a sandbox as well. The web tool list is fixed by name. Summarising tool calls is off unless a setting turns it on. The main compaction logic sits in a separate crate that was not read.

### Aider-AI/aider

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/coding-agents/vendored/aider/) · [upstream](https://github.com/Aider-AI/aider)

Python terminal assistant. It ranks code symbols to build a small map of the repository for the model, and applies edits written as search and replace blocks.

- **Repository map within a token budget**: [`aider/repomap.py:42`](../../ai-and-agents/coding-agents/vendored/aider/aider/repomap.py#L42) `RepoMap`. Links files by which symbols they define and use, ranks them with PageRank weighted toward files in the chat and names the user mentioned, then searches for the number of symbols that fits the token limit within about 15%.
- **Forgiving search and replace**: [`aider/coders/editblock_coder.py:157`](../../ai-and-agents/coding-agents/vendored/aider/aider/coders/editblock_coder.py#L157) `replace_most_similar_chunk`. Tries exact lines, then the same block with a uniform indentation shift, then blocks shortened with '...', where each piece must match exactly once.
- **Error text that helps the model retry**: [`aider/coders/editblock_coder.py:41`](../../ai-and-agents/coding-agents/vendored/aider/aider/coders/editblock_coder.py#L41) `apply_edits`. Shows the closest real lines, says when the new text is already there, and tells the model which blocks worked so it resends only the failed ones.
- Use it to: give an AI a map of a large codebase; apply search and replace blocks from a chat reply; pair programming in the terminal
- Copy with it: `aider/queries`; `aider/special.py`; `aider/waiting.py`
- Needs: Python; networkx; grep-ast; tree-sitter; pygments; diskcache
- Change: The replace functions are plain Python and lift out easily. RepoMap expects an io object and a model with a token counter; pass small stand-ins and copy the queries folder.
- Watch out: In get_ranked_tags the square root of the reference count is taken again for each file that defines the name, so later files get too little weight. Edits are written as they succeed, so a failed batch leaves files half changed unless you do a dry run first. If a block does not match its file, it is tried on every other file in the chat. The fuzzy matching code sits after a return and never runs.

### anomalyco/opencode

**Adapt** · `MIT` · [local copy](../../ai-and-agents/coding-agents/vendored/opencode/) · [upstream](https://github.com/anomalyco/opencode)

TypeScript coding agent built on the Effect library. The parts read are its edit tool, which matches text the model wrote against the real file, and its project snapshots.

- **Edit matching that keeps line endings**: [`packages/core/src/tool/plugin/edit.ts:182`](../../ai-and-agents/coding-agents/vendored/opencode/packages/core/src/tool/plugin/edit.ts#L182) `matchView`. Tries exact text, then curly quotes and dashes as plain ones, then trailing spaces ignored. Matches on a view with plain line endings and maps positions back, so CRLF and mixed files keep their bytes outside the change.
- **Helpful message when an edit misses**: [`packages/core/src/tool/plugin/edit.ts:221`](../../ai-and-agents/coding-agents/vendored/opencode/packages/core/src/tool/plugin/edit.ts#L221) `missHint`. Says if the new text is already there, or shows up to 12 of the closest real lines with numbers. Only shown when reading that file is already allowed, so a failed edit cannot leak content.
- **Snapshots in a separate git store**: [`packages/core/src/snapshot.ts:19`](../../ai-and-agents/coding-agents/vendored/opencode/packages/core/src/snapshot.ts#L19) `Snapshot`. Keeps snapshots in the app's data folder, not the user's repository, skips untracked files over 2 MB, refuses to snapshot the home folder or disk root, and blocks restore paths outside the project.
- Use it to: find-and-replace edit tool for an AI agent; edit files with Windows line endings safely; snapshot a project outside its git folder
- Copy with it: `packages/core/src/git.ts`; `packages/core/src/file-mutation.ts`
- Needs: TypeScript; effect; git
- Change: The matching functions in edit.ts are plain string code: copy them and call them from your own tool. The snapshot service depends on Effect and git.ts, so rewrite it from its rules.
- Watch out: The edit must match exactly one place unless replaceAll is set, so models need enough context. Indentation differences are not forgiven. Line matching compares every line of the file, which is slow on very large files. Snapshots are off for projects without git.

### cline/cline

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/coding-agents/vendored/cline/) · [upstream](https://github.com/cline/cline)

TypeScript coding agent shipped as a VS Code extension, command line and SDK. The part read saves the workspace with git before each user turn so changes can be rolled back.

- **Workspace checkpoints with git**: [`sdk/packages/core/src/hooks/checkpoint-hooks.ts:497`](../../ai-and-agents/coding-agents/vendored/cline/sdk/packages/core/src/hooks/checkpoint-hooks.ts#L497) `createCheckpointHooks`. Saves tracked and untracked files as a stash-shaped commit without touching the working tree or the user's index, and stores it under a private ref so it stays out of git stash list. A resumed run does not overwrite the snapshot taken before it.
- **Fast snapshot of untracked files**: [`sdk/packages/core/src/hooks/checkpoint-hooks.ts:249`](../../ai-and-agents/coding-agents/vendored/cline/sdk/packages/core/src/hooks/checkpoint-hooks.ts#L249) `createUntrackedParentCommit`. Keeps a separate git index between turns so unchanged files are not hashed again, passes paths through a file to avoid command-length limits, removes entries for deleted files, and rebuilds once if the index is damaged.
- Use it to: undo file changes made by an AI agent; checkpoint a git workspace before each agent turn; coding agent for VS Code and the terminal
- Copy with it: `sdk/packages/core/src/session/user-run-messages.ts`
- Needs: git; Node.js; @cline/shared
- Change: Copy the git functions and replace the hook wrapper, logger, data folder and message counter with yours. The restore step is in another file that was not read.
- Watch out: Works only in a git repository. If the snapshot fails it falls back to the HEAD commit, which does not contain uncommitted work. Every new untracked file that is not ignored is stored in the repository's git objects, large ones included. Scratch folders are removed after 14 days.

### continuedev/continue

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/coding-agents/vendored/continue/) · [upstream](https://github.com/continuedev/continue)

TypeScript coding assistant for editors. The parts read track which files need indexing per branch, merge shortened model output into a file using its syntax tree, and locate text to replace.

- **Incremental index bookkeeping**: [`core/indexing/refreshIndex.ts:395`](../../ai-and-agents/coding-agents/vendored/continue/core/indexing/refreshIndex.ts#L395) `getComputeDeleteAddRemove`. Compares file times first and hashes only what changed, then sorts files into compute, delete, add tag and remove tag. Content already indexed on another branch is tagged instead of computed again.
- **Merge code with skipped sections**: [`core/edit/lazy/deterministic.ts:129`](../../ai-and-agents/coding-agents/vendored/continue/core/edit/lazy/deterministic.ts#L129) `deterministicApplyLazyEdit`. Uses the syntax tree to fill 'existing code' comments with the original code, without a second model call. Gives up when no match is found or over 30% of the diff is removals, so you can fall back to a model.
- **Text search in steps**: [`core/edit/searchAndReplace/findSearchMatch.ts:324`](../../ai-and-agents/coding-agents/vendored/continue/core/edit/searchAndReplace/findSearchMatch.ts#L324) `findSearchMatch`. One small file without imports that reports which method matched: exact, trimmed, ignoring case, or ignoring all whitespace.
- Use it to: re-index only changed files in a codebase; merge AI code that says existing code here; find text to replace in a file
- Copy with it: `core/indexing/utils.ts`; `core/indexing/types.ts`; `core/diff/myers.ts`; `core/edit/lazy/findInAst.ts`; `core/util/treeSitter.ts`
- Needs: TypeScript; sqlite and sqlite3; p-limit; web-tree-sitter; fastest-levenshtein
- Change: For indexing, supply your own file list, reader and database path. For edits, drop the ignore-case and ignore-whitespace steps in findSearchMatch or ask the user when they are used.
- Watch out: findSearchMatch takes the first match and can match with the wrong case or with all spaces removed, which may change the wrong code. The lazy merge has an option to handle only full rewrites, which its comment calls a slow reintroduction, so treat it as not fully trusted. Files over 5 MB are not indexed.

### google-gemini/gemini-cli

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/coding-agents/vendored/gemini-cli/) · [upstream](https://github.com/google-gemini/gemini-cli)

TypeScript terminal agent for Gemini. The parts read detect when the model repeats itself and decide whether each tool call runs, asks the user or is refused.

- **Loop detection in three layers**: [`packages/core/src/services/loopDetectionService.ts:133`](../../ai-and-agents/coding-agents/vendored/gemini-cli/packages/core/src/services/loopDetectionService.ts#L133) `LoopDetectionService`. Catches the same tool calls repeating in cycles of 1 to 5, and repeated text while it streams, skipping code blocks and lists that share a prefix. After 30 turns it also asks a model, and checks more or less often depending on its confidence.
- **Rules for tool permission**: [`packages/core/src/policy/policy-engine.ts:302`](../../ai-and-agents/coding-agents/vendored/gemini-cli/packages/core/src/policy/policy-engine.ts#L302) `PolicyEngine`. Sorted rules match on tool, MCP server, arguments, mode and subagent. With no user present the default is deny. Redirects and command substitution turn a prefix-based allow back into a question, and argument patterns must use a regex engine that cannot hang.
- Use it to: stop an AI agent stuck in a loop; allow, ask or deny rules for agent tools; terminal agent for Gemini models
- Copy with it: `packages/core/src/policy/types.ts`; `packages/core/src/utils/shell-utils.ts`
- Needs: TypeScript; Node.js; tree-sitter shell parser for the policy engine
- Change: Take checkToolCallLoop and the text-chunk functions; they need only node:crypto. The model check and logging are tied to Gemini classes, so pass in your own. Read the policy engine for its rules and rebuild a smaller one.
- Watch out: Tool calls are compared by exact JSON, so one changed argument hides a loop, and a poll repeated 5 times counts as one. In YOLO mode dangerous or unparseable commands keep their allow decision. isTrustedFolder returns true if no check is supplied. The policy file is 1,447 lines and only its first part was read.

### openai/codex

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/coding-agents/vendored/codex/) · [upstream](https://github.com/openai/codex)

Rust coding agent for the terminal. The parts read apply model-written patches, limit system calls for sandboxed commands on Linux, and recognise risky commands.

- **Find patch lines despite small differences**: [`codex-rs/apply-patch/src/seek_sequence.rs:12`](../../ai-and-agents/coding-agents/vendored/codex/codex-rs/apply-patch/src/seek_sequence.rs#L12) `seek_sequence`. Tries exact lines, then ignores trailing spaces, then all outer spaces, then fancy dashes and quotes. Can start from the end of the file. About 110 lines with no dependencies.
- **Turn patch chunks into replacements**: [`codex-rs/apply-patch/src/file_update.rs:60`](../../ai-and-agents/coding-agents/vendored/codex/codex-rs/apply-patch/src/file_update.rs#L60) `compute_replacements`. Works forward through the file so repeated code matches in order, leaves context lines untouched to keep their exact bytes, and fails with the missing text instead of guessing.
- **Network block with seccomp**: [`codex-rs/linux-sandbox/src/seccomp.rs:101`](../../ai-and-agents/coding-agents/vendored/codex/codex-rs/linux-sandbox/src/seccomp.rs#L101) `install_network_seccomp_filter_on_current_thread`. Blocks sockets except local Unix ones, plus process tracing, io_uring and the x32 call numbers that would get around a simple filter. Comments explain each choice.
- **Dangerous command check through wrappers**: [`codex-rs/shell-command/src/command_safety/is_dangerous_command.rs:38`](../../ai-and-agents/coding-agents/vendored/codex/codex-rs/shell-command/src/command_safety/is_dangerous_command.rs#L38) `dangerous_command_match`. Looks inside sudo, env, trap and shell -c scripts to a set depth, and treats deeper nesting as dangerous.
- Use it to: apply patches written by an AI model; block network access for commands on Linux; spot dangerous shell commands behind wrappers
- Copy with it: `codex-rs/apply-patch/src/parser.rs`; `codex-rs/apply-patch/src/text_file.rs`; `codex-rs/shell-command/src/bash.rs`
- Needs: Rust; seccompiler and libc for the sandbox; similar; tree-sitter for shell parsing
- Change: seek_sequence.rs lifts out alone and is short enough to port. compute_replacements needs the chunk and Replacement types. The seccomp file uses codex policy types; replace them with your own on/off settings.
- Watch out: The seccomp filter does not limit files; that is done by bubblewrap in other files. On POSIX the command check matches little beyond rm with force, so it is not a full safety list. The loosest patch match ignores indentation, which can hit the wrong place in Python or YAML. Files are updated one by one; whether a multi-file patch rolls back was not checked.

### OpenHands/OpenHands

**Adapt** · `MIT` · [local copy](../../ai-and-agents/coding-agents/vendored/OpenHands/) · [upstream](https://github.com/OpenHands/OpenHands)

TypeScript web and desktop app, called Agent Canvas, that starts conversations with coding agents running on separate servers. This repository holds the screens, API clients and launch scripts, not the agent loop.

- **HTTP and WebSocket proxy for local backends**: [`scripts/proxy-utils.mjs:324`](../../ai-and-agents/coding-agents/vendored/OpenHands/scripts/proxy-utils.mjs#L324) `createProxyHandlers`. Handles early failures on both HTTP and WebSocket, ignores harmless socket resets, counts open requests, and opens a new connection per plain-HTTP request because reused ones caused random 502s when the backend was closing.
- **Rewrite JSON replies safely in a proxy**: [`scripts/proxy-utils.mjs:237`](../../ai-and-agents/coding-agents/vendored/OpenHands/scripts/proxy-utils.mjs#L237) `rewriteJsonResponse`. Changes a JSON body only up to a size limit. Larger, compressed or non-JSON replies stream through unchanged instead of being cut.
- **Tool that lets the agent drive the UI**: [`tools/canvas_ui_tool.py:117`](../../ai-and-agents/coding-agents/vendored/OpenHands/tools/canvas_ui_tool.py#L117) `CanvasUITool`. The server only acknowledges the call and the browser acts on it from the event stream, so the agent can open a file, tab or preview without the server knowing about the screen. The file calls itself the legacy version; the idea is what to take.
- Use it to: web screen for several coding agents; reverse proxy for a local agent server with WebSockets; let an agent point the UI at a file or tab
- Needs: Node.js 24+; httpxy; openhands-sdk for the Python tool
- Change: proxy-utils.mjs needs only httpxy, so copy that file alone. For an agent loop, look at the OpenHands SDK package that the Python tool imports, or another project in this category.
- Watch out: The proxy adds no login or allow-list; put your own in front of it. Its diagnostics default to SIGUSR1, a Unix signal. The Python tool file is kept for old conversations only.
- README says otherwise: The catalog treats this as the agent itself. The code here is the control screen; the agent and its tools come from the separate openhands.sdk package.

### SWE-agent/SWE-agent

**Adapt** · `MIT` · [local copy](../../ai-and-agents/coding-agents/vendored/SWE-agent/) · [upstream](https://github.com/SWE-agent/SWE-agent)

Python research agent that fixes GitHub issues in a container. History processors shorten what the model sees, and small command-line tools do the editing.

- **Hide old command output**: [`sweagent/agent/history_processors.py:85`](../../ai-and-agents/coding-agents/vendored/SWE-agent/sweagent/agent/history_processors.py#L85) `LastNObservations`. Replaces older outputs with a line count, always keeps the first message with the task, and lets tags force output to stay or go. The polling setting changes history only every few steps so prompt caching still helps.
- **Drop outdated file views**: [`sweagent/agent/history_processors.py:215`](../../ai-and-agents/coding-agents/vendored/SWE-agent/sweagent/agent/history_processors.py#L215) `ClosedWindowHistoryProcessor`. When the same file was shown several times, keeps only the latest view and shortens the rest.
- **Edit tool that undoes bad edits**: [`tools/windowed_edit_replace/bin/edit:58`](https://github.com/SWE-agent/SWE-agent/blob/3ea751c087f32b16e039a2233dd6eefecef325d5/tools/windowed_edit_replace/bin/edit#L58) (upstream) `_LINT_ERROR_TEMPLATE`. Checks the file with flake8 before and after. If the edit added errors it is undone, and the model sees the error, the attempted result and the original side by side.
- **Parsers for model replies**: [`sweagent/tools/parsing.py:371`](../../ai-and-agents/coding-agents/vendored/SWE-agent/sweagent/tools/parsing.py#L371) `FunctionCallingParser`. One of about ten parsers with the same call shape, covering function calls, XML, JSON and code blocks, so models without tool support can still be used.
- Use it to: shorten old tool output in agent history; reject an AI edit that breaks syntax; parse tool calls from different model formats
- Copy with it: `sweagent/types.py`; `tools/windowed/lib/windowed_file.py`; `tools/windowed/lib/flake8_utils.py`
- Needs: Python; pydantic; flake8 for the edit tool
- Change: Copy the history classes and match the message_type and tags fields to your own messages. For the edit tool take the two library files too, and swap flake8 for your language's checker.
- Watch out: The edit tool declares replace_all as type=bool, so any non-empty text, even False, turns it on. With replace_all it reports all lint errors, old ones included, so a file that already had errors rejects every edit. ClosedWindowHistoryProcessor skips a message with numbered lines but no file header, which drops it from history. The project's README says mini-swe-agent has replaced it.

---
[← Coding Agents](./README.md) · [All best parts](../../BEST-PARTS.md)
