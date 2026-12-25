# Best Parts: Code Quality & Review

What to reuse from each project, found by reading its code. 11 projects: 7 adapt, 4 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Apply automatic fixes to text or code | **eslint/eslint** [`lib/linter/source-code-fixer.js:61`](../../devops-and-automation/code-quality/vendored/eslint/lib/linter/source-code-fixer.js#L61) | Small file in the local copy that is easy to lift into any JavaScript tool. | In Rust, or when a bad fix must never be saved, follow astral-sh/ruff, which stops if a fix breaks valid code. |
| Generate nicely formatted code | **prettier/prettier** [`src/document/printer/printer.js:179`](../../devops-and-automation/code-quality/vendored/prettier/src/document/printer/printer.js#L179) | Layout engine that is separate from any language and can be used from the npm package. | To format whole projects quickly with one tool use biomejs/biome; for Python use astral-sh/ruff. |
| Review pull requests with AI | **The-PR-Agent/pr-agent** [`pr_agent/algo/pr_processing.py:883`](../../devops-and-automation/code-quality/vendored/pr-agent/pr_agent/algo/pr_processing.py#L883) | MIT licence, supports several git hosts, and handles diffs too large for one call. | Study kodustech/kodus-ai for reviewing only what is new after a rebase; its licence does not allow copying into closed code. |
| Turn on a strict checker without fixing every old problem first | **vimeo/psalm** [`src/Psalm/ErrorBaseline.php:40`](../../devops-and-automation/code-quality/vendored/psalm/src/Psalm/ErrorBaseline.php#L40) | Baseline stores the code text, so moved lines stay known, and it only shrinks when updated. | To follow each problem across scans with its history study SonarSource/sonarqube. |
| Skip files that have not changed | **prettier/prettier** [`src/cli/format-results-cache.js:35`](../../devops-and-automation/code-quality/vendored/prettier/src/cli/format-results-cache.js#L35) | Short local file that can compare by file date or by content. | For large projects with many threads follow the one-file-per-package cache in astral-sh/ruff. |
| Fail a build when quality or coverage drops | **SonarSource/sonarqube** [`server/sonar-server-common/src/main/java/org/sonar/server/qualitygate/QualityGateEvaluatorImpl.java:56`](https://github.com/SonarSource/sonarqube/blob/bfa4ec1cff6bff20a64b4dda1973647b2cdf9a12/server/sonar-server-common/src/main/java/org/sonar/server/qualitygate/QualityGateEvaluatorImpl.java#L56) (upstream) | Clear pass or fail rules that ignore percentages on very small changes. | For coverage that dropped outside the edited lines study codecov/umbrella. |
| Check the licences of code you use | **aboutcode-org/scancode-toolkit** [`src/licensedcode/index.py:966`](https://github.com/aboutcode-org/scancode-toolkit/blob/3c4fddd0e14f9a21a0400683bfa8ae2a9b96da03/src/licensedcode/index.py#L966) (upstream) | The only licence scanner here; run it as a command line tool. | No alternative in this category. |

## Every project

### astral-sh/ruff

**Adapt** · `MIT` · [local copy](../../devops-and-automation/code-quality/vendored/ruff/) · [upstream](https://github.com/astral-sh/ruff)

Python linter and formatter in Rust. The local copy has the web playground, a fuzz tester and packaging files; the Rust linter and formatter source is upstream.

- **Apply fixes in one pass**: [`crates/ruff_linter/src/fix/mod.rs:54`](../../devops-and-automation/code-quality/vendored/ruff/crates/ruff_linter/src/fix/mod.rs#L54) `apply_fixes`. Orders fixes by position, skips overlaps, applies an edit shared by two fixes once, allows only one fix per isolation group, and records a source map. Unsafe fixes are filtered out unless asked for.
- **Fix until stable, with a safety check**: [`crates/ruff_linter/src/linter.rs:525`](../../devops-and-automation/code-quality/vendored/ruff/crates/ruff_linter/src/linter.rs#L525) `lint_fix`. Parses again after each round and stops with an error if a fix broke code that was valid before, instead of saving it. Gives up after 100 rounds and names the rules involved.
- **Result cache**: [`crates/ruff/src/cache.rs:188`](../../devops-and-automation/code-quality/vendored/ruff/crates/ruff/src/cache.rs#L188) `PackageCache`. One file per package, keyed by settings and version; entries depend on modified time and permissions. Writes to a temporary file and renames it, treats a damaged cache as empty, and drops files not seen for 30 days.
- **Run a program with a time limit**: [`python/py-fuzzer/fuzz.py:114`](../../devops-and-automation/code-quality/vendored/ruff/python/py-fuzzer/fuzz.py#L114) `run_executable`. Starts the program in its own group and, on timeout or Ctrl+C, kills the whole group on Linux and macOS so no child process is left running.
- Use it to: apply code fixes until nothing changes; cache results per file safely; stop a hung child process and its children; lint and format Python
- Copy with it: `crates/ruff_diagnostics/src/edit.rs`; `crates/ruff_diagnostics/src/fix.rs`; `crates/ruff_diagnostics/src/source_map.rs`
- Needs: Rust; rkyv; tempfile; Python 3.14+ for the fuzz script
- Change: To lint, install ruff. Copy the fix and cache ideas into your own tool; cmp_fix lists special cases for ruff rules that you should delete. run_executable copies out on its own.
- Watch out: The cache trusts modified time, so a file changed without a new time is seen as unchanged. On Windows run_executable kills only the main process, not its children.

### biomejs/biome

**Adapt** · `Apache-2.0` · [local copy](../../devops-and-automation/code-quality/vendored/biome/) · [upstream](https://github.com/biomejs/biome)

Linter and formatter in Rust. The local copy has only manifests, readmes, build scripts and examples; no linter or formatter source.

- **Disable comment parser**: [`crates/biome_suppression/src/lib.rs:95`](../../devops-and-automation/code-quality/vendored/biome/crates/biome_suppression/src/lib.rs#L95) `parse_suppression_comment`. Reads line, block, hash, HTML and MDX comments, supports line, whole-file and start/end ranges, accepts several categories in one comment, asks for a reason, and returns errors with exact positions.
- **Rule runner**: [`crates/biome_analyze/src/lib.rs:323`](../../devops-and-automation/code-quality/vendored/biome/crates/biome_analyze/src/lib.rs#L323) `PhaseRunner`. Runs visitors over the syntax tree in phases, queues findings by position, drops those covered by a disable comment, and at the end reports comments that hid nothing or repeat another one.
- **Name registry built at compile time**: [`crates/biome_diagnostics_categories/build.rs:4`](../../devops-and-automation/code-quality/vendored/biome/crates/biome_diagnostics_categories/build.rs#L4) `define_categories`. Turns one list of rule names and links into constants, a parser and macros, so a misspelled name fails to compile.
- Use it to: parse disable comments that require a reason; run lint rules in phases; lint and format JavaScript, JSON and CSS
- Copy with it: `crates/biome_analyze/src/suppressions.rs`; `crates/biome_analyze/src/signals.rs`
- Needs: Rust; biome_rowan (syntax tree); biome_diagnostics; biome_console
- Change: To lint or format, install the npm package. To reuse the comment parser, copy the crate and replace the biome text range and message types.
- Watch out: The crates depend on each other, so taking one brings several more. The comment parser panics on a comment opener it does not know.

### eslint/eslint

**Adapt** · `MIT` · [local copy](../../devops-and-automation/code-quality/vendored/eslint/) · [upstream](https://github.com/eslint/eslint)

JavaScript linter. The local copy has the engine, config loading and command line; the rules, the JavaScript language layer and the result cache are upstream.

- **Merge fixes into text**: [`lib/linter/source-code-fixer.js:61`](../../devops-and-automation/code-quality/vendored/eslint/lib/linter/source-code-fixer.js#L61) `applyFixes`. Sorts fixes by position, applies them in one pass, skips any that overlap or touch an earlier one and hands those back for the next pass. Handles a byte-order mark and can filter which fixes to apply. Has almost no dependencies.
- **Fix until stable**: [`lib/linter/linter.js:351`](../../devops-and-automation/code-quality/vendored/eslint/lib/linter/linter.js#L351) `verifyAndFix`. Lints and fixes up to 10 times, stops on a syntax error, detects two fixes that keep undoing each other, and lints again at the end so the messages match the final text.
- **Disable comments**: [`lib/linter/apply-disable-directives.js:189`](../../devops-and-automation/code-quality/vendored/eslint/lib/linter/apply-disable-directives.js#L189) `processUnusedDirectives`. Turns block, line and next-line comments into start and stop pairs, keeps hidden problems with their reason, and reports comments that hide nothing, with a fix that removes them.
- **Shared work list for threads**: [`lib/eslint/worker.js:122`](../../devops-and-automation/code-quality/vendored/eslint/lib/eslint/worker.js#L122) `filePathIndexArray`. Each thread takes the next file with one atomic counter in shared memory, so fast threads take more files and no central queue is needed. Results carry their index so order can be restored.
- Use it to: apply several automatic text fixes safely; add disable comments to a linter; share files between worker threads; lint JavaScript
- Copy with it: `lib/eslint/eslint.js`
- Needs: Node.js; debug; espree; esquery
- Change: To lint, install the npm package. To reuse parts, copy source-code-fixer.js and replace the debug call; copy the worker loop as a pattern.
- Watch out: The fixer skips fixes that only touch, so one pass is not enough. A fix that is syntactically wrong is kept: the loop stops at the error and does not restore the earlier text. The engine will not start from the local copy alone because the rules folder is missing.

### phpstan/phpstan

**Adapt** · `MIT` · [local copy](../../devops-and-automation/code-quality/vendored/phpstan/) · [upstream](https://github.com/phpstan/phpstan)

Release repository for the PHPStan checker: a phar loader, the website and the online playground. The analyser itself is developed in a different repository, phpstan/phpstan-src.

- **Playground API**: [`playground-api/handler.ts:272`](../../devops-and-automation/code-quality/vendored/phpstan/playground-api/handler.ts#L272) `createTabs`. Runs one snippet on ten PHP versions at the same time, then merges neighbouring versions with identical errors into one tab such as PHP 8.0 - 8.4. Checks input, and treats a runner failure as an error even when the call itself succeeded.
- **Request config without mix-ups**: [`playground-runner/runner-config.php:113`](../../devops-and-automation/code-quality/vendored/phpstan/playground-runner/runner-config.php#L113) `playground_config_path`. Names each generated config file by a hash of its content, so a warm server cannot answer with the previous request's cached settings. Also keeps environment secrets out of the generated container and unpacks prebuilt containers with a write then rename.
- **Phar class loader**: [`bootstrap.php:9`](../../devops-and-automation/code-quality/vendored/phpstan/bootstrap.php#L9) `PharAutoloader`. Loads the tool's classes from the phar only when asked, and skips a polyfill the host project has already loaded.
- Use it to: online playground for a code checker; group identical results by version; load a tool from a phar file; check PHP types
- Copy with it: `playground-runner/bref.php`; `playground-runner/precompile.php`
- Needs: PHP; Node.js; AWS Lambda and S3; zod
- Change: To check PHP, add phpstan/phpstan as a dev dependency. For a playground, copy createTabs and the config naming, and replace the fixed bucket name and Lambda calls.
- Watch out: The core analyser is not here, so nothing in this repository shows how types are worked out. The API code shown has no rate limit or code size check.

### prettier/prettier

**Adapt** · `MIT` · [local copy](../../devops-and-automation/code-quality/vendored/prettier/) · [upstream](https://github.com/prettier/prettier)

Code formatter for web languages. The local copy has the command line and the main flow; the layout engine, comment handling and the language printers are upstream.

- **Layout engine**: [`src/document/printer/printer.js:179`](../../devops-and-automation/code-quality/vendored/prettier/src/document/printer/printer.js#L179) `printDocToString`. Takes a tree of text, groups, indents and possible line breaks, keeps each group on one line when it fits and breaks it when not. Works with a stack instead of recursion and measures only as far as the next line break. Good base for any code generator.
- **Paths to files**: [`src/cli/expand-patterns.js:14`](../../devops-and-automation/code-quality/vendored/prettier/src/cli/expand-patterns.js#L14) `expandPatterns`. Accepts files, folders, globs and exclusions, removes duplicates, refuses symbolic links, handles Windows slashes and gives a different message for each kind of empty result.
- **Skip unchanged files**: [`src/cli/format-results-cache.js:35`](../../devops-and-automation/code-quality/vendored/prettier/src/cli/format-results-cache.js#L35) `FormatResultsCache`. Keys each file by its date or content plus a hash of tool version, Node version and options, and deletes and rebuilds a cache file it cannot read.
- **Format a selection**: [`src/main/range.js:213`](../../devops-and-automation/code-quality/vendored/prettier/src/main/range.js#L213) `calculateRange`. Trims blank space from the selected range and widens it to whole statements the parser understands.
- Use it to: format generated code to a line width; turn command line paths and globs into a file list; skip unchanged files with a cache; format only a selected range
- Copy with it: `src/document/builders`; `src/document/utilities`; `src/document/printer/indent.js`; `src/document/printer/print-result.js`; `src/document/printer/trim-indentation.js`; `src/main/core.js`
- Needs: Node.js; fast-glob; file-entry-cache
- Change: To format code, install the npm package; its doc printer is part of the package. Copy src/document only if you need your own layout engine without the rest.
- Watch out: A tree with wrong group nesting still prints, just badly, so test the output. Range formatting depends on lists of node types per language and does not suit a new language as it is.

### The-PR-Agent/pr-agent

**Adapt** · `MIT` · [local copy](../../devops-and-automation/code-quality/vendored/pr-agent/) · [upstream](https://github.com/The-PR-Agent/pr-agent)

AI reviewer for pull requests on GitHub, GitLab, Bitbucket, Azure DevOps and Gitea. The local copy has the webhook servers, settings and prompts; diff handling, git providers and the review tools are upstream.

- **Pack a diff into a token budget**: [`pr_agent/algo/pr_processing.py:883`](../../devops-and-automation/code-quality/vendored/pr-agent/pr_agent/algo/pr_processing.py#L883) `generate_full_patch`. Adds whole file patches until the budget is used, counts the joined text again and drops patches if it went over, and returns the files that did not fit so they can go in another call or be listed.
- **Comments posted once**: [`pr_agent/algo/inline_comment_dedup.py:238`](../../devops-and-automation/code-quality/vendored/pr-agent/pr_agent/algo/inline_comment_dedup.py#L238) `InlineCommentStore`. Hides two short hashes in each comment, one for the wording and one for the suggested code, and skips a new comment when either matches. Needs no database, and still works within one run if old comments cannot be read.
- **Settings a repository may not change**: [`pr_agent/config_security.py:45`](../../devops-and-automation/code-quality/vendored/pr-agent/pr_agent/config_security.py#L45) `REPO_HOST_ONLY_KEYS_BY_SECTION`. List of settings that a reviewed repository or a comment must not override, such as output addresses, credentials and file paths, with the attack each one prevents.
- **Request size limit**: [`pr_agent/servers/request_body_limit.py:10`](../../devops-and-automation/code-quality/vendored/pr-agent/pr_agent/servers/request_body_limit.py#L10) `RequestBodyLimitMiddleware`. Rejects a body over the limit from its declared size or while counting the received bytes, before the app reads it, then replays it to the app.
- Use it to: fit a large diff into a model's token limit; avoid posting the same review comment twice; fall back to another AI model; limit webhook body size; review pull requests with AI
- Copy with it: `pr_agent/algo/git_patch_processing.py`; `pr_agent/algo/token_handler.py`; `pr_agent/algo/utils.py`; `pr_agent/settings/pr_reviewer_prompts.toml`
- Needs: Python 3.12+; FastAPI; Dynaconf; LiteLLM
- Change: Run it as a GitHub Action or webhook app. The middleware copies out if you pass the size yourself. For the packing code, replace get_settings and the token handler.
- Watch out: Most modules read global settings, so lifting one out takes some work. The wording hash includes the line number and only the first 80 characters, so a comment on code that moved is posted again. The middleware keeps the whole body in memory.

### vimeo/psalm

**Adapt** · `MIT` · [local copy](../../devops-and-automation/code-quality/vendored/psalm/) · [upstream](https://github.com/vimeo/psalm)

PHP checker with taint tracking. The local copy has the public classes, plugin examples and baseline file code; everything under src/Psalm/Internal, including the analyser, is upstream.

- **Baseline of known problems**: [`src/Psalm/ErrorBaseline.php:40`](../../devops-and-automation/code-quality/vendored/psalm/src/Psalm/ErrorBaseline.php#L40) `ErrorBaseline`. Saves current problems by file, type and code text instead of line number, so moving code does not bring them back. Updating only removes fixed entries and never adds new ones, and the file is sorted so diffs stay small.
- **Match problems to the baseline**: [`src/Psalm/Internal/BaselineMatcher.php:42`](../../devops-and-automation/code-quality/vendored/psalm/src/Psalm/Internal/BaselineMatcher.php#L42) `consume`. Uses up one entry per problem, so a second copy of the same bad line is still reported. Cleans line endings and invalid characters the same way on both sides.
- **Taint graph**: [`src/Psalm/Internal/Codebase/TaintFlowGraph.php:2751`](../../devops-and-automation/code-quality/vendored/psalm/src/Psalm/Internal/Codebase/TaintFlowGraph.php#L2751) `connectSinksAndSources`. Collects sources, sinks and the paths between them for the whole project, prepares separate paths for each call so results do not mix, then resolves them and can show the full route of a finding.
- Use it to: adopt a strict checker in an old codebase; follow untrusted input to dangerous calls; check PHP types
- Copy with it: `src/Psalm/Internal/Codebase/DataFlowGraph.php`; `src/Psalm/IssueBuffer.php`
- Needs: PHP; ext-dom
- Change: To check PHP, install it with Composer. For your own checker, copy the two baseline files and replace the Config and FileProvider classes.
- Watch out: The taint graph file is about 4,500 lines and tied to the analyser; treat it as a design to study. The step that walks the graph is in a separate class that was not read. The baseline class will not load from the local copy because it calls BaselineMatcher.

### aboutcode-org/scancode-toolkit

**Reference only** · `Apache-2.0 + CC-BY-4.0 (mixed)` · link only · [upstream](https://github.com/aboutcode-org/scancode-toolkit)

Scanner that finds licences, copyrights and package data in code. Licence text is matched against a large set of rules.

- **Licence matching steps**: [`src/licensedcode/index.py:966`](https://github.com/aboutcode-org/scancode-toolkit/blob/3c4fddd0e14f9a21a0400683bfa8ae2a9b96da03/src/licensedcode/index.py#L966) (upstream) `match_query`. Goes from cheap to costly: a hash of the whole text, then licence id lines, then exact phrases, and only then approximate matching. Removes long complete matches from the text before going on, and accepts a deadline.
- **Candidate shortlist**: [`src/licensedcode/match_set.py:244`](https://github.com/aboutcode-org/scancode-toolkit/blob/3c4fddd0e14f9a21a0400683bfa8ae2a9b96da03/src/licensedcode/match_set.py#L244) (upstream) `compute_candidates`. Ranks rules by shared words, first ignoring and then counting repeats, and keeps the top 50 for the slow comparison. Words typical of legal text must match, which removes most false candidates.
- Use it to: detect licences in source code; find the closest known text among thousands; audit licences before a release
- Needs: Python
- Change: Run it as a command line tool in your build and read its JSON output. Code is Apache-2.0 but the licence data and bundled parts have other terms, so check each file before copying anything.
- Watch out: The shortlist code notes that it still computes too many candidates, which costs time.

### codecov/umbrella

**Reference only** · `Not permissive (see upstream)` · link only · [upstream](https://github.com/codecov/umbrella)

Codecov's API, worker and shared code in Python. The worker reads coverage files in many formats and compares two commits.

- **Unexpected coverage changes**: [`apps/worker/services/comparison/changes.py:87`](https://github.com/codecov/umbrella/blob/17a6108bff56307b0ebd7d20fa1bb579296c8cd9/apps/worker/services/comparison/changes.py#L87) (upstream) `get_changes`. Lines up old and new line numbers using the git diff and reports only coverage that changed outside the edited lines, as well as files that vanished from the report. Handles renames and deletions.
- Use it to: find coverage drops outside the changed lines; compare coverage of two commits; coverage reports on pull requests
- Needs: Python; Django; PostgreSQL; Redis
- Change: The licence (Functional Source License 1.1) bars competing use: use the hosted service or read it for ideas only, and check the licence before hosting it. Rebuild the line mapping yourself.
- Watch out: The main function's own comment says the person documenting it did not write it and learned it from tests, so expect unclear edge cases.

### kodustech/kodus-ai

**Reference only** · `AGPL-3.0 + Enterprise` · link only · [upstream](https://github.com/kodustech/kodus-ai)

Self-hosted AI code reviewer in TypeScript, built as a chain of review stages.

- **What is new after a rebase**: [`libs/code-review/infrastructure/adapters/services/rebase-interdiff.ts:313`](https://github.com/kodustech/kodus-ai/blob/31a2cdacab5d8f308b37f545e1d1dceb484a5e4c/libs/code-review/infrastructure/adapters/services/rebase-interdiff.ts#L313) (upstream) `rebaseInterdiff`. Compares the pull request diff before and after a rebase by changed line, enclosing block and neighbouring lines instead of line numbers. Falls back to reviewing the whole file when a reviewed change disappeared or the comparison takes too long.
- **Diff with line numbers**: [`libs/common/utils/patch.ts:210`](https://github.com/kodustech/kodus-ai/blob/31a2cdacab5d8f308b37f545e1d1dceb484a5e4c/libs/common/utils/patch.ts#L210) (upstream) `convertToUnifiedDiffWithLineNumbers`. Adds the new file's line number to kept and added lines and leaves removed lines without one, so a model can point to a real line. Stops at 50,000 lines and says that the diff was cut.
- Use it to: review only what is new after a rebase; number diff lines for an AI reviewer
- Needs: Node.js; diff (npm)
- Change: AGPL with a separate enterprise licence for some folders: run it as its own service, and do not copy code. Rebuild the interdiff idea from this description.
- Watch out: An edit on a line next to a reviewed change makes that change count as new. Which parts need the enterprise licence was not checked in detail.

### SonarSource/sonarqube

**Reference only** · `LGPL-3.0` · link only · [upstream](https://github.com/SonarSource/sonarqube)

Code quality server in Java. It matches problems between two scans and decides whether a project passes its quality gate.

- **Match problems between scans**: [`sonar-core/src/main/java/org/sonar/core/issue/tracking/Tracker.java:31`](https://github.com/SonarSource/sonarqube/blob/bfa4ec1cff6bff20a64b4dda1973647b2cdf9a12/sonar-core/src/main/java/org/sonar/core/issue/tracking/Tracker.java#L31) (upstream) `trackNonClosed`. Tries the strictest match first (rule, line, line text and message), then loosens step by step. In the middle it detects moved code by comparing hashes of the lines around each problem, and skips the costly comparison when there are too many combinations.
- **Quality gate**: [`server/sonar-server-common/src/main/java/org/sonar/server/qualitygate/QualityGateEvaluatorImpl.java:56`](https://github.com/SonarSource/sonarqube/blob/bfa4ec1cff6bff20a64b4dda1973647b2cdf9a12/server/sonar-server-common/src/main/java/org/sonar/server/qualitygate/QualityGateEvaluatorImpl.java#L56) (upstream) `evaluate`. Checks each condition and ignores failed coverage and duplication conditions on changes under 20 lines, where a percentage means little. Marks the result when it did so.
- Use it to: recognise the same problem after code moves; pass or fail a build on quality rules; track code quality over time
- Needs: Java; SQL database
- Change: LGPL: run the server and use its scanner and web API. Rewrite the matching steps in your own words rather than copying the classes.
- Watch out: The last matching step accepts the same rule and line text with a different message, so two problems on equal lines can be swapped.

---
[← Code Quality & Review](./README.md) · [All best parts](../../BEST-PARTS.md)
