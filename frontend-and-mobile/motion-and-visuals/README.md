# Animation, Diagrams & Visual Assets

> **Domain**: Frontend & Mobile · **Path**: `frontend-and-mobile/motion-and-visuals/` · **Tags**: `animation`, `lottie`, `diagrams`, `3d`, `maps`, `images`

Motion, skeletons, node editors, image tooling, patterns, 3D and maps.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| UI transitions in React/Vue | [motiondivision/motion](https://github.com/motiondivision/motion) ([local](vendored/motion/)) | Declarative and actively developed |
| Designer-made animation | [airbnb/lottie-web](https://github.com/airbnb/lottie-web) ([local](vendored/lottie-web/)) | Plays exported JSON |
| Node editor | [xyflow/xyflow](https://github.com/xyflow/xyflow) ([local](vendored/xyflow/)) | Permissive licence, custom nodes |
| Diagrams from text | [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) ([local](vendored/mermaid/)) | Renders in Markdown |
| Maps | [maplibre/maplibre-gl-js](https://github.com/maplibre/maplibre-gl-js) ([local](vendored/maplibre-gl-js/)) | Vector tiles without a vendor key |

## How It Works

```mermaid
graph LR
  Need{What moves?} -->|UI state| Motion
  Need -->|Designer asset| Lottie
  Need -->|Graph or flow| XYFlow
  Need -->|3D| Three.js
  Need -->|Map| MapLibre
```

## Dependencies & Prerequisites

- Respect prefers-reduced-motion
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls frontend-and-mobile/motion-and-visuals/vendored
cat frontend-and-mobile/motion-and-visuals/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

34 resources from the source collection, 29 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Animation and motion

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | JSON animations rendered as SVG, canvas, or HTML. Install lottie-web. | `MIT` | 33.4k | [`vendored/lottie-web`](vendored/lottie-web/) | **In this repo** |
| [LottieFiles/lottie-react](https://github.com/LottieFiles/lottie-react) | React wrapper for Lottie JSON animations. | `MIT` | 796 | [`vendored/lottie-react`](vendored/lottie-react/) | **In this repo**; archived upstream |
| [LottieFiles/dotlottie-web](https://github.com/LottieFiles/dotlottie-web) | Compressed .lottie format with a smaller runtime. | `MIT` | 984 | [`vendored/dotlottie-web`](vendored/dotlottie-web/) | **In this repo** |
| [rive-app/rive-react](https://github.com/rive-app/rive-react) | Interactive vector animations with state machines. React, web, and mobile runtimes. | `MIT` | 1.2k | [`vendored/rive-react`](vendored/rive-react/) | **In this repo** |
| [motiondivision/motion](https://github.com/motiondivision/motion) | React, Vue, and vanilla animation library, formerly Framer Motion. | `MIT` | 37.3k | [`vendored/motion`](vendored/motion/) | **In this repo** |
| [greensock/GSAP](https://github.com/greensock/GSAP) | High-performance JavaScript animation with timelines, ScrollTrigger, and SVG morphing. | `No licence file` | 33.0k | - | Link only (licence) |
| [juliangarnier/anime](https://github.com/juliangarnier/anime) | Lightweight JavaScript animation for CSS, SVG, and DOM properties. | `MIT` | 76.5k | [`vendored/anime`](vendored/anime/) | **In this repo** |
| [formkit/auto-animate](https://github.com/formkit/auto-animate) | Zero-config transition animations for React, Vue, and Svelte. | `MIT` | 14.0k | [`vendored/auto-animate`](vendored/auto-animate/) | **In this repo** |
| [animate-css/animate.css](https://github.com/animate-css/animate.css) | CSS keyframe animation classes. Install via npm or CDN. | `Hippocratic-2.1` | 83.2k | - | Link only (licence) |
| [miniMAC/magic](https://github.com/miniMAC/magic) | CSS animations for attention, loading, and transitions. | `MIT` | 8.6k | [`vendored/magic`](vendored/magic/) | **In this repo** |
| [pmndrs/react-spring](https://github.com/pmndrs/react-spring) | Spring-physics animation for React. | `MIT` | 29.4k | [`vendored/react-spring`](vendored/react-spring/) | **In this repo** |

### Loading and skeleton components

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [danilowoz/react-content-loader](https://github.com/danilowoz/react-content-loader) | SVG skeleton loaders for React and React Native. | `MIT` | 14.0k | [`vendored/react-content-loader`](vendored/react-content-loader/) | **In this repo** |
| [tobiasahlin/SpinKit](https://github.com/tobiasahlin/SpinKit) | CSS loading spinners. | `MIT` | 19.3k | [`vendored/SpinKit`](vendored/SpinKit/) | **In this repo** |
| [dvtng/react-loading-skeleton](https://github.com/dvtng/react-loading-skeleton) | Customizable skeleton components for React. | `MIT` | 4.2k | [`vendored/react-loading-skeleton`](vendored/react-loading-skeleton/) | **In this repo** |

### Diagrams, flows, and node editors

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [xyflow/xyflow](https://github.com/xyflow/xyflow) | React and Svelte node-based editors with pan, zoom, edges, and custom nodes. Install @xyflow/react. | `MIT` | 39.5k | [`vendored/xyflow`](vendored/xyflow/) | **In this repo** |
| [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) | Text-to-diagram rendering for flowcharts, sequence diagrams, Gantt, and ER diagrams. | `MIT` | 91.6k | [`vendored/mermaid`](vendored/mermaid/) | **In this repo** |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | Whiteboard and hand-drawn diagram editor with collaboration support. | `MIT` | 138.0k | [`vendored/excalidraw`](vendored/excalidraw/) | **In this repo** |
| [tldraw/tldraw](https://github.com/tldraw/tldraw) | Infinite-canvas whiteboard and drawing SDK. | `tldraw licence` | 52.0k | - | Link only (licence) |
| [konvajs/konva](https://github.com/konvajs/konva) | Canvas 2D drawing and interaction library for shapes, drag-and-drop, and layers. | `MIT` | 15.5k | [`vendored/konva`](vendored/konva/) | **In this repo** |
| [fabricjs/fabric.js](https://github.com/fabricjs/fabric.js) | Canvas object model with selection, grouping, serialization, and SVG export. | `MIT` | 31.6k | [`vendored/fabric.js`](vendored/fabric.js/) | **In this repo** |
| [jgraph/drawio](https://github.com/jgraph/drawio) | Complete diagramming application with flowcharts, UML, and network diagrams. | `Apache-2.0` | 10.0k | [`vendored/drawio`](vendored/drawio/) | **In this repo** |

### Image processing and optimization

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [lovell/sharp](https://github.com/lovell/sharp) | Node.js image resizing, conversion, cropping, and format optimization. Install sharp. | `Apache-2.0` | 33.0k | [`vendored/sharp`](vendored/sharp/) | **In this repo** |
| [GoogleChromeLabs/squoosh](https://github.com/GoogleChromeLabs/squoosh) | Browser and CLI image compression with visual quality comparison. | `Apache-2.0` | 26.3k | [`vendored/squoosh`](vendored/squoosh/) | **In this repo** |
| [fengyuanchen/cropperjs](https://github.com/fengyuanchen/cropperjs) | JavaScript image cropping with aspect ratios, rotation, and canvas output. | `MIT` | 13.9k | [`vendored/cropperjs`](vendored/cropperjs/) | **In this repo** |
| [imgproxy/imgproxy](https://github.com/imgproxy/imgproxy) | Self-hosted image resizing and optimization service with signed URLs. | `Apache-2.0` | 11.3k | [`vendored/imgproxy`](vendored/imgproxy/) | **In this repo** |

### Backgrounds, gradients, and patterns

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [lowmess/hero-patterns](https://github.com/lowmess/hero-patterns) | SVG background patterns with React and Tailwind variants. | `MIT` | 70 | [`vendored/hero-patterns`](vendored/hero-patterns/) | **In this repo**; listed as `steveschoger/hero-patterns` |
| [itmeo/webgradients](https://github.com/itmeo/webgradients) | CSS gradient presets with copyable CSS. | `MIT` | 2.5k | [`vendored/webgradients`](vendored/webgradients/) | **In this repo** |
| [bansal/pattern.css](https://github.com/bansal/pattern.css) | CSS-only background patterns. | `No licence file` | 3.9k | - | Link only (licence) |

### Typography and avatars

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [google/fonts](https://github.com/google/fonts) | Font files, CSS API, and variable fonts. | `Per-font (OFL / Apache-2.0)` | 21.0k | - | Link only (licence) |
| [dicebear/dicebear](https://github.com/dicebear/dicebear) | SVG avatar generation with dozens of styles and an HTTP API. | `MIT` | 10.4k | [`vendored/dicebear`](vendored/dicebear/) | **In this repo** |

### 3D, WebGL, and maps

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [mrdoob/three.js](https://github.com/mrdoob/three.js) | WebGL and WebGPU 3D rendering with scenes, materials, and loaders. | `MIT` | 122.5k | [`vendored/three.js`](vendored/three.js/) | **In this repo** |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | React renderer for Three.js with declarative components. | `MIT` | 34.6k | [`vendored/react-three-fiber`](vendored/react-three-fiber/) | **In this repo** |
| [Leaflet/Leaflet](https://github.com/Leaflet/Leaflet) | Lightweight interactive maps with markers, layers, and GeoJSON. | `BSD-2-Clause` | 46.1k | [`vendored/Leaflet`](vendored/Leaflet/) | **In this repo** |
| [maplibre/maplibre-gl-js](https://github.com/maplibre/maplibre-gl-js) | GPU-accelerated vector maps with styles, clustering, and 3D terrain. | `BSD-3-Clause` | 12.4k | [`vendored/maplibre-gl-js`](vendored/maplibre-gl-js/) | **In this repo** |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
