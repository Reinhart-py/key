# Mobile Apps, PWA, File Uploads & Object Storage

> **Domain**: Frontend & Mobile · **Path**: `frontend-and-mobile/mobile-apps/` · **Tags**: `mobile`, `react-native`, `expo`, `flutter`, `capacitor`, `pwa`, `workbox`, `uppy`, `seaweedfs`

Cross-platform mobile (Expo/React Native, Flutter, Ionic/Capacitor), PWA offline caching (Workbox), file uploaders (Uppy, FilePond), and S3 object storage.

## What This Category Contains

- [`configs/docker-compose.seaweedfs.yml`](./configs/docker-compose.seaweedfs.yml) — SeaweedFS S3-compatible object storage Compose config (`Apache-2.0`)
- [`examples/pwa-service-worker.js`](./examples/pwa-service-worker.js) — Workbox runtime caching service worker blueprint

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

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
