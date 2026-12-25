# Desktop Applications

> **Domain**: Frontend & Mobile · **Path**: `frontend-and-mobile/desktop-apps/` · **Tags**: `desktop`, `electron`, `tauri`, `native`

Open-source desktop apps to study for architecture, UX and packaging.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## When to Use What

| You need | Start with | Why |
| :-- | :-- | :-- |
| Electron app with auto-update and Git UI | [desktop/desktop](https://github.com/desktop/desktop) ([local](vendored/desktop/)) | Mature TypeScript/Electron structure |
| Native editor performance | [lapce/lapce](https://github.com/lapce/lapce) ([local](vendored/lapce/)) | Rust UI and plugin design |
| Cross-platform media tool | [marktext/marktext](https://github.com/marktext/marktext) ([local](vendored/marktext/)) | Compact Electron + Vue codebase |

## How It Works

```mermaid
graph LR
  UI[Renderer / UI] --> IPC[IPC boundary]
  IPC --> Core[Main process / native core]
  Core --> FS[(Files)]
  Core --> Update[Signed auto-update]
```

## Dependencies & Prerequisites

- Node.js, Rust or the platform SDK, depending on the project
- Each package lists its own requirements in its README and manifest files

## Setup

```bash
# See what is available locally, then read a package's README and pinned commit
ls frontend-and-mobile/desktop-apps/vendored
cat frontend-and-mobile/desktop-apps/vendored/<package>/ATTRIBUTION.md
```

Local copies are selections. To run a full project, clone it at the commit in `ATTRIBUTION.md`.

<!-- collection:start -->
## Collected Resources

50 resources from the source collection, 14 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Android applications

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [laurent22/joplin](https://github.com/laurent22/joplin) | Joplin - the privacy-focused note taking app with sync capabilities for Windows, macOS, Linux, Android and iOS. | `AGPL-3.0` | 57.8k | - | Link only (licence) |
| [standardnotes/app](https://github.com/standardnotes/app) | Think fearlessly with end-to-end encrypted notes and files. For issues, visit https://standardnotes.com/forum or https://standardnotes.com/help. | `AGPL-3.0` | 6.8k | - | Link only (licence) |
| [AppFlowy-IO/AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | Bring projects, wikis, and teams together with AI. AppFlowy is the AI collaborative workspace where you achieve more without losing control of your data. The leading open source Notion alternative. | `AGPL-3.0` | 80.9k | - | Link only (licence) |
| [localsend/localsend](https://github.com/localsend/localsend) | An open-source cross-platform alternative to AirDrop | `Apache-2.0` | 106.1k | [`vendored/localsend`](../mobile-apps/vendored/localsend/) | **In this repo** |

### Desktop applications

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [microsoft/vscode](https://github.com/microsoft/vscode) | Visual Studio Code | `MIT` | 194.6k | [`vendored/vscode`](vendored/vscode/) | **In this repo** |
| [zed-industries/zed](https://github.com/zed-industries/zed) | Code at the speed of thought – Zed is a high-performance, multiplayer code editor from the creators of Atom and Tree-sitter. | `GPL / AGPL / Apache (mixed)` | 97.6k | - | Link only (licence) |
| [lapce/lapce](https://github.com/lapce/lapce) | Lightning-fast and Powerful Code Editor written in Rust | `Apache-2.0` | 39.3k | [`vendored/lapce`](vendored/lapce/) | **In this repo** |
| [desktop/desktop](https://github.com/desktop/desktop) | Focus on what matters instead of fighting with Git. | `MIT` | 22.3k | [`vendored/desktop`](vendored/desktop/) | **In this repo** |
| [gitbutlerapp/gitbutler](https://github.com/gitbutlerapp/gitbutler) | The GitButler version control client, backed by Git, powered by Tauri/Rust/Svelte | `FSL-1.1` | 22.1k | - | Link only (licence) |
| [beekeeper-studio/beekeeper-studio](https://github.com/beekeeper-studio/beekeeper-studio) | Modern and easy to use database GUI & SQL client for MySQL, Postgres, SQLite, SQL Server, ClickHouse, and more. Linux, MacOS, and Windows. | `GPL-3.0` | 24.0k | - | Link only (licence) |
| [dbeaver/dbeaver](https://github.com/dbeaver/dbeaver) | Free universal database tool and SQL client | `Apache-2.0` | 52.8k | [`vendored/dbeaver`](vendored/dbeaver/) | **In this repo** |
| [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | There can be more than Notion and Miro. AFFiNE(pronounced [ə‘fain]) is a next-gen knowledge base that brings planning, sorting and creating all together. Privacy first, open-source, customizable and ready to use. | `MIT` | 83.3k | [`vendored/AFFiNE`](vendored/AFFiNE/) | **In this repo** |
| [logseq/logseq](https://github.com/logseq/logseq) | A privacy-first, open-source platform for knowledge management and collaboration. Download link: http://github.com/logseq/logseq/releases. roadmap: https://logseq.io/p/NX4mc_ggEV | `AGPL-3.0` | 46.0k | - | Link only (licence) |
| [Zettlr/Zettlr](https://github.com/Zettlr/Zettlr) | Your One-Stop Publication Workbench | `GPL-3.0` | 14.1k | - | Link only (licence) |
| [marktext/marktext](https://github.com/marktext/marktext) | 📝A simple and elegant markdown editor, available for Linux, macOS and Windows. | `MIT` | 65.3k | [`vendored/marktext`](vendored/marktext/) | **In this repo** |
| [notepad-plus-plus/notepad-plus-plus](https://github.com/notepad-plus-plus/notepad-plus-plus) | Notepad++ official repository | `GPL-3.0` | 30.2k | - | Link only (licence) |
| [microsoft/PowerToys](https://github.com/microsoft/PowerToys) | Microsoft PowerToys is a collection of utilities that supercharge productivity and customization on Windows | `MIT` | 142.9k | [`vendored/PowerToys`](vendored/PowerToys/) | **In this repo** |
| [files-community/Files](https://github.com/files-community/Files) | A modern file manager that helps users organize their files and folders. | `MIT` | 47.5k | [`vendored/Files`](vendored/Files/) | **In this repo** |
| [keepassxreboot/keepassxc](https://github.com/keepassxreboot/keepassxc) | KeePassXC is a cross-platform community-driven port of the Windows application “KeePass Password Safe”. | `GPL` | 30.8k | - | Link only (licence) |
| [bitwarden/clients](https://github.com/bitwarden/clients) | Bitwarden client apps (web, browser extension, desktop, and cli). | `GPL-3.0 + Bitwarden` | 14.5k | - | Link only (licence) |
| [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk) | An open-source remote desktop application designed for self-hosting, as an alternative to TeamViewer. | `AGPL-3.0` | 137.4k | - | Link only (licence) |
| [rxhanson/Rectangle](https://github.com/rxhanson/Rectangle) | Move and resize windows on macOS with keyboard shortcuts and snap areas | `MIT` | 30.6k | [`vendored/Rectangle`](vendored/Rectangle/) | **In this repo** |
| [lwouis/alt-tab-macos](https://github.com/lwouis/alt-tab-macos) | Windows alt-tab on macOS | `GPL-3.0` | 16.7k | - | Link only (licence) |
| [signalapp/Signal-Desktop](https://github.com/signalapp/Signal-Desktop) | A private messenger for Windows, macOS, and Linux. | `AGPL-3.0` | 16.9k | - | Link only (licence) |
| [element-hq/element-desktop](https://github.com/element-hq/element-desktop) | A glossy Matrix collaboration client for desktop. | `AGPL-3.0` | 1.5k | - | Link only (licence); archived upstream |
| [obsproject/obs-studio](https://github.com/obsproject/obs-studio) | OBS Studio - Free and open source software for live streaming and screen recording | `GPL-2.0` | 81.6k | - | Link only (licence) |
| [audacity/audacity](https://github.com/audacity/audacity) | Audio Editor | `GPL-3.0` | 19.4k | - | Link only (licence) |
| [HandBrake/HandBrake](https://github.com/HandBrake/HandBrake) | HandBrake's development repository | `GPL-2.0` | 25.5k | - | Link only (licence) |
| [videolan/vlc](https://github.com/videolan/vlc) | VLC media player - plays everything, runs anywhere. Code here: https://code.videolan.org/videolan/vlc | `GPL-2.0` | 20.9k | - | Link only (licence) |
| [mpv-player/mpv](https://github.com/mpv-player/mpv) | 🎥 Command line media player | `GPL-2.0` | 38.7k | - | Link only (licence) |
| [iina/iina](https://github.com/iina/iina) | The modern video player for macOS. | `GPL-3.0` | 47.7k | - | Link only (licence) |
| [mifi/lossless-cut](https://github.com/mifi/lossless-cut) | The swiss army knife of lossless video/audio editing | `GPL-2.0` | 47.5k | - | Link only (licence) |
| [pear-devs/pear-desktop](https://github.com/pear-devs/pear-desktop) | Pear 🍐 is extension for music player | `MIT` | 34.3k | [`vendored/pear-desktop`](vendored/pear-desktop/) | **In this repo**; listed as `th-ch/youtube-music` |
| [blender/blender](https://github.com/blender/blender) | Official mirror of Blender | `GPL` | 24.2k | - | Link only (licence) |
| [inkscape/inkscape](https://github.com/inkscape/inkscape) | Project Website: https://inkscape.org - Code Repository: https://gitlab.com/inkscape/inkscape - Draw freely. 🖌 | `No licence file` | 4.2k | - | Link only (licence) |
| [GNOME/gimp](https://github.com/GNOME/gimp) | Read-only mirror of https://gitlab.gnome.org/GNOME/gimp | `GPL-3.0` | 6.7k | - | Link only (licence) |
| [KDE/krita](https://github.com/KDE/krita) | Krita is a free and open source cross-platform application that offers an end-to-end solution for creating digital art files from scratch built on the KDE and Qt frameworks. | `GPL-3.0` | 11.0k | - | Link only (licence) |
| [darktable-org/darktable](https://github.com/darktable-org/darktable) | darktable is an open source photography workflow application and raw developer | `GPL-3.0` | 13.8k | - | Link only (licence) |
| [KDE/kdenlive](https://github.com/KDE/kdenlive) | Free and open source video editor, based on MLT Framework and KDE Frameworks | `GPL-3.0` | 6.4k | - | Link only (licence) |
| [LibreOffice/core](https://github.com/LibreOffice/core) | Read-only LibreOffice core repo - no pull request (use gerrit instead https://gerrit.libreoffice.org/) - don't download zip, use https://dev-www.libreoffice.org/bundles/ instead | `GPL-3.0` | 4.8k | - | Link only (licence) |
| [ONLYOFFICE/DesktopEditors](https://github.com/ONLYOFFICE/DesktopEditors) | Open-source office suite pack that comprises all the tools you need to work with documents, spreadsheets, presentations, PDFs, and PDF forms on Windows, Linux, and macOS | `AGPL-3.0` | 6.0k | - | Link only (licence) |
| [kovidgoyal/calibre](https://github.com/kovidgoyal/calibre) | The official source code repository for the calibre ebook manager | `GPL-3.0` | 26.8k | - | Link only (licence) |
| [qbittorrent/qBittorrent](https://github.com/qbittorrent/qBittorrent) | qBittorrent BitTorrent client | `GPL` | 43.0k | - | Link only (licence) |
| [Heroic-Games-Launcher/HeroicGamesLauncher](https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher) | A games launcher for GOG, Amazon and Epic Games for Linux, Windows and macOS. | `GPL-3.0` | 13.0k | - | Link only (licence) |
| [PrismLauncher/PrismLauncher](https://github.com/PrismLauncher/PrismLauncher) | A custom launcher for Minecraft that allows you to easily manage multiple installations of Minecraft at once (Fork of MultiMC) | `GPL-3.0` | 11.5k | - | Link only (licence) |
| [microsoft/terminal](https://github.com/microsoft/terminal) | The new Windows Terminal and the original Windows console host, all in the same place! | `MIT` | 105.8k | [`vendored/terminal`](vendored/terminal/) | **In this repo** |
| [alacritty/alacritty](https://github.com/alacritty/alacritty) | A cross-platform, OpenGL terminal emulator. | `Apache-2.0` | 66.7k | [`vendored/alacritty`](vendored/alacritty/) | **In this repo** |
| [wezterm/wezterm](https://github.com/wezterm/wezterm) | A GPU-accelerated cross-platform terminal emulator and multiplexer written by @wez and implemented in Rust | `MIT` | 30.1k | [`vendored/wezterm`](vendored/wezterm/) | **In this repo**; listed as `wez/wezterm` |
| [zen-browser/desktop](https://github.com/zen-browser/desktop) | Welcome to a calmer internet | `MPL-2.0` | 46.6k | - | Link only (licence) |
| [mozilla-firefox/firefox](https://github.com/mozilla-firefox/firefox) | The official repository of Mozilla's Firefox web browser. | `MPL-2.0 (mixed)` | 14.2k | - | Link only (licence) |
<!-- collection:end -->

---
[← Back to Master Index](../../README.md) · [Department index](../README.md) · [Machine Catalog](../../CATALOG.json)
