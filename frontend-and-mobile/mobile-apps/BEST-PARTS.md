# Best Parts: Mobile Apps, PWA, File Uploads & Object Storage

What to reuse from each project, found by reading its code. 48 projects: 4 reuse as is, 8 adapt, 36 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Make a web app work offline and send failed requests later | **GoogleChrome/workbox** [`packages/workbox-background-sync/src/Queue.ts:78`](../../frontend-and-mobile/mobile-apps/vendored/workbox/packages/workbox-background-sync/src/Queue.ts#L78) | MIT and installable per package; the queue covers browsers with and without Background Sync. | Precaching only: PrecacheStrategy in the same project. |
| Upload large files or whole folders from a browser | **dropzone/dropzone** [`packages/dropzone/src/dropzone.ts:1335`](../../frontend-and-mobile/mobile-apps/vendored/dropzone/packages/dropzone/src/dropzone.ts#L1335) | MIT, no runtime dependencies, and already has chunks, parallel sending, retries and folder reading. | If uploads must continue after the app restarts, study the saved part states in ente/ente (AGPL, reference only). |
| Send files between devices on the same network | **localsend/localsend** [`packages/core/src/discovery/mod.rs:349`](../../frontend-and-mobile/mobile-apps/vendored/localsend/packages/core/src/discovery/mod.rs#L349) | Apache-2.0 Rust core with discovery, pinned certificates and streamed saving as separate modules. | For chat over Bluetooth or Tor read briar/briar (GPL, reference only). |
| Search a list and tolerate typing mistakes | **organicmaps/organicmaps** [`libs/base/levenshtein_dfa.cpp:280`](../../frontend-and-mobile/mobile-apps/vendored/organicmaps/libs/base/levenshtein_dfa.cpp#L280) | Handles wrong, missing and swapped letters at low cost per word, under Apache-2.0. | For short lists where the user types only some letters in order, follow the scoring idea in Neamar/KISS (GPL, reference only). |
| Keep Android location updates working when Google location fails | **organicmaps/organicmaps** [`android/sdk/src/main/java/app/organicmaps/sdk/location/LocationHelper.java:37`](../../frontend-and-mobile/mobile-apps/vendored/organicmaps/android/sdk/src/main/java/app/organicmaps/sdk/location/LocationHelper.java#L37) | Only project here with time limits and automatic change of location source. | With no need for a fallback, call the platform location API directly. |
| Add swipe typing to a keyboard | **florisboard/florisboard** [`app/src/main/kotlin/dev/patrickgold/florisboard/ime/text/gestures/StatisticalGlideTypingClassifier.kt:45`](../../frontend-and-mobile/mobile-apps/vendored/florisboard/app/src/main/kotlin/dev/patrickgold/florisboard/ime/text/gestures/StatisticalGlideTypingClassifier.kt#L45) | Complete recogniser in one Kotlin file under Apache-2.0, with the gesture detector beside it. | For general touch gestures in Flutter use the gesture arena in flutter/flutter. |
| Accept signed S3 requests in your own server | **seaweedfs/seaweedfs** [`weed/s3api/auth_signature_v4.go:259`](../../data-and-backend/databases/vendored/seaweedfs/weed/s3api/auth_signature_v4.go#L259) | Apache-2.0 and strict about unsigned headers, link age and bucket mismatch; the streaming reader is next to it. | If you only need storage, run seaweedfs, or minio/minio (AGPL) as a separate service. |
| Show a very long list in a mobile app | **facebook/react-native** [`packages/virtualized-lists/Lists/VirtualizeUtils.js:96`](../../frontend-and-mobile/mobile-apps/vendored/react-native/packages/virtualized-lists/Lists/VirtualizeUtils.js#L96) | MIT list code that limits work per batch and handles rows of unknown height. | In a Flutter app use the list widgets of the SDK (flutter/flutter). |

## Every project

### dropzone/dropzone

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/mobile-apps/vendored/dropzone/) · [upstream](https://github.com/enyo/dropzone)

Browser upload widget in TypeScript over XMLHttpRequest, with previews, a queue, chunked uploads and client-side image resizing. It has no runtime dependencies.

- **Upload queue with chunks**: [`packages/dropzone/src/dropzone.ts:1335`](../../frontend-and-mobile/mobile-apps/vendored/dropzone/packages/dropzone/src/dropzone.ts#L1335) `uploadFiles`. Slices the transformed file, runs one or several chunks at a time, retries a failed chunk up to a limit, frees finished chunk data, and calls chunksUploaded before marking the file done so the server can join the parts.
- **Dropped folder reader**: [`packages/dropzone/src/dropzone.ts:799`](../../frontend-and-mobile/mobile-apps/vendored/dropzone/packages/dropzone/src/dropzone.ts#L799) `_addFilesFromDirectory`. Calls readEntries until it returns nothing, since browsers deliver folders in batches, walks subfolders, keeps the full path, and still resolves when a file cannot be read.
- Use it to: drag and drop file upload; upload large file in chunks from browser; upload dropped folder; resize image before upload
- Copy with it: `packages/dropzone/src`
- Change: Install the dropzone package. Set chunking, forceChunking, retryChunks and parallelChunkUploads, and write the server side that joins chunks. Validate type and size again on the server.
- Watch out: Chunk retries are immediate, with no delay, and also repeat on permanent errors such as 403. Nothing is saved between page loads, so an interrupted upload cannot resume after a refresh. A 2xx reply with broken JSON still counts as success.

### facebook/react-native

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/mobile-apps/vendored/react-native/) · [upstream](https://github.com/react/react-native)

Framework for native apps in React. Its list code tracks measured row sizes and works out which rows to mount around the visible area.

- **Render window calculation**: [`packages/virtualized-lists/Lists/VirtualizeUtils.js:96`](../../frontend-and-mobile/mobile-apps/vendored/react-native/packages/virtualized-lists/Lists/VirtualizeUtils.js#L96) `computeWindowedRenderLimits`. Grows the window from the visible rows outward, limits new rows per batch, fills in the scroll direction first, and handles the list shrinking below the current scroll position.
- **Measured and estimated row sizes**: [`packages/virtualized-lists/Lists/ListMetricsAggregator.js:59`](../../frontend-and-mobile/mobile-apps/vendored/react-native/packages/virtualized-lists/Lists/ListMetricsAggregator.js#L59) `ListMetricsAggregator`. Estimates unmeasured rows from the last measured row plus the running average, converts offsets for right-to-left horizontal lists, and resets when the orientation changes.
- Use it to: virtualized list for long feeds; build native app with React; estimate row heights while scrolling; decide which list rows to render
- Copy with it: `packages/virtualized-lists`
- Needs: react; react-native
- Change: Use it as the framework, or install @react-native/virtualized-lists. The two files are Flow-typed; strip the types and the feature flag check to use the maths elsewhere.
- Watch out: The average keeps the sizes of rows that were later removed, because metrics are only cleared on an orientation change. Window growth is one row per loop step, so a huge window costs time. An impossible window throws an error.

### flutter/flutter

**Reuse as is** · `BSD-3-Clause` · [local copy](../../frontend-and-mobile/mobile-apps/vendored/flutter/) · [upstream](https://github.com/flutter/flutter)

Cross-platform UI framework in Dart. The parts read decide which gesture wins a touch, compute fling speed, and drive a keyboard-usable autocomplete.

- **Gesture conflict resolution**: [`packages/flutter/lib/src/gestures/arena.dart:117`](../../frontend-and-mobile/mobile-apps/vendored/flutter/packages/flutter/lib/src/gestures/arena.dart#L117) `GestureArenaManager`. One arena per pointer: recognisers may accept early, reject, or hold the decision (double tap), the last one left wins, and a sweep on pointer up picks the first.
- **Fling velocity estimate**: [`packages/flutter/lib/src/gestures/velocity_tracker.dart:138`](../../frontend-and-mobile/mobile-apps/vendored/flutter/packages/flutter/lib/src/gestures/velocity_tracker.dart#L138) `VelocityTracker`. Fits a quadratic by least squares over the last 100 ms, ends the sample at a 40 ms pause so a stop before release gives zero, and has separate variants for iOS scrolling.
- **Headless autocomplete**: [`packages/flutter/lib/src/widgets/autocomplete.dart:171`](../../frontend-and-mobile/mobile-apps/vendored/flutter/packages/flutter/lib/src/widgets/autocomplete.dart#L171) `RawAutocomplete`. Covers arrow, page and first/last keys with Apple and non-Apple shortcuts, dismiss, focus tracking and an overlay, while you supply the field and the option list.
- Use it to: build iOS and Android app from one codebase; accessible autocomplete in Flutter; estimate fling velocity from touch points; resolve competing gestures
- Needs: Flutter SDK
- Change: Import from the SDK; do not copy. Use RawAutocomplete when the Material version does not fit your design.
- Watch out: The arena and velocity code rely on GestureBinding and debug helpers, so they do not run outside Flutter. With fewer than three samples the fling velocity is reported as zero.

### GoogleChrome/workbox

**Reuse as is** · `MIT` · [local copy](../../frontend-and-mobile/mobile-apps/vendored/workbox/) · [upstream](https://github.com/GoogleChrome/workbox)

Service worker libraries for caching and offline use. Strategies, precaching, expiry and a request queue stored in IndexedDB are separate packages.

- **Offline request queue**: [`packages/workbox-background-sync/src/Queue.ts:78`](../../frontend-and-mobile/mobile-apps/vendored/workbox/packages/workbox-background-sync/src/Queue.ts#L78) `Queue`. Stores requests in IndexedDB, drops entries past the retention time, puts a failed request back at the front to keep order, re-registers if requests arrive during a replay, and replays at start-up where Background Sync is missing.
- **Precache with integrity repair**: [`packages/workbox-precaching/src/PrecacheStrategy.ts:36`](../../frontend-and-mobile/mobile-apps/vendored/workbox/packages/workbox-precaching/src/PrecacheStrategy.ts#L36) `PrecacheStrategy`. Fails the install if any file does not cache, and when a file was evicted later it refetches it and restores the cache only when an integrity hash protects it.
- **Network first with timeout**: [`packages/workbox-strategies/src/NetworkFirst.ts:39`](../../frontend-and-mobile/mobile-apps/vendored/workbox/packages/workbox-strategies/src/NetworkFirst.ts#L39) `NetworkFirst`. Serves the cache after the timeout but lets the network response finish and update the cache; if the cache was empty it waits for the network anyway.
- Use it to: make web app work offline; queue failed requests until online; network first with cache fallback; precache build files in service worker
- Needs: workbox-core; idb
- Change: Install the packages you need. Pass your own onSync when a server error should count as a failure.
- Watch out: The default replay only treats a rejected fetch as failure: a 500 answer counts as sent and the request is lost. Each request is removed from the store before it is sent, so a worker killed mid-request loses it. CacheExpiration clears its running flag without a finally, so one storage error stops later clean-ups in that worker lifetime.

### deckerst/aves

**Adapt** · `BSD-3-Clause` · [local copy](../../frontend-and-mobile/mobile-apps/vendored/aves/) · [upstream](https://github.com/deckerst/aves)

Flutter photo gallery for Android. Dart code queues platform calls by priority and edits XMP packets; Kotlin code (not in the local copy) reads image metadata.

- **Priority queue for slow platform calls**: [`lib/services/common/service_policy.dart:12`](../../frontend-and-mobile/mobile-apps/vendored/aves/lib/services/common/service_policy.dart#L12) `ServicePolicy`. Runs at most max(4, CPU count) calls at once, lowest priority number first, and lets a queued call be cancelled or paused and later resumed with the same future. That is what keeps thumbnails responsive while scrolling fast.
- **XMP packet editor**: [`lib/utils/xmp_utils.dart:6`](../../frontend-and-mobile/mobile-apps/vendored/aves/lib/utils/xmp_utils.dart#L6) `XMP`. edit creates the xmpmeta, RDF and Description nodes when missing, removes a property whether it was stored as attribute or element, supports update-only-if-present, stamps modify dates, and returns null when nothing meaningful is left.
- **Text diff, match and patch**: [`lib/utils/diff_match.dart:36`](../../frontend-and-mobile/mobile-apps/vendored/aves/lib/utils/diff_match.dart#L36) `Diff`. Local Dart adaptation of the Google diff-match-patch library, in one 1,480-line file with its Apache notice kept.
- Use it to: prioritised async task queue in Flutter; pause off-screen thumbnail loading; edit XMP metadata in Dart; diff two texts in Dart
- Copy with it: `lib/services/common/service_policy.dart`
- Needs: flutter; collection; xml (XMP editor)
- Change: In ServicePolicy replace device.availableProcessors with Platform.numberOfProcessors and use your own priority constants. For XMP bring the namespace, element and enum definitions it imports. Keep the Apache-2.0 notice on diff_match.dart.
- Watch out: If a key is queued twice at the same priority, the second task overwrites the first in the map and the first future never completes. The default key is the closure hashCode, so pass an explicit key. Running calls cannot be cancelled, only queued ones. The source uses very new Dart syntax (primary constructors, `new` named constructors), so older SDKs will not parse it. The local copy has utilities and themes but not the media services, viewer or Android metadata code.

### florisboard/florisboard

**Adapt** · `Apache-2.0` · [local copy](../../frontend-and-mobile/mobile-apps/vendored/florisboard/) · [upstream](https://github.com/florisboard/florisboard)

Android keyboard in Kotlin and Compose. Swipe typing compares the drawn path with the ideal path of dictionary words, by shape and by position, weighted by word frequency.

- **Swipe typing recogniser**: [`app/src/main/kotlin/dev/patrickgold/florisboard/ime/text/gestures/StatisticalGlideTypingClassifier.kt:45`](../../frontend-and-mobile/mobile-apps/vendored/florisboard/app/src/main/kotlin/dev/patrickgold/florisboard/ime/text/gestures/StatisticalGlideTypingClassifier.kt#L45) `StatisticalGlideTypingClassifier`. Narrows the dictionary by the two nearest start and end keys and by path length before the costly comparison, resamples both paths to 200 points, handles accents by their base letter, and adds a looped path for double letters.
- **Glide versus tap detector**: [`app/src/main/kotlin/dev/patrickgold/florisboard/ime/text/gestures/GlideTypingGesture.kt:31`](../../frontend-and-mobile/mobile-apps/vendored/florisboard/app/src/main/kotlin/dev/patrickgold/florisboard/ime/text/gestures/GlideTypingGesture.kt#L31) `GlideTypingGesture`. Decides within 500 ms from distance and speed, reads the batched historical touch points Android delivers, excludes delete, shift and space keys, and replays earlier points once it is sure.
- Use it to: swipe typing word recognition; detect glide gesture on Android keyboard; build custom Android keyboard
- Copy with it: `app/src/main/kotlin/dev/patrickgold/florisboard/ime/text/gestures/GlideTypingClassifier.kt`; `app/src/main/kotlin/dev/patrickgold/florisboard/ime/text/gestures/GlideTypingManager.kt`
- Needs: Android SDK; androidx.collection; a word list with frequencies
- Change: Swap TextKey for a small key class with a code and bounds, and pass in a word list and frequency function instead of nlpManager. Tune the shape and location constants for your layout.
- Watch out: Constants are fixed numbers in the code. A drawn path keeps at most 500 points; later ones are dropped silently. The ideal length is cached per word, so for double letters the looped path reuses the plain length. Recognition runs over every remaining word on each uncached call. The local copy has the settings and extension screens and shared libraries, not the keyboard, input or gesture code.

### localsend/localsend

**Adapt** · `Apache-2.0` · [local copy](../../frontend-and-mobile/mobile-apps/vendored/localsend/) · [upstream](https://github.com/localsend/localsend)

Local file transfer app: a Flutter interface over a Rust core. The core finds peers by multicast with an HTTP scan as fallback, talks HTTPS with self-signed certificates pinned by fingerprint, and streams uploads to disk.

- **LAN device discovery**: [`packages/core/src/discovery/mod.rs:349`](../../frontend-and-mobile/mobile-apps/vendored/localsend/packages/core/src/discovery/mod.rs#L349) `discover_staged`. Announces by multicast while probing previously known addresses, waits a grace period, and scans the /24 only if nobody was confirmed. Probing takes the identity from the TLS certificate, not from what the peer claims, and only one scan per interface runs at a time.
- **Fingerprint-pinned TLS for self-signed peers**: [`packages/core/src/http/client/server_cert_verifier.rs:66`](../../frontend-and-mobile/mobile-apps/vendored/localsend/packages/core/src/http/client/server_cert_verifier.rs#L66) `PinnedServerCertVerifier`. Replaces CA and host name checks with certificate validity, self-signature and SHA-256 fingerprint, but still delegates the handshake signature check, which naive "accept any certificate" verifiers skip.
- **Upload stream to file**: [`packages/core/src/http/server/common/save.rs:106`](../../frontend-and-mobile/mobile-apps/vendored/localsend/packages/core/src/http/server/common/save.rs#L106) `save_req_to_target`. Hashes while writing through a bounded channel so a slow disk slows the sender, accepts a path, a consumer stream or an Android file descriptor, and separates aborted uploads from checksum mismatch.
- **Self-signed certificate helper**: [`packages/core/src/crypto/cert.rs:32`](https://github.com/localsend/localsend/blob/c9c3e3fc01fbf96a835838b067a30f51787344bc/packages/core/src/crypto/cert.rs#L32) (upstream) `generate_self_signed`. Creates an RSA-2048 key and certificate and the upper-case hex fingerprint that peers compare.
- Use it to: find devices on local network; send files between phones over Wi-Fi; pin self-signed TLS certificate in Rust; stream upload to disk with checksum
- Copy with it: `packages/core/src/crypto`; `packages/core/src/http`; `packages/core/src/multicast`; `packages/core/src/discovery`
- Needs: Rust: tokio, hyper, rustls, rcgen, rsa, x509-parser, sha2, futures-util
- Change: Depend on packages/core as a crate rather than copying single files; the modules use each other. Change certificate common name, port and multicast group for your own product. Keep the LocalSend DTOs only if you want protocol compatibility.
- Watch out: The subnet scan always assumes a /24. Discovery probes use an unpinned client, so a first contact is trusted on first use, and over plain HTTP the fingerprint is just what the peer says. The local copy holds Flutter pages and server/src/main.rs, whose config, controller and util modules are absent, so that server cannot build from it.

### mihonapp/mihon

**Adapt** · `Apache-2.0` · [local copy](../../frontend-and-mobile/mobile-apps/vendored/mihon/) · [upstream](https://github.com/mihonapp/mihon)

Manga reader for Android. Reusable pieces include a small version-migration runner, a fair OkHttp rate limiter, a per-source download queue, and archive and EPUB readers built on libarchive.

- **OkHttp rate limiter**: [`core/common/src/main/kotlin/eu/kanade/tachiyomi/network/interceptor/RateLimitInterceptor.kt:58`](../../frontend-and-mobile/mobile-apps/vendored/mihon/core/common/src/main/kotlin/eu/kanade/tachiyomi/network/interceptor/RateLimitInterceptor.kt#L58) `RateLimitInterceptor`. Sliding window limit with a fair lock so requests go in order; responses served from cache give their slot back, cancelled calls leave the queue, and it uses the monotonic clock. Can be limited to one host.
- **Resumable parallel downloader**: [`app/src/main/java/eu/kanade/tachiyomi/data/download/Downloader.kt:80`](../../frontend-and-mobile/mobile-apps/vendored/mihon/app/src/main/java/eu/kanade/tachiyomi/data/download/Downloader.kt#L80) `Downloader`. One active chapter per source with shared page slots, continues partial .tmp files by byte range (append only on HTTP 206, restart on 416), backs off 2/4/8 seconds, checks free space, and works in a temporary folder that is renamed only when every page is present.
- **App upgrade migration runner**: [`app/src/main/java/mihon/core/migration/Migrator.kt:9`](../../frontend-and-mobile/mobile-apps/vendored/mihon/app/src/main/java/mihon/core/migration/Migrator.kt#L9) `Migrator`. Runs only the migrations between the old and new version in order, one after another, keeps going if one fails, supports 'always' migrations, first install and dry runs, and lets the UI wait for the end.
- **EPUB image order reader**: [`core/archive/src/main/kotlin/mihon/core/archive/EpubReader.kt:13`](../../frontend-and-mobile/mobile-apps/vendored/mihon/core/archive/src/main/kotlin/mihon/core/archive/EpubReader.kt#L13) `EpubReader`. Follows container.xml, manifest and spine to list images in reading order, including SVG image tags, and copes with archives made with backslash paths.
- Use it to: run app upgrade migrations on Android; rate limit OkHttp requests; resumable image downloads on Android; read images from an EPUB; write a CBZ or ZIP file on Android
- Copy with it: `app/src/main/java/mihon/core/migration`; `core/archive/src/main/kotlin/mihon/core/archive`
- Needs: okhttp; kotlinx-coroutines; libarchive Android bindings; jsoup; com.hippo.unifile
- Change: The rate limiter and the migration folder lift out almost alone: replace logcat calls and the Android clock. The downloader needs its provider, cache, notifier and source types replaced. For EpubReader pass any reader that opens entries by name.
- Watch out: Local copy holds mostly screens; the downloader, rate limiter, extension loader, sync and backup code are not in it. Migrator is a global object, and a failed migration is only logged, never retried. The rate limiter blocks the calling thread while waiting. EpubReader throws if a spine page is missing from the archive and does not URL-decode paths.

### mpv-android/mpv-android

**Adapt** · `MIT` · [local copy](../../frontend-and-mobile/mobile-apps/vendored/mpv-android/) · [upstream](https://github.com/mpv-android/mpv-android)

Video player that wraps the native libmpv library. A JNI layer passes commands, properties and events between mpv and Kotlin, and a SurfaceView subclass handles start-up and the surface life cycle.

- **Player touch gestures**: [`app/src/main/java/is/xyz/mpv/TouchGestures.kt:28`](../../frontend-and-mobile/mobile-apps/vendored/mpv-android/app/src/main/java/is/xyz/mpv/TouchGestures.kt#L28) `TouchGestures`. Self-contained state machine: locks to one direction after a trigger distance, splits left and right halves for brightness and volume, tells double taps by zone, ignores the top and bottom 5% so system bars still work, and rejects NaN touch points.
- **mpv surface view**: [`app/src/main/java/is/xyz/mpv/BaseMPVView.kt:11`](../../frontend-and-mobile/mobile-apps/vendored/mpv-android/app/src/main/java/is/xyz/mpv/BaseMPVView.kt#L11) `BaseMPVView`. Gets the order right: options before init, file loaded only after the surface exists, video output switched off before the surface is detached and restored when it returns.
- **mpv event bridge**: [`app/src/main/jni/event.cpp:71`](../../frontend-and-mobile/mobile-apps/vendored/mpv-android/app/src/main/jni/event.cpp#L71) `event_thread`. Dedicated native thread that turns typed mpv properties and events into Java calls, frees local references so long sessions do not leak, and drops log lines with bytes that would crash JNI string creation.
- **Frame grab for thumbnails**: [`app/src/main/jni/thumbnail.cpp:17`](../../frontend-and-mobile/mobile-apps/vendored/mpv-android/app/src/main/jni/thumbnail.cpp#L17) `grabThumbnail`. Takes a raw screenshot from mpv, checks format and stride, crops to a square and scales it into an Android bitmap without touching the disk.
- Use it to: embed mpv player in an Android app; swipe gestures for volume brightness and seek; play any video format on Android
- Copy with it: `app/src/main/java/is/xyz/mpv/MPVLib.kt`; `app/src/main/jni`
- Needs: libmpv and ffmpeg built for Android
- Change: TouchGestures can be taken alone: replace the R.string defaults in syncSettings and rename the package. For the player, copy BaseMPVView, MPVLib and the jni folder, and add the upstream buildscripts to build libmpv.
- Watch out: The scripts that build libmpv and ffmpeg are not in the local copy, so the native part cannot be built from it. State is global (one g_mpv), so only one player per process. MIT covers this code only; the licence of your mpv and ffmpeg build applies separately. No tests seen for the gestures.

### organicmaps/organicmaps

**Adapt** · `Apache-2.0` · [local copy](../../frontend-and-mobile/mobile-apps/vendored/organicmaps/) · [upstream](https://github.com/organicmaps/organicmaps)

Offline maps engine in C++ with Android and iOS shells. The parts read build an automaton that matches a word within N typos, watch Android location providers for stalls, thin out polylines, and pack GPS points as deltas.

- **Typo-tolerant matcher as an automaton**: [`libs/base/levenshtein_dfa.cpp:280`](../../frontend-and-mobile/mobile-apps/vendored/organicmaps/libs/base/levenshtein_dfa.cpp#L280) `LevenshteinDFA`. Builds the state machine once per query word, so each candidate costs one table step per letter and can be dropped at the first rejecting state. Handles swapped letters, reports errors made so far on prefixes, and can restrict which typos are allowed in the first letters.
- **Location source watchdog with fallback**: [`android/sdk/src/main/java/app/organicmaps/sdk/location/LocationHelper.java:37`](../../frontend-and-mobile/mobile-apps/vendored/organicmaps/android/sdk/src/main/java/app/organicmaps/sdk/location/LocationHelper.java#L37) `LocationHelper`. Puts separate deadlines on the settings check, registration and first fix, and on fixes that stop arriving, then switches to the native provider. A generation counter ignores callbacks from the replaced provider; stale and inaccurate fixes are filtered.
- **Polyline simplification**: [`libs/geometry/simplification.hpp:92`](../../frontend-and-mobile/mobile-apps/vendored/organicmaps/libs/geometry/simplification.hpp#L92) `SimplifyNearOptimal`. Header-only. Besides an iterative Douglas-Peucker (explicit stack, no recursion) it has a dynamic-programming version that minimises the number of kept points, with a look-ahead cap to bound the cost.
- **GPS track archive format**: [`libs/tracking/archive.hpp:76`](../../frontend-and-mobile/mobile-apps/vendored/organicmaps/libs/tracking/archive.hpp#L76) `BasicArchive`. Ring buffer with a minimum time between points; the traits store latitude, longitude and time as variable-length integers, using a tighter value range for deltas, with zlib helpers around it.
- Use it to: typo-tolerant search over many words; fall back from Google fused location to native GPS; simplify GPS track or polyline; compress GPS track for upload
- Copy with it: `libs/base/levenshtein_dfa.hpp`; `libs/tracking/archive.cpp`
- Needs: C++ standard library; boost circular_buffer (track archive); Google Play services location (fused provider only)
- Change: For the matcher, replace strings::UniString and the ASSERT macros with std::u32string and assert. simplification.hpp only needs your own distance function. For LocationHelper, remove the LocationState native calls and the map object, and keep the provider interface, generation counter and deadlines.
- Watch out: The code leans on the project base library (UniString, ASSERT, Logger, ObserverList), so nothing compiles alone. A matcher state may hold at most 24 positions, guarded only by an assertion. LocationHelper must run on the UI thread. The local copy has routing cost models, shaders and tracking but not these stronger parts.

### seaweedfs/seaweedfs

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/databases/vendored/seaweedfs/) · [upstream](https://github.com/seaweedfs/seaweedfs)

Distributed object and file store in Go. The parts read authenticate S3 requests, decode signed streaming uploads, rebuild erasure-coded shards and merge overlapping file writes.

- **S3 Signature V4 verification**: [`weed/s3api/auth_signature_v4.go:259`](../../data-and-backend/databases/vendored/seaweedfs/weed/s3api/auth_signature_v4.go#L259) `verifyV4Signature`. Rejects x-amz headers that were not signed, limits presigned links to seven days, tries raw and decoded paths and proxy host variants, trusts X-Forwarded-Prefix only from known proxies, and refuses a request whose signed host names a different bucket.
- **Signed streaming upload reader**: [`weed/s3api/chunked_reader_v4.go:174`](../../data-and-backend/databases/vendored/seaweedfs/weed/s3api/chunked_reader_v4.go#L174) `s3ChunkedReader`. An io.Reader state machine that checks the chained signature of each chunk and of the trailer, verifies CRC32, CRC32C, CRC64NVME, SHA-1 or SHA-256 trailers, refuses unsigned chunks on a signed stream and limits header line length.
- **Erasure shard rebuild**: [`weed/storage/erasure_coding/ec_encoder.go:257`](../../data-and-backend/databases/vendored/seaweedfs/weed/storage/erasure_coding/ec_encoder.go#L257) `generateMissingEcFiles`. Checks present shards against stored checksums before using them as input, writes to .rebuilding files, verifies the result, then renames and fsyncs the directory. Stops if so many shards mismatch that the checksum file itself is suspect.
- **Overlapping writes resolved to intervals**: [`weed/filer/interval_list.go:27`](../../data-and-backend/databases/vendored/seaweedfs/weed/filer/interval_list.go#L27) `IntervalList`. Generic linked list that splits and trims ranges so the newest timestamp wins, which is the core of reading a file written in overlapping chunks.
- Use it to: verify AWS Signature V4 in Go server; accept S3 aws-chunked uploads; rebuild erasure coded shards safely; self-host S3 compatible storage
- Copy with it: `weed/s3api/s3err`; `weed/s3api/s3_constants`
- Needs: Go; klauspost/reedsolomon (erasure code); minio/crc64nvme; dustin/go-humanize
- Change: interval_list.go is nearly standalone. For the S3 code, replace the IdentityAccessManagement lookups with your own key lookup and drop the STS and FIPS branches. To just get storage, run SeaweedFS instead of extracting code.
- Watch out: The S3 code is tied to the IAM type, glog and s3err. A chunk is handed to the caller before its signature is checked at the end of the chunk, so discard the object if the reader later returns an error. The local copy has mostly the IAM API, Helm charts and Terraform; its main storage and S3 code is absent.

### thunderbird/thunderbird-android

**Adapt** · `Apache-2.0` · [local copy](../../frontend-and-mobile/mobile-apps/vendored/thunderbird-android/) · [upstream](https://github.com/thunderbird/thunderbird-android)

Full email client (formerly K-9 Mail). Has its own IMAP, POP3 and SMTP code, IMAP push that survives Android sleep, automatic server setup lookup and an HTML mail cleaner.

- **IMAP IDLE loop**: [`mail/protocols/imap/src/main/java/com/fsck/k9/mail/store/imap/RealImapFolderIdler.kt:8`](../../frontend-and-mobile/mobile-apps/vendored/thunderbird-android/mail/protocols/imap/src/main/java/com/fsck/k9/mail/store/imap/RealImapFolderIdler.kt#L8) `RealImapFolderIdler`. Releases the wake lock only while waiting for the server, renews IDLE on a timer before servers drop it, handles servers that answer without a continuation, catches changes that arrive right after the command and never sends DONE twice.
- **Shared alarm for many timers**: [`backend/imap/src/main/java/com/fsck/k9/backend/imap/BackendIdleRefreshManager.kt:16`](../../frontend-and-mobile/mobile-apps/vendored/thunderbird-android/backend/imap/src/main/java/com/fsck/k9/backend/imap/BackendIdleRefreshManager.kt#L16) `BackendIdleRefreshManager`. Uses one system alarm for all open IDLE connections and fires timers that are nearly due together, so the phone wakes up less often.
- **HTML email sanitizer**: [`library/html-cleaner/src/main/kotlin/app/k9mail/html/cleaner/BodyCleaner.kt:7`](../../frontend-and-mobile/mobile-apps/vendored/thunderbird-android/library/html-cleaner/src/main/kotlin/app/k9mail/html/cleaner/BodyCleaner.kt#L7) `BodyCleaner`. jsoup allow-list tuned for real mail: keeps old layout attributes and inline styles, allows cid and data images, keeps safe body attributes and moves style tags out of links.
- Use it to: IMAP IDLE push email on Android; sanitize HTML email with jsoup; find mail server settings from an email address; IMAP client in Kotlin
- Copy with it: `library/html-cleaner/src/main/kotlin/app/k9mail/html/cleaner`
- Needs: jsoup; okhttp
- Change: html-cleaner is a small module you can copy whole. The IMAP module needs the mail/common module and logger interfaces. Supply your own alarm and wake lock implementations.
- Watch out: Local copy has only demo backend, catalogue screens and templates; no mail protocol code. The sanitizer removes the protocol check on links and allows style tags and remote images, so the page showing it must still block scripts, unsafe link schemes and tracking images. Automatic setup by default also tries plain HTTP (httpsOnly is false).

### AdAway/AdAway

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/AdAway/AdAway)

Android ad blocker. In VPN mode it receives only DNS packets, answers blocked names itself and forwards the rest to the real server.

- **DNS filter over a VPN tunnel**: [`app/src/main/java/org/adaway/vpn/dns/DnsPacketProxy.java:58`](https://github.com/AdAway/AdAway/blob/928cda71929da85031e72d644d385404ee709066/app/src/main/java/org/adaway/vpn/dns/DnsPacketProxy.java#L58) (upstream) `DnsPacketProxy`. Parses IPv4 and IPv6 UDP packets, maps the fake DNS address back to the real one, answers a blocked name as "no data" with an SOA record so clients cache it, supports redirects to A or AAAA, and rebuilds the reply packet with addresses swapped and checksums fixed.
- Use it to: block ads on Android with local VPN; DNS filter without root; answer DNS queries from an app
- Needs: pcap4j; dnsjava; Android VpnService
- Change: GPL-3.0: use as a design reference for a DNS-only VpnService. The packet and DNS libraries it uses are separate projects with their own licences.
- Watch out: DNS over TCP packets are dropped. A redirect answers with an A or AAAA record whatever type was asked. Names not found in the list are allowed.

### ankidroid/Anki-Android

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/ankidroid/Anki-Android)

Anki flashcards for Android in Kotlin over a shared Rust backend. The parts read upgrade stored settings step by step and run media sync as background work.

- **Numbered settings upgrades**: [`AnkiDroid/src/main/java/com/ichi2/anki/servicelayer/PreferenceUpgradeService.kt:52`](https://github.com/ankidroid/Anki-Android/blob/a3e1431a880a3ae85a2db1891e6590355ebeee2c/AnkiDroid/src/main/java/com/ichi2/anki/servicelayer/PreferenceUpgradeService.kt#L52) (upstream) `PreferenceUpgradeService`. Each change is a small class with its own number, runs once, and stores its number right after it finishes, so an interrupted upgrade continues at the next step. A new install can be marked as up to date without running them.
- **Background sync worker**: [`AnkiDroid/src/main/java/com/ichi2/anki/worker/SyncMediaWorker.kt:56`](https://github.com/ankidroid/Anki-Android/blob/a3e1431a880a3ae85a2db1891e6590355ebeee2c/AnkiDroid/src/main/java/com/ichi2/anki/worker/SyncMediaWorker.kt#L56) (upstream) `SyncMediaWorker`. Holds a lock against parallel syncs, waits a second before showing a notification so short syncs stay silent, updates it only when the progress changed, and stops the backend when the user cancels.
- Use it to: migrate app settings between versions; long sync with progress notification; flashcard app for Android
- Needs: androidx.work; Kotlin coroutines
- Change: GPL-3.0: copy the pattern, which needs only a list of steps and one stored number.
- Watch out: Upgrade steps run in list order, and a crash between a step and saving its number runs that step again, so each must be repeatable. BackupManager.repairCollection puts the database path unquoted in a shell command and does not check the exit code.

### AntennaPod/AntennaPod

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/AntennaPod/AntennaPod)

Podcast player for Android in Java. The part read downloads feeds and episodes with OkHttp.

- **Resumable downloader**: [`net/download/service/src/main/java/de/danoeh/antennapod/net/download/service/feed/remote/HttpDownloader.java:43`](https://github.com/AntennaPod/AntennaPod/blob/e696b5cb6a2360c369443afd09e6449dc7d54725/net/download/service/src/main/java/de/danoeh/antennapod/net/download/service/feed/remote/HttpDownloader.java#L43) (upstream) `HttpDownloader`. Continues with Range plus If-Range so a changed file restarts, uses the server Content-Range as the true start, refuses small text pages sent in place of audio, checks free space and final size, and retries once on HTTP/1.1 after a protocol error.
- Use it to: resume interrupted download on Android; download podcast episodes; conditional feed refresh
- Needs: OkHttp; commons-io
- Change: GPL-3.0: reimplement the header logic with your own OkHttp client.
- Watch out: A read error in the middle of a download is only logged; if the server gave no length, the cut-off file is then reported as a success. A text reply with no length counts as small and is refused. If-Modified-Since is not sent when the last change is over three days old, so old feeds are downloaded in full.

### AppFlowy-IO/AppFlowy

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/AppFlowy-IO/AppFlowy)

Workspace app with a Flutter interface and a Rust core. The part read filters database rows by a tree of conditions and tells the interface which rows appear or vanish.

- **Nested filter engine**: [`frontend/rust-lib/flowy-database2/src/services/filter/controller.rs:41`](https://github.com/AppFlowy-IO/AppFlowy/blob/8fcee27d9bd93aad4ee0191d5d8d915d6a9a4e93/frontend/rust-lib/flowy-database2/src/services/filter/controller.rs#L41) (upstream) `FilterController`. Edits a tree of and/or filters by id, removes all filters of a deleted field, re-checks a single changed row as an urgent task and the whole view in the background, filters rows in parallel, and pre-fills a new row so it passes the active filters.
- Use it to: nested and/or filters for a table view; update filtered rows live; build a Notion-like database view
- Needs: Rust: tokio, rayon, dashmap
- Change: AGPL-3.0: learn the structure and write your own.
- Watch out: Tied to the project task scheduler, protobuf types and collab storage. Failed filter edits are only logged, so the caller is not told. Removing hidden rows scans the hidden list for every row, which is quadratic on large tables.

### beemdevelopment/Aegis

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/beemdevelopment/Aegis)

Two-factor code app for Android in Java. The parts read store one master key wrapped separately for each unlock method, and write rotating backups to a folder the user chose.

- **Several unlock methods for one vault**: [`app/src/main/java/com/beemdevelopment/aegis/vault/slots/Slot.java:28`](https://github.com/beemdevelopment/Aegis/blob/d5b5246efee1fa2c0cf2466e3df87a4f8b33a2f8/app/src/main/java/com/beemdevelopment/aegis/vault/slots/Slot.java#L28) (upstream) `Slot`. The vault has one master key; every password or biometric key wraps its own copy with its own parameters. Adding or removing an unlock method therefore never re-encrypts the content. SlotList can leave out regular password slots when a separate backup password exists.
- **Rotating backups through the file picker**: [`app/src/main/java/com/beemdevelopment/aegis/vault/VaultBackupManager.java:36`](https://github.com/beemdevelopment/Aegis/blob/d5b5246efee1fa2c0cf2466e3df87a4f8b33a2f8/app/src/main/java/com/beemdevelopment/aegis/vault/VaultBackupManager.java#L36) (upstream) `VaultBackupManager`. Runs on one background thread, checks that the saved folder permission still exists, writes a dated file, and deletes only old files whose names match its own pattern. The result is saved so the app can show a failed backup.
- Use it to: encrypted vault with password and biometric unlock; keep last N backups in user folder; two-factor code app for Android
- Needs: Android SDK; androidx.documentfile
- Change: GPL-3.0: use as a design for a multi-unlock vault and for backup rotation.
- Watch out: A backup that fails while copying leaves the partial file in the folder, and it later counts as one of the recent versions. The copy is not read back to check it.

### bitwarden/android

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/bitwarden/android)

Password manager for Android in Kotlin. The part read turns the screen structure of an autofill request into fields that can be filled.

- **Autofill screen parser**: [`app/src/main/kotlin/com/x8bit/bitwarden/data/autofill/parser/AutofillParserImpl.kt:105`](https://github.com/bitwarden/android/blob/5065b15ffa0c37449df73ac6adfdb500c322c602/app/src/main/kotlin/com/x8bit/bitwarden/data/autofill/parser/AutofillParserImpl.kt#L105) (upstream) `AutofillParserImpl`. Walks the view tree, takes the website from the browser address bar where needed, finds the focused field and fills only fields of the same kind (login, card or identity). Skips blocked sites and logs a clear reason whenever nothing can be filled.
- Use it to: build Android autofill service; detect login and card fields on screen; password manager for Android
- Needs: Android autofill framework
- Change: GPL-3.0: use it as a guide to the cases an autofill service must handle.
- Watch out: Browser support depends on a fixed list of address bar ids, which must follow browser changes. Several paths depend on feature flags and on site rules from a separate manager. Only the first 330 of about 715 lines were read.

### briar/briar

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/briar/briar)

Peer-to-peer messenger in Java. The part read manages the rotating keys and one-time tags that let a device recognise an incoming stream without the sender revealing an identity.

- **Rotating keys with a replay window**: [`bramble-core/src/main/java/org/briarproject/bramble/transport/TransportKeyManagerImpl.java:49`](https://github.com/briar/briar/blob/8d30232061ceed195e9e1a3cfab07fd79a600b01/bramble-core/src/main/java/org/briarproject/bramble/transport/TransportKeyManagerImpl.java#L49) (upstream) `TransportKeyManagerImpl`. Calculates the expected tags in advance, removes a tag once seen so it cannot be replayed, slides a window to allow streams out of order, updates keys at each time period, and activates a new outgoing key only after the peer has used the matching set.
- Use it to: rotate message keys by time period; recognise peers by one-time tags; messenger over Bluetooth, Wi-Fi and Tor
- Needs: Java; the project crypto and database modules
- Change: GPL-3.0: study the state machine. Do not design your own protocol from this single file.
- Watch out: If saving a key update to the database fails, the error is logged but the next update is not scheduled, so rotation stops until restart. Peers need roughly correct clocks because keys follow time periods.

### ceph/ceph

**Reference only** · `LGPL-2.1 / LGPL-3.0` · link only · [upstream](https://github.com/ceph/ceph)

Distributed storage system in C++. The part read is CRUSH, which computes where data lives from an id and a weighted map of the cluster.

- **Weighted placement (straw2)**: [`src/crush/mapper.c:342`](https://github.com/ceph/ceph/blob/95c0b26c378635df3fa308071382a73335e4fd2c/src/crush/mapper.c#L342) (upstream) `bucket_straw2_choose`. Each item draws a hash-based value scaled by its weight and the highest wins, so a weight change only moves data to or from that item. Uses an integer logarithm table, so every machine gets the identical answer, and gives zero-weight items no chance.
- Use it to: place data across servers without a lookup table; weighted consistent hashing; self-host distributed storage
- Needs: C compiler; no external library for the placement code
- Change: LGPL: link to the library or run Ceph. For a small system, reimplement the idea (weighted rendezvous hashing) rather than taking the file.
- Watch out: Older bucket types (list, tree, straw) remain in the same file for compatibility. An unknown bucket type quietly returns its first item. Two copies of the rule engine (classic and MSR) make the file about 2,000 lines.

### Droid-ify/client

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/Droid-ify/client)

F-Droid client for Android in Kotlin. The parts read install APKs through the system, queue installs and update the app index.

- **APK install as a suspending call**: [`app/src/main/kotlin/com/looker/droidify/installer/installers/session/SessionInstaller.kt:23`](https://github.com/Droid-ify/client/blob/f87855516d84bde32462b5bd3b7d4657de670f6a/app/src/main/kotlin/com/looker/droidify/installer/installers/session/SessionInstaller.kt#L23) (upstream) `SessionInstaller`. Wraps a system install session in one suspending function that returns the result, abandons the session when cancelled or on a file error, and asks for silent updates on Android 12 and later.
- **Install queue**: [`app/src/main/kotlin/com/looker/droidify/installer/InstallManager.kt:34`](https://github.com/Droid-ify/client/blob/f87855516d84bde32462b5bd3b7d4657de670f6a/app/src/main/kotlin/com/looker/droidify/installer/InstallManager.kt#L34) (upstream) `InstallManager`. Handles one install at a time, ignores a package that is already queued, exposes the state of each package, and picks the installer (system, Shizuku or root) from the settings when each item starts.
- Use it to: install APK from inside an app; queue app installs; update a repository index with diffs
- Needs: Android PackageInstaller; Kotlin coroutines
- Change: GPL-3.0: reimplement the wrapper using the Android documentation. Install permission must be declared and granted by the user.
- Watch out: The downloader asks for the rest of a file but does not check for a 206 answer before appending, so a server that sends the whole file could corrupt it. The uninstall call returns before the uninstall is finished. The index sync only logs whether the diff merge succeeded.

### element-hq/element-android

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/element-hq/element-android)

Matrix chat client for Android in Kotlin. The part read encrypts attachments before upload and checks them after download.

- **Attachment encryption**: [`matrix-sdk-android/src/main/java/org/matrix/android/sdk/internal/crypto/attachments/MXEncryptedAttachments.kt:38`](https://github.com/element-hq/element-android/blob/06ae34f17c380325de2c6cdcd6ce11ba5d6dff88/matrix-sdk-android/src/main/java/org/matrix/android/sdk/internal/crypto/attachments/MXEncryptedAttachments.kt#L38) (upstream) `MXEncryptedAttachments`. Encrypts a stream with a new AES-256 key per file, hashes the encrypted bytes in the same pass, and returns key, start value and hash in the format Matrix clients share. Large files go straight to disk.
- Use it to: encrypt file before upload; Matrix chat app for Android; stream encryption with checksum
- Needs: Java cryptography; Android Base64
- Change: AGPL-3.0: follow the Matrix specification for the format. For a new design use an authenticated mode such as AES-GCM in chunks.
- Watch out: Decryption writes plain data to the output before the hash is checked at the end, so the caller must discard the output when it returns false. There is a second encrypt function that keeps the whole file in memory. Progress uses an estimated size.

### ente/ente

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/ente/ente)

End-to-end encrypted photo and file apps. The part read uploads an encrypted file in parts to presigned S3 links and can continue after the app is killed.

- **Resumable multipart upload**: [`mobile/apps/photos/lib/module/upload/service/multipart.dart:29`](https://github.com/ente/ente/blob/b3d918e84e2dce4bfe25fff319807313a273a2d1/mobile/apps/photos/lib/module/upload/service/multipart.dart#L29) (upstream) `MultiPartUploader`. Saves every finished part and its ETag in a local database, continues from the first missing part, sends an MD5 per part, requests new links for the same encrypted file when old ones get 401, 403 or 404, and stops if the file size changed.
- Use it to: resume multipart S3 upload on mobile; upload encrypted files with presigned URLs; end-to-end encrypted photo backup
- Needs: dio; a local SQLite table; S3-compatible storage
- Change: AGPL-3.0: copy the design, not the code. The database states pending, uploaded and completed are the key idea.
- Watch out: Parts are sent one at a time. Only HTTP 520 is retried here, up to a limit and with no delay; other errors go to the caller. In debug builds it throws on purpose on the fourth part to exercise resuming. Resume counts only parts finished in order from the start.

### Etar-Group/Etar-Calendar

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/Etar-Group/Etar-Calendar)

Android calendar in Java over the system calendar provider. The part read saves edits to events, including changes to one, all following or all events of a series.

- **Edits to repeating events**: [`app/src/main/java/com/android/calendar/event/EditEventHelper.java:311`](https://github.com/Etar-Group/Etar-Calendar/blob/709591230e9f7d02bdf9037c1bf5882396903e1d/app/src/main/java/com/android/calendar/event/EditEventHelper.java#L311) (upstream) `saveEvent`. Builds a single batch of provider operations for each case: an exception row for one event, splitting the series for this and following, delete and insert when the repeat rule is removed, and moving to another calendar.
- **Ending a series at a date**: [`app/src/main/java/com/android/calendar/event/EditEventHelper.java:448`](https://github.com/Etar-Group/Etar-Calendar/blob/709591230e9f7d02bdf9037c1bf5882396903e1d/app/src/main/java/com/android/calendar/event/EditEventHelper.java#L448) (upstream) `updatePastEvents`. For rules with a count it expands the series to find how many events are past, and gives the rest to the new series; other rules get an end date one second before the split.
- Use it to: edit one or all future repeating events; split a recurring event series; calendar app for Android
- Needs: Android calendar provider
- Change: GPL-3.0: use the case list as a checklist for your own repeat editing. For the rule expansion choose a permissively licensed RRULE library.
- Watch out: Splitting at the first event throws an exception, so callers must test for that first, as saveEvent does. The expansion ignores extra dates and excluded dates. The file is about 1,640 lines and still uses the old Time class style.

### f-droid/fdroidclient

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/f-droid/fdroidclient)

F-Droid client and libraries in Kotlin. The parts read check the signature of the app index, choose download mirrors and apply index changes.

- **Mirror choice and failover**: [`libs/download/src/commonMain/kotlin/org/fdroid/download/MirrorChooser.kt:19`](https://github.com/f-droid/fdroidclient/blob/811ce654316b604af83277c6ee3e6cae06c70eb5/libs/download/src/commonMain/kotlin/org/fdroid/download/MirrorChooser.kt#L19) (upstream) `MirrorChooserImpl`. Shuffles mirrors to spread load, puts those with fewer errors first, leaves out onion mirrors without a proxy, and does not try others when a login was refused.
- **Signed index check**: [`libs/index/src/androidMain/kotlin/org/fdroid/index/JarIndexVerifier.kt:13`](https://github.com/f-droid/fdroidclient/blob/811ce654316b604af83277c6ee3e6cae06c70eb5/libs/index/src/androidMain/kotlin/org/fdroid/index/JarIndexVerifier.kt#L13) (upstream) `JarIndexVerifier`. Reads the entry to its end so Java checks the signature, demands exactly one signer with one certificate, and compares it with the pinned certificate or fingerprint. Without a pin it returns the certificate, to be stored on first use.
- **Partial updates to data classes**: [`libs/index/src/androidMain/kotlin/org/fdroid/index/v2/ReflectionDiffer.kt:31`](https://github.com/f-droid/fdroidclient/blob/811ce654316b604af83277c6ee3e6cae06c70eb5/libs/index/src/androidMain/kotlin/org/fdroid/index/v2/ReflectionDiffer.kt#L31) (upstream) `ReflectionDiffer`. Applies a JSON patch to immutable objects: missing means unchanged, null means reset to null or the default, and nested objects are merged.
- Use it to: verify a signed app index; try download mirrors in order; apply JSON patch to Kotlin data class
- Needs: Ktor; kotlinx.serialization; kotlin-reflect
- Change: The app is GPL-3.0, but the libs folder, where all three files are, has its own Apache-2.0 LICENSE file. Confirm that it covers the module you need, then use that module as a dependency instead of copying app code.
- Watch out: Without a pinned certificate the first index is trusted as it is. ReflectionDiffer supports only a few field types and has a special case for a field named features. Reflection needs keep rules when code is shrunk.

### FossifyOrg/Calendar

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/FossifyOrg/Calendar)

Android calendar app. Has a hand-written ICS reader and writer, an RRULE-to-bitmask converter, and a two-way bridge to Android's CalendarContract provider (the CalDAV account itself is synced by another app).

- **ICS importer**: [`app/src/main/kotlin/org/fossify/calendar/helpers/IcsImporter.kt:77`](https://github.com/FossifyOrg/Calendar/blob/2483f8f6addffc4e609ea6aae69b75677a13f24b/app/src/main/kotlin/org/fossify/calendar/helpers/IcsImporter.kt#L77) (upstream) `importEvents`. Unfolds continuation lines, handles DTSTART and RRULE in either order, DURATION instead of DTEND, only DISPLAY/EMAIL alarms, EXDATE lists, Samsung colour tags and the exclusive end date of all-day events with a daylight-saving fix. Skips an event if the stored copy with the same UID is as new as LAST-MODIFIED.
- **RRULE and ICS date parser**: [`app/src/main/kotlin/org/fossify/calendar/helpers/Parser.kt:17`](https://github.com/FossifyOrg/Calendar/blob/2483f8f6addffc4e609ea6aae69b75677a13f24b/app/src/main/kotlin/org/fossify/calendar/helpers/Parser.kt#L17) (upstream) `parseRepeatInterval`. Maps FREQ/INTERVAL/COUNT/UNTIL/BYDAY to interval seconds plus a weekday bitmask, and turns daily rules that carry BYDAY into weekly ones.
- **Android calendar provider sync**: [`app/src/main/kotlin/org/fossify/calendar/helpers/CalDAVHelper.kt:46`](https://github.com/FossifyOrg/Calendar/blob/2483f8f6addffc4e609ea6aae69b75677a13f24b/app/src/main/kotlin/org/fossify/calendar/helpers/CalDAVHelper.kt#L46) (upstream) `CalDAVHelper`. Covers insert, update, delete, reminders, attendees and per-occurrence exceptions against CalendarContract in one class. Only its outline was read.
- Use it to: parse iCalendar ICS files on Android; import calendar events without duplicates; sync with Android calendar provider; parse RRULE strings
- Needs: org.joda.time; Room; org.fossify.commons
- Change: GPL-3.0: study it, do not copy into closed code. For your own version use a real iCalendar library and keep the edge cases listed here.
- Watch out: The importer keeps only the first three alarms. BYDAY for monthly rules is reduced to 'nth weekday of the start date' or 'last', so other ordinals are lost, and BYMONTHDAY only recognises -1. Unknown FREQ values become interval 0, meaning no repeat. Parsing is by line prefix, not by a property/parameter grammar.

### FossifyOrg/Gallery

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/FossifyOrg/Gallery)

Android gallery. Collects media per folder from MediaStore, the file system or a USB drive, and uses a content-triggered job to add new photos to its own database.

- **Media collection across storage models**: [`app/src/main/kotlin/org/fossify/gallery/helpers/MediaFetcher.kt:29`](https://github.com/FossifyOrg/Gallery/blob/4f50981bd522ffb11094f559aa03e6cdc1c5e678/app/src/main/kotlin/org/fossify/gallery/helpers/MediaFetcher.kt#L29) (upstream) `getFilesFrom`. Picks the source per case: USB drive, MediaStore grouped by folder on Android 11+ without all-files access, or direct folder listing, and falls back to the listing when MediaStore has nothing for that folder.
- **New photo watcher**: [`app/src/main/kotlin/org/fossify/gallery/jobs/NewPhotoFetcher.kt:23`](https://github.com/FossifyOrg/Gallery/blob/4f50981bd522ffb11094f559aa03e6cdc1c5e678/app/src/main/kotlin/org/fossify/gallery/jobs/NewPhotoFetcher.kt#L23) (upstream) `NewPhotoFetcher`. JobScheduler job triggered by MediaStore content URIs, so no running service is needed. It extracts the changed row ids, looks up their paths, refreshes only those folders and reschedules itself, which such jobs require.
- Use it to: list photos and videos by folder on Android; detect new photos in the background; support scoped storage in a gallery app
- Needs: org.fossify.commons; Room
- Change: GPL-3.0: use as a reference. The job pattern is small enough to write fresh from the Android JobInfo.TriggerContentUri API.
- Watch out: The MediaStore path relies on the DATA path column and filters in Kotlin after querying every file. Matching favourites is a nested loop over all media. The watcher swallows query exceptions, builds SQL by joining ids, and onStopJob returns false so an interrupted job is not retried.

### Freeyourgadget/Gadgetbridge

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/Freeyourgadget/Gadgetbridge)

Android app that talks to watches and bands without vendor apps. The part read serialises all Bluetooth LE operations to a device.

- **Serial Bluetooth LE queue**: [`app/src/main/java/nodomain/freeyourgadget/gadgetbridge/service/btle/BtLEQueue.java:61`](https://github.com/Freeyourgadget/Gadgetbridge/blob/a0948ee1cbc2a870f91d313f8e37df5f524465f7/app/src/main/java/nodomain/freeyourgadget/gadgetbridge/service/btle/BtLEQueue.java#L61) (upstream) `BtLEQueue`. Android permits one pending GATT operation at a time, so a worker thread runs grouped actions one by one and waits for each callback. On disconnect it releases the waits, drops queued work, and reconnects either automatically or after the device is seen in a scan.
- Use it to: queue Bluetooth LE operations on Android; reconnect to a BLE device; use a smartwatch without the vendor app
- Needs: Android Bluetooth API
- Change: AGPL-3.0: rewrite the pattern, for example with a coroutine and a mutex. Add a timeout to each wait.
- Watch out: Waits for a callback have no timeout, so one lost callback blocks the queue until the device disconnects. Queued commands are thrown away on disconnect, without telling the code that added them. Pausing polls every 100 ms.

### HeliBorg/HeliBoard

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/HeliBorg/HeliBoard)

Android keyboard derived from the AOSP one. Layout files are parsed into key rows with sizes and popups, and typed text is matched against native dictionaries with a separate rule set deciding when to autocorrect.

- **Autocorrect decision rules**: [`app/src/main/java/helium314/keyboard/latin/suggestions/Suggest.kt:118`](https://github.com/HeliBorg/HeliBoard/blob/106386356f0ff5b13ab6617bca4d1cea4d9513e6/app/src/main/java/helium314/keyboard/latin/suggestions/Suggest.kt#L118) (upstream) `shouldBeAutoCorrected`. Refuses to correct words with digits, mostly-caps words, resumed words and text with @ or . unless the suggestion has them too; compares scores of the typed word and the suggestion, and handles two languages being active at once.
- **Data-driven layout builder**: [`app/src/main/java/helium314/keyboard/keyboard/internal/keyboard_parser/KeyboardParser.kt:37`](https://github.com/HeliBorg/HeliBoard/blob/106386356f0ff5b13ab6617bca4d1cea4d9513e6/app/src/main/java/helium314/keyboard/keyboard/internal/keyboard_parser/KeyboardParser.kt#L37) (upstream) `KeyboardParser`. Merges base rows, number row, locale popups and functional keys aligned from top and bottom around a placeholder, adds tablet-only keys, and then distributes key widths.
- Use it to: build an Android keyboard; decide when to autocorrect a word; build keyboard layouts from data files
- Needs: native AOSP dictionary library; dictionary files
- Change: GPL-3.0: fork the app if you want a keyboard; otherwise reuse the rule list as a checklist.
- Watch out: Both classes read global Settings and depend on many AOSP classes, so they do not lift out. The code's own todo notes that one autocorrect branch may be too aggressive. Thresholds such as a score gap of 20 are fixed numbers.

### ImranR98/Obtainium

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/ImranR98/Obtainium)

Flutter app that installs and updates Android apps from their release pages. The part read fetches only a few byte ranges of a remote APK to learn its version.

- **Remote APK version reader**: [`lib/services/apk_version_service.dart:33`](https://github.com/ImranR98/Obtainium/blob/6d104b8a485e03a9c6d9ef8b6986f55b5291cc2e/lib/services/apk_version_service.dart#L33) (upstream) `ApkVersionService`. Uses HTTP range requests to read the zip directory at the end of the file, then only the manifest; also looks inside XAPK bundles for the base APK, retries once if the file changed between requests, and caps sizes against zip bombs.
- Use it to: read APK version without downloading it; read one file from a remote zip; update Android apps from GitHub releases
- Needs: Flutter; archive (zip and zstd); a server that supports range requests
- Change: GPL-3.0: reimplement the approach. The steps are end-of-directory record, directory, local header, manifest.
- Watch out: Fails for servers without range support and for bundles whose inner APK is compressed. It depends on project classes for range reading, zip parsing and binary XML.

### iNPUTmice/Conversations

**Reference only** · `GPL-3.0` · link only · [upstream](https://codeberg.org/iNPUTmice/Conversations)

XMPP chat client for Android in Java. The parts read log in with SCRAM and recover messages after a dropped connection.

- **SCRAM login client**: [`src/main/java/eu/siacs/conversations/crypto/sasl/ScramMechanism.java:24`](https://codeberg.org/iNPUTmice/Conversations/src/commit/edb9f06b67c8e70cfbf61b84ac56966202e885ef/src/main/java/eu/siacs/conversations/crypto/sasl/ScramMechanism.java#L24) (upstream) `ScramMechanism`. Refuses weak iteration counts, duplicate attributes, the reserved m attribute and nonces that do not start with its own, supports channel binding, checks a hash of the offered login methods to spot downgrades, and caches derived keys.
- **Resume and resend after reconnect**: [`src/main/java/eu/siacs/conversations/xmpp/XmppConnection.java:759`](https://codeberg.org/iNPUTmice/Conversations/src/commit/edb9f06b67c8e70cfbf61b84ac56966202e885ef/src/main/java/eu/siacs/conversations/xmpp/XmppConnection.java#L759) (upstream) `processResumed`. Numbers every sent stanza, drops those the server confirms, and on resume checks the session id, then marks the rest unsent and sends them again. A failed resume still uses the count the server returns.
- Use it to: SCRAM login client; resend unacknowledged messages after reconnect; XMPP chat app for Android
- Needs: Android SDK; Guava
- Change: GPL-3.0: study it, or fork the app under the same licence. For your own XMPP client use a permissively licensed library and compare its resume behaviour with this.
- Watch out: XmppConnection is a 3,200-line class mixed with notifications and account UI. The code logs, but does not reject, a server that acknowledges more stanzas than were sent. Passwords are turned into bytes with the platform default charset.

### iSoron/uhabits

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/iSoron/uhabits)

Habit tracker with a shared Kotlin core separate from the Android UI. Turns raw check marks into computed days for 'N times in D days' goals, an exponentially smoothed strength score, streaks and reminders.

- **Habit strength score**: [`uhabits-core/src/commonMain/kotlin/org/isoron/uhabits/core/models/ScoreList.kt:66`](https://github.com/iSoron/uhabits/blob/82c1ff287a8ac05321bfa95b61399fa8a2d1da5b/uhabits-core/src/commonMain/kotlin/org/isoron/uhabits/core/models/ScoreList.kt#L66) (upstream) `recompute`. Moving average over a sliding window of the habit's own frequency, so weekly habits do not decay daily. Skipped days neither help nor hurt, and it covers yes/no, 'at least' and 'at most' number goals.
- **Flexible frequency fill-in**: [`uhabits-core/src/commonMain/kotlin/org/isoron/uhabits/core/models/EntryList.kt:105`](https://github.com/iSoron/uhabits/blob/82c1ff287a8ac05321bfa95b61399fa8a2d1da5b/uhabits-core/src/commonMain/kotlin/org/isoron/uhabits/core/models/EntryList.kt#L105) (upstream) `buildIntervals`. Finds groups of N check marks inside D days and marks the covered days as automatically done; monthly goals use the real month length, and snapIntervalsTogether shifts overlapping groups back so they do not waste days.
- **Reminder scheduler with snooze**: [`uhabits-core/src/jvmMain/java/org/isoron/uhabits/core/reminders/ReminderScheduler.kt:35`](https://github.com/iSoron/uhabits/blob/82c1ff287a8ac05321bfa95b61399fa8a2d1da5b/uhabits-core/src/jvmMain/java/org/isoron/uhabits/core/reminders/ReminderScheduler.kt#L35) (upstream) `ReminderScheduler`. Platform-free logic behind a small SystemScheduler interface; reschedules after commands that matter, drops expired snoozes and skips archived habits.
- Use it to: habit streak and score algorithm; schedule habit reminders with snooze; flexible habits like 3 times per week
- Change: GPL-3.0: rewrite from the idea. The score is one line of maths: new = old*m + done*(1-m), with m = 0.5^(sqrt(frequency)/13).
- Watch out: Scores are recomputed over the whole interval each time rather than incrementally. Constants (13, doubling the window for less-than-daily habits) have no explanation next to the formula. The reminder scheduler sits in the JVM source set, not the shared one.

### KotatsuApp/Kotatsu

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/KotatsuApp/Kotatsu)

Manga reader. Its WorkManager download job fetches chapters page by page into a folder or archive, with pause, skip, ETA and merging into an existing download.

- **Pausable chapter download worker**: [`app/src/main/kotlin/org/koitharu/kotatsu/download/ui/worker/DownloadWorker.kt:142`](https://github.com/KotatsuApp/Kotatsu/blob/34f6e5232bf7f0bcdf8f3fbddb986697518e82a4/app/src/main/kotlin/org/koitharu/kotatsu/download/ui/worker/DownloadWorker.kt#L142) (upstream) `downloadMangaImpl`. Locks per title so two jobs cannot write the same output, limits page downloads with a semaphore, checks for pause between items, reports ETA and stuck state on a ticker, publishes each finished chapter at once and merges with files already on disk.
- **Retry, then pause and ask**: [`app/src/main/kotlin/org/koitharu/kotatsu/download/ui/worker/DownloadWorker.kt:225`](https://github.com/KotatsuApp/Kotatsu/blob/34f6e5232bf7f0bcdf8f3fbddb986697518e82a4/app/src/main/kotlin/org/koitharu/kotatsu/download/ui/worker/DownloadWorker.kt#L225) (upstream) `runFailsafe`. Retries network errors a fixed number of times, uses the server's delay for 'too many requests', and when it gives up it pauses the job so the user can retry, skip this item or skip all errors instead of losing the whole download.
- Use it to: pausable background downloads on Android; download many images in parallel with progress; download comic chapters to CBZ
- Needs: androidx.work; okhttp
- Change: GPL-3.0: reference only. Follow the structure (lock, output object with flush per chapter, pausing handle) in your own worker.
- Watch out: Skipped pages and chapters are left out of the output with no gap marker in the code read. Only IOException is retried. The worker is tied to the app's repositories and manga parser library.

### Kunzisoft/KeePassDX

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/Kunzisoft/KeePassDX)

KeePass-compatible password manager. Reads and writes KDB/KDBX files, merges two copies by timestamps, fills forms through Android autofill and unlocks with a Keystore key guarded by biometrics.

- **Vault merge**: [`database/src/main/java/com/kunzisoft/keepass/database/merge/DatabaseKDBXMerger.kt:42`](https://github.com/Kunzisoft/KeePassDX/blob/e0500775e1d32b6deced41e5e3bb2ea4738b77c9/database/src/main/java/com/kunzisoft/keepass/database/merge/DatabaseKDBXMerger.kt#L42) (upstream) `DatabaseKDBXMerger`. Merges by last-modified time at the level of each setting group, entry and group; the losing version of an entry is kept in history instead of dropped, a deletion wins only if it is newer than the edit, and attachments are re-stored in the target file.
- **Autofill field detection**: [`app/src/main/java/com/kunzisoft/keepass/credentialprovider/autofill/StructureParser.kt:38`](https://github.com/Kunzisoft/KeePassDX/blob/e0500775e1d32b6deced41e5e3bb2ea4738b77c9/app/src/main/java/com/kunzisoft/keepass/credentialprovider/autofill/StructureParser.kt#L38) (upstream) `StructureParser`. Checks autofill hints, then HTML attributes, then Android input types; recognises about 20 one-time-code field names, keeps a plain text field as a username candidate until a password field shows up, and can block webviews.
- **Keystore key for biometric unlock**: [`app/src/main/java/com/kunzisoft/keepass/biometric/DeviceUnlockManager.kt:48`](https://github.com/Kunzisoft/KeePassDX/blob/e0500775e1d32b6deced41e5e3bb2ea4738b77c9/app/src/main/java/com/kunzisoft/keepass/biometric/DeviceUnlockManager.kt#L48) (upstream) `DeviceUnlockManager`. Creates an authentication-bound key that is invalidated when new biometrics are enrolled, uses StrongBox when the device has it, and handles the older device-credential API separately.
- Use it to: detect login fields for Android autofill; merge two KeePass databases; unlock with biometrics and Android Keystore; sync conflict resolution for an encrypted vault
- Change: GPL-3.0: do not copy. Useful as a checklist for your own autofill service or merge rules.
- Watch out: The merge trusts device clocks, so a wrong clock can pick the wrong version; the older version stays in history. StrongBox is requested whenever present with no fallback in the key creation code read.

### LawnchairLauncher/lawnchair

**Reference only** · `Apache-2.0 / GPL-3.0 (mixed)` · link only · [upstream](https://github.com/LawnchairLauncher/lawnchair)

Android home screen based on the Android launcher, in Kotlin and Java. The part read imports a Nova Launcher backup.

- **Importer for another launcher backup**: [`lawnchair/src/app/lawnchair/backup/NovaBackupConverter.kt:33`](https://github.com/LawnchairLauncher/lawnchair/blob/1ca9f981d8a37955118801e244d944262ae44274/lawnchair/src/app/lawnchair/backup/NovaBackupConverter.kt#L33) (upstream) `NovaBackupConverter`. Extracts only two named files with a path check, shows counts before importing, builds a staged database in a transaction, maps folders and drawer folders, orders folder items by position, pins app shortcuts again, and always removes the temporary folder.
- Use it to: import home screen from another launcher; migrate SQLite layout between apps; custom Android launcher
- Needs: Android launcher source; SQLite
- Change: Mixed Apache and GPL files, so treat it as a reference and check the header of any file. The flow of preview, staged database and restore is what to reuse.
- Watch out: Grid settings are saved before the database is restored, so a failed restore leaves the new grid with the old layout. Widgets are imported without a widget id. Fractional positions are cut to whole cells. The converter depends on launcher classes.

### LemmyNet/jerboa

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/LemmyNet/jerboa)

Lemmy client in Jetpack Compose. Notable for a step-by-step account health check, distance-based swipe actions and a Markwon-based Markdown view.

- **Account health check**: [`app/src/main/java/com/jerboa/feat/AccountVerificationState.kt:217`](https://github.com/LemmyNet/jerboa/blob/db3392d9fda233c87c1516aeb1dfd05c4565b012/app/src/main/java/com/jerboa/feat/AccountVerificationState.kt#L217) (upstream) `checkAccountVerification`. Runs ordered checks (network, server alive, account deleted, banned, token valid, site loaded), stops at the first failure so the user gets the real cause, and only stores the result once every check passed.
- **Multi-action swipe row**: [`app/src/main/java/com/jerboa/ui/components/common/SwipeToAction.kt:38`](https://github.com/LemmyNet/jerboa/blob/db3392d9fda233c87c1516aeb1dfd05c4565b012/app/src/main/java/com/jerboa/ui/components/common/SwipeToAction.kt#L38) (upstream) `SwipeToAction`. Several actions per side chosen by swipe distance, with haptics; the row always springs back. Works around Compose not passing progress to its confirm callback.
- **Markdown renderer setup**: [`app/src/main/java/com/jerboa/ui/components/common/MarkdownHelper.kt:78`](https://github.com/LemmyNet/jerboa/blob/db3392d9fda233c87c1516aeb1dfd05c4565b012/app/src/main/java/com/jerboa/ui/components/common/MarkdownHelper.kt#L78) (upstream) `MarkdownHelper`. Low-bandwidth mode turns images into links, links inside tables stay clickable, and taps on links do not also trigger the parent row.
- Use it to: check that a saved login still works; swipe actions on a list row in Compose; render Markdown in Jetpack Compose
- Needs: Markwon; androidx.compose.material3
- Change: AGPL-3.0: reference only.
- Watch out: The health check always restarts from an anonymous or stored state and assumes earlier steps set shared variables, so resuming midway would crash; the code avoids this by storing only 'none' or 'complete'. The swipe code calls its own workaround hacky and depends on Material 3 internals. MarkdownHelper is a global object.

### libre-tube/LibreTube

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/libre-tube/LibreTube)

YouTube client. Downloads streams in ranged chunks from a foreground service and can build the subscription feed on the device by reading channel feeds.

- **Resumable download service**: [`app/src/main/java/com/github/libretube/services/DownloadService.kt:270`](https://github.com/libre-tube/LibreTube/blob/fdaac35017df039df00f74571d5375d9e0d9c6e8/app/src/main/java/com/github/libretube/services/DownloadService.kt#L270) (upstream) `downloadFile`. Appends from the current file size, retries failed chunks with a counter that resets on progress, limits concurrent downloads, starts the next queued item when one ends, and resumes when the network returns.
- **On-device subscription feed**: [`app/src/main/java/com/github/libretube/repo/LocalFeedRepository.kt:31`](https://github.com/libre-tube/LibreTube/blob/fdaac35017df039df00f74571d5375d9e0d9c6e8/app/src/main/java/com/github/libretube/repo/LocalFeedRepository.kt#L31) (upstream) `LocalFeedRepository`. Reads the cheap channel feed first and only loads the heavy channel pages if the newest upload is unknown; works in small parallel groups with random pauses after 50 channels to avoid being blocked.
- Use it to: resumable downloads in an Android service; build a subscription feed without an account
- Needs: NewPipeExtractor; Room; okhttp; okio
- Change: GPL-3.0: reference only. Check YouTube's terms before building something similar.
- Watch out: Progress is cast to Int, so files over 2 GB would show wrong numbers. On HTTP 403 the range code closes the response and then reads its body for the log. Retry waits a fixed 200 ms. An empty channel feed may throw in maxBy, though the caller catches it.

### M66B/NetGuard

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/M66B/NetGuard)

Firewall for Android that passes traffic through a local VPN, with packet handling in C. The part read finds the server name in a TLS handshake.

- **Server name from TLS ClientHello**: [`app/src/main/jni/netguard/tls.c:22`](https://github.com/M66B/NetGuard/blob/166df969c3cedd7023c13613d9816c185702c6c9/app/src/main/jni/netguard/tls.c#L22) (upstream) `get_sni`. Walks the ClientHello with a length check before each field, stops at the server name extension, and limits the name to the output size. This allows domain rules without decrypting traffic.
- Use it to: per-app firewall without root; read server name from TLS hello; block traffic with Android VPN
- Needs: Android NDK
- Change: GPL-3.0: write your own parser from the TLS specification and use this as a list of the checks needed.
- Watch out: The read position is an 8-bit number, so a hello with a long cipher list overflows it and the name is not found or is read from the wrong place. The whole hello must be in one packet; split ones are ignored.

### minio/minio

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/minio/minio)

S3-compatible object store in Go. The parts read hold a lock across several servers and read data that is spread over disks with parity.

- **Distributed read-write lock**: [`internal/dsync/drwmutex.go:113`](https://github.com/minio/minio/blob/7aac2a2c5b7c882e68c1ce017d8256be2feea27f/internal/dsync/drwmutex.go#L113) (upstream) `DRWMutex`. Needs a majority of servers, releases partial locks when it fails, also releases grants that arrive too late, refreshes the lock in the background and calls you back when the majority is lost.
- **Parallel erasure read**: [`cmd/erasure-decode.go:32`](https://github.com/minio/minio/blob/7aac2a2c5b7c882e68c1ce017d8256be2feea27f/cmd/erasure-decode.go#L32) (upstream) `parallelReader`. Starts only as many reads as there are data shards, prefers local disks, starts one more read for each failure, and returns the data together with an error that says healing is needed.
- Use it to: quorum lock across servers; read erasure coded data with failed disks; self-host S3 compatible storage
- Needs: Go; klauspost/reedsolomon
- Change: AGPL-3.0: run it as a separate service or study it. For a permissive licence see seaweedfs in this category.
- Watch out: The lock waits between attempts with a plain sleep, so a cancelled context is noticed late. The lock gives no fencing token, so a paused holder could still write after losing it; use the loss callback. Release failures are left to expire on the servers.

### Neamar/KISS

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/Neamar/KISS)

Search-first Android launcher in Java. The part read scores how well typed letters match a name.

- **Fuzzy match scoring**: [`app/src/main/java/fr/neamar/kiss/utils/fuzzy/FuzzyScore.java:14`](https://github.com/Neamar/KISS/blob/a8668f197e3edd1baf5308ea9649baf7b3194344/app/src/main/java/fr/neamar/kiss/utils/fuzzy/FuzzyScore.java#L14) (upstream) `FuzzyScore`. Letters must appear in order. Adjacent letters, word starts and capital letters score more; skipped letters score less. It tries later positions of a letter to find a better match, stops early when a match is impossible, and can return matched positions for highlighting.
- Use it to: fuzzy match app names while typing; rank search results by match quality; search-based Android launcher
- Needs: Java only
- Change: GPL-3.0: do not copy the file; reimplement the scoring, or use organicmaps in this category when you need typo tolerance.
- Watch out: Finds letters in order only, so a typo or swapped letters gives no match. The retry depth is fixed at 7. Only white space counts as a word separator, not a dash or dot. The match result object is reused between calls.

### nextcloud/android

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/nextcloud/android)

Nextcloud client. WorkManager jobs replay file operations made offline and upload new files from watched folders.

- **Offline operation replay**: [`app/src/main/java/com/nextcloud/client/jobs/offlineOperations/OfflineOperationsWorker.kt:46`](https://github.com/nextcloud/android/blob/34ba16451851a9bee287f6d6379eb777e83ceda0/app/src/main/java/com/nextcloud/client/jobs/offlineOperations/OfflineOperationsWorker.kt#L46) (upstream) `OfflineOperationsWorker`. Re-reads each queued operation before running it because an earlier one may have removed or renamed it, updates the paths of later operations after a success, drops operations inside a deleted folder, and asks the user only if the server file really differs.
- **Auto upload worker**: [`app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt:60`](https://github.com/nextcloud/android/blob/34ba16451851a9bee287f6d6379eb777e83ceda0/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L60) (upstream) `AutoUploadWorker`. Works in database batches, skips empty files that are still being written, slows down when files are locked, and stops the run on bad login or full quota instead of failing every file.
- Use it to: queue file changes while offline; auto upload camera photos; sync conflict handling on Android
- Needs: androidx.work; Room; nextcloud android-library
- Change: GPL-2.0: reference only.
- Watch out: Both workers depend on the older ownCloud storage classes. When there is no network the offline worker returns success and relies on another trigger. Conflicting auto uploads are marked as handled, so they are not tried again.

### open-keychain/open-keychain

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/open-keychain/open-keychain)

OpenPGP app for Android in Java. The part read looks up a public key on the mail domain of an address.

- **Key lookup by email domain**: [`OpenKeychain/src/main/java/org/sufficientlysecure/keychain/keyimport/WebKeyDirectoryClient.java:46`](https://github.com/open-keychain/open-keychain/blob/8d0bd1f8537fb3a795fda8161f730a313ef7b01c/OpenKeychain/src/main/java/org/sufficientlysecure/keychain/keyimport/WebKeyDirectoryClient.java#L46) (upstream) `WebKeyDirectoryClient`. Tries the advanced Web Key Directory address, then the direct one when the host is unknown or the key is not found, supports a proxy, and separates "no key" from a real network failure.
- Use it to: find a PGP key by email address; OpenPGP encryption on Android; fall back between two lookup URLs
- Needs: OkHttp; the project PGP classes
- Change: GPL-3.0: other apps can ask OpenKeychain to encrypt or sign through its API instead of including its code.
- Watch out: HTTP responses that are not successful are never closed, which leaks connections. This class does not check that the key returned belongs to the address asked for.

### OxygenCobalt/Auxio

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/OxygenCobalt/Auxio)

Local music player on Media3/ExoPlayer with its own library indexer (musikr) that reads tags through TagLib in a streaming pipeline.

- **Predictable shuffle order**: [`app/src/main/java/org/oxycblt/auxio/playback/service/BetterShuffleOrder.kt:34`](https://github.com/OxygenCobalt/Auxio/blob/5f23379437f4c0cc2af3585b78307d2f8aff287b/app/src/main/java/org/oxycblt/auxio/playback/service/BetterShuffleOrder.kt#L34) (upstream) `BetterShuffleOrder`. Replaces ExoPlayer's shuffle: songs added with 'play next' come right after the current song rather than at random spots, moves keep the visible order, and the chosen song is first.
- **ReplayGain audio processor**: [`app/src/main/java/org/oxycblt/auxio/playback/replaygain/ReplayGainAudioProcessor.kt:47`](https://github.com/OxygenCobalt/Auxio/blob/5f23379437f4c0cc2af3585b78307d2f8aff287b/app/src/main/java/org/oxycblt/auxio/playback/replaygain/ReplayGainAudioProcessor.kt#L47) (upstream) `ReplayGainAudioProcessor`. Changes volume at the exact track boundary by reading the stream's own timeline entry on flush, falls back between track and album gain, uses album gain only when playing that album, and has separate pre-amp values for untagged files.
- **Library indexing pipeline**: [`musikr/src/main/java/org/oxycblt/musikr/Musikr.kt:46`](https://github.com/OxygenCobalt/Auxio/blob/5f23379437f4c0cc2af3585b78307d2f8aff287b/musikr/src/main/java/org/oxycblt/musikr/Musikr.kt#L46) (upstream) `Musikr`. Explore, extract and evaluate steps run at the same time through channels with live progress; cleanup is a separate call after the new library is in use.
- Use it to: shuffle order that keeps play next working; ReplayGain volume in ExoPlayer; index a music library on Android
- Needs: androidx.media3; TagLib
- Change: GPL-3.0: reference only. The shuffle rules are easy to write again against Media3's ShuffleOrder interface.
- Watch out: ReplayGain supports only 16-bit PCM and throws on other formats. The pipeline channels are unlimited, so a very large library is held in memory. Uses unstable Media3 APIs.

### signalapp/Signal-Android

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/signalapp/Signal-Android)

Signal messenger. Among much else it has its own persistent job system with chains, constraints and retries, and a small helper that seals secrets with a hardware-backed key.

- **Persistent job controller**: [`app/src/main/java/org/thoughtcrime/securesms/jobmanager/JobController.java:41`](https://github.com/signalapp/Signal-Android/blob/c05596c69b6af86bd7383ff32c30090f6d80d0d2/app/src/main/java/org/thoughtcrime/securesms/jobmanager/JobController.java#L41) (upstream) `JobController`. Stores jobs before running them, so they survive a restart; enforces limits per job type and queue, passes output to dependent jobs, rejects chains that can never run, keeps state across retries and adds runners when many jobs are ready.
- **Keystore sealing helper**: [`core/util/src/main/java/org/signal/core/util/crypto/KeyStoreHelper.java:42`](https://github.com/signalapp/Signal-Android/blob/c05596c69b6af86bd7383ff32c30090f6d80d0d2/core/util/src/main/java/org/signal/core/util/crypto/KeyStoreHelper.java#L42) (upstream) `KeyStoreHelper`. AES-GCM with a fresh IV per call, all Keystore work on one thread to avoid concurrent access problems, and a second attempt when reading the key fails.
- Use it to: durable background job queue on Android; encrypt secrets with Android Keystore; job chains with dependencies and retries
- Change: AGPL-3.0: reference only. For most apps WorkManager gives you the stored jobs; copy the ideas of per-queue limits and output passing.
- Watch out: JobController is one of many linked classes and holds a single lock around storage. KeyStoreHelper turns every crypto error into an AssertionError, which crashes the app if the key is lost, and blocks the caller while waiting. The key is not bound to user authentication.

### simplex-chat/simplex-chat

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/simplex-chat/simplex-chat)

Private messenger with a Haskell core shared by its apps. The part read packs many small messages into size-limited batches.

- **Size-limited message batching**: [`src/Simplex/Chat/Messages/Batch.hs:14`](https://github.com/simplex-chat/simplex-chat/blob/d7fcafd7aa09856f018d840536016ce8015cb6da/src/Simplex/Chat/Messages/Batch.hs#L14) (upstream) `batchMessages`. Counts the exact framing cost of JSON or binary batches before adding each item, keeps order, passes earlier errors through in place, and reports an item that is too large instead of dropping the batch.
- Use it to: pack small messages into fixed-size blocks; private messenger without user ids; batch events under a size limit
- Needs: GHC; simplexmq
- Change: AGPL-3.0: take the idea only.
- Watch out: Encryption and transport live in the separate simplexmq library, not in this repository. One batching function relies on the existing body having an exact format, stated only in a comment. The main library modules are very large (up to about 500 KB each).

### TeamNewPipe/NewPipe

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/TeamNewPipe/NewPipe)

Android video and audio client in Java. The parts read download a file in blocks with several threads, and keep a small window of the play queue loaded.

- **Multi-thread block download**: [`app/src/main/java/us/shandian/giga/get/DownloadRunnable.java:24`](https://github.com/TeamNewPipe/NewPipe/blob/da0f329abcd316aa57122bc96034376ab0a8926f/app/src/main/java/us/shandian/giga/get/DownloadRunnable.java#L24) (upstream) `DownloadRunnable`. Every thread takes a block, asks for exactly that byte range and writes it at its place. A block remembers its progress, so a retry continues; a 416 restarts the block, and a 403 lets one thread fetch a new link.
- **Loading a window of the play queue**: [`app/src/main/java/org/schabi/newpipe/player/playback/MediaSourceManager.java:46`](https://github.com/TeamNewPipe/NewPipe/blob/da0f329abcd316aa57122bc96034376ab0a8926f/app/src/main/java/org/schabi/newpipe/player/playback/MediaSourceManager.java#L46) (upstream) `MediaSourceManager`. Loads only the items around the current one, reacts at once to rare events and after a pause to frequent ones, and holds the player until the current item really matches the queue.
- Use it to: download one file with several threads; gapless playlist loading; watch and download online video on Android
- Needs: HttpURLConnection; RxJava; ExoPlayer or Media3 for the player part
- Change: GPL-3.0: reimplement the block plan. The server must support byte ranges for the multi-thread mode.
- Watch out: Retries happen at once with no delay. The retry counter belongs to the thread, not the block, so several bad blocks share one limit. The range code stops at any answer other than 206.

### termux/termux-app

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/termux/termux-app)

Terminal app for Android. The parts read start a process on a pseudo terminal from native code and unpack the Linux files on first start.

- **Process on a pseudo terminal**: [`terminal-emulator/src/main/jni/termux.c:25`](https://github.com/termux/termux-app/blob/e61a5bec9cb0a4b69476c35d08381a3ab94c6c4d/terminal-emulator/src/main/jni/termux.c#L25) (upstream) `create_subprocess`. Opens the terminal, sets UTF-8 mode and size, starts a new session in the child, unblocks signals, closes inherited files, sets the environment and runs the command; matching calls resize the window and return the exit status.
- **First start file installer**: [`app/src/main/java/com/termux/app/TermuxInstaller.java:65`](https://github.com/termux/termux-app/blob/e61a5bec9cb0a4b69476c35d08381a3ab94c6c4d/app/src/main/java/com/termux/app/TermuxInstaller.java#L65) (upstream) `setupBootstrapIfNeeded`. Unpacks into a staging folder, sets execute permission, creates symbolic links from a list, and only then renames the folder into place, so an interrupted install is not mistaken for a finished one.
- Use it to: run a shell inside an Android app; open a pseudo terminal from Java; install bundled files safely on first start
- Needs: Android NDK
- Change: GPL-3.0. LICENSE.md lists exceptions, including terminal code taken from an Apache-2.0 project, so read it before any reuse. Otherwise write the native call from this sequence.
- Watch out: If the terminal setup or fork fails, the opened terminal file is not closed. The wait call does not handle interruption by a signal. The bundled archive is read fully into memory, and its entry names are not checked for path escapes, which is only fine for a trusted bundled file.

### tuskyapp/Tusky

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/tuskyapp/Tusky)

Mastodon client. Caches the home timeline in Room through a Paging 3 mediator and sends posts from a service that waits for media.

- **Cached timeline with gaps**: [`app/src/main/java/com/keylesspalace/tusky/components/timeline/viewmodel/CachedTimelineRemoteMediator.kt:37`](https://github.com/tuskyapp/Tusky/blob/43ae0bb4556392393a3d759ce42a93f3a003e83a/app/src/main/java/com/keylesspalace/tusky/components/timeline/viewmodel/CachedTimelineRemoteMediator.kt#L37) (upstream) `CachedTimelineRemoteMediator`. Keeps the reader's place: new posts go on top, a 'load more' row is added when they do not reach the cached ones, deleted posts inside a refreshed range disappear, and expanded or revealed state is kept.
- **Background post sender**: [`app/src/main/java/com/keylesspalace/tusky/service/SendStatusService.kt:138`](https://github.com/tuskyapp/Tusky/blob/43ae0bb4556392393a3d759ce42a93f3a003e83a/app/src/main/java/com/keylesspalace/tusky/service/SendStatusService.kt#L138) (upstream) `sendStatus`. Waits for uploads and for server-side media processing with growing pauses, uses one idempotency key across retries so a post is not doubled, and deletes the draft only after success.
- Use it to: offline cached timeline with Paging 3; load more gap in a social feed; send posts in the background with retry
- Needs: androidx.paging; Room
- Change: GPL-3.0: reference only.
- Watch out: Media processing is polled with no upper limit in the code read. The send queue lives in the service's memory. The mediator assumes ids sort by time.

---
[← Mobile Apps, PWA, File Uploads & Object Storage](./README.md) · [All best parts](../../BEST-PARTS.md)
