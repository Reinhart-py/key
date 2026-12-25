# Best Parts: Desktop Applications

What to reuse from each project, found by reading its code. 26 projects: 1 reuse as is, 4 adapt, 19 reference only, 2 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Embed a terminal in a desktop app | **alacritty/alacritty** [`alacritty_terminal/src/event_loop.rs:46`](../../frontend-and-mobile/desktop-apps/vendored/alacritty/alacritty_terminal/src/event_loop.rs#L46) | UI-free Rust library that keeps reading the shell while the UI draws. | For C# on Windows, start from the ConPTY sample in microsoft/terminal. |
| Start a shell inside a Windows pseudo console from C# | **microsoft/terminal** [`samples/ConPTY/GUIConsole/GUIConsole.ConPTY/Processes/ProcessFactory.cs:21`](../../frontend-and-mobile/desktop-apps/vendored/terminal/samples/ConPTY/GUIConsole/GUIConsole.ConPTY/Processes/ProcessFactory.cs#L21) | Small MIT sample that shows how to attach a process to ConPTY. | For Rust, use the alacritty_terminal crate. |
| Reload a config file when it changes | **alacritty/alacritty** [`alacritty/src/config/monitor.rs:26`](../../frontend-and-mobile/desktop-apps/vendored/alacritty/alacritty/src/config/monitor.rs#L26) | Handles editors that save by rename and groups bursts of events. | For files on network shares, study the checksum and polling approach in keepassxreboot/keepassxc (GPL, ideas only). |
| Copy, move and delete files with undo on Windows | **files-community/Files** [`src/Files.App/Utils/Storage/History/StorageHistoryOperations.cs:10`](../../frontend-and-mobile/desktop-apps/vendored/Files/src/Files.App/Utils/Storage/History/StorageHistoryOperations.cs#L10) | Permissive code that reverses real file operations. | For undo inside a document, study the function-chain pattern in KDE/kdenlive (GPL, ideas only). |
| Snap windows or panels to zones | **microsoft/PowerToys** [`src/modules/fancyzones/FancyZonesLib/Layout.cpp:186`](../../frontend-and-mobile/desktop-apps/vendored/PowerToys/src/modules/fancyzones/FancyZonesLib/Layout.cpp#L186) | Finds which zone or zones are under the pointer. | For resizable split panes inside one window, study the pane tree in zen-browser/desktop (MPL). |
| Split and run SQL scripts, including SQL written by AI | **dbeaver/dbeaver** [`plugins/org.jkiss.dbeaver.model.sql/src/org/jkiss/dbeaver/model/sql/parser/SQLScriptParser.java:92`](../../frontend-and-mobile/desktop-apps/vendored/dbeaver/plugins/org.jkiss.dbeaver.model.sql/src/org/jkiss/dbeaver/model/sql/parser/SQLScriptParser.java#L92) | Splits scripts into statements using the rules of each database. | To add checks before AI-written SQL runs, read ExecuteSQLFunction.java in the same project. |
| Save app settings to a JSON file without losing data | **mozilla-firefox/firefox** [`toolkit/modules/JSONFile.sys.mjs:95`](https://github.com/mozilla-firefox/firefox/blob/d3afe0fae96bc8cba019db843c74cc3178fdeb05/toolkit/modules/JSONFile.sys.mjs#L95) (upstream) | Temp-file writes, grouped saves, corrupt-file handling and backup restore in one 525-line module. | MPL-2.0, so copied files stay MPL; for larger documents, study the SQLite approach in audacity/audacity (GPL, ideas only). |

## Every project

### alacritty/alacritty

**Reuse as is** · `Apache-2.0` · [local copy](../../frontend-and-mobile/desktop-apps/vendored/alacritty/) · [upstream](https://github.com/alacritty/alacritty)

Terminal emulator split into a UI-free library (alacritty_terminal: grid, selection, PTY loop) and a winit/OpenGL front end. A PTY thread parses bytes into a shared terminal guarded by a fair mutex and tells the UI to redraw through an event proxy.

- **PTY event loop**: [`alacritty_terminal/src/event_loop.rs:46`](../../frontend-and-mobile/desktop-apps/vendored/alacritty/alacritty_terminal/src/event_loop.rs#L46) `EventLoop`. Keeps reading while the UI holds the terminal lock and only blocks once its read buffer is full, caps bytes parsed per lock, keeps partial writes queued, times out synchronized updates, and ignores the Linux EIO a PTY gives when the child hangs up.
- **Scrollback ring buffer**: [`alacritty_terminal/src/grid/storage.rs:33`](../../frontend-and-mobile/desktop-apps/vendored/alacritty/alacritty_terminal/src/grid/storage.rs#L33) `Storage`. Scrolling only moves an offset instead of shifting rows; grows in 1,000-line steps, frees memory only after 1,000 spare lines, and avoids a modulo in the hot index path.
- **Config file watcher**: [`alacritty/src/config/monitor.rs:26`](../../frontend-and-mobile/desktop-apps/vendored/alacritty/alacritty/src/config/monitor.rs#L26) `ConfigMonitor`. Watches parent folders so editors that save by rename still trigger, ignores move-away events, debounces bursts, and hashes the path list to know when imports changed and the watcher must restart.
- **Fair mutex**: [`alacritty_terminal/src/sync.rs:11`](../../frontend-and-mobile/desktop-apps/vendored/alacritty/alacritty_terminal/src/sync.rs#L11) `FairMutex`. A second 'next' lock stops a busy reader thread from starving the render thread; lease() lets one side reserve the next turn. Under 50 lines.
- Use it to: embed a terminal emulator core in Rust; read and write a PTY without freezing the UI; scrollback ring buffer; hot reload a config file; reflow terminal text on resize
- Copy with it: `alacritty_terminal`; `alacritty/src/config/monitor.rs`
- Needs: vte; polling; parking_lot; rustix-openpty (Unix); windows-sys and miow (Windows); notify (config watcher)
- Change: Depend on the alacritty_terminal crate instead of copying the grid and PTY code: Term, search and the Unix/Windows PTY files are not in the local copy. Implement EventListener for your UI. FairMutex and the watcher can be lifted alone; replace the watcher's event proxy and thread helper.
- Watch out: The local crate version is 0.26.1-dev. Storage::swap is unsafe and assumes a Row is exactly four machine words, checked only in debug builds. Storage equality panics if either buffer is rotated. The watcher does nothing when given more than 1,024 paths.

### dbeaver/dbeaver

**Adapt** · `Apache-2.0` · [local copy](../../frontend-and-mobile/desktop-apps/vendored/dbeaver/) · [upstream](https://github.com/dbeaver/dbeaver)

Eclipse-based database client in Java. The local copy is plugin manifests, SQL template classes and the sample database handler; the SQL parser and AI tools are upstream.

- **SQL script splitter**: [`plugins/org.jkiss.dbeaver.model.sql/src/org/jkiss/dbeaver/model/sql/parser/SQLScriptParser.java:92`](../../frontend-and-mobile/desktop-apps/vendored/dbeaver/plugins/org.jkiss.dbeaver.model.sql/src/org/jkiss/dbeaver/model/sql/parser/SQLScriptParser.java#L92) `parseQueryImpl`. Tracks nested blocks, so a semicolon inside BEGIN...END, DECLARE, brackets or dollar quotes does not end a statement; handles END LOOP, CASE used as an expression, custom delimiters and blank-line separation per dialect.
- **Guard for SQL written by an AI**: [`plugins/org.jkiss.dbeaver.model.ai/src/org/jkiss/dbeaver/model/ai/functions/ExecuteSQLFunction.java:179`](../../frontend-and-mobile/desktop-apps/vendored/dbeaver/plugins/org.jkiss.dbeaver.model.ai/src/org/jkiss/dbeaver/model/ai/functions/ExecuteSQLFunction.java#L179) `executeVerifiedQueries`. Verifies every statement before running any: rejects executable comments, honours read-only connections, checks the statement category and that each object is in the allowed scope, and falls back to token checks when the parser fails.
- **Schema snapshot within a token budget**: [`plugins/org.jkiss.dbeaver.model.ai/src/org/jkiss/dbeaver/model/ai/impl/AIDatabaseSnapshotService.java:73`](../../frontend-and-mobile/desktop-apps/vendored/dbeaver/plugins/org.jkiss.dbeaver.model.ai/src/org/jkiss/dbeaver/model/ai/impl/AIDatabaseSnapshotService.java#L73) `appendContext`. Tries the full schema first and, if it does not fit, builds a partial one; skips system, hidden and out-of-scope objects.
- Use it to: split a SQL script into statements; let an AI agent run SQL safely; fit a database schema into an LLM token budget; find the SQL statement at the cursor
- Copy with it: `plugins/org.jkiss.dbeaver.model.sql`; `plugins/org.jkiss.dbeaver.model.ai`
- Needs: DBeaver model plugins; Eclipse JFace text document interfaces; JSqlParser
- Change: The parser depends on DBeaver's dialect, preference and document classes. Use the model plugins as a unit, or port the block-tracking loop and the order of checks to your own tokenizer.
- Watch out: parseQueryImpl is one method of roughly 400 lines with many dialect special cases. The splitter relies on each dialect declaring its block keywords. The scope checks depend on metadata the driver can see.

### files-community/Files

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/desktop-apps/vendored/Files/) · [upstream](https://github.com/files-community/Files)

WinUI 3 file manager. File work goes through the Windows shell's file operation API on an STA thread with progress and cancel, and each finished action is stored as a history entry that can be undone or redone.

- **Shell file operations with progress**: [`src/Files.App/Utils/Storage/Operations/FileOperationsHelpers.cs:191`](../../frontend-and-mobile/desktop-apps/vendored/Files/src/Files.App/Utils/Storage/Operations/FileOperationsHelpers.cs#L191) `DeleteItemAsync`. Runs shell operations on an STA thread, sizes items in parallel, reports per-item HRESULTs, supports elevation and cancel by id, and allows for the shell reporting an asynchronously deleted file twice.
- **Undo and redo of file actions**: [`src/Files.App/Utils/Storage/History/StorageHistoryOperations.cs:10`](../../frontend-and-mobile/desktop-apps/vendored/Files/src/Files.App/Utils/Storage/History/StorageHistoryOperations.cs#L10) `StorageHistoryOperations`. Maps each action to its opposite, always confirms before an undo that deletes, and rewrites the stored entry after recycle/restore because Recycle Bin item paths change each time.
- **Collapsible sidebar control**: [`src/Files.App.Controls/Sidebar/SidebarView.xaml.cs:17`](../../frontend-and-mobile/desktop-apps/vendored/Files/src/Files.App.Controls/Sidebar/SidebarView.xaml.cs#L17) `SidebarView`. Switches between minimal, compact and expanded widths and has a resizer that handles pointer and keyboard. Item drag and drop and automation peers sit beside it.
- Use it to: undo and redo file operations; copy, move and delete files through the Windows shell with progress; WinUI sidebar with drag and drop; delete to Recycle Bin from C#
- Copy with it: `src/Files.App.Controls/Sidebar`; `src/Files.App/Utils/Storage/History`; `src/Files.App/Utils/Storage/Operations`
- Needs: Windows App SDK / WinUI 3; Vanara shell wrappers; CommunityToolkit
- Change: Replace the app-wide statics (App.HistoryWrapper, App.Logger), the file tag database update and the StatusCenter progress model with your own. The sidebar's XAML theme files are needed too.
- Watch out: Undo and Redo of archive extraction call Debugger.Break and report success without undoing. Undo of a rename ignores the result of each rename. History lives in memory only and has no size limit. DeleteItemAsync swallows the exception text when the shell call fails.

### microsoft/PowerToys

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/desktop-apps/vendored/PowerToys/) · [upstream](https://github.com/microsoft/PowerToys)

Set of Windows utilities, mostly C++ and C#. The local copy has only tools and build files; the useful logic (FancyZones, PowerRename, Keyboard Manager) is upstream.

- **Zone hit testing for window snapping**: [`src/modules/fancyzones/FancyZonesLib/Layout.cpp:186`](../../frontend-and-mobile/desktop-apps/vendored/PowerToys/src/modules/fancyzones/FancyZonesLib/Layout.cpp#L186) `ZonesFromPoint`. Uses a sensitivity radius so the pointer between two zones selects both, ignores near misses outside a zone, and resolves truly overlapping zones by smallest, largest, position or closest centre.
- **Rename engine**: [`src/modules/powerrename/lib/PowerRenameRegEx.cpp:31`](../../frontend-and-mobile/desktop-apps/vendored/PowerToys/src/modules/powerrename/lib/PowerRenameRegEx.cpp#L31) `Replace`. Normalises to NFC and swaps non-breaking spaces before matching, expands date, metadata, counter and random tokens in the right order, and advances the counter only when the item matched.
- **Command line shim**: [`tools/CliShim/main.cpp:137`](../../frontend-and-mobile/desktop-apps/vendored/PowerToys/tools/CliShim/main.cpp#L137) `CreateShimJob`. Ties the child to the shim with a kill-on-close job so killing the shim kills the tool, while silent breakaway lets the tool's own children live on. Forwards the raw argument text so quoting is unchanged and uses separate exit codes for shim failures.
- Use it to: snap windows into custom zones; bulk rename files with regex and counters; wrap several command line tools behind one shim exe; kill a child process when the parent dies on Windows
- Copy with it: `tools/CliShim`
- Needs: Win32; WIL; Boost.Regex (optional rename engine)
- Change: CliShim is small enough to copy: replace the generated CliShimTargets.g.inc table. For zones take Layout, LayoutConfigurator and Zone and remove the settings singleton, logger and trace calls.
- Watch out: ZonesFromPoint compares every pair of captured zones and reads a global setting. Replace compiles its regex again for every file (a TODO says so) and works in MAX_PATH buffers when expanding tokens. The shim continues without the job if creating it fails.

### microsoft/terminal

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/desktop-apps/vendored/terminal/) · [upstream](https://github.com/microsoft/terminal)

Windows Terminal and console host. Upstream holds a VT parser, a text buffer and a ConPTY connection in C++; the local copy holds mainly the small ConPTY samples in C# and C++, build files and the TSF input code.

- **VT escape sequence parser**: [`src/terminal/parser/stateMachine.cpp:1983`](../../frontend-and-mobile/desktop-apps/vendored/terminal/src/terminal/parser/stateMachine.cpp#L1983) `ProcessString`. Prints plain runs in bulk and only steps character by character inside sequences; caches sequences split across reads, caps parameter counts, and tells a lone Alt+[ keypress apart from a broken-up CSI.
- **ConPTY connection with clean shutdown**: [`src/cascadia/TerminalConnection/ConptyConnection.cpp:466`](../../frontend-and-mobile/desktop-apps/vendored/terminal/src/cascadia/TerminalConnection/ConptyConnection.cpp#L466) `_OutputThread`. Queues the next overlapped read before raising output so slow handlers do not delay input, keeps UTF-8 state across reads, and Close loops CancelIoEx until the thread really ends so no callback hits a destroyed object.
- **Buffer reflow**: [`src/buffer/out/textBuffer.cpp:2781`](https://github.com/microsoft/terminal/blob/105bb39c99541ebe0e3a52ba4e8815b6d2bac2b9/src/buffer/out/textBuffer.cpp#L2781) (upstream) `Reflow`. Rewraps lines at a new width while keeping cursor, viewport tops, marks, colours, images and hyperlinks; stops before overwriting the row that holds the cursor.
- **Minimal C# pseudoconsole launcher**: [`samples/ConPTY/GUIConsole/GUIConsole.ConPTY/Processes/ProcessFactory.cs:21`](../../frontend-and-mobile/desktop-apps/vendored/terminal/samples/ConPTY/GUIConsole/GUIConsole.ConPTY/Processes/ProcessFactory.cs#L21) `ConfigureProcessThread`. Shows the two-step attribute list sizing and the PROC_THREAD_ATTRIBUTE_PSEUDOCONSOLE setup that managed Process.Start cannot do, with Win32 errors surfaced.
- Use it to: host cmd or PowerShell inside a Windows app; start a process attached to a ConPTY pseudoconsole; parse VT escape sequences in C++; reflow terminal buffer on resize
- Copy with it: `samples/ConPTY/GUIConsole/GUIConsole.ConPTY`
- Needs: Windows with the ConPTY API; WIL and GSL (C++ parts); C++/WinRT (ConptyConnection)
- Change: For a C# app start from the GUIConsole.ConPTY project and add ResizePseudoConsole, an OutputReady null check and async exit. The C++ parser needs an engine class that implements its action callbacks plus the til headers.
- Watch out: The sample Terminal.Start blocks its thread until the process exits, throws if nobody subscribed to OutputReady, and passes no working directory or environment. EchoCon waits a fixed 500 ms for final output. Reflow truncates double-height rows instead of wrapping them.

### audacity/audacity

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/audacity/audacity)

Audio editor that keeps each project in one SQLite file. The project code shows how to use SQLite as a document format: background checkpoints, safe compaction and backups.

- **Safe compaction**: [`au3/libraries/au3-project-file-io/ProjectFileIO.cpp:1514`](https://github.com/audacity/audacity/blob/f29cf3d9220dcf8fd053c54064fdd70976bc57d9/au3/libraries/au3-project-file-io/ProjectFileIO.cpp#L1514) (upstream) `Compact`. Copies live data to a temp database, keeps it only if smaller, flushes it to disk, then swaps by rename with a backup it can put back. It runs only when 80% or less of the file is in use.
- **Background checkpoints**: [`au3/libraries/au3-project-file-io/DBConnection.cpp:220`](https://github.com/audacity/audacity/blob/f29cf3d9220dcf8fd053c54064fdd70976bc57d9/au3/libraries/au3-project-file-io/DBConnection.cpp#L220) (upstream) `CheckpointThread`. Turns off automatic checkpoints and does them on a second thread, waking it from the SQLite WAL hook and retrying while the database is busy.
- Use it to: use SQLite as a document file format; shrink a project file safely; keep the write-ahead log small without UI pauses
- Needs: SQLite; wxWidgets
- Change: GPL-3.0: rebuild the steps with plain SQLite calls. Keep the full flush to disk before the rename; macOS needs F_FULLFSYNC.
- Watch out: The checkpoint loop retries forever while the database is busy and shows a write error only once. Compaction needs free disk space for a second copy. CopyTo and SaveProject were only outlined, not read.

### blender/blender

**Reference only** · `GPL` · link only · [upstream](https://github.com/blender/blender)

3D creation suite. Its array store keeps many versions of a large array in little memory, which is how mesh undo steps stay affordable.

- **De-duplicating array history**: [`source/blender/blenlib/intern/array_store.cc:1839`](https://github.com/blender/blender/blob/198e0f583f3b55feb315929cad67cc8ce539c6b3/source/blender/blenlib/intern/array_store.cc#L1839) (upstream) `BLI_array_store_state_add`. Compares a new array with an earlier version, shares matching chunks from both ends, then uses hashes to find chunks that moved. Versions can be removed in any order.
- Use it to: store many undo versions of a large array; de-duplicate binary snapshots in memory; compact undo for mesh or text data
- Change: GPL: rebuild it from the long comment at the top of the file, or use a content-defined chunking library. The tests beside it show the cases to cover.
- Watch out: Data length must be a multiple of the fixed stride, checked only by an assert. Reading a version copies the whole array. Chunk size is a trade-off between memory and matching quality.

### darktable-org/darktable

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/darktable-org/darktable)

Raw photo editor that runs an image through a chain of processing steps. The pipeline cache keeps the output of each step keyed by a hash, so changing one slider only recomputes the later steps.

- **Per-step result cache**: [`src/develop/pixelpipe_cache.c:300`](https://github.com/darktable-org/darktable/blob/45980b69bf45617097508ffc25bb575b0199b0e1/src/develop/pixelpipe_cache.c#L300) (upstream) `dt_dev_pixelpipe_cache_get`. Looks up a step output by hash, evicts invalid, then empty, then oldest lines, never the last-used one, and gives important lines a head start so they live longer.
- **Cache trimming**: [`src/develop/pixelpipe_cache.c:377`](https://github.com/darktable-org/darktable/blob/45980b69bf45617097508ffc25bb575b0199b0e1/src/develop/pixelpipe_cache.c#L377) (upstream) `dt_dev_pixelpipe_cache_checkmem`. Frees invalid lines first, then the oldest, until the cache is under a share of available memory; trims harder on machines with little memory.
- Use it to: cache step results in an image pipeline; skip recomputing unchanged edit steps; limit cache memory for large images
- Change: GPL-3.0: do not copy into closed code. Rebuild the idea: hash the settings of every step up to this one, use it as the key, and evict by age with a protected class.
- Watch out: When allocation fails the line gets size 0 and a null buffer, so callers must check for null. A matching hash with a different size is treated as a bug and dropped. Export and thumbnail pipes use only two lines, so they get almost no caching.

### GNOME/gimp

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/GNOME/gimp)

Image editor. The two parts worth studying are its undo history with a memory budget and its time-sliced redraw of large dirty areas.

- **Undo stack with memory budget**: [`app/core/gimpimage-undo.c:43`](https://github.com/GNOME/gimp/blob/b2325c1df8409e59c088482c5b2381e044aa0a29/app/core/gimpimage-undo.c#L43) (upstream) `gimp_image_undo_free_space`. Always keeps a minimum number of steps, then drops the oldest until the history fits a byte budget. The same file nests undo groups and merges repeated edits of one type.
- **Time-sliced redraw**: [`app/core/gimpchunkiterator.c:430`](https://github.com/GNOME/gimp/blob/b2325c1df8409e59c088482c5b2381e044aa0a29/app/core/gimpchunkiterator.c#L430) (upstream) `gimp_chunk_iterator_next`. Splits a dirty region into tile-aligned chunks, does the visible area first, and sizes each chunk from the speed it measured so every slice fits a time interval.
- Use it to: undo history with a memory limit; group several edits into one undo; redraw a large canvas without freezing the UI
- Change: GPL-3.0: learn from it, or write a GIMP plug-in. For your own app, copy the policy: minimum levels, then a byte budget; visible area first, then adaptive chunks.
- Watch out: The undo step you just pushed can be freed at once if the budget is exceeded, so do not keep a pointer to it. A hard limit of 1,024 levels carries a FIXME. Both files depend on GObject and GEGL.

### HandBrake/HandBrake

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/HandBrake/HandBrake)

Video converter. libhb/sync.c repairs broken timestamps so audio, video and subtitles stay in step after conversion.

- **Audio gap repair**: [`libhb/sync.c:1056`](https://github.com/HandBrake/HandBrake/blob/6b5c0a13ce5d541e916a92340b7d2d1fc7e0de7c/libhb/sync.c#L1056) (upstream) `fixAudioGap`. Fills gaps over 20 ms with silence, treats jumps over a minute as bad timestamps, and shifts time instead when the audio is passed through and cannot be padded.
- **Video dejitter**: [`libhb/sync.c:883`](https://github.com/HandBrake/HandBrake/blob/6b5c0a13ce5d541e916a92340b7d2d1fc7e0de7c/libhb/sync.c#L883) (upstream) `dejitterVideo`. Replaces uneven timestamps, typical of soft telecine, with evenly spaced ones when they line up again within a third of a frame.
- Use it to: fix audio and video drift when converting files; fill gaps in an audio track; smooth jittery video timestamps
- Change: GPL-2.0: run HandBrakeCLI as a separate program, or use the thresholds and order of repairs as a guide for your own FFmpeg pipeline.
- Watch out: One 3,475-line file with shared state, so functions do not lift out alone. Times are in 90 kHz ticks, not milliseconds.

### KDE/kdenlive

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/KDE/kdenlive)

Video editor. Timeline edits build matching undo and redo functions as they go, so one user action made of many small changes can be reversed or rolled back.

- **Undo built from functions**: [`src/undohelper.hpp:17`](https://github.com/KDE/kdenlive/blob/910b36245a2a2cc37c77730ecb4f5d1e8a8ed819/src/undohelper.hpp#L17) (upstream) `PUSH_LAMBDA`. Chains small undo and redo functions into one pair while the edit runs, so a failure midway can run the undo chain at once.
- **Clip move**: [`src/timeline2/model/timelinemodel.cpp:69`](https://github.com/KDE/kdenlive/blob/910b36245a2a2cc37c77730ecb4f5d1e8a8ed819/src/timeline2/model/timelinemodel.cpp#L69) (upstream) `requestClipMove`. Public call takes the lock, turns moves of grouped clips into a group move, and pushes one undo entry only if everything succeeded.
- Use it to: undo and redo for compound edits; roll back a half-finished edit; move clips on a video timeline
- Needs: Qt
- Change: GPL-3.0: the pattern is a few lines in any language with closures. Keep the rule that every helper takes the undo and redo chains as arguments.
- Watch out: The timeline model is 8,382 lines and was read only around clip moves. Closures capture ids and the model pointer, so they are only safe while the model lives. Undo failure is only caught by a debug assert.

### KDE/krita

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/KDE/krita)

Painting app. It swaps image tiles to disk when memory runs low and queues brush strokes so they can be cancelled or previewed at low resolution.

- **Tile swapper**: [`libs/image/tiles3/swap/kis_tile_data_swapper.cpp:19`](https://github.com/KDE/krita/blob/dd8726dc78dcababb9ac6f884be5d8abd2db27a1/libs/image/tiles3/swap/kis_tile_data_swapper.cpp#L19) (upstream) `KisTileDataSwapper`. Background thread writes undo-only tiles to disk first, then walks all tiles like a clock hand and takes those not used since the last pass. Soft, hard and emergency limits control how much it does.
- **Stroke queue**: [`libs/image/kis_strokes_queue.cpp:29`](https://github.com/KDE/krita/blob/dd8726dc78dcababb9ac6f884be5d8abd2db27a1/libs/image/kis_strokes_queue.cpp#L29) (upstream) `startStroke`. Queues a quick low-resolution twin next to the full stroke, so the user sees a result while the full one is still being computed; undo can cancel both.
- Use it to: handle images larger than memory; swap undo data to disk first; queue and cancel drawing strokes; fast low-resolution preview while painting
- Needs: Qt
- Change: GPL-3.0: learn the design. Order of eviction and the paired preview stroke are the parts to carry over to your own canvas.
- Watch out: The emergency limit swaps inside the calling thread, so painting can pause. Lock order between the tile store and swapper is delicate; the source warns against changing it and notes a possible livelock.

### keepassxreboot/keepassxc

**Reference only** · `GPL` · link only · [upstream](https://github.com/keepassxreboot/keepassxc)

Password manager. It merges two copies of a database entry by entry and watches the file for changes made by sync tools.

- **Two-way merge**: [`src/core/Merger.cpp:471`](https://github.com/keepassxreboot/keepassxc/blob/2413eacab4915fedc98ea90e58400374bcb70429/src/core/Merger.cpp#L471) (upstream) `mergeHistory`. The newer entry wins and the older one is kept in its history. In the same file, deletions apply only in synchronise mode and only when the item was not edited later; a dry run lists the changes first.
- **File watcher**: [`src/core/FileWatcher.cpp:18`](https://github.com/keepassxreboot/keepassxc/blob/2413eacab4915fedc98ea90e58400374bcb70429/src/core/FileWatcher.cpp#L18) (upstream) `FileWatcher`. Confirms a change with a checksum so a touch does not count, polls on network or unknown file systems, and pauses around the app's own saves.
- Use it to: merge two offline copies of a database; sync deletions without losing newer edits; watch a file on a network share for changes
- Needs: Qt
- Change: GPL: rebuild the merge rules (stable ids, modified time, deletion records, history) in your own data model.
- Watch out: Conflicts are settled by clock time to the second, so wrong clocks or two edits in the same second can lose data; the code warns about this. One branch meant to force the remote history item has a condition that looks inverted, so it seems to do nothing. The watcher does not visibly watch the path again after the file is replaced.

### kovidgoyal/calibre

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/kovidgoyal/calibre)

E-book manager. Its search box understands field names, and, or, not and brackets, using a small hand-written parser.

- **Search query parser**: [`src/calibre/utils/search_query_parser.py:335`](https://github.com/kovidgoyal/calibre/blob/3631acb69c780e4e4e2307bc15bd823fe9ed72ee/src/calibre/utils/search_query_parser.py#L335) (upstream) `SearchQueryParser`. Turns text into a small tree and evaluates it over sets, checking only items still in play. A subclass supplies the matching; it also stops saved searches that call themselves.
- Use it to: search box with field:value filters; parse and, or, not with brackets; saved searches that can include other searches
- Change: GPL-3.0: rebuild it, as the grammar is short and written in the class comment. Or use a permissive parser library such as Lark. For SQL, translate the tree into a WHERE clause.
- Watch out: parse() accepts a candidates argument but overwrites it with the full set. An unknown field name is not an error: it is searched as plain text. Candidate narrowing reaches get_matches only when optimize is on.

### LibreOffice/core

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/LibreOffice/core)

Office suite. The parts studied are the lock files that warn when someone else has a document open and the autosave that feeds crash recovery.

- **Document lock file**: [`svl/source/misc/documentlockfile.cxx:48`](https://github.com/LibreOffice/core/blob/3522c0c1d1b0d1ef3ab59d1e3b5622731611688c/svl/source/misc/documentlockfile.cxx#L48) (upstream) `GenDocumentLockFile`. Creates the lock by moving a temp file into place without overwriting, so an existing name means someone else holds it. Checks the owner before removing it.
- **Autosave of one document**: [`framework/source/services/autorecovery.cxx:821`](https://github.com/LibreOffice/core/blob/3522c0c1d1b0d1ef3ab59d1e3b5622731611688c/framework/source/services/autorecovery.cxx#L821) (upstream) `implts_saveOneDoc`. Records that a save is being tried before trying it, keeps the document password on the recovery copy, writes a new temp file each time, and retries on failure.
- Use it to: lock a shared document while editing; autosave and crash recovery; warn who has a file open
- Change: Treat as copyleft: copy the protocol, not the code. A lock file with user, host and time, created without overwrite, is enough for most apps.
- Watch out: A crash leaves the lock file behind, so you need a way to take over a stale lock. The code is tied to the UNO component system. The recovery file is 4,343 lines and only the save path was read.

### logseq/logseq

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/logseq/logseq)

Outline note app on a graph database, with sync between devices. Its sync code orders list items without renumbering and spots when two copies differ.

- **Order key repair**: [`deps/db-sync/src/logseq/db_sync/order.cljs:5`](https://github.com/logseq/logseq/blob/637288608264a4dcbea33530b8094e57f721fcb7/deps/db-sync/src/logseq/db_sync/order.cljs#L5) (upstream) `fix-duplicate-orders!`. List order is a text key between two neighbours, so a move changes one item. When two devices pick the same key, this gives the clashing siblings new keys in a fixed order.
- **Incremental checksum**: [`deps/db-sync/src/logseq/db_sync/checksum.cljs:468`](https://github.com/logseq/logseq/blob/637288608264a4dcbea33530b8094e57f721fcb7/deps/db-sync/src/logseq/db_sync/checksum.cljs#L468) (upstream) `update-checksum`. Sums a hash per block, so a change only subtracts the old hash and adds the new one instead of reading the whole graph.
- **Incoming change cleanup**: [`deps/db-sync/src/logseq/db_sync/tx_sanitize.cljs:283`](https://github.com/logseq/logseq/blob/637288608264a4dcbea33530b8094e57f721fcb7/deps/db-sync/src/logseq/db_sync/tx_sanitize.cljs#L283) (upstream) `sanitize-tx`. Drops timestamp and order updates for items another device deleted, which would bring back empty ghost items, and removes orphaned children.
- Use it to: reorder list items in a synced app; detect when two synced copies differ; clean incoming sync changes that refer to deleted items
- Needs: DataScript
- Change: AGPL-3.0: do not copy into a closed or hosted product. Use a permissive fractional-indexing library and rebuild the additive checksum.
- Watch out: The checksum is two 32-bit hashes, good for spotting drift but not for security. With encryption on it covers structure only, not titles. Code is ClojureScript tied to DataScript.

### mozilla-firefox/firefox

**Reference only** · `MPL-2.0 (mixed)` · link only · [upstream](https://github.com/mozilla-firefox/firefox)

Web browser. Two of its JavaScript modules are good models for desktop apps: a safe JSON settings file and a signed remote settings client.

- **JSON settings file**: [`toolkit/modules/JSONFile.sys.mjs:95`](https://github.com/mozilla-firefox/firefox/blob/d3afe0fae96bc8cba019db843c74cc3178fdeb05/toolkit/modules/JSONFile.sys.mjs#L95) (upstream) `JSONFile`. Groups frequent saves, writes through a temp file, moves an unreadable file aside as .corrupt, restores from a backup if set, and finishes pending saves at shutdown.
- **Signed remote settings**: [`services/settings/RemoteSettingsClient.sys.mjs:749`](https://github.com/mozilla-firefox/firefox/blob/d3afe0fae96bc8cba019db843c74cc3178fdeb05/services/settings/RemoteSettingsClient.sys.mjs#L749) (upstream) `validateCollectionSignature`. Starts from data shipped with the app, syncs changes, checks the signature over the full merged data, and fetches everything again if the check fails.
- Use it to: save app settings to a JSON file safely; recover from a corrupt settings file; ship signed remote config with an offline default
- Change: MPL-2.0: files you copy stay under MPL. Replace IOUtils, PathUtils and the shutdown blocker with your platform's versions; rebuild the remote settings flow around your own signing key.
- Watch out: A failed save is passed to a handler or logged, not thrown, so callers may not notice. The remote settings client depends on Mozilla's signature service, IndexedDB wrapper and telemetry.

### mpv-player/mpv

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/mpv-player/mpv)

Command-line and embeddable video player. Its dispatch queue lets other threads safely reach into the player, and its video loop decides frame timing and speed changes.

- **Cross-thread dispatch queue**: [`misc/dispatch.c:45`](https://github.com/mpv-player/mpv/blob/af4a2cd74959d5f734f3d772dae7362c661cf740/misc/dispatch.c#L45) (upstream) `mp_dispatch_lock`. One small API for both queueing work on a target thread and pausing that thread to touch its state directly; wake-ups are written so a signal is not lost.
- **A/V sync nudging**: [`player/video.c:382`](https://github.com/mpv-player/mpv/blob/af4a2cd74959d5f734f3d772dae7362c661cf740/player/video.c#L382) (upstream) `adjust_sync`. Corrects a tenth of the measured difference per frame and caps the step at a fraction of the frame time, so correction stays smooth.
- Use it to: run a callback on another thread; get safe access to a state-owning thread; keep video in sync with audio
- Change: GPL-2.0 in this catalogue: embed the player through libmpv rather than copying code. Take the queue design as a pattern for your own language.
- Watch out: dispatch.c supports only one processing thread and asserts on re-entry; it also needs mpv's own allocator and thread wrappers. The frame-drop check in player/video.c is called a crappy heuristic in its own comment. The libmpv API file was not read.

### notepad-plus-plus/notepad-plus-plus

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/notepad-plus-plus/notepad-plus-plus)

Windows text editor. One file handles saving, encodings, unsaved-tab backups and saving to protected folders.

- **Snapshot backup**: [`PowerEditor/src/ScintillaComponent/Buffer.cpp:1292`](https://github.com/notepad-plus-plus/notepad-plus-plus/blob/4ff4bf65d62835e33d7d92394bad2c8228d61673/PowerEditor/src/ScintillaComponent/Buffer.cpp#L1292) (upstream) `backupCurrentBuffer`. Writes changed tabs to a backup folder and saves the session. Never-saved tabs go to a temp file first and are swapped in, because the backup is their only copy.
- **Save with fallbacks**: [`PowerEditor/src/ScintillaComponent/Buffer.cpp:1548`](https://github.com/notepad-plus-plus/notepad-plus-plus/blob/4ff4bf65d62835e33d7d92394bad2c8228d61673/PowerEditor/src/ScintillaComponent/Buffer.cpp#L1548) (upstream) `saveBuffer`. Checks free space with a timeout, keeps hidden and system flags, and on access denied hands the text to an elevated copy of the program through a protected memory mapping.
- Use it to: keep unsaved tabs after a crash; save a file that needs admin rights; check disk space before saving
- Needs: Win32; Scintilla
- Change: GPL-3.0: rebuild the flow. Prefer temp file plus replace for every save, not only for untitled tabs.
- Watch out: Normal saves write straight over the target file, so a crash mid-write can damage it. With a special encoding only the result of the last block is checked, so an earlier failed write can go unnoticed. Paths are limited to MAX_PATH here. The elevated side was not read.

### obsproject/obs-studio

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/obsproject/obs-studio)

Screen recorder and live streamer. The RTMP output drops frames or lowers bitrate when the network is slow, and the output layer reconnects after a lost connection.

- **Frame dropping and dynamic bitrate**: [`plugins/obs-outputs/rtmp-stream.c:1752`](https://github.com/obsproject/obs-studio/blob/1aa92f2402ef4ef79c867e412a57ddc2f344e276/plugins/obs-outputs/rtmp-stream.c#L1752) (upstream) `check_to_drop_frames`. Measures how many milliseconds are queued and drops the least important video frames first, never audio or keyframes. The same file can lower the bitrate from measured throughput and raise it later.
- **Reconnect with backoff**: [`libobs/obs-output.c:2969`](https://github.com/obsproject/obs-studio/blob/1aa92f2402ef4ef79c867e412a57ddc2f344e276/libobs/obs-output.c#L2969) (upstream) `output_reconnect`. Starts at a short delay, grows it by a factor with random jitter up to a cap, and can be cancelled while waiting.
- Use it to: handle a slow network while live streaming; change video bitrate on the fly; reconnect with increasing delays
- Change: GPL-2.0: drive OBS from outside or write a plug-in. For your own streamer, reuse the policy: act on queued milliseconds, drop by priority, change bitrate in steps.
- Watch out: The bitrate function contains disabled code. The reconnect code checks pthread_create for a negative result although its errors are positive, so a failed thread start would be missed.

### PrismLauncher/PrismLauncher

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/PrismLauncher/PrismLauncher)

Minecraft launcher. Its download layer handles rate limits and odd redirects, and its file helpers can clone files without using extra disk space.

- **Download request**: [`launcher/net/Request.cpp:183`](https://github.com/PrismLauncher/PrismLauncher/blob/40dc36e340238f6966c5f343d2ecd05712079fbc/launcher/net/Request.cpp#L183) (upstream) `downloadError`. On HTTP 429 it reads Retry-After as seconds or a date, otherwise doubles the wait, and gives up when the wait is over a minute or after four retries. The same file limits redirects to ten.
- **Copy-on-write clone**: [`launcher/FileSystem.cpp:1437`](https://github.com/PrismLauncher/PrismLauncher/blob/40dc36e340238f6966c5f343d2ecd05712079fbc/launcher/FileSystem.cpp#L1437) (upstream) `clone_file`. One call that checks both paths are on the same file system, then uses the native clone feature on Windows, Linux or macOS and reports not supported otherwise.
- Use it to: download files with retry on rate limits; respect the Retry-After header; copy large folders without using disk space
- Needs: Qt
- Change: GPL-3.0: rebuild with your HTTP client. Fall back to a normal copy when cloning is not supported.
- Watch out: Only status 429 is retried; other network errors fail at once. Windows cloning works only on ReFS or Btrfs, not normal NTFS. The per-system clone functions were outlined, not read.

### qbittorrent/qBittorrent

**Reference only** · `GPL` · link only · [upstream](https://github.com/qbittorrent/qBittorrent)

BitTorrent client. Useful side pieces are its login password hashing, its watched folder importer and its TV episode filter for RSS feeds.

- **Watched folder importer**: [`src/base/torrentfileswatcher.cpp:107`](https://github.com/qbittorrent/qBittorrent/blob/a423f85fc6eac2907716615091979cdde6aa3d3e/src/base/torrentfileswatcher.cpp#L107) (upstream) `processFailedTorrents`. A file that cannot be read yet is retried on a timer, since it may still be copying, and is renamed as rejected after too many tries.
- **Password hashing**: [`src/base/utils/password.cpp:60`](https://github.com/qbittorrent/qBittorrent/blob/a423f85fc6eac2907716615091979cdde6aa3d3e/src/base/utils/password.cpp#L60) (upstream) `slowEquals`. Salted PBKDF2-SHA512 with 100,000 rounds and a comparison that takes the same time whether or not the hash matches.
- **Episode filter**: [`src/base/rss/rss_autodownloadrule.cpp:362`](https://github.com/qbittorrent/qBittorrent/blob/a423f85fc6eac2907716615091979cdde6aa3d3e/src/base/rss/rss_autodownloadrule.cpp#L362) (upstream) `matchesSmartEpisodeFilter`. Turns a title into a season and episode key, skips keys already seen, and still allows one repack or proper version.
- Use it to: import files dropped into a watched folder; hash a login password; skip episodes already downloaded
- Needs: Qt; OpenSSL
- Change: GPL: rebuild the ideas. For passwords use a maintained library such as Argon2 or bcrypt instead.
- Watch out: The round count is fixed in code and not stored with the hash, so it cannot be raised without breaking old hashes. Imported files are deleted after the signal is sent, before anything confirms they were added. Magnet files are removed even if a line was invalid.

### videolan/vlc

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/videolan/vlc)

Media player. Its playlist shuffler and its clock are small, separate pieces with ideas that carry over to any player.

- **Playlist shuffler**: [`src/playlist/randomizer.c:413`](https://github.com/videolan/vlc/blob/2701b87b6960671e36888705c8753b7154657672/src/playlist/randomizer.c#L413) (upstream) `randomizer_Next`. Shuffles lazily inside one array, so there are no repeats in a cycle, previous works across cycles, and items can be added or removed at any time. It also avoids replaying recent items when a new cycle starts.
- **Master clock drift**: [`src/clock/clock.c:469`](https://github.com/videolan/vlc/blob/2701b87b6960671e36888705c8753b7154657672/src/clock/clock.c#L469) (upstream) `vlc_clock_master_update_coeff`. Averages the ratio between stream time and system time, and starts over when timestamps go backwards or the ratio leaves a sane range.
- Use it to: shuffle a playlist without repeats; previous button that works in shuffle mode; keep audio and video clocks aligned
- Change: The header of the shuffler file says LGPL-2.1 or later, though the repository is listed as GPL-2.0. Use libVLC to play media. The shuffle is easy to rebuild from its header comment, which explains the array layout.
- Watch out: GitHub is a mirror; development happens on code.videolan.org. The shuffler uses nrand48, which Windows does not have by default.

### zen-browser/desktop

**Reference only** · `MPL-2.0` · link only · [upstream](https://github.com/zen-browser/desktop)

Firefox-based browser with workspaces and split view. The split view keeps panes in a tree of rows and columns sized in percent.

- **Split pane tree**: [`src/zen/split-view/ZenViewSplitter.mjs:1060`](https://github.com/zen-browser/desktop/blob/77ebce8eda35a5ee6ce422364bdb8511f6cca5fe/src/zen/split-view/ZenViewSplitter.mjs#L1060) (upstream) `splitIntoNode`. Adds a pane to any side, reusing the parent when the direction matches and adding a level when it does not. removeNode grows the rest in proportion and collapses levels with one child.
- **Tree to screen layout**: [`src/zen/split-view/ZenViewSplitter.mjs:286`](https://github.com/zen-browser/desktop/blob/77ebce8eda35a5ee6ce422364bdb8511f6cca5fe/src/zen/split-view/ZenViewSplitter.mjs#L286) (upstream) `applyGridLayout`. Walks the tree once and turns percentages into CSS inset values for each pane and divider, so the panes themselves never move in the DOM.
- Use it to: split panes like an editor or tiling window; drag a pane to the side of another; remove a pane and let others fill the space
- Change: MPL-2.0: if you copy this file, keep it under MPL and share your changes to it. Otherwise rebuild the tree (about 200 lines) and drop the browser tab parts.
- Watch out: The 3,223-line file mixes the tree with Firefox tab, drag and menu code. Node sizes are plain numbers with no minimum enforced in the functions read. Workspace sync was only outlined.

### inkscape/inkscape

**Skip** · `No licence file` · link only · [upstream](https://github.com/inkscape/inkscape)

The GitHub repository holds only a README and a picture that point to GitLab. There is no program code here.

- Use it to: nothing to reuse from this repository
- Change: Go to gitlab.com/inkscape/inkscape for the vector editor source.
- Watch out: Skipped because no code is on GitHub. The real code is on GitLab and was not reviewed.

### ONLYOFFICE/DesktopEditors

**Skip** · `AGPL-3.0` · link only · [upstream](https://github.com/ONLYOFFICE/DesktopEditors)

A wrapper repository: 12 files and a list of Git submodules for the desktop office suite. There is no program code here.

- Use it to: nothing to reuse from this repository
- Change: Look in the separate ONLYOFFICE repositories named in .gitmodules, such as core, sdkjs and desktop-apps. This one is AGPL-3.0.
- Watch out: Skipped because the repository only points to other repositories. Those were not reviewed here.

---
[← Desktop Applications](./README.md) · [All best parts](../../BEST-PARTS.md)
