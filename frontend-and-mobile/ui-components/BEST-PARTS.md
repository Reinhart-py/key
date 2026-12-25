# Best Parts: UI Component Systems, Charts & Data Tables

What to reuse from each project, found by reading its code. 43 projects: 21 reuse as is, 14 adapt, 8 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Very large or live time series | **leeoniya/uPlot** [`src/paths/linear.js:47`](../../frontend-and-mobile/ui-components/vendored/uPlot/src/paths/linear.js#L47) | It reduces each pixel column to entry, low, high and exit, so spikes stay visible. | Use apache/echarts when you need many chart types, tooltips and zoom controls. |
| Everyday charts from data tables | **observablehq/plot** [`src/plot.js:22`](../../frontend-and-mobile/ui-components/vendored/plot/src/plot.js#L22) | Marks and transforms combine into a chart with little code. | Use chartjs/Chart.js for canvas charts, or airbnb/visx to draw your own in React. |
| Accessible dialogs, menus and focus | **adobe/react-spectrum** [`packages/react-aria/src/focus/FocusScope.tsx:104`](../../frontend-and-mobile/ui-components/vendored/react-spectrum/packages/react-aria/src/focus/FocusScope.tsx#L104) | Behaviour comes as hooks without styles, including nested focus traps and focus return. | Use mui/material-ui when you also want ready styles. Or: **radix-ui/primitives** [`packages/react/focus-scope/src/focus-scope.tsx:92`](../../frontend-and-mobile/ui-components/vendored/primitives/packages/react/focus-scope/src/focus-scope.tsx#L92). Handles nested traps, removed elements and focus return, more cases than the other traps read here. |
| Drag and drop lists or boards | **clauderic/dnd-kit** [`packages/helpers/src/move.ts:320`](../../frontend-and-mobile/ui-components/vendored/dnd-kit/packages/helpers/src/move.ts#L320) | One helper updates a list or a set of columns, and keyboard sorting is included. | For dragging shapes inside an SVG chart, use airbnb/visx. |
| Editable data grid in React | **Comcast/react-data-grid** [`src/hooks/useViewportRows.ts:13`](../../frontend-and-mobile/ui-components/vendored/react-data-grid/src/hooks/useViewportRows.ts#L13) | MIT source is small enough to read, with row windowing and in-cell editing. | Use ag-grid/ag-grid community for Angular, Vue or more built-in features. |
| Command palette | **dip/cmdk** [`cmdk/src/index.tsx:169`](../../frontend-and-mobile/ui-components/vendored/cmdk/cmdk/src/index.tsx#L169) | Filtering, ranking and keyboard control are done; you supply items and styles. | For a form field with suggestions, use useAutocomplete from mui/material-ui. |
| PDF viewer with text search | **mozilla/pdf.js** [`web/pdf_find_controller.js:95`](../../frontend-and-mobile/ui-components/vendored/pdf.js/web/pdf_find_controller.js#L95) | Search handles accents and line breaks, and the render queue draws visible pages first. | To let users browse stored files of many kinds, see filebrowser/filebrowser. |
| Styled components without a JavaScript framework | **saadeghi/daisyui** [`packages/daisyui/functions/pluginOptionsHandler.js:3`](../../frontend-and-mobile/ui-components/vendored/daisyui/packages/daisyui/functions/pluginOptionsHandler.js#L3) | Tailwind class names with themes and an optional prefix, mostly plain CSS. | Use themesberg/flowbite when you need scripted modals and dropdowns. |
| Table with sorting, filters and row selection in your own design | **TanStack/table** [`packages/table-core/src/features/row-selection/rowSelectionFeature.utils.ts:740`](../../frontend-and-mobile/ui-components/vendored/table/packages/table-core/src/features/row-selection/rowSelectionFeature.utils.ts#L740) | Logic only, so any markup works, and it includes range selection and a worker for large data. | For spreadsheet-like editing on a canvas use glideapps/glide-data-grid. |
| Copy and paste between a web grid and Excel or Sheets | **glideapps/glide-data-grid** [`packages/core/src/data-editor/copy-paste.ts:239`](../../frontend-and-mobile/ui-components/vendored/glide-data-grid/packages/core/src/data-editor/copy-paste.ts#L239) | The clipboard code is one file that handles both HTML and plain text. | For a table that is only read, use TanStack/table. |
| Form with validation and repeating rows | **react-hook-form/react-hook-form** [`src/useFieldArray.ts:52`](../../frontend-and-mobile/ui-components/vendored/react-hook-form/src/useFieldArray.ts#L52) | Row ids, errors and touched flags move together, and late async results are dropped. | If the form comes from a JSON Schema, use rjsf-team/react-jsonschema-form. |
| Rich text editor with mentions or slash commands | **ueberdosis/tiptap** [`packages/suggestion/src/suggestion.ts:43`](../../frontend-and-mobile/ui-components/vendored/tiptap/packages/suggestion/src/suggestion.ts#L43) | Trigger matching, async lookup and dismissal are already separate pieces. | Use meta/lexical when you want to build the editor behaviour yourself. |
| Dashboard with charts and a date range | **tremorlabs/tremor** [`src/components/BarChart/BarChart.tsx:559`](../../frontend-and-mobile/admin-dashboards/vendored/tremor/src/components/BarChart/BarChart.tsx#L559) | Its whole source is in the local copy and is made for copying. | Use recharts/recharts or plouc/nivo directly for other chart types. |
| Chat window with streaming replies | **shadcn-ui/ui** [`packages/react/src/message-scroller/use-message-scroller-controller.ts:57`](../../frontend-and-mobile/ui-components/vendored/ui/packages/react/src/message-scroller/use-message-scroller-controller.ts#L57) | Covers following, scrolling away and loading older messages, and needs only React. | No other project read here has this part. |
| Survey with branching and calculated answers | **surveyjs/survey-library** [`packages/survey-core/src/expressions/expressionExecutor.ts:152`](../../frontend-and-mobile/ui-components/vendored/survey-library/packages/survey-core/src/expressions/expressionExecutor.ts#L152) | Core has no dependencies and checks expressions before running them. | Study formbricks/formbricks for sending answers with retry, but check its licence first. |

## Every project

### adobe/react-spectrum

**Reuse as is** · `Apache-2.0` · [local copy](../../frontend-and-mobile/ui-components/vendored/react-spectrum/) · [upstream](https://github.com/adobe/react-spectrum)

React Aria behaviour hooks, React Stately state hooks and the Spectrum design system. The hooks return props for your own elements.

- **Nested focus scopes**: [`packages/react-aria/src/focus/FocusScope.tsx:104`](../../frontend-and-mobile/ui-components/vendored/react-spectrum/packages/react-aria/src/focus/FocusScope.tsx#L104) `FocusScope`. Keeps a tree of scopes so a menu inside a dialog works, contains Tab, restores focus only if nothing else took it, continues Tab after the trigger for portals, and avoids an endless loop with Android TalkBack.
- **Hide outside content**: [`packages/react-aria/src/overlays/ariaHideOutside.ts:50`](../../frontend-and-mobile/ui-components/vendored/react-spectrum/packages/react-aria/src/overlays/ariaHideOutside.ts#L50) `ariaHideOutside`. Counts references for stacked popups, watches for nodes added later, crosses shadow roots, keeps live regions and toasts readable, and works around iOS VoiceOver rows.
- **Press handling**: [`packages/react-aria/src/interactions/usePress.ts:194`](../../frontend-and-mobile/ui-components/vendored/react-spectrum/packages/react-aria/src/interactions/usePress.ts#L194) `usePress`. Detects virtual clicks from screen readers, copes with wrong VoiceOver coordinates, long presses and Safari drags that never send a cancel.
- Use it to: accessible dialog focus handling in React; hide the page from screen readers behind a popup; one press event for mouse, touch, keyboard and screen readers; position a popover inside the screen
- Copy with it: `packages/react-aria/src/utils`
- Needs: react; react-dom
- Change: Install react-aria-components or react-aria and style it yourself. The hooks lean on shared utilities, so copying single files is costly.
- Watch out: The local copy is example apps and build scripts only: no hook or component source. The code admits focus can leave a modal in Chrome with TalkBack. usePress is over 1,200 lines; only its structure and browser workarounds were read.

### airbnb/visx

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/visx/) · [upstream](https://github.com/airbnb/visx)

React building blocks for SVG charts, split into small packages. You draw the chart yourself and add drag, brush, keyboard and layout pieces as hooks or components.

- **Chart keyboard navigation**: [`packages/visx-a11y/src/useChartKeyboardNav.ts:98`](../../frontend-and-mobile/ui-components/vendored/visx/packages/visx-a11y/src/useChartKeyboardNav.ts#L98) `useChartKeyboardNav`. Enter opens data mode, arrows move by point and series, Home and End jump, Escape returns focus to the chart. It switches off above a point-count limit.
- **Drag hook with limits**: [`packages/visx-drag/src/useDrag.ts:71`](../../frontend-and-mobile/ui-components/vendored/visx/packages/visx-drag/src/useDrag.ts#L71) `useDrag`. Can snap to the pointer or keep the grab offset, and can hold the drag inside a box or along sampled points of an SVG path.
- **Brush select, move and resize**: [`packages/visx-brush/src/BaseBrush.tsx:62`](../../frontend-and-mobile/ui-components/vendored/visx/packages/visx-brush/src/BaseBrush.tsx#L62) `BaseBrush`. Clamps every edge to the chart, stops a moved box at the border without shrinking it, and rescales the selection when the chart changes size.
- Use it to: drag SVG shapes in React; keep dragging inside a box or along a path; keyboard navigation for chart points; brush to select or resize a chart range
- Copy with it: `packages/visx-drag/src`; `packages/visx-a11y/src`; `packages/visx-brush/src`
- Needs: react; @visx/event; @visx/point
- Change: Install only the @visx packages you need. visx-drag also needs @visx/event and @visx/point; all three pieces need React 18 or 19.
- Watch out: BaseBrush is a 729-line class component, changes its saved start and end points in place, and its window handlers use mouse events, not touch. The local copy lacks the tooltip, zoom, xychart, responsive and text packages.

### apache/echarts

**Reuse as is** · `Apache-2.0` · [local copy](../../frontend-and-mobile/ui-components/vendored/echarts/) · [upstream](https://github.com/apache/echarts)

Large charting library with its own data store, diffing and step-by-step render pipeline. Charts are described with one options object.

- **Column data store with downsampling**: [`src/data/DataStore.ts:873`](../../frontend-and-mobile/ui-components/vendored/echarts/src/data/DataStore.ts#L873) `lttbDownSample`. Keeps typed-array columns plus an index list, so filtering changes the index and not the data. The LTTB reducer keeps one empty point per bucket so gaps in a line survive.
- **Keyed old/new diff**: [`src/data/DataDiffer.ts:55`](../../frontend-and-mobile/ui-components/vendored/echarts/src/data/DataDiffer.ts#L55) `DataDiffer`. Reports added, updated and removed items by key, copes with duplicate keys, and prefixes keys so names such as constructor cannot clash.
- **Pipeline of resumable steps**: [`src/core/task.ts:86`](../../frontend-and-mobile/ui-components/vendored/echarts/src/core/task.ts#L86) `createTask`. Each stage remembers how far it got, handles only the next slice, and never runs past what the stage before it has finished. Marking one dirty resets those after it.
- Use it to: downsample large chart data; filter chart columns without copying them; match old and new items by key for animation; render big data in small steps
- Copy with it: `src/data`; `src/core/task.ts`
- Change: For charts, install echarts from npm. DataDiffer is the easiest file to lift alone; DataStore and task.ts import other parts of src.
- Watch out: lttbDownSample uses the row index as x, so unevenly spaced times are treated as even. It also divides the bucket average by the full bucket size when empty values were skipped. The local copy has the data and core code but not the chart, tooltip or zoom views.

### chakra-ui/chakra-ui

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/chakra-ui/) · [upstream](https://github.com/chakra-ui/chakra-ui)

React component library with a token-based style system, plus hooks for overlays, async lists and common state.

- **Dialogs you can await**: [`packages/react/src/hooks/use-overlay.tsx:73`](../../frontend-and-mobile/ui-components/vendored/chakra-ui/packages/react/src/hooks/use-overlay.tsx#L73) `createOverlay`. Opening returns a promise with the value passed to close, and a second promise resolves after the exit animation. Removing a dialog settles both, so callers do not hang.
- **Async list loading**: [`packages/react/src/hooks/use-async-list.ts:113`](../../frontend-and-mobile/ui-components/vendored/chakra-ui/packages/react/src/hooks/use-async-list.ts#L113) `useAsyncList`. Cancels the previous request on each new search, ignores late replies, supports cursor paging, and hides old items when a dependency changes.
- Use it to: open a dialog from code and await its answer; load and page a searchable list; themed React components
- Change: Install @chakra-ui/react. For createOverlay, render its Viewport once near the app root, then call open with an id and props.
- Watch out: Not stored locally. useAsyncList has no typing delay in the part I read, so add one for a paid or slow search API. Updating an unknown overlay id throws.

### chartjs/Chart.js

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/Chart.js/) · [upstream](https://github.com/chartjs/Chart.js)

Canvas chart library. Controllers turn datasets into elements, scales make ticks, and plugins hook into the update cycle. Hover lookup uses binary search on sorted data.

- **Line decimation**: [`src/plugins/plugin.decimation.js:3`](../../frontend-and-mobile/ui-components/vendored/Chart.js/src/plugins/plugin.decimation.js#L3) `lttbDecimation`. Computes bucket edges by multiplying before dividing so rounding never skips a point, and starts the best area at -1 so flat data does not crash. The same file has a min/max reducer that keeps peaks per pixel column, and restores the original data when turned off.
- **Hover hit test**: [`src/core/core.interaction.ts:45`](../../frontend-and-mobile/ui-components/vendored/Chart.js/src/core/core.interaction.ts#L45) `binarySearch`. Avoids scanning every point, widens the range across null gaps when spanGaps is on, and handles reversed axes.
- **Tick thinning**: [`src/core/core.scale.autoskip.js:16`](../../frontend-and-mobile/ui-components/vendored/Chart.js/src/core/core.scale.autoskip.js#L16) `autoSkip`. Keeps major ticks, picks a step that divides the space between them evenly, and handles descending axes.
- Use it to: draw common charts on canvas; reduce 100k points to screen width; find the chart element under the pointer; drop axis labels that do not fit
- Copy with it: `src/plugins/plugin.decimation.js`; `src/helpers`
- Needs: none for the decimation functions except its helper imports
- Change: Install chart.js and register only the parts you use. lttbDecimation and minMaxDecimation can be copied alone if your data is an array of {x, y}.
- Watch out: The local copy has only src/core: elements, controllers, plugins, scales and helpers are missing, so it does not build. Decimation is off by default and only works for line charts with an x index axis, a linear or time scale and parsing:false. Canvas output has no built-in text for screen readers in the code read here.

### clauderic/dnd-kit

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/dnd-kit/) · [upstream](https://github.com/clauderic/dnd-kit)

Drag and drop toolkit. A framework-free core handles sensors, collisions and sorting, with thin adapters for React and other frameworks.

- **Apply a drop to your data**: [`packages/helpers/src/move.ts:320`](../../frontend-and-mobile/ui-components/vendored/dnd-kit/packages/helpers/src/move.ts#L320) `move`. Takes a flat list or a record of columns and returns a new one. Handles moves between columns, empty columns, cancelled drags and items already moved on screen.
- **Pointer sensor**: [`packages/dom/src/core/sensors/pointer/PointerSensor.ts:98`](../../frontend-and-mobile/ui-components/vendored/dnd-kit/packages/dom/src/core/sensors/pointer/PointerSensor.ts#L98) `PointerSensor`. Follows only the finger that started, waits for a hold or a small move, ignores buttons and inputs inside the item, and blocks the stray click after a drop.
- **Keyboard sorting**: [`packages/dom/src/sortable/plugins/SortableKeyboardPlugin.ts:19`](../../frontend-and-mobile/ui-components/vendored/dnd-kit/packages/dom/src/sortable/plugins/SortableKeyboardPlugin.ts#L19) `SortableKeyboardPlugin`. Finds the nearest visible target in the arrow direction, prefers the same group, and scrolls it into view.
- **Default collision rule**: [`packages/collision/src/algorithms/default.ts:17`](../../frontend-and-mobile/ui-components/vendored/dnd-kit/packages/collision/src/algorithms/default.ts#L17) `defaultCollisionDetection`. Uses the target under the pointer first and falls back to shape overlap. For rectangles, smaller targets rank higher, which suits nested drop zones.
- Use it to: drag and drop lists; kanban board with columns; reorder items with the keyboard; start a drag on touch without breaking scroll
- Change: Install @dnd-kit/react and @dnd-kit/helpers, then call move in the drag-over or drag-end handler. Save the result to your server yourself.
- Watch out: The local copy holds only examples and app templates; the packages named here are upstream. move compares vertical centres when dropping into another column, so check it for horizontal layouts.

### Comcast/react-data-grid

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/react-data-grid/) · [upstream](https://github.com/Comcast/react-data-grid)

React data grid that draws only the rows near the viewport. Supports in-cell editing, grouped headers, merged cells, summary rows and tree rows.

- **Visible row window**: [`src/hooks/useViewportRows.ts:13`](../../frontend-and-mobile/ui-components/vendored/react-data-grid/src/hooks/useViewportRows.ts#L13) `useViewportRows`. Plain arithmetic for fixed heights, prefix positions with binary search for variable heights, and four extra rows on each side.
- **Next cell for a key press**: [`src/utils/activePositionUtils.ts:86`](../../frontend-and-mobile/ui-components/vendored/react-data-grid/src/utils/activePositionUtils.ts#L86) `getNextActivePosition`. One function covers merged cells, grouped headers, summary rows and optional wrap to the next row.
- **Cell editor wrapper**: [`src/EditCell.tsx:48`](../../frontend-and-mobile/ui-components/vendored/react-data-grid/src/EditCell.tsx#L48) `EditCell`. Saves on an outside click even if the page stops the event, treats clicks in portalled editors as inside, and leaves keys to open modal dialogs.
- **Active cell state**: [`src/hooks/useActivePosition.ts:23`](../../frontend-and-mobile/ui-components/vendored/react-data-grid/src/hooks/useActivePosition.ts#L23) `useActivePosition`. Resets the active cell when its row or column goes away, and drops an edit if the row was changed from outside.
- Use it to: editable spreadsheet-like table in React; scroll through many rows smoothly; grid keyboard navigation; rows with different heights
- Copy with it: `src`
- Needs: react; react-dom
- Change: Install react-data-grid and pass columns, rows and onRowsChange. Sorting and filtering of the rows is your code. useViewportRows can be copied alone.
- Watch out: The package version is a 7.0.0 beta and needs React 19.2. With a row height function, all heights are computed up front, which the code itself warns can be slow.

### dip/cmdk

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/cmdk/) · [upstream](https://github.com/dip/cmdk)

Unstyled React command menu. It filters and sorts the items you render as children and moves the selection by keyboard while focus stays in the input.

- **Fuzzy match score**: [`cmdk/src/command-score.ts:155`](../../frontend-and-mobile/ui-components/vendored/cmdk/cmdk/src/command-score.ts#L155) `commandScore`. One file with no imports. Rewards unbroken matches and word starts, forgives swapped letters, and remembers partial results so repeats are cheap.
- **Command menu**: [`cmdk/src/index.tsx:169`](../../frontend-and-mobile/ui-components/vendored/cmdk/cmdk/src/index.tsx#L169) `Command`. Batches item mounts into one filter pass, sorts groups by their best item, skips disabled items, and ignores keys while an IME is composing text.
- Use it to: command palette in React; fuzzy search ranking for short lists; searchable menu with keyboard control
- Copy with it: `cmdk/src`
- Needs: @radix-ui/react-dialog; @radix-ui/react-primitive; @radix-ui/react-id; @radix-ui/react-compose-refs
- Change: Install cmdk and add your own styles. For server search set shouldFilter to false and render the results yourself. commandScore can be copied alone.
- Watch out: Selection is by value, so two items with the same value are both marked selected. Sorting moves real DOM nodes and only knows mounted items, so it does not fit a virtualised list.

### glideapps/glide-data-grid

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/glide-data-grid/) · [upstream](https://github.com/glideapps/glide-data-grid)

React data grid drawn on a canvas. Clipboard, column sizing, row grouping and undo are separate modules; the renderer reuses pixels of the last frame while scrolling.

- **Spreadsheet clipboard, both ways**: [`packages/core/src/data-editor/copy-paste.ts:239`](../../frontend-and-mobile/ui-components/vendored/glide-data-grid/packages/core/src/data-editor/copy-paste.ts#L239) `decodeHTML`. Reads HTML tables from the clipboard, with special handling for Apple Numbers paragraphs and line breaks. getCopyBufferContents in the same file writes tab-separated text and an HTML table that keeps raw value and type in attributes, so grid-to-grid paste loses nothing.
- **Scroll by copying the last frame**: [`packages/core/src/internal/data-grid/render/data-grid-render.blit.ts:21`](../../frontend-and-mobile/ui-components/vendored/glide-data-grid/packages/core/src/internal/data-grid/render/data-grid-render.blit.ts#L21) `blitLastFrame`. Moves the previous canvas image and returns only the strips to redraw, respecting sticky columns, frozen bottom rows and pixel ratio. Falls back to a full redraw on diagonal scroll or small areas.
- **Undo and redo hook**: [`packages/source/src/use-undo-redo.ts:107`](../../frontend-and-mobile/ui-components/vendored/glide-data-grid/packages/source/src/use-undo-redo.ts#L107) `useUndoRedo`. Groups all edits of one tick, such as a paste, into a single undo step and restores the selection with it.
- **Nested collapsible row groups**: [`packages/core/src/data-editor/row-grouping.ts:190`](../../frontend-and-mobile/ui-components/vendored/glide-data-grid/packages/core/src/data-editor/row-grouping.ts#L190) `mapRowIndexToPath`. Maps a visible row to group path, original row and content row, taking collapsed parents into account.
- Use it to: copy and paste cells to Excel or Google Sheets; canvas data grid for very large tables; undo and redo in an editable grid; collapsible row groups in a grid; auto-size table columns to content
- Copy with it: `packages/core/src/data-editor/copy-paste.ts`; `packages/core/src/data-editor/row-grouping.ts`; `packages/source/src/use-undo-redo.ts`
- Needs: react; lodash; canvas-hypertxt; @linaria/react; react-number-format; marked
- Change: Install @glideapps/glide-data-grid for the grid. copy-paste.ts can be lifted alone if you replace its GridCell types and assertNever.
- Watch out: Copied cell text and link addresses are put into the clipboard HTML without escaping &lt; or &, so a cell containing markup is exported as markup; escape it. Pasting ignores colspan and rowspan. Undo history has no limit and its Ctrl+Z handler listens on the whole window, so it also fires in other inputs. mapRowIndexToPath checks the length of a function instead of the array (harmless, the loop falls through). package.json is an alpha version, 6.0.4-alpha25.

### leeoniya/uPlot

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/uPlot/) · [upstream](https://github.com/leeoniya/uPlot)

Small canvas chart for aligned columnar arrays. One closure holds all chart state, redraws are driven by invalidated scales, and path builders turn columns into Path2D objects.

- **Per-pixel line reducer**: [`src/paths/linear.js:47`](../../frontend-and-mobile/ui-components/vendored/uPlot/src/paths/linear.js#L47) `linear`. When there are over 4 points per pixel it draws only entry, min, max and exit for each pixel column, jumps ahead in steps of 8 to find column edges, and treats null as a gap but undefined as missing.
- **Y range and tick step together**: [`src/rangeY.js:20`](../../frontend-and-mobile/ui-components/vendored/uPlot/src/rangeY.js#L20) `rangeY`. Picks range and step in one search, honours soft and hard limits, avoids decimal drift by rounding to the step's digits, and returns null when no clean grid fits instead of looping.
- **Cursor sync between charts**: [`src/sync.js:3`](../../frontend-and-mobile/ui-components/vendored/uPlot/src/sync.js#L3) `_sync`. A tiny keyed publish/subscribe hub that never sends an event back to its sender.
- Use it to: plot very large time series fast; live updating line chart; downsample a line per pixel without losing spikes; sync cursors across several charts; choose nice y axis ranges
- Copy with it: `src`
- Change: Install uplot and pass data as [xs, ys1, ys2]. x must be ascending. sync.js can be copied alone; linear.js needs the path helpers in src/paths/utils.js.
- Watch out: uPlot.js is one 4,000-line file, so internals are hard to lift out. It draws on canvas and I saw no keyboard or screen reader support in the function list. The local copy leaves out the large test suite.

### mantinedev/mantine

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/mantine/) · [upstream](https://github.com/mantinedev/mantine)

React component library. The hooks package has no runtime dependencies besides React, so single hooks can be taken out; the Combobox store drives all its select-like inputs.

- **Tab key focus loop**: [`packages/@mantine/hooks/src/use-focus-trap/scope-tab.ts:100`](../../frontend-and-mobile/ui-components/vendored/mantine/packages/@mantine/hooks/src/use-focus-trap/scope-tab.ts#L100) `scopeTab`. Treats a radio group as one stop, lets date inputs, iframes and media players use their own inner tab stops first, skips elements that refuse focus and works in a shadow root.
- **Draggable window**: [`packages/@mantine/hooks/src/use-floating-window/use-floating-window.ts:90`](../../frontend-and-mobile/ui-components/vendored/mantine/packages/@mantine/hooks/src/use-floating-window/use-floating-window.ts#L90) `useFloatingWindow`. Mouse and touch dragging with optional handle and axis lock, keeps the window inside the viewport also when it resizes, and removes all drag listeners with one AbortController.
- Use it to: trap keyboard focus in a dialog; input mask for phone or card number in React; draggable floating window; build a custom select or autocomplete
- Copy with it: `packages/@mantine/hooks/src/use-focus-trap/tabbable.ts`
- Needs: react
- Change: Install @mantine/hooks, or copy scope-tab.ts with tabbable.ts. For custom selects use useCombobox from @mantine/core.
- Watch out: Combobox tracks the highlighted option through DOM attributes rather than React state, and choosing a disabled option selects nothing and returns null. The floating window re-clamps when the element resizes, but no window resize listener was seen in the code read. No other parts of this large library were read.

### mozilla/pdf.js

**Reuse as is** · `Apache-2.0` · [local copy](../../frontend-and-mobile/ui-components/vendored/pdf.js/) · [upstream](https://github.com/mozilla/pdf.js)

PDF parser and renderer in JavaScript with a complete viewer. A worker parses the file, pages draw to canvas, and separate layers hold selectable text, annotations and search results.

- **Search with position mapping**: [`web/pdf_find_controller.js:95`](../../frontend-and-mobile/ui-components/vendored/pdf.js/web/pdf_find_controller.js#L95) `normalize`. Normalises accents, ligatures, Hangul, line-end hyphens and line breaks, and records shifts so getOriginalIndex can map a match back to the original text for highlighting.
- **Render priority queue**: [`web/pdf_rendering_queue.js:29`](../../frontend-and-mobile/ui-components/vendored/pdf.js/web/pdf_rendering_queue.js#L29) `PDFRenderingQueue`. Draws visible pages first, then high-zoom detail, holes in spread layouts, then the next page in the scroll direction and thumbnails; pauses lower work and cleans up after 30 seconds idle.
- **Small complete viewer**: [`examples/mobile-viewer/viewer.mjs:34`](../../frontend-and-mobile/ui-components/vendored/pdf.js/examples/mobile-viewer/viewer.mjs#L34) `PDFViewerApplication`. Shows the wiring of viewer, link service, history and progress, destroys the old document before opening a new one, and separates missing, invalid and server errors.
- Use it to: show a PDF in the browser; search text inside a PDF and highlight it; render PDF pages in the right order while scrolling; accent-insensitive text search with correct positions
- Copy with it: `web/pdf_find_utils.js`; `web/ui_utils.js`; `web/event_utils.js`
- Needs: pdfjs-dist with its worker file and cmaps
- Change: Install pdfjs-dist, set workerSrc to the matching version, and use its viewer components. Start from the mobile-viewer example. The queue can be copied alone for any page-like list.
- Watch out: The local copy has examples, the scripting API, a PostScript compiler and debug views, but not the parser, display code or viewer. The mobile example turns the text layer off and points at node_modules paths. Search uses RegExp.escape, which needs a recent browser or a polyfill.

### mui/material-ui

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/material-ui/) · [upstream](https://github.com/mui/material-ui)

React component library in Material Design style. The hard behaviour sits in unstyled pieces: a focus trap, a modal stack manager and an autocomplete hook, wrapped by styled components.

- **Stacked modal manager**: [`packages/mui-material/src/Modal/ModalManager.ts:236`](../../frontend-and-mobile/ui-components/vendored/material-ui/packages/mui-material/src/Modal/ModalManager.ts#L236) `ModalManager`. Hides everything outside the top dialog from screen readers, even siblings of its ancestors, gives access back to the parent when a nested dialog closes, and pads for the missing scrollbar so the page does not jump.
- **Focus trap**: [`packages/mui-material/src/Unstable_TrapFocus/FocusTrap.tsx:129`](../../frontend-and-mobile/ui-components/vendored/material-ui/packages/mui-material/src/Unstable_TrapFocus/FocusTrap.tsx#L129) `FocusTrap`. Handles positive tab order, radio groups and Strict Mode re-runs, returns focus on close, and polls for focus lost to body because some browsers send no event.
- **Autocomplete logic without styling**: [`packages/mui-material/src/useAutocomplete/useAutocomplete.js:97`](../../frontend-and-mobile/ui-components/vendored/material-ui/packages/mui-material/src/useAutocomplete/useAutocomplete.js#L97) `useAutocomplete`. Covers highlight sync with aria-activedescendant, multiple values, free text, inline completion and accent-insensitive filtering.
- Use it to: accessible modal in React; trap keyboard focus in a dialog; stack several open dialogs; build an autocomplete combobox
- Copy with it: `packages/mui-material/src/utils`
- Needs: react; @mui/utils; @mui/system for styled parts
- Change: Install @mui/material and import the piece you need. If copying, bring the small utils it imports. Rename the .mui-fixed class used for fixed headers.
- Watch out: FocusTrap is still exported under an Unstable name and runs a 50 ms timer while open. useAutocomplete is a 1,600-line JavaScript file; only its outline was read. The modal manager trusts callers to remove what they add.

### observablehq/plot

**Reuse as is** · `ISC` · [local copy](../../frontend-and-mobile/ui-components/vendored/plot/) · [upstream](https://github.com/observablehq/plot)

Chart library on top of D3. plot() collects channels from all marks, infers scales, axes, facets and margins, then renders SVG. Transforms such as stack, bin and dodge compute new channels before scaling.

- **Nearest-point pointer**: [`src/interactions/pointer.js:9`](../../frontend-and-mobile/ui-components/vendored/plot/src/interactions/pointer.js#L9) `pointerK`. Picks the closest datum within a radius, can favour one axis, works across facets and several marks by choosing one winner per animation frame, supports click-to-stick, and emits an input event with the datum.
- **Stacking**: [`src/transforms/stack.js:78`](../../frontend-and-mobile/ui-components/vendored/plot/src/transforms/stack.js#L78) `stack`. Keeps separate running totals for negative and positive values, and offers normalize, center and wiggle offsets plus inside-out order for streamgraphs.
- **Beeswarm placement**: [`src/transforms/dodge.js:62`](../../frontend-and-mobile/ui-components/vendored/plot/src/transforms/dodge.js#L62) `dodge`. Finds overlapping circles with an interval tree and tries only tangent positions, so it handles varying radii without a physics simulation.
- **Whole-plot assembly**: [`src/plot.js:22`](../../frontend-and-mobile/ui-components/vendored/plot/src/plot.js#L22) `plot`. Shows how to infer shared scales from many layers, re-run them after layout-dependent transforms, and skip empty facets.
- Use it to: draw a chart from tidy data in a few lines; tooltip that snaps to the nearest point; stack bars or areas with negative values; beeswarm layout without overlaps; small multiples / faceted charts
- Copy with it: `src`
- Needs: d3 ^7.9; interval-tree-1d; isoformat
- Change: Install @observablehq/plot; the modules share internals and are hard to lift alone. dodge.js and stack.js are the easiest to port as algorithms.
- Watch out: The local copy has no src/marks folder, so index.js and plot.js cannot load from it. Output is SVG, one node per datum for many marks, so large data will be slow. Click-to-stick only reacts to a mouse, not touch. Version is 0.6.x.

### radix-ui/primitives

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/primitives/) · [upstream](https://github.com/radix-ui/primitives)

Unstyled React parts for dialogs, menus and popovers, split into small packages. The low-level packages handle focus, outside presses and exit animation, and can be used alone.

- **Modal focus trap**: [`packages/react/focus-scope/src/focus-scope.tsx:92`](../../frontend-and-mobile/ui-components/vendored/primitives/packages/react/focus-scope/src/focus-scope.tsx#L92) `FocusScope`. Pauses the outer trap when a nested one opens, moves focus back when the focused element is removed, handles shadow roots and IME typing, and restores the old focus on close.
- **Outside press and layer stack**: [`packages/react/dismissable-layer/src/dismissable-layer.tsx:87`](../../frontend-and-mobile/ui-components/vendored/primitives/packages/react/dismissable-layer/src/dismissable-layer.tsx#L87) `DismissableLayer`. Starts listening a tick late so the opening click does not close it, and counts presses inside React portals as inside.
- **Exit animation holder**: [`packages/react/presence/src/presence.tsx:13`](../../frontend-and-mobile/ui-components/vendored/primitives/packages/react/presence/src/presence.tsx#L13) `usePresence`. Keeps the element mounted until its CSS exit animation ends or is cancelled, and avoids a flash on the last frame.
- Use it to: accessible modal dialog focus trap; close popover on outside click or Escape; keep React element mounted for exit animation
- Needs: react; react-dom; @radix-ui/react-compose-refs; @radix-ui/react-primitive; @radix-ui/react-use-callback-ref
- Change: Install the single @radix-ui package you need instead of copying, because the files import many small sibling packages. Add your own styles.
- Watch out: Presence waits only for CSS animations, not transitions. The focus stack is shared by the whole module, so two installed versions would not know about each other. The local copy has only build and test settings, no components.

### react-hook-form/react-hook-form

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/react-hook-form/) · [upstream](https://github.com/react-hook-form/react-hook-form)

React form state library with no runtime dependencies. Values live outside React state, and only components that read a changed piece of state re-render.

- **Form state engine**: [`src/logic/createFormControl.ts:152`](../../frontend-and-mobile/ui-components/vendored/react-hook-form/src/logic/createFormControl.ts#L152) `createFormControl`. Tracks which state each component reads, and uses version counters to drop slow validation results that belong to old values or to a form that was since reset.
- **Repeating rows**: [`src/useFieldArray.ts:52`](../../frontend-and-mobile/ui-components/vendored/react-hook-form/src/useFieldArray.ts#L52) `useFieldArray`. Keeps stable row ids beside the values, moves errors and touched flags with their row, and can focus the new row.
- **Built-in rule checks**: [`src/logic/validateField.ts:99`](../../frontend-and-mobile/ui-components/vendored/react-hook-form/src/logic/validateField.ts#L99) `getMinMaxMessage`. Compares numbers, dates, times and weeks, including time ranges that cross midnight, and can report through the browser's own validity messages.
- **Safe nested set**: [`src/utils/set.ts:1`](../../frontend-and-mobile/ui-components/vendored/react-hook-form/src/utils/set.ts#L1) `PROTOTYPE_KEYWORDS`. Writes a value by path and refuses prototype keys, so a field name cannot pollute objects.
- Use it to: React form with validation; form with add and remove rows; async form validation without stale errors
- Needs: react
- Change: Install the package. Use register for plain inputs and useController for component-library inputs.
- Watch out: The engine is one closure of about 2,900 lines, so it is hard to take apart. The local copy has the hooks but not src/logic or the set helper, so it is not usable alone.

### saadeghi/daisyui

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/daisyui/) · [upstream](https://github.com/saadeghi/daisyui)

Tailwind plugin that adds component classes and themes. A build turns CSS files into JavaScript objects; at run time the plugin filters, prefixes and registers them.

- **Class prefixer**: [`packages/daisyui/functions/addPrefix.js:198`](../../frontend-and-mobile/ui-components/vendored/daisyui/packages/daisyui/functions/addPrefix.js#L198) `addPrefix`. Walks each selector character by character, so dots inside quotes, attributes, comments and escapes are left alone; it renames CSS variables too but keeps Tailwind and theme ones.
- **Theme selection**: [`packages/daisyui/functions/pluginOptionsHandler.js:3`](../../frontend-and-mobile/ui-components/vendored/daisyui/packages/daisyui/functions/pluginOptionsHandler.js#L3) `pluginOptionsHandler`. Writes default, dark-preference and data-theme rules in an order that lets an explicit choice win, and supports a checked input as a theme switch with no script.
- **CSS-only dropdown**: [`packages/daisyui/src/components/dropdown.css`](../../frontend-and-mobile/ui-components/vendored/daisyui/packages/daisyui/src/components/dropdown.css). Works with focus, details or the popover API, uses anchor positioning with a fallback, and honours reduced motion.
- Use it to: style plain HTML with Tailwind component classes; switch themes with CSS only; add a prefix to CSS class names safely; dropdown without JavaScript
- Copy with it: `packages/daisyui/functions/themeOrder.js`
- Needs: tailwindcss
- Change: Install daisyui and enable it in your Tailwind CSS file. Use include or exclude to ship only needed parts, and prefix to avoid class clashes.
- Watch out: Styling only: no focus trap, arrow keys or ARIA state, so menus and dialogs still need markup and script for access. The focus-based dropdown closes when focus leaves and does not expose an expanded state. An unknown theme name marked prefersdark is passed on as undefined.

### shadcn-ui/ui

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/ui/) · [upstream](https://github.com/shadcn-ui/ui)

React and Tailwind components that you copy into your project with a command-line tool. It also has a separate package for chat scrolling without styles.

- **Chat scroll control**: [`packages/react/src/message-scroller/use-message-scroller-controller.ts:57`](../../frontend-and-mobile/ui-components/vendored/ui/packages/react/src/message-scroller/use-message-scroller-controller.ts#L57) `useMessageScrollerController`. Follows new text only while the reader is at the bottom, stops when they scroll up, keeps the position when older messages load above, and can pin a new turn near the top.
- **App sidebar**: [`apps/v4/registry/new-york-v4/ui/sidebar.tsx:56`](../../frontend-and-mobile/ui-components/vendored/ui/apps/v4/registry/new-york-v4/ui/sidebar.tsx#L56) `SidebarProvider`. Open state can be controlled or internal, mobile state is separate, and there is a keyboard shortcut and a cookie that a server can read.
- **Themed chart wrapper**: [`apps/v4/registry/new-york-v4/ui/chart.tsx:41`](../../frontend-and-mobile/ui-components/vendored/ui/apps/v4/registry/new-york-v4/ui/chart.tsx#L41) `ChartContainer`. Turns one settings object into CSS colour variables limited to that chart, with light and dark values.
- Use it to: chat window that follows streaming messages; collapsible app sidebar for React; themed chart wrapper for Recharts; copy-in Tailwind components
- Copy with it: `packages/react/src/message-scroller`
- Needs: react; tailwindcss; radix-ui; recharts
- Change: Add UI components with the shadcn command and then edit them as your own. For chat scrolling, copy the whole message-scroller folder; its package lists only React as a peer.
- Watch out: The sidebar takes Ctrl+B or Cmd+B on the whole window, also inside text editors, and writes its cookie even when you control the state. Chart colours go into a style tag without escaping, so do not pass user input. The local copy has templates and settings, no components.

### TanStack/table

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/examples/tanstack-table-examples/) · [core code](../../frontend-and-mobile/ui-components/vendored/table/) · [upstream](https://github.com/TanStack/table)

Table logic without any UI: sorting, filtering, grouping, selection and paging. Framework packages connect the same core to React and others.

- **Shift-click range selection**: [`packages/table-core/src/features/row-selection/rowSelectionFeature.utils.ts:740`](../../frontend-and-mobile/ui-components/vendored/table/packages/table-core/src/features/row-selection/rowSelectionFeature.utils.ts#L740) `selectRowRange`. Works on the order shown on screen, checks that the anchor row has not moved, and respects rows that cannot be selected.
- **Natural text sorting**: [`packages/table-core/src/features/row-sorting/sortFns.ts:216`](../../frontend-and-mobile/ui-components/vendored/table/packages/table-core/src/features/row-sorting/sortFns.ts#L216) `compareChunks`. Sorts item2 before item10 without splitting strings by regex.
- **Table work in a Web Worker**: [`packages/table-core/src/worker/createTableWorker.ts:119`](../../frontend-and-mobile/ui-components/vendored/table/packages/table-core/src/worker/createTableWorker.ts#L119) `createTableWorker`. Sends one request at a time, merges waiting changes into the latest one and drops answers for old data.
- **Grouped rows**: [`packages/table-core/src/features/column-grouping/createGroupedRowModel.ts:31`](../../frontend-and-mobile/ui-components/vendored/table/packages/table-core/src/features/column-grouping/createGroupedRowModel.ts#L31) `createGroupedRowModel`. Builds nested groups and works out totals only when they are read.
- Use it to: sortable and filterable table with my own markup; shift-click row range selection; filter and sort large table in a web worker; group rows with totals
- Needs: @tanstack/react-table; @tanstack/table-core; @tanstack/store
- Change: Install @tanstack/react-table and write the markup yourself. The two local React examples show filters and paging.
- Watch out: If the worker fails, the table keeps its last results and stops updating. Group keys become text, so 1 and "1" share a group. Natural sorting does not treat decimals or minus signs as numbers. The local copy has two examples only.

### ueberdosis/tiptap

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/tiptap/) · [upstream](https://github.com/ueberdosis/tiptap)

Rich text editor toolkit on ProseMirror, made of a core and many extensions. You supply the toolbar and styles.

- **Mention and slash menu trigger**: [`packages/suggestion/src/suggestion.ts:43`](../../frontend-and-mobile/ui-components/vendored/tiptap/packages/suggestion/src/suggestion.ts#L43) `Suggestion`. Opens on a trigger character, and remembers a dismissed spot so Escape keeps it closed.
- **Trigger text matching**: [`packages/suggestion/src/findSuggestionMatch.ts:20`](../../frontend-and-mobile/ui-components/vendored/tiptap/packages/suggestion/src/findSuggestionMatch.ts#L20) `findSuggestionMatch`. Finds the last trigger before the cursor, with rules for spaces, allowed characters before it and start of line.
- **Async suggestion requests**: [`packages/suggestion/src/plugin/async.ts:15`](../../frontend-and-mobile/ui-components/vendored/tiptap/packages/suggestion/src/plugin/async.ts#L15) `createSuggestionAsyncRequestManager`. Waits between key presses, aborts old requests and ignores late answers.
- **Block ids**: [`packages/extension-unique-id/src/unique-id.ts:70`](../../frontend-and-mobile/ui-components/vendored/tiptap/packages/extension-unique-id/src/unique-id.ts#L70) `UniqueID`. Gives copied and split blocks a new id, waits for shared editing to sync first, and stays out of undo history.
- Use it to: rich text editor with mentions; slash command menu in an editor; stable ids for editor blocks
- Needs: @tiptap/core; @tiptap/pm; @tiptap/suggestion; @tiptap/extension-unique-id; @floating-ui/dom
- Change: Install the packages. The async request manager is the part that is easiest to reuse outside an editor.
- Watch out: Dropping text from another editor deletes the source text after a fixed 10 ms wait. The local copy has demos and settings only, no package source.

### xtermjs/xterm.js

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/xterm.js/) · [upstream](https://github.com/xtermjs/xterm.js)

Terminal for the web with no dependencies. It parses terminal output, keeps the screen buffer and draws it; extras such as search and links are add-ons.

- **Escape code parser**: [`src/common/parser/EscapeSequenceParser.ts:263`](../../frontend-and-mobile/ui-components/vendored/xterm.js/src/common/parser/EscapeSequenceParser.ts#L263) `EscapeSequenceParser`. Table-driven parser that lets you add your own handlers, including async ones that pause and resume in the middle of a chunk.
- **Time-sliced write queue**: [`src/common/input/WriteBuffer.ts:36`](../../frontend-and-mobile/ui-components/vendored/xterm.js/src/common/input/WriteBuffer.ts#L36) `WriteBuffer`. Works in slices of about 12 ms so the page stays responsive, and handles output straight after a key press sooner.
- **IME typing**: [`src/browser/input/CompositionHelper.ts:20`](../../frontend-and-mobile/ui-components/vendored/xterm.js/src/browser/input/CompositionHelper.ts#L20) `CompositionHelper`. Reads composed text from a hidden text area, also when there is text after the caret.
- **Links across wrapped lines**: [`addons/addon-web-links/src/WebLinkProvider.ts:26`](../../frontend-and-mobile/ui-components/vendored/xterm.js/addons/addon-web-links/src/WebLinkProvider.ts#L26) `LinkComputer`. Joins wrapped lines, allows for wide characters and checks each match with URL.
- Use it to: terminal in the browser; parse terminal escape codes; show large streaming output without freezing the page
- Needs: @xterm/xterm
- Change: Install @xterm/xterm and the add-ons you need, then connect it to your own shell process on a server.
- Watch out: The write queue throws when more than 50 MB is waiting, so the sender must slow down. IME code uses the deprecated keyCode. The local copy lacks the parser, buffer, input and add-on folders.

### filebrowser/filebrowser

**Adapt** · `Apache-2.0` · [local copy](../../frontend-and-mobile/ui-components/vendored/filebrowser/) · [upstream](https://github.com/filebrowser/filebrowser)

Go server plus Vue front end over a folder on disk. Each user gets a filesystem confined to their scope; uploads use the tus protocol with an expiring in-memory or Redis record; requests carry an HS256 JWT.

- **Per-user filesystem jail**: [`files/scoped.go:19`](../../frontend-and-mobile/ui-components/vendored/filebrowser/files/scoped.go#L19) `ScopedFs`. Resolves the real on-disk target before every open, stat, rename or delete. Follows dangling symlinks hop by hop (limit 255) so a write cannot create a file outside, checks new paths against their nearest existing parent, and compares with a trailing separator so /srvother is not inside /srv.
- **Resumable chunk writer**: [`http/tus_handlers.go:192`](../../frontend-and-mobile/ui-components/vendored/filebrowser/http/tus_handlers.go#L192) `tusPatchUpload`. Rejects a chunk whose offset differs from the file size, reads at most one byte past the declared length and truncates back on overflow, fsyncs, keeps the upload record alive during slow transfers, and drains a rejected body so the client sees the status.
- **Abandoned upload cleanup**: [`http/upload_cache_memory.go:43`](../../frontend-and-mobile/ui-components/vendored/filebrowser/http/upload_cache_memory.go#L43) `memoryUploadCache`. On expiry it deletes the partial file through the scoped callback, not a raw path, so a folder swapped for a symlink cannot redirect the delete.
- **Upload conflict check in the browser**: [`frontend/src/utils/upload.ts:108`](../../frontend-and-mobile/ui-components/vendored/filebrowser/frontend/src/utils/upload.ts#L108) `checkConflict`. Compares raw, un-encoded paths, normalises Windows separators, and only walks the destination tree when a folder is being uploaded.
- Use it to: resumable file upload server in Go; stop symlink escape from a user folder; tus upload endpoint; JWT auth with silent renew in Go; detect upload name conflicts before sending
- Copy with it: `files/scoped.go`; `http/tus_handlers.go`; `http/upload_cache_memory.go`; `http/upload_cache_redis.go`
- Needs: github.com/spf13/afero; github.com/golang-jwt/jwt/v5; a TTL cache package; Redis (optional)
- Change: Take files/scoped.go first: it only needs afero. The tus handlers depend on the app's data, user and files types; replace those with your own auth and path source. Use the Redis cache when running more than one instance.
- Watch out: The local copy holds only commands, rules and some front-end utilities: all server code named here except upload.ts is upstream. The jail checks the path and then opens it, so a swap between the two steps is still possible. In the tus create handler a failed MkdirAll returns the earlier not-found error instead of the mkdir error. The token embeds user permissions and is also accepted from a cookie on GET. The upload client utility imports the app's stores and API.

### frappe/gantt

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/gantt/) · [upstream](https://github.com/frappe/gantt)

Plain JavaScript SVG gantt chart. It parses tasks and dependencies, draws a grid, bars and arrows, and turns mouse movement into snapped start, end and progress changes.

- **Drag, resize and timeline extension**: [`src/index.js:417`](../../frontend-and-mobile/ui-components/vendored/gantt/src/index.js#L417) `bind_bar_events`. Snaps to a unit or duration, jumps over ignored days, moves dependent bars along, separates a click from a drag by 10 pixels, and adds more dates when you scroll near an edge while keeping the scroll position.
- **Dependency arrows**: [`src/arrow.js:3`](../../frontend-and-mobile/ui-components/vendored/gantt/src/arrow.js#L3) `Arrow`. Works out a rounded path for tasks above or below and loops back when the target starts before the source ends.
- **Task date reading**: [`src/date_utils.js:29`](../../frontend-and-mobile/ui-components/vendored/gantt/src/date_utils.js#L29) `read_dates`. Treats midnight with a zone as a whole day, so a task does not shift by a day in another time zone, but keeps real times exact.
- Use it to: show project tasks on a timeline; drag and resize gantt bars; draw dependency arrows between tasks; parse task dates with time zones safely
- Copy with it: `src`
- Change: Install frappe-gantt or copy src. Save changes from its date and progress events. Fix get_all_dependent_tasks if you need whole chains to move.
- Watch out: get_all_dependent_tasks adds the found tasks to its result before filtering against that same result, so the loop ends after direct dependents: longer chains do not move. Mouse events only, no touch or keyboard. Releasing the button outside the SVG ends the drag without saving. The document mouseup listener is never removed, so destroyed charts leak. Tests cover dates only, not dragging.

### fullcalendar/fullcalendar

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/fullcalendar/) · [upstream](https://github.com/fullcalendar/fullcalendar)

Calendar UI. Its layout kernel is plain TypeScript that stacks event segments into levels, limits them by count or pixel height and works out what goes behind a more link. A separate plugin expands RRULE events.

- **Event stacking and more-link layout**: [`packages/preact/src/seg-placement/kernel.ts:138`](../../frontend-and-mobile/ui-components/vendored/fullcalendar/packages/preact/src/seg-placement/kernel.ts#L138) `buildPixelLimitedLayout`. Places events by measured height, reserves room for the more link, can slice an event so its visible part still shows, and returns isSettled=false while heights are not measured yet so the caller knows to lay out again.
- **Fixed row-count layout**: [`packages/preact/src/seg-placement/kernel.ts:94`](../../frontend-and-mobile/ui-components/vendored/fullcalendar/packages/preact/src/seg-placement/kernel.ts#L94) `buildLevelLimitedLayout`. Same packing with a maximum number of rows; can keep strict event order or fill gaps, and can count the more link as one of the rows.
- **RRULE event expansion**: [`packages/rrule/src/recurring-type.ts:20`](../../frontend-and-mobile/ui-components/vendored/fullcalendar/packages/rrule/src/recurring-type.ts#L20) `recurringType`. Widens the query range by a day each side so time zone offsets do not drop events, tells all-day from timed and zoned from floating input, and handles exdate and exrule.
- Use it to: lay out overlapping multi-day events in a month view; show +N more link in calendar cells; expand RRULE recurring events with exceptions; recurring events in the right time zone
- Copy with it: `packages/preact/src/seg-placement/kernel.ts`; `packages/preact/src/seg-placement/span-math.ts`; `packages/preact/src/seg-placement/print.ts`
- Needs: preact; temporal-polyfill; rrule (recurring plugin only)
- Change: For a whole calendar install the @fullcalendar packages. To lift only the layout, take kernel.ts and span-math.ts: give each segment key, start, end, isStart, isEnd and orderIndex, and pass a map of measured heights.
- Watch out: Input must already be sorted; buildSegLevels places segments in the order given. In the rrule plugin only the first EXDATE line of a string is inspected for time and zone, exdate parsing has no guard for bad input, and a code comment admits numeric timestamps are not handled. The local copy has only framework wrappers and one theme.

### GrapesJS/grapesjs

**Adapt** · `BSD-3-Clause` · [local copy](../../frontend-and-mobile/ui-components/vendored/grapesjs/) · [upstream](https://github.com/GrapesJS/grapesjs)

Page builder framework built on Backbone. It parses HTML into a component tree, works out drop positions inside the canvas iframe and edits elements with resize handles.

- **Drag handles for resizing**: [`packages/core/src/utils/Resizer.ts:269`](../../frontend-and-mobile/ui-components/vendored/grapesjs/packages/core/src/utils/Resizer.ts#L269) `Resizer`. Framework-free apart from small helpers: eight handles, min and max size, step, percent or pixel units measured against the parent, Shift to toggle locked ratio, and moves the box when resizing from the top or left.
- **HTML to component tree**: [`packages/core/src/parser/model/ParserHtml.ts:43`](../../frontend-and-mobile/ui-components/vendored/grapesjs/packages/core/src/parser/model/ParserHtml.ts#L43) `ParserHtml`. Removes scripts unless allowed, strips unsafe attributes, pulls style tags into parsed CSS, handles fragments and full documents, recognises custom component types and merges text-only children into one text block.
- **Drop position finder**: [`packages/core/src/utils/sorter/DropLocationDeterminer.ts:51`](../../frontend-and-mobile/ui-components/vendored/grapesjs/packages/core/src/utils/sorter/DropLocationDeterminer.ts#L51) `DropLocationDeterminer`. Finds the nearest valid parent and the index before or after a sibling, rate-limits mouse moves, corrects cached sizes when the canvas scrolls and works inside a shadow root.
- Use it to: embed a drag and drop page builder; resize elements with drag handles; convert HTML into editable JSON components; find where a dragged block should drop
- Copy with it: `packages/core/src/utils/Resizer.ts`; `packages/core/src/utils/mixins.ts`; `packages/core/src/utils/dom.ts`
- Needs: backbone; underscore; codemirror
- Change: Use the grapesjs package for a builder and add your own blocks. Only Resizer is realistic to lift alone; pass it a container and an update callback. The parser and sorter need the editor model.
- Watch out: Final sizes are cut to whole numbers with parseInt even in percent mode, so percent widths lose decimals. Stored HTML still needs server-side cleaning; parser options can turn scripts and unsafe attributes back on. The core is still Backbone based.

### jaredpalmer/formik

**Adapt** · `Apache-2.0` · [local copy](../../frontend-and-mobile/ui-components/vendored/formik/) · [upstream](https://github.com/jaredpalmer/formik)

React form library. State sits in a ref-backed reducer; field, form and schema validators run together and their errors are merged. FieldArray applies the same change to values, errors and touched flags.

- **Immutable nested set by path**: [`packages/formik/src/utils.ts:112`](../../frontend-and-mobile/ui-components/vendored/formik/packages/formik/src/utils.ts#L112) `setIn`. Clones only the objects along the path, creates arrays or objects depending on whether the next key is a number, returns the same object when nothing changed, and deletes the key for undefined.
- **Repeated field operations**: [`packages/formik/src/FieldArray.tsx:392`](../../frontend-and-mobile/ui-components/vendored/formik/packages/formik/src/FieldArray.tsx#L392) `FieldArray`. Move, swap, insert and remove keep errors and touched flags aligned with their rows, and it copes with sparse array-like objects.
- **Form controller hook**: [`packages/formik/src/Formik.tsx:134`](../../frontend-and-mobile/ui-components/vendored/formik/packages/formik/src/Formik.tsx#L134) `useFormik`. Merges field, schema and form-level errors, tells Yup validation errors from real exceptions and does not set state after unmount.
- Use it to: React form state with Yup validation; add, remove and reorder repeated form fields; update nested object by path without mutation
- Copy with it: `packages/formik/src`
- Needs: react; lodash; deepmerge; react-fast-compare; hoist-non-react-statics; tiny-warning
- Change: For new React forms prefer react-hook-form. Take setIn and getIn from utils.ts if you only need path updates; they use lodash clone and toPath.
- Watch out: Validation results have no order guard: a slow older async validation can overwrite newer errors. Every change re-renders all users of the form context. setIn does not block __proto__ in paths, so do not feed it untrusted keys. The local copy has examples and config, not the library.

### meta/lexical

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/lexical/) · [upstream](https://github.com/meta/lexical)

Rich text editor framework with an immutable editor state. History decides per update whether to merge, push or ignore; a separate package holds plain DOM accessibility helpers and announcement extensions.

- **Undo step grouping**: [`packages/lexical-history/src/index.ts:285`](../../frontend-and-mobile/ui-components/vendored/lexical/packages/lexical-history/src/index.ts#L285) `createMergeActionGetter`. Merges fast typing of the same kind into one step, treats a whole input-method composition as one step and drops it if nothing changed, and always starts a new step for paste and cut.
- **Focus trap in plain DOM**: [`packages/lexical-a11y/src/index.ts:172`](../../frontend-and-mobile/ui-components/vendored/lexical/packages/lexical-a11y/src/index.ts#L172) `registerFocusTrap`. Tries each candidate until one really takes focus, looks through shadow roots, allows chosen outside elements, pulls escaped focus back and returns it on cleanup.
- **Arrow-key toolbar navigation**: [`packages/lexical-a11y/src/index.ts:293`](../../frontend-and-mobile/ui-components/vendored/lexical/packages/lexical-a11y/src/index.ts#L293) `registerRovingTabIndex`. One tab stop per toolbar, arrows by orientation, Home and End, wraps round, re-reads items on every key press so changed toolbars keep working.
- **Live region announcer**: [`packages/lexical-a11y/src/index.ts:554`](../../frontend-and-mobile/ui-components/vendored/lexical/packages/lexical-a11y/src/index.ts#L554) `AriaLiveRegionExtension`. Adds an invisible character when the same message repeats, because screen readers otherwise stay silent.
- Use it to: rich text editor in React; group typing into sensible undo steps; accessible toolbar with arrow keys; screen reader announcements; trap focus in a popover without a library
- Copy with it: `packages/lexical-a11y/src/index.ts`
- Needs: lexical; @lexical/extension; @lexical/utils
- Change: Install the lexical packages for an editor. The two register functions are not editor-specific, but are exposed through extensions and import helpers from lexical; replace those to use them alone.
- Watch out: The trap and roving index do not skip invisible or disabled items themselves. Roving cleanup sets every item to tabIndex 0 instead of the original value, and arrows are not flipped for right-to-left. APIs still move: version is 0.54. The local copy lacks the editor core.

### microsoft/monaco-editor

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/monaco-editor/) · [upstream](https://github.com/microsoft/monaco-editor)

Packaging repository around the editor core, which is built from the VS Code repository. It adds language definitions, JSON/CSS/HTML/TypeScript workers and a separate client that connects Monaco to any language server.

- **Language server client**: [`monaco-lsp-client/src/adapters/LspClient.ts:43`](../../frontend-and-mobile/ui-components/vendored/monaco-editor/monaco-lsp-client/src/adapters/LspClient.ts#L43) `MonacoLspClient`. Performs the initialize handshake and registers about 22 features, from completion and rename to semantic tokens and diagnostics, against server capabilities.
- **Command safety policy**: [`monaco-lsp-client/src/adapters/LspCommandPolicy.ts:31`](../../frontend-and-mobile/ui-components/vendored/monaco-editor/monaco-lsp-client/src/adapters/LspCommandPolicy.ts#L31) `LspCommandPolicy`. A server may trigger only commands it registered itself plus two harmless local ones, so a hostile server cannot run arbitrary editor commands.
- **Lazy worker manager**: [`src/languages/features/json/workerManager.ts:13`](../../frontend-and-mobile/ui-components/vendored/monaco-editor/src/languages/features/json/workerManager.ts#L13) `WorkerManager`. Starts the worker on first use, restarts it when settings change, and stops it after two idle minutes.
- Use it to: connect Monaco to a language server; embed the VS Code editor in a web app; stop a language server from running editor commands; start language workers only when needed
- Copy with it: `monaco-lsp-client/src`
- Needs: monaco-editor; a JSON-RPC message transport to the language server
- Change: Install monaco-editor. Copy monaco-lsp-client only if you need its adapters and supply a message transport. Start bundler set-up from samples/browser-esm-vite.
- Watch out: The local copy is samples, small register files and one language; the client and workers are upstream only. The document sync opens files under a lower-cased URI but sends requests with the original case, which can break case-sensitive servers and Linux paths. It always sends incremental changes, sends rootUri null, opens every model whatever its language, and nothing handles a failed initialize. One small policy test was seen for the client.

### plouc/nivo

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/nivo/) · [upstream](https://github.com/plouc/nivo)

React charts on top of d3, split into one package per chart plus shared scales, legends and hover code. The layout functions are plain TypeScript without React.

- **Nearest-point hover for any chart**: [`packages/voronoi/src/hooks.ts:120`](../../frontend-and-mobile/ui-components/vendored/nivo/packages/voronoi/src/hooks.ts#L120) `useMeshEvents`. Finds the closest point with a Delaunay search instead of one hover target per point, has a maximum distance, separate enter, move and leave events, touch support and cursor or point-anchored tooltips.
- **Stacked bar layout**: [`packages/bar/src/compute/stacked.ts:149`](../../frontend-and-mobile/ui-components/vendored/nivo/packages/bar/src/compute/stacked.ts#L149) `generateStackedBars`. Stacks negative values below zero, drops zeros for log scales, supports both directions and reversed scales, and hides series without losing the rest.
- **Legend item placement**: [`packages/legends/src/compute.ts:118`](../../frontend-and-mobile/ui-components/vendored/nivo/packages/legends/src/compute.ts#L118) `computeItemLayout`. Gives symbol and label positions, anchors and baselines for all four directions with or without justify; same numbers serve SVG and canvas.
- **Chart-to-SVG HTTP API**: [`packages/express/src/index.ts:8`](../../frontend-and-mobile/ui-components/vendored/nivo/packages/express/src/index.ts#L8) `nivo`. Validates posted chart settings with a schema per chart type and returns an id whose URL renders SVG.
- Use it to: stacked bar chart in React; tooltip for the nearest point in a chart; position chart legends; serve charts as SVG from a server
- Copy with it: `packages/voronoi/src`; `packages/bar/src/compute`; `packages/legends/src`
- Needs: react; d3-scale; d3-shape; d3-delaunay; @react-spring/web
- Change: Install the @nivo package for the chart you need. For hover on your own chart use @nivo/voronoi and give it point positions.
- Watch out: Min and max are taken by spreading all values into Math.min, which fails on very large arrays. The Express routes have no login or limits, and unknown properties are dropped during validation. Still version 0.99. The local copy has only the server packages and examples, no chart code.

### recharts/recharts

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/recharts/) · [upstream](https://github.com/recharts/recharts)

React charts built from components, with a Redux store inside each chart. The tick, Sankey and treemap maths are separate functions that can be read or lifted.

- **Round axis ticks**: [`src/util/scale/getNiceTickValues.ts:234`](../../frontend-and-mobile/ui-components/vendored/recharts/src/util/scale/getNiceTickValues.ts#L234) `getNiceTickValues`. Uses decimal arithmetic to avoid float noise, keeps zero as a tick when the range crosses it, and handles reversed, single-value and infinite ranges.
- **Sankey layout**: [`src/chart/Sankey.tsx:623`](../../frontend-and-mobile/ui-components/vendored/recharts/src/chart/Sankey.tsx#L623) `computeData`. Places nodes in columns by longest path with a guard against cycles, then relaxes positions, removes overlaps and moves nodes hidden by passing links.
- **Overlap-free tick labels**: [`src/cartesian/getTicks.ts:149`](../../frontend-and-mobile/ui-components/vendored/recharts/src/cartesian/getTicks.ts#L149) `getTicks`. Measures labels, including angled ones, and drops those that overlap, with options to keep the first or last.
- Use it to: React charts from components; Sankey diagram in React; choose round axis tick values; treemap layout
- Copy with it: `src/util/scale/util`
- Needs: react; @reduxjs/toolkit; react-redux; reselect; decimal.js-light; victory-vendor; es-toolkit
- Change: Install the package for whole charts. The tick function needs only decimal.js-light and its helper file. For the Sankey, take the layout functions and leave the React component.
- Watch out: Brings Redux Toolkit and react-redux into the bundle. Tick overlap checks need a browser to measure text. The local copy has src/chart but not the axis, state or utility folders it imports.

### rjsf-team/react-jsonschema-form

**Adapt** · `Apache-2.0` · [local copy](../../frontend-and-mobile/ui-components/vendored/react-jsonschema-form/) · [upstream](https://github.com/rjsf-team/react-jsonschema-form)

Builds React forms from a JSON Schema, with themes for several component libraries. Schema logic and validation sit in packages without UI.

- **Turn Ajv errors into form errors**: [`packages/validator-ajv8/src/processRawValidationErrors.ts:99`](../../frontend-and-mobile/ui-components/vendored/react-jsonschema-form/packages/validator-ajv8/src/processRawValidationErrors.ts#L99) `transformRJSFValidationErrors`. Uses field titles in messages, points a missing-property error at the missing field, and removes repeats caused by anyOf and oneOf.
- **Validator built ahead of time**: [`packages/validator-ajv8/src/precompiledValidator.ts:46`](../../frontend-and-mobile/ui-components/vendored/react-jsonschema-form/packages/validator-ajv8/src/precompiledValidator.ts#L46) `AJV8PrecompiledValidator`. Runs validation functions compiled in advance instead of compiling in the browser, and throws an error naming the schema part that was not compiled.
- **Clean data after a schema change**: [`packages/utils/src/schema/sanitizeDataForNewSchema.ts:286`](../../frontend-and-mobile/ui-components/vendored/react-jsonschema-form/packages/utils/src/schema/sanitizeDataForNewSchema.ts#L286) `typeChangeClears`. When a user switches option, keeps values that still fit and clears those whose type or date format no longer does.
- Use it to: generate a React form from JSON Schema; form validation without eval under a strict CSP; keep form data when the schema changes
- Needs: react; @rjsf/core; @rjsf/utils; @rjsf/validator-ajv8; ajv; ajv-formats
- Change: Install @rjsf/core, @rjsf/utils, @rjsf/validator-ajv8 and one theme. Copy a theme template only to change how fields look.
- Watch out: The code read is 7.0.0-beta.5, so APIs may still change. A precompiled validator works only for the exact root schema it was built from. The schema helpers are long and depend on each other. The local copy has theme templates only.

### surveyjs/survey-library

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/survey-library/) · [upstream](https://github.com/surveyjs/survey-library)

Survey and form engine driven by JSON, with a core package that has no dependencies and separate UI packages. The core includes its own expression language and input masks.

- **Expression runner**: [`packages/survey-core/src/expressions/expressionExecutor.ts:152`](../../frontend-and-mobile/ui-components/vendored/survey-library/packages/survey-core/src/expressions/expressionExecutor.ts#L152) `ExpressionExecutor`. Parses once, lists the variables used, checks for unknown functions and variables, and runs nested async functions before the ones that need them.
- **Pattern input mask**: [`packages/survey-core/src/mask/mask_pattern.ts:144`](../../frontend-and-mobile/ui-components/vendored/survey-library/packages/survey-core/src/mask/mask_pattern.ts#L144) `InputMaskPattern`. Handles fixed and escaped characters, edits in the middle of the text and the caret position, and returns the unmasked value.
- **Custom function list**: [`packages/survey-core/src/functionsfactory.ts:13`](../../frontend-and-mobile/ui-components/vendored/survey-library/packages/survey-core/src/functionsfactory.ts#L13) `FunctionFactory`. Registers functions that expressions may call, including async ones.
- Use it to: survey with show and hide rules; run user-written expressions in a form; input mask for phone or card number
- Needs: survey-core
- Change: Install survey-core with the UI package for your framework. The mask pattern functions are the easiest part to lift alone.
- Watch out: An async expression returns false at once and gives its result through a callback; no timeout or failure path was seen. With whole-mask matching on, an incomplete value unmasks to an empty string. The local copy has only screenshot demos and settings.

### themesberg/flowbite

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/flowbite/) · [upstream](https://github.com/themesberg/flowbite)

TypeScript classes (modal, drawer, dropdown, tabs, carousel and so on) that toggle Tailwind classes on existing HTML. init functions scan data attributes; a global registry stores each instance so other scripts can find or destroy it.

- **Modal behaviour**: [`src/components/modal/index.ts:22`](../../frontend-and-mobile/ui-components/vendored/flowbite/src/components/modal/index.ts#L22) `Modal`. Builds and removes the backdrop, locks body scroll, closes on Escape and outside click, supports a static backdrop, and removes its own listeners when hidden.
- **Instance registry**: [`src/dom/instances.ts:16`](../../frontend-and-mobile/ui-components/vendored/flowbite/src/dom/instances.ts#L16) `Instances`. Lets data attributes and code share one instance per element id, with override that destroys the old one first, so re-initialising a page does not double up.
- Use it to: add modal and dropdown behaviour to Tailwind HTML; data-attribute UI components without a framework; track UI component instances by id
- Copy with it: `src/dom`; `src/components/modal`
- Needs: @popperjs/core; tailwindcss 4
- Change: Import the package and call its init functions after each client-side page change, or copy one component with src/dom. Add focus handling yourself.
- Watch out: The modal never moves focus into the dialog, traps Tab, or returns focus to the trigger, and hiding one modal removes the body scroll lock even when another is open. No test files exist in the repository tree. In the dropdown, a search for keyboard handling found none. Its dropdown needs Popper 2.

### tremorlabs/tremor

**Adapt** · `Apache-2.0` · [local copy](../../frontend-and-mobile/admin-dashboards/vendored/tremor/) · [upstream](https://github.com/tremorlabs/tremor)

Dashboard components for React and Tailwind that are meant to be copied. Includes charts on Recharts, date pickers, tables and toasts.

- **Date and range picker**: [`src/components/DatePicker/DatePicker.tsx:1193`](../../frontend-and-mobile/admin-dashboards/vendored/tremor/src/components/DatePicker/DatePicker.tsx#L1193) `DateRangePicker`. Has presets, optional time fields, and Apply and Cancel, where Cancel or closing puts the old range back.
- **Bar chart**: [`src/components/BarChart/BarChart.tsx:559`](../../frontend-and-mobile/admin-dashboards/vendored/tremor/src/components/BarChart/BarChart.tsx#L559) `BarChart`. Stacked and percent modes, click to select a bar or series, and a scrolling legend that works with arrow keys.
- **Toast store**: [`src/hooks/useToast.ts:178`](../../frontend-and-mobile/admin-dashboards/vendored/tremor/src/hooks/useToast.ts#L178) `useToast`. Keeps toasts outside React, so code outside components can show one.
- Use it to: dashboard charts with Tailwind; date range picker with presets; bar chart with clickable legend; toast messages in React
- Copy with it: `src/utils`; `src/components/Calendar/Calendar.tsx`; `src/components/Button/Button.tsx`; `src/hooks/useOnWindowResize.ts`
- Needs: react; recharts; @radix-ui/react-popover; @react-aria/datepicker; @react-stately/datepicker; @internationalized/date; react-day-picker; date-fns; tailwind-variants; @remixicon/react
- Change: Copy the component folder with the utils it imports. Fix the preset check and the toast limits before use.
- Watch out: The preset check compares month and day numbers without the year, so a valid preset such as the 1st of next month can throw when fromDay is the 15th. Only one toast shows at a time, and a dismissed toast stays in memory for about 17 minutes. The time field compares window directly, which throws during server rendering.

### wekan/wekan

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/wekan/) · [upstream](https://github.com/wekan/wekan)

Meteor and MongoDB Kanban app. Board changes create activities that become tray, email and webhook messages, sent directly or through stored queues.

- **SSRF-safe fetch**: [`server/lib/ssrfGuard.js:513`](../../frontend-and-mobile/ui-components/vendored/wekan/server/lib/ssrfGuard.js#L513) `fetchSafe`. Resolves the name once, rejects if any address is private, connects to that exact IP while keeping the real host for TLS, catches decimal IPs, and rechecks each redirect. This stops DNS rebinding.
- **Durable webhook queue**: [`server/lib/webhookOutbox.js:38`](../../frontend-and-mobile/ui-components/vendored/wekan/server/lib/webhookOutbox.js#L38) `createWebhookOutbox`. Stores jobs before sending with an id per event, takes a lease per webhook, batches a group, backs off from 30 seconds to an hour for 10 tries, and uses the current URL and token at delivery.
- **Webhook build and echo guard**: [`server/notifications/outgoing.js:156`](../../frontend-and-mobile/ui-components/vendored/wekan/server/notifications/outgoing.js#L156) `prepareOutgoingWebhook`. Builds the message separately from sending it, leaves out people who opted out, and the same file uses short locks so a two-way webhook does not answer itself.
- Use it to: send webhooks without SSRF; durable webhook queue on MongoDB; stop webhook echo loops; make drag and drop work on touch screens
- Copy with it: `server/lib/webhookSignature.js`; `server/lib/syncLease.js`; `models/lib/webhookPayload.js`; `models/lib/attachmentUrlValidation.js`
- Needs: MongoDB; Node.js; Meteor for outgoing.js only
- Change: webhookOutbox.js takes its collections and post function as arguments, so it lifts out well with its lease, signature and payload helpers. ssrfGuard.js needs the shared IP block list and its security log call removed. The outgoing file is tied to Meteor.
- Watch out: The local copy has the notification code but not the guard, queue, models or board UI. The queue is at-least-once, so receivers must drop duplicates. Its catch block discards the send error, so a failed job keeps no reason. The app is very large: single model files exceed 150 KB.

### ag-grid/ag-grid

**Reference only** · `MIT / Commercial Dual` · link only · [upstream](https://github.com/ag-grid/ag-grid)

Feature-heavy data grid for plain JavaScript, React, Angular and Vue. The community packages are MIT; the enterprise package needs a paid licence.

- **Sort only the changed rows**: [`packages/ag-grid-community/src/clientSideRowModel/deltaSort.ts:31`](https://github.com/ag-grid/ag-grid/blob/96b0f12ca835a4d56abd43f883f78ead7e7d8612/packages/ag-grid-community/src/clientSideRowModel/deltaSort.ts#L31) (upstream) `doDeltaSort`. Sorts just the touched rows and merges them into the old order, with row position as the tie-breaker. Falls back to a full sort for tiny lists.
- **Flexible column widths**: [`packages/ag-grid-community/src/columns/columnFlexService.ts:19`](https://github.com/ag-grid/ag-grid/blob/96b0f12ca835a4d56abd43f883f78ead7e7d8612/packages/ag-grid-community/src/columns/columnFlexService.ts#L19) (upstream) `ColumnFlexService`. Follows the CSS flexbox method: share the space, clamp to minimum and maximum, freeze those that hit a limit, and repeat. Rounding leftovers go to the last column.
- Use it to: large data grid with many features; share spare width between flexible columns; re-sort a big table after a few rows change
- Change: Use the ag-grid-community package for the free features and check that nothing imports ag-grid-enterprise. Study these two files for the methods.
- Watch out: Mixed licence in one repository, so look at the licence file of each package before taking code. Not stored locally. Both files depend on grid-internal types.

### apexcharts/apexcharts.js

**Reference only** · `MIT / Commercial Dual` · link only · [upstream](https://github.com/apexcharts/apexcharts.js)

SVG chart library with optional canvas drawing. Data is parsed, reduced and scaled in modules around one shared state object; a large keyboard module moves a cursor through points and drives the tooltip.

- **Keyboard access to points**: [`src/modules/accessibility/KeyboardNavigation.js:21`](https://github.com/apexcharts/apexcharts.js/blob/ebddd98e49b3097056f3cee7a8558085493ac286/src/modules/accessibility/KeyboardNavigation.js#L21) (upstream) `KeyboardNavigation`. Arrows move between points and series and skip points outside the zoomed range, Shift+Arrow pans, +/-/0 zoom, two-step Escape, and a live region is cleared before each message so repeats are read out.
- **Downsampling that knows the data shape**: [`src/modules/Data.js:1166`](https://github.com/apexcharts/apexcharts.js/blob/ebddd98e49b3097056f3cee7a8558085493ac286/src/modules/Data.js#L1166) (upstream) `lttbDownsample`. Re-samples the raw rows for the visible window on every zoom, and uses separate OHLC and range aggregation because LTTB would drop highs and lows.
- Use it to: keyboard navigation for a chart; downsample a chart and add detail on zoom; screen reader announcements for chart points
- Change: Do not copy. If you qualify for its free licence or buy one, install it as a dependency. For the LTTB idea use Chart.js, whose code is MIT.
- Watch out: The licence is not plain MIT: free use is limited to organisations under USD 2 million a year, and it bans competing chart products and shipping it inside products for customers without an OEM licence. In lttbDownsample missing y values go through a number conversion, so gaps deserve a check.

### codemirror/dev

**Reference only** · `MIT` · [local copy](../../frontend-and-mobile/ui-components/vendored/dev/) · [upstream](https://github.com/codemirror/dev)

Only the workspace for CodeMirror developers. Its script clones about 35 separate package repositories, builds them and writes changelogs. The editor itself is not in this repository, here or upstream.

- **Multi-repository workspace script**: [`bin/cm.js:81`](../../frontend-and-mobile/ui-components/vendored/dev/bin/cm.js#L81) `install`. Clones each package next to the others, builds them together, and derives version bumps and release notes from commit messages.
- **Editor set-up example**: [`demo/demo.ts:1`](../../frontend-and-mobile/ui-components/vendored/dev/demo/demo.ts#L1) `EditorView`. Shows the minimum wiring: basicSetup, a language, a highlight style and a theme passed as extensions.
- Use it to: set up a CodeMirror 6 development checkout; manage releases across many small git repositories
- Needs: git; npm; @codemirror/* packages
- Change: To build an editor, install codemirror plus @codemirror/state, @codemirror/view and a language package from npm. Do not copy this repository.
- Watch out: No editor code here, so the state, view and collaboration code could not be judged. The demo is a large repeated bug-test page rather than a clean starter. The tool clones from code.haverbeke.berlin and its clean command calls rm, which is awkward on Windows.

### d3/d3

**Reference only** · `ISC` · [local copy](../../frontend-and-mobile/ui-components/vendored/d3/) · [upstream](https://github.com/d3/d3)

The d3 package here is one file that re-exports 30 separate modules. Scales, shapes, zoom, force and the rest live in their own repositories; this one mainly holds documentation.

- **Module list**: [`src/index.js:22`](../../frontend-and-mobile/ui-components/vendored/d3/src/index.js#L22) `d3-scale`. Shows every module the bundle pulls in, so you can install only the ones you need.
- **Render on view helper**: [`docs/components/deferRender.js:2`](../../frontend-and-mobile/ui-components/vendored/d3/docs/components/deferRender.js#L2) `deferRender`. Draws at once if on screen, otherwise when near the viewport or when the browser is idle, and returns a cancel function. Useful for pages with many charts.
- Use it to: pick the right D3 module; build a custom chart from low-level parts; draw charts only when they scroll into view
- Needs: the d3-* packages
- Change: Install single modules such as d3-scale, d3-shape and d3-array instead of the whole package. In React, let D3 compute and let React draw. deferRender can be copied as is.
- Watch out: None of the real algorithms are in this repository, locally or upstream, so they were not judged here. The docs examples are Vue components, not a component library.

### formbricks/formbricks

**Reference only** · `AGPL-3.0 + Enterprise` · link only · [upstream](https://github.com/formbricks/formbricks)

Survey platform. The browser survey package keeps answers in a queue mirrored to IndexedDB and replays them in order, and evaluates branching rules against answers, variables and hidden fields.

- **Offline response queue**: [`packages/surveys/src/lib/response-queue.ts:42`](https://github.com/formbricks/formbricks/blob/e92872ebb847c593989710a51a38a2c4230981a3/packages/surveys/src/lib/response-queue.ts#L42) (upstream) `ResponseQueue`. Persists each answer to IndexedDB before sending, sends one at a time, backs off 1s, 2s, 4s, drops permanently rejected answers instead of blocking the queue, and separately remembers rows that were sent but failed to delete so they are not sent twice.
- **Survey logic evaluator**: [`packages/surveys/src/lib/logic.ts:95`](https://github.com/formbricks/formbricks/blob/e92872ebb847c593989710a51a38a2c4230981a3/packages/surveys/src/lib/logic.ts#L95) (upstream) `performActions`. Runs all actions of a matched rule: calculations feed later ones, only the first jump wins, and required questions and preselected answers are returned as data. Operand lookup turns localized answer labels back into choice ids, so rules work in every language.
- Use it to: queue form answers offline and sync later; evaluate survey branching logic; retry failed form submissions in the browser; skip or jump survey questions by condition
- Needs: Formbricks server API; IndexedDB
- Change: AGPL plus enterprise files, so do not copy. Self-host Formbricks and call it, or rebuild the queue design from the description.
- Watch out: The queue is tied to Formbricks survey state, reCAPTCHA and quota handling. The retry delay has no jitter and does not read Retry-After in the code read.

### handsontable/handsontable

**Reference only** · `Commercial / non-commercial` · link only · [upstream](https://github.com/handsontable/handsontable)

Spreadsheet grid. An index mapper keeps source, visible and rendered row numbers in step while rows are moved, filtered or hidden, and a small parser turns clipboard text into cells.

- **Row and column index mapper**: [`handsontable/src/translations/indexMapper.ts:56`](https://github.com/handsontable/handsontable/blob/4e5f652922846add6c0f2a305e0d2e9209e10b6b/handsontable/src/translations/indexMapper.ts#L56) (upstream) `IndexMapper`. Separates trimmed (removed from the data view) from hidden (kept but not drawn) indexes, stores lookups in typed arrays, and batches several changes into one cache rebuild.
- **Spreadsheet clipboard text parser**: [`handsontable/src/3rdparty/SheetClip/SheetClip.ts:54`](https://github.com/handsontable/handsontable/blob/4e5f652922846add6c0f2a305e0d2e9209e10b6b/handsontable/src/3rdparty/SheetClip/SheetClip.ts#L54) (upstream) `parse`. Handles quoted cells with line breaks and doubled quotes, all newline styles, and falls back safely when a cell merely starts with a quote.
- Use it to: parse text pasted from Excel; map visible rows to source rows when sorted, filtered or hidden; spreadsheet grid in the browser
- Change: The licence is commercial or non-commercial evaluation. Buy a licence and use the package, or use glide-data-grid's MIT clipboard code instead.
- Watch out: The matching stringify only quotes cells that contain a line feed, so a tab inside a cell shifts columns when pasted. parse cuts the string repeatedly, which is slow for very large pastes.

### mickael-kerjean/filestash

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/mickael-kerjean/filestash)

Go file server where each storage type is a plugin behind one backend interface. The save handler supports plain upload, tus-style chunks streamed to the backend, and an rdiff delta that rebuilds the file on the server.

- **Upload handler with three protocols**: [`server/pkg/files/handler_save.go:26`](https://github.com/mickael-kerjean/filestash/blob/086af95ca498141a3bfebfdbef694a2bd53b541b/server/pkg/files/handler_save.go#L26) (upstream) `FileSave`. Users who may upload but not edit cannot overwrite. If-Unmodified-Since gives a 412 when somebody else saved first.
- **Delta save**: [`server/pkg/files/handler_save.go:254`](https://github.com/mickael-kerjean/filestash/blob/086af95ca498141a3bfebfdbef694a2bd53b541b/server/pkg/files/handler_save.go#L254) (upstream) `handlerRDIFF`. Applies the patch to a hidden part file, verifies a SHA-256 sent after the patch, then renames over the original and removes the part file on every failure path.
- Use it to: one file API over S3, FTP, SFTP and WebDAV; resumable upload to any storage backend; save a file only if it has not changed; send only the changed parts of a file
- Change: AGPL-3.0: do not copy. Run it as a separate service, or write your own from the design: chunk upload feeding a stream into the backend Save call, and temp file plus hash plus rename for deltas.
- Watch out: Chunk state lives in process memory, so uploads break across several instances or a restart. The tus checksum is compared as hex text, while the tus standard sends base64, and a bad checksum is found only after the bytes reached the backend. Upload HEAD, POST and PATCH share a cache key of path plus session, so two uploads of the same path in one session collide. When the final rename fails, the original is deleted before the second try.

### mui/mui-x

**Reference only** · `Unlicensed / Check Upstream` · link only · [upstream](https://github.com/mui/mui-x)

Data grid, date pickers and charts for Material UI. Its virtualizer package works out which rows and columns to draw from scroll position and re-renders synchronously when needed.

- **Two-axis virtualizer**: [`packages/x-virtualizer/src/features/virtualization/virtualization.ts:455`](https://github.com/mui/mui-x/blob/ff42364b120b95827d64604af717e2d95ef798a3/packages/x-virtualizer/src/features/virtualization/virtualization.ts#L455) (upstream) `computeRenderContext`. Buffers more in the scroll direction, uses binary search when row heights are measured and exponential search when they are not, moves the first row up to include a row-spanning cell's origin, and supports right-to-left and pinned columns.
- Use it to: virtualize rows and columns in a data grid; virtual scrolling with variable row heights; virtual table with merged cells
- Needs: react; @mui/material; @emotion/react; @emotion/styled
- Change: Install @mui/x-data-grid. The catalog licence is unclear, though package.json of x-data-grid and x-virtualizer both say MIT; Pro and Premium packages need a separate check before use.
- Watch out: Columns are not virtualized when any visible row has automatic height, unless an option is set, so wide grids get slow. Uses flushSync during scrolling. The virtualizer is version 0.8, so its API may change.

---
[← UI Component Systems, Charts & Data Tables](./README.md) · [All best parts](../../BEST-PARTS.md)
