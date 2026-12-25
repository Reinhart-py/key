# Mobile Apps, PWA, File Uploads & Object Storage

> **Domain**: Frontend & Mobile · **Path**: `frontend-and-mobile/mobile-apps/` · **Tags**: `mobile`, `react-native`, `expo`, `flutter`, `capacitor`, `pwa`, `workbox`, `uppy`, `seaweedfs`

Cross-platform mobile (Expo/React Native, Flutter, Ionic/Capacitor), PWA offline caching (Workbox), file uploaders (Uppy, FilePond), and S3 object storage.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`configs/docker-compose.seaweedfs.yml`](./configs/docker-compose.seaweedfs.yml) - SeaweedFS S3-compatible object storage Compose config (`Apache-2.0`)
- [`examples/pwa-service-worker.js`](./examples/pwa-service-worker.js) - Workbox runtime caching service worker blueprint

## When to Use What

| Need | Recommended Choice | License |
| :--- | :--- | :--- |
| **Cross-Platform JS Mobile** | `React Native` + `Expo` | MIT |
| **Single-Codebase Compiled Mobile** | `Flutter` | BSD-3-Clause |
| **Web-to-Mobile Wrapper / PWA** | `Capacitor` / `Workbox` + `PWABuilder` | MIT |
| **Chunked / Resumable Uploads** | `Uppy` / `FilePond` | MIT |
| **Self-Hosted S3 Object Storage** | `SeaweedFS` (Apache-2.0) or `MinIO` (AGPL-3.0) | Apache-2.0 / AGPL-3.0 |

## How It Works (Architecture)

```mermaid
sequenceDiagram
  participant Client as Mobile / Web (Uppy)
  participant API as Backend API
  participant S3 as SeaweedFS / S3
  Client->>API: Request presigned upload URL
  API-->>Client: Signed PUT URL
  Client->>S3: Direct multipart/tus upload
```

## Dependencies & Prerequisites

- Docker (for SeaweedFS)
- Node.js 20+ (Expo/Workbox/Uppy) or Flutter SDK

## Setup & Quickstart

```bash
# Boot S3-compatible SeaweedFS object storage locally
docker compose -f frontend-and-mobile/mobile-apps/configs/docker-compose.seaweedfs.yml up -d
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [facebook/react-native](https://github.com/react/react-native) | `MIT` | C++ | 127.2k | A framework for building native applications using React |
| [expo/expo](https://github.com/expo/expo) | `MIT` | TypeScript | 54.2k | An open-source framework for making universal native apps with React. Expo runs on Android, iOS, and t... |
| [flutter/flutter](https://github.com/flutter/flutter) | `BSD-3-Clause` | Dart | 181.8k | Flutter makes it easy and fast to build beautiful apps for mobile and beyond |
| [ionic-team/ionic-framework](https://github.com/ionic-team/ionic-framework) | `MIT` | TypeScript | 52.8k | A powerful cross-platform UI toolkit for building native-quality iOS, Android, and Progressive Web App... |
| [ionic-team/capacitor](https://github.com/ionic-team/capacitor) | `MIT` | TypeScript | 17.3k | Build cross-platform Native Progressive Web Apps for iOS, Android, and the Web ⚡️ |
| [GoogleChrome/workbox](https://github.com/GoogleChrome/workbox) | `MIT` | JavaScript | 13.1k | 📦 Workbox: JavaScript libraries for Progressive Web Apps |
| [pwa-builder/PWABuilder](https://github.com/pwa-builder/PWABuilder) | `MIT` | TypeScript | 3.9k | Package your web apps for the app store: iOS App Store, Google Play, Microsoft Store, Mac Store |
| [transloadit/uppy](https://github.com/transloadit/uppy) | `MIT` | TypeScript | 31.1k | The next open source file uploader for web browsers :dog: |
| [pqina/filepond](https://github.com/pqina/filepond) | `MIT` | TypeScript | 16.4k | 🌊 A flexible and fun JavaScript file upload library |
| [dropzone/dropzone](https://github.com/enyo/dropzone) | `MIT` | JavaScript | 18.4k | Dropzone is an easy to use drag'n'drop library. It supports image previews and shows nice progress bars. |
| [minio/minio](https://github.com/minio/minio) | `AGPL-3.0` | Go | 61.2k | MinIO is a high-performance, S3 compatible object store, open sourced under GNU AGPLv3 license. |
| [seaweedfs/seaweedfs](https://github.com/seaweedfs/seaweedfs) | `Apache-2.0` | Go | 36.7k | SeaweedFS is a distributed storage system for object storage (S3), file systems, Iceberg table buckets... |
| [ceph/ceph](https://github.com/ceph/ceph) | `LGPL-2.1 / LGPL-3.0` | C++ | 17.3k | Ceph is a distributed object, block, and file storage platform |
| [nextcloud/server](https://github.com/nextcloud/server) | `AGPL-3.0` | PHP | 38.0k | ☁️ Nextcloud server, a safe home for all your data |
| [owncloud/core](https://github.com/owncloud/core) | `AGPL-3.0` | PHP | 8.9k | :cloud: ownCloud web server core (Files, DAV, etc.) |
<!-- collection:start -->
## Collected Resources

50 resources from the source collection, 7 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Android applications

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [signalapp/Signal-Android](https://github.com/signalapp/Signal-Android) | A private messenger for Android. | `AGPL-3.0` | 29.9k | - | Link only (licence) |
| [thunderbird/thunderbird-android](https://github.com/thunderbird/thunderbird-android) | Thunderbird for Android – Open Source Email App for Android (fka K-9 Mail) | `Apache-2.0` | 14.5k | [`vendored/thunderbird-android`](vendored/thunderbird-android/) | **In this repo** |
| [element-hq/element-android](https://github.com/element-hq/element-android) | A Matrix collaboration client for Android. | `AGPL-3.0` | 3.7k | - | Link only (licence) |
| [iNPUTmice/Conversations](https://codeberg.org/iNPUTmice/Conversations) | Conversations is an open source XMPP/Jabber client for Android | `GPL-3.0` | 404 | - | Link only (licence) |
| [briar/briar](https://github.com/briar/briar) | Mirror of https://code.briarproject.org/briar/briar | `GPL-3.0` | 737 | - | Link only (licence) |
| [simplex-chat/simplex-chat](https://github.com/simplex-chat/simplex-chat) | SimpleX - the first messaging network operating without user identifiers of any kind - 100% private by design! iOS, Android and desktop apps 📱! | `AGPL-3.0` | 19.9k | - | Link only (licence) |
| [tuskyapp/Tusky](https://github.com/tuskyapp/Tusky) | An Android client for the microblogging server Mastodon | `GPL-3.0` | 2.6k | - | Link only (licence); archived upstream |
| [LemmyNet/jerboa](https://github.com/LemmyNet/jerboa) | A native Android app for Lemmy | `AGPL-3.0` | 1.3k | - | Link only (licence) |
| [TeamNewPipe/NewPipe](https://github.com/TeamNewPipe/NewPipe) | A libre lightweight streaming front-end for Android. | `GPL-3.0` | 41.6k | - | Link only (licence) |
| [libre-tube/LibreTube](https://github.com/libre-tube/LibreTube) | An alternative frontend for YouTube, for Android. | `GPL-3.0` | 13.2k | - | Link only (licence) |
| [AntennaPod/AntennaPod](https://github.com/AntennaPod/AntennaPod) | A podcast manager for Android | `GPL-3.0` | 8.5k | - | Link only (licence) |
| [KotatsuApp/Kotatsu](https://github.com/KotatsuApp/Kotatsu) | Manga reader for Android | `GPL-3.0` | 9.0k | - | Link only (licence); archived upstream |
| [mihonapp/mihon](https://github.com/mihonapp/mihon) | Free and open source manga reader for Android | `Apache-2.0` | 26.5k | [`vendored/mihon`](vendored/mihon/) | **In this repo** |
| [ankidroid/Anki-Android](https://github.com/ankidroid/Anki-Android) | AnkiDroid: Anki flashcards on Android. Your secret trick to achieve superhuman information retention. | `GPL-3.0` | 12.5k | - | Link only (licence) |
| [laurent22/joplin](https://github.com/laurent22/joplin) | Joplin - the privacy-focused note taking app with sync capabilities for Windows, macOS, Linux, Android and iOS. | `AGPL-3.0` | 57.8k | - | Link only (licence) |
| [streetwriters/notesnook](https://github.com/streetwriters/notesnook) | A fully open source & end-to-end encrypted note taking alternative to Evernote. | `GPL-3.0` | 15.1k | - | Link only (licence) |
| [standardnotes/app](https://github.com/standardnotes/app) | Think fearlessly with end-to-end encrypted notes and files. For issues, visit https://standardnotes.com/forum or https://standardnotes.com/help. | `AGPL-3.0` | 6.8k | - | Link only (licence) |
| [AppFlowy-IO/AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | Bring projects, wikis, and teams together with AI. AppFlowy is the AI collaborative workspace where you achieve more without losing control of your data. The leading open source Notion alternative. | `AGPL-3.0` | 80.9k | - | Link only (licence) |
| [tasks/tasks](https://github.com/tasks/tasks) | Bringing Astrid Tasks back from the dead | `GPL-3.0` | 5.9k | - | Link only (licence) |
| [iSoron/uhabits](https://github.com/iSoron/uhabits) | Loop Habit Tracker, a mobile app for creating and maintaining long-term positive habits | `GPL-3.0` | 10.6k | - | Link only (licence) |
| [Etar-Group/Etar-Calendar](https://github.com/Etar-Group/Etar-Calendar) | Android open source calendar | `GPL-3.0` | 2.6k | - | Link only (licence) |
| [FossifyOrg/Calendar](https://github.com/FossifyOrg/Calendar) | A simple calendar with events, customizable widgets and no ads. | `GPL-3.0` | 2.3k | - | Link only (licence) |
| [deckerst/aves](https://github.com/deckerst/aves) | Aves is a gallery and metadata explorer app, built for Android with Flutter. | `BSD-3-Clause` | 5.7k | [`vendored/aves`](vendored/aves/) | **In this repo** |
| [FossifyOrg/Gallery](https://github.com/FossifyOrg/Gallery) | Browse your memories without any interruptions with this photo and video gallery | `GPL-3.0` | 4.1k | - | Link only (licence) |
| [zhanghai/MaterialFiles](https://github.com/zhanghai/MaterialFiles) | Material Design file manager for Android | `GPL-3.0` | 9.9k | - | Link only (licence) |
| [TeamAmaze/AmazeFileManager](https://github.com/TeamAmaze/AmazeFileManager) | Material design file manager for Android | `GPL-3.0` | 6.5k | - | Link only (licence) |
| [nextcloud/android](https://github.com/nextcloud/android) | 📱 Nextcloud Android app | `GPL-2.0` | 5.8k | - | Link only (licence) |
| [immich-app/immich](https://github.com/immich-app/immich) | High performance self-hosted photo and video management solution. | `AGPL-3.0` | 123.9k | - | Link only (licence) |
| [ente/ente](https://github.com/ente/ente) | 💚 End-to-end encrypted cloud for everything. | `AGPL-3.0` | 31.3k | - | Link only (licence); listed as `ente-io/ente` |
| [bitwarden/android](https://github.com/bitwarden/android) | Bitwarden mobile apps (Password Manager and Authenticator) for Android. | `GPL-3.0` | 9.8k | - | Link only (licence) |
| [Kunzisoft/KeePassDX](https://github.com/Kunzisoft/KeePassDX) | Lightweight vault and password manager for Android, KeePassDX allows editing encrypted data in a single file in KeePass format and fill in the forms in a secure way. | `GPL-3.0` | 8.0k | - | Link only (licence) |
| [beemdevelopment/Aegis](https://github.com/beemdevelopment/Aegis) | A free, secure and open source app for Android to manage your 2-step verification tokens. | `GPL-3.0` | 13.9k | - | Link only (licence) |
| [open-keychain/open-keychain](https://github.com/open-keychain/open-keychain) | OpenKeychain is an OpenPGP implementation for Android. | `GPL-3.0` | 2.6k | - | Link only (licence) |
| [M66B/NetGuard](https://github.com/M66B/NetGuard) | A simple way to block access to the internet per app | `GPL-3.0` | 4.1k | - | Link only (licence) |
| [AdAway/AdAway](https://github.com/AdAway/AdAway) | AdAway is a free and open source ad blocker for Android. | `GPL-3.0` | 9.8k | - | Link only (licence) |
| [localsend/localsend](https://github.com/localsend/localsend) | An open-source cross-platform alternative to AirDrop | `Apache-2.0` | 106.1k | [`vendored/localsend`](vendored/localsend/) | **In this repo** |
| [ImranR98/Obtainium](https://github.com/ImranR98/Obtainium) | Get Android app updates straight from the source. | `GPL-3.0` | 23.0k | - | Link only (licence) |
| [Droid-ify/client](https://github.com/Droid-ify/client) | Clutterfree F-Droid client, [mirror] https://codeberg.org/droidify/client | `GPL-3.0` | 8.0k | - | Link only (licence) |
| [f-droid/fdroidclient](https://github.com/f-droid/fdroidclient) | Android client application. | `GPL-3.0` | 3.4k | - | Link only (licence) |
| [termux/termux-app](https://github.com/termux/termux-app) | Termux - a terminal emulator application for Android OS extendible by variety of packages. | `GPL-3.0` | 67.8k | - | Link only (licence) |
| [HeliBorg/HeliBoard](https://github.com/HeliBorg/HeliBoard) | Customizable and privacy-conscious open-source keyboard | `GPL-3.0` | 6.9k | - | Link only (licence) |
| [florisboard/florisboard](https://github.com/florisboard/florisboard) | An open-source keyboard for Android which respects your privacy. Currently in beta. | `Apache-2.0` | 8.9k | [`vendored/florisboard`](vendored/florisboard/) | **In this repo** |
| [Neamar/KISS](https://github.com/Neamar/KISS) | Lightning fast, open-source, &lt; 1Mb Android launcher | `GPL-3.0` | 3.6k | - | Link only (licence) |
| [LawnchairLauncher/lawnchair](https://github.com/LawnchairLauncher/lawnchair) | No clever tagline needed. | `Apache-2.0 / GPL-3.0 (mixed)` | 14.3k | - | Link only (licence) |
| [videolan/vlc-android](https://github.com/videolan/vlc-android) | VLC for Android, Android TV and ChromeOS | `GPL-2.0` | 4.2k | - | Link only (licence) |
| [mpv-android/mpv-android](https://github.com/mpv-android/mpv-android) | Video player for Android based on libmpv ↦ #mpv-android @ irc.libera.chat | `MIT` | 3.8k | [`vendored/mpv-android`](vendored/mpv-android/) | **In this repo** |
| [OxygenCobalt/Auxio](https://github.com/OxygenCobalt/Auxio) | A simple, rational music player for android | `GPL-3.0` | 4.6k | - | Link only (licence) |
| [z-huang/InnerTune](https://github.com/z-huang/InnerTune) | A Material 3 YouTube Music client for Android | `GPL-3.0` | 6.2k | - | Link only (licence) |
| [organicmaps/organicmaps](https://github.com/organicmaps/organicmaps) | 🍃 Organic Maps is a free Android & iOS offline maps app for more than 12M travelers, tourists, hikers, and cyclists. It uses crowd-sourced OpenStreetMap data and is developed with love by the community. No ads, no tracking, no ... | `Apache-2.0` | 16.4k | [`vendored/organicmaps`](vendored/organicmaps/) | **In this repo** |
| [Freeyourgadget/Gadgetbridge](https://github.com/Freeyourgadget/Gadgetbridge) | We are on codeberg.org now! https://codeberg.org/Freeyourgadget/Gadgetbridge - Gadgetbridge - A free and cloudless replacement for your gadget vendors' closed source Android applications. Supports Pebble, Mi Band, Liveview, HPlus ... | `AGPL-3.0` | 4.6k | - | Link only (licence); archived upstream |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
