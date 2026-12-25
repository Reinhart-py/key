# Best Parts: Application & Supply-Chain Security

What to reuse from each project, found by reading its code. 22 projects: 3 reuse as is, 12 adapt, 7 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Rate limit an Express API or login route | **express-rate-limit/express-rate-limit** [`source/ip-key-generator.ts:27`](../../identity-and-security/security/vendored/express-rate-limit/source/ip-key-generator.ts#L27) | Complete MIT code with careful IPv6 handling and setup checks. | For abuse seen across many servers' logs, use crowdsecurity/crowdsec. |
| Find secrets in a repo or redact them from text | **gitleaks/gitleaks** [`config/gitleaks.toml`](../../identity-and-security/security/configs/gitleaks-default/config/gitleaks.toml) | A large ready rule set that also works as input for your own scanner. | Use aquasecurity/trivy if you also need CVE scanning in the same tool. |
| Encrypt files, exports or backups | **FiloSottile/age** [`age.go:155`](../../identity-and-security/security/vendored/age/age.go#L155) | Small API, no settings to choose, and damaged or cut files are detected. | Use jedisct1/libsodium outside Go, or tink-crypto's current libraries when keys live in a cloud KMS. |
| Hash user passwords | **jedisct1/libsodium** [`src/libsodium/crypto_pwhash/crypto_pwhash.c:193`](../../identity-and-security/security/vendored/libsodium/src/libsodium/crypto_pwhash/crypto_pwhash.c#L193) | Argon2id by default, with a check for when to rehash. | Read OWASP/CheatSheetSeries for minimum settings if your framework already has a hasher. |
| Scan images and dependencies for known CVEs | **aquasecurity/trivy** [`pkg/report/sarif.go:45`](../../identity-and-security/security/vendored/trivy/pkg/report/sarif.go#L45) | Covers images, packages and config, with reports CI tools can read. | Use anchore/grype when you already have an SBOM, or DependencyCheck for Java files without package data. |
| Get secrets into Kubernetes | **external-secrets/external-secrets** [`pkg/controllers/externalsecret/externalsecret_controller.go:179`](../../identity-and-security/security/vendored/external-secrets/pkg/controllers/externalsecret/externalsecret_controller.go#L179) | Keeps secrets in your vault or cloud store and refreshes them. | Use bitnami/sealed-secrets if you have no vault and want encrypted secrets in git. |
| Issue and renew internal TLS certificates | **smallstep/certificates** [`ca/renew.go:20`](../../identity-and-security/security/vendored/certificates/ca/renew.go#L20) | Private authority plus background renewal without a restart. | If certificates already arrive as files, copy the reloader in crowdsecurity/crowdsec. |
| Scan your own running web app in CI | **zaproxy/zaproxy** [`docker/zap-baseline.py:232`](../../identity-and-security/security/vendored/zaproxy/docker/zap-baseline.py#L232) | Passive scan with a simple pass or fail rules file. | Use github/codeql or semgrep to check source code instead. |

## Every project

### express-rate-limit/express-rate-limit

**Reuse as is** · `MIT` · [local copy](../../identity-and-security/security/vendored/express-rate-limit/) · [upstream](https://github.com/express-rate-limit/express-rate-limit)

Express middleware that counts requests per client in a fixed time window and answers 429 over the limit. It ships an in-memory store and accepts any other store with the same interface.

- **Turns a client IP into a fair rate-limit key**: [`source/ip-key-generator.ts:27`](../../identity-and-security/security/vendored/express-rate-limit/source/ip-key-generator.ts#L27) `ipKeyGenerator`. Groups IPv6 clients by /56 subnet so one user cannot get a fresh counter by changing address, and gives an IPv4 address the same key whichever way it is written inside IPv6.
- **Startup and per-request checks for wrong setup**: [`source/validations.ts:70`](../../identity-and-security/security/vendored/express-rate-limit/source/validations.ts#L70) `validations`. Detects an over-trusting proxy setting, a missing proxy setting, a store shared by two limiters and a request counted twice. These mistakes otherwise make a limiter silently useless.
- **In-memory counter store**: [`source/memory-store.ts:23`](../../identity-and-security/security/vendored/express-rate-limit/source/memory-store.ts#L23) `MemoryStore`. Rotates two maps every window, so old clients are dropped without scanning every key, and the timer does not keep the process alive.
- **Standard rate-limit response headers**: [`source/headers.ts:164`](../../identity-and-security/security/vendored/express-rate-limit/source/headers.ts#L164) `setDraft8Headers`. Covers the draft 8 header format, including safe string escaping and a hashed partition key; drafts 6, 7 and the old X- headers are in the same file.
- Use it to: rate limit an Express API; slow down login guessing; key requests by IPv6 subnet; send RateLimit headers
- Copy with it: `source/types.ts`; `source/utils.ts`; `source/console-logger.ts`; `source/time-constants.ts`; `source/rate-limit.ts`
- Needs: express (peer); ip-address ^10.2.0; debug ^4.4.3; Node >= 16
- Change: Install the npm package, set limit and windowMs per route, set Express trust proxy to your real proxy count, and pass a shared store when you run more than one process.
- Watch out: The default store lives in one process, so counts are not shared and reset on restart. The window is fixed, so a burst across the boundary can pass up to twice the limit. The default limit is 5 per minute. With passOnStoreError on, a broken store lets every request through. Setup problems are only logged.

### FiloSottile/age

**Reuse as is** · `BSD-3-Clause` · [local copy](../../identity-and-security/security/vendored/age/) · [upstream](https://github.com/FiloSottile/age)

A Go library and CLI that encrypts a stream to one or more public keys or to a passphrase, with no settings to get wrong.

- **Encrypt a stream for several recipients**: [`age.go:155`](../../identity-and-security/security/vendored/age/age.go#L155) `Encrypt`. Wraps one file key for each recipient and authenticates the header. It also refuses to mix post-quantum and classic recipients, which would weaken the file.
- **Chunked authenticated stream encryption**: [`internal/stream/stream.go:263`](../../identity-and-security/security/vendored/age/internal/stream/stream.go#L263) `EncryptReader`. Uses 64 KiB ChaCha20-Poly1305 chunks with a counter and a last-chunk flag, so cut, reordered or extended files are detected without holding the file in memory.
- **Random access into an encrypted file**: [`age.go:286`](../../identity-and-security/security/vendored/age/age.go#L286) `DecryptReaderAt`. Checks the final chunk first, then decrypts only the chunks you ask for. Useful for encrypted zips or large backups.
- **Public-key recipient**: [`x25519.go:30`](../../identity-and-security/security/vendored/age/x25519.go#L30) `X25519Recipient`. A short example of wrapping a key with a fresh key pair and HKDF; copy its interface to add your own recipient type.
- Use it to: encrypt files or backups; encrypt for several people at once; read part of an encrypted file; password-protect an export
- Copy with it: `internal/stream`; `internal/format`; `internal/bech32`; `primitives.go`; `scrypt.go`; `pq.go`; `parse.go`
- Needs: golang.org/x/crypto; filippo.io/hpke; filippo.io/edwards25519; filippo.io/nistec; Go >= 1.25
- Change: Import filippo.io/age rather than copying files. Take recipients from your config or user table and store the private identities in a secret manager.
- Watch out: The writer must be closed or the file is cut short. Decrypt hands out data before the end is checked, so discard everything on a late error. It does not prove who made the file. internal/stream cannot be imported from another module.

### jedisct1/libsodium

**Reuse as is** · `ISC` · [local copy](../../identity-and-security/security/vendored/libsodium/) · [upstream](https://github.com/jedisct1/libsodium)

A C library of modern encryption, signing and password hashing with one safe default for each job. Bindings exist for most languages. The local copy lacks the headers and build files.

- **Password hashing with upgrade check**: [`src/libsodium/crypto_pwhash/crypto_pwhash.c:193`](../../identity-and-security/security/vendored/libsodium/src/libsodium/crypto_pwhash/crypto_pwhash.c#L193) `crypto_pwhash_str_needs_rehash`. The stored text holds its own settings, so you can raise the cost later and rehash users as they log in.
- **Ordered chunk encryption**: [`src/libsodium/crypto_secretstream/xchacha20poly1305/secretstream_xchacha20poly1305.c:112`](../../identity-and-security/security/vendored/libsodium/src/libsodium/crypto_secretstream/xchacha20poly1305/secretstream_xchacha20poly1305.c#L112) `crypto_secretstream_xchacha20poly1305_push`. Chunks cannot be reordered or removed from the middle, keys refresh by themselves and a final tag marks the true end.
- **Anonymous encryption to a public key**: [`src/libsodium/crypto_box/crypto_box_seal.c:25`](../../identity-and-security/security/vendored/libsodium/src/libsodium/crypto_box/crypto_box_seal.c#L25) `crypto_box_seal`. Anyone can encrypt for the server and only the server can read it. Good for form drops or backup keys.
- **Protected memory helpers**: [`src/libsodium/sodium/utils.c:636`](../../identity-and-security/security/vendored/libsodium/src/libsodium/sodium/utils.c#L636) `sodium_malloc`. Places secrets between guard pages, checks for overruns and wipes them on release; constant-time compare is in the same file.
- Use it to: hash passwords; encrypt messages to a public key; encrypt a large file in chunks; keep keys in protected memory
- Copy with it: `src/libsodium/crypto_pwhash`; `src/libsodium/crypto_box`; `src/libsodium/sodium`
- Needs: system or package-manager build of libsodium; a language binding
- Change: Do not copy C files. Install the library or a binding, call sodium_init once at start and choose hashing limits that suit your server.
- Watch out: Wrong arguments can abort the whole process. A failed memory lock is ignored. Your code must check for the final tag, or a cut-off stream looks complete. Password hashing uses a lot of memory on purpose, so limit parallel logins.

### anchore/grype

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/security/vendored/grype/) · [upstream](https://github.com/anchore/grype)

Matches the packages in an image, folder or SBOM against a vulnerability database. The top-level matching flow is local; version comparison and the matchers are upstream.

- **Matching flow**: [`grype/vulnerability_matcher.go:99`](../../identity-and-security/security/vendored/grype/grype/vulnerability_matcher.go#L99) `FindMatchesContext`. Runs a matcher per package type, survives a crash in one matcher, then applies ignore rules, VEX and a fail-on-severity check.
- **Version comparison for many ecosystems**: [`grype/version/version.go:117`](../../identity-and-security/security/vendored/grype/grype/version/version.go#L117) `Compare`. Gives each format its own rules (deb, rpm, apk, Python, Maven, Ruby, Go and more), which plain semver code gets wrong.
- **Fallback comparison for odd versions**: [`grype/version/fuzzy_constraint.go:25`](../../identity-and-security/security/vendored/grype/grype/version/fuzzy_constraint.go#L25) `newFuzzyConstraint`. Handles version ranges when the format is unknown.
- Use it to: check an SBOM for known CVEs; compare package versions across ecosystems; fail a build on severity
- Copy with it: `grype/search`; `grype/distro`
- Needs: github.com/anchore/syft; grype vulnerability database; Go
- Change: Use the CLI in CI, or import grype as a library when you already have an SBOM. For version comparison alone, import grype/version.
- Watch out: Non-fatal matcher errors are only logged, so a result can be incomplete without failing. It needs a downloaded database and Syft package data. The local copy does not compile alone.

### aquasecurity/trivy

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/security/vendored/trivy/) · [upstream](https://github.com/aquasecurity/trivy)

One scanner for vulnerabilities, secrets and misconfigurations in images, file systems and clusters. The local copy has caching, reports and templates; scanners and detectors are upstream.

- **Secret scanner for large streams**: [`pkg/fanal/secret/scanner.go:525`](https://github.com/aquasecurity/trivy/blob/f698ead619065499739c2ee71d6dd648e958ff37/pkg/fanal/secret/scanner.go#L525) (upstream) `scanStream`. Reads in overlapping chunks, corrects line and byte positions, removes duplicate hits in the overlap and masks the secret before it is reported.
- **SARIF report writer**: [`pkg/report/sarif.go:45`](../../identity-and-security/security/vendored/trivy/pkg/report/sarif.go#L45) `SarifWriter`. Maps findings, severities and file paths to the format code-scanning tools read, with stable rule numbers and cleaned remote paths.
- **Cache key that knows when to expire**: [`pkg/cache/key.go:19`](../../identity-and-security/security/vendored/trivy/pkg/cache/key.go#L19) `CalcKey`. Hashes the item, analyzer versions, options and policy file contents, so changed rules never reuse an old result.
- **Finding filter with reasons kept**: [`pkg/result/filter.go:63`](../../identity-and-security/security/vendored/trivy/pkg/result/filter.go#L63) `FilterResult`. Applies severity, status, ignore file, VEX and policy rules, and keeps suppressed findings on record rather than hiding them.
- Use it to: scan images and dependencies for CVEs; write SARIF for GitHub code scanning; scan large files for secrets; ignore findings until a date
- Copy with it: `pkg/report`; `contrib/gitlab.tpl`; `contrib/junit.tpl`; `contrib/html.tpl`
- Needs: owenrumney/go-sarif; google/go-containerregistry; vulnerability database download
- Change: Run the binary or its CI action and read the JSON or SARIF output. Rewrite the small cache-key or SARIF code against your own finding type if you only need that part.
- Watch out: The local copy cannot scan anything alone. SARIF columns are always 1. A read error in the secret stream is logged and the partial result is used. One duplicate check compares fixed versions as plain text. Results depend on a fresh database.

### bitnami/sealed-secrets

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/security/vendored/sealed-secrets/) · [upstream](https://github.com/bitnami/sealed-secrets)

A Kubernetes controller and CLI. The CLI encrypts a Secret with the cluster's public key so it can sit in git; only the controller can decrypt it back into a normal Secret.

- **Public-key encryption for data of any size**: [`pkg/crypto/crypto.go:36`](../../identity-and-security/security/vendored/sealed-secrets/pkg/crypto/crypto.go#L36) `HybridEncrypt`. About a screen of standard-library code: a one-time AES-GCM key wrapped with RSA-OAEP, plus a label that ties the result to one name or namespace.
- **Scope label that stops a sealed value being moved**: [`pkg/apis/sealedsecrets/v1alpha1/sealedsecret_expansion.go:91`](../../identity-and-security/security/vendored/sealed-secrets/pkg/apis/sealedsecrets/v1alpha1/sealedsecret_expansion.go#L91) `EncryptionLabel`. Binds the ciphertext to namespace and name, to namespace only, or to nothing. Decrypting it under another name fails.
- **Registry of many private keys**: [`pkg/controller/keyregistry.go:27`](../../identity-and-security/security/vendored/sealed-secrets/pkg/controller/keyregistry.go#L27) `KeyRegistry`. Seals with the newest key and keeps the old ones for decryption, which is what makes key rotation safe.
- **Controller logic for turning sealed into real secrets**: [`pkg/controller/controller.go:632`](../../identity-and-security/security/vendored/sealed-secrets/pkg/controller/controller.go#L632) `Rotate`. Shows retry handling, refusal to overwrite Secrets it does not manage, and care to avoid leaking values through unauthenticated endpoints.
- Use it to: commit encrypted secrets to git; encrypt data for one server to open; rotate encryption keys
- Copy with it: `pkg/crypto`; `pkg/controller/keys.go`
- Needs: Go standard crypto; golang.org/x/crypto/ssh; k8s.io/client-go and apimachinery (controller only)
- Change: For your own app copy only pkg/crypto and choose your own label, such as the tenant ID. For Kubernetes install the released controller instead of building one.
- Watch out: Decryption tries every key in turn. Losing the controller's private keys makes all sealed values unreadable, so back them up. Rotate always encrypts again although its comment says otherwise, and as read it drops the data templates. The API types and the CLI package are not in the local copy.

### crowdsecurity/crowdsec

**Adapt** · `MIT` · [local copy](../../identity-and-security/security/vendored/crowdsec/) · [upstream](https://github.com/crowdsecurity/crowdsec)

Reads logs, spots abuse with leaky buckets and publishes block decisions that a firewall or proxy plugin enforces. API code is local; the detection engine and parsers are upstream.

- **Leaky-bucket detector**: [`pkg/leakybucket/bucket.go:122`](../../identity-and-security/security/vendored/crowdsec/pkg/leakybucket/bucket.go#L122) `LeakRoutine`. Each source gets a bucket that drains over time and raises an alert when it overflows, with timed and conditional variants. A good base for login or abuse alerts.
- **TLS certificate hot reload**: [`pkg/apiserver/certreloader.go:22`](../../identity-and-security/security/vendored/crowdsec/pkg/apiserver/certreloader.go#L22) `certReloader`. Small and nearly standalone: checks for changes at handshake time at most every 10 seconds and keeps the old certificate if the new pair is half written.
- **Splits a batch by count and size**: [`pkg/apiserver/apic.go:518`](../../identity-and-security/security/vendored/crowdsec/pkg/apiserver/apic.go#L518) `splitSignals`. Keeps each upload under both an item limit and a byte limit and drops single items that are too large.
- **IP range to sortable numbers**: [`pkg/types/ip.go:37`](../../identity-and-security/security/vendored/crowdsec/pkg/types/ip.go#L37) `Addr2Ints`. Turns IPv4 and IPv6 ranges into signed integers so a normal SQL index can answer whether an address is blocked.
- Use it to: block abusive IP addresses; detect login guessing from logs; reload TLS certificates without restart; store IP ranges in SQL
- Copy with it: `pkg/exprhelpers`
- Needs: sirupsen/logrus; expr-lang/expr; ent (database); Go
- Change: Run the agent plus one of its enforcement plugins, and write a scenario for your own log format. Copy the certificate reloader directly, replacing logrus with your logger.
- Watch out: Uploading stops at the first failed batch, so later signals are lost. Every live bucket uses a goroutine. The IP number mapping is custom, so read and write with the same function. By default it can share signals with the central service; check that setting.

### dependency-check/DependencyCheck

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/security/vendored/DependencyCheck/) · [upstream](https://github.com/dependency-check/DependencyCheck)

Finds known vulnerabilities in Java and other dependencies by guessing each library's CPE name from its evidence and looking it up in a local copy of the NVD. The engine is local; analyzers and database code are upstream.

- **Phased analysis engine**: [`core/src/main/java/org/owasp/dependencycheck/Engine.java:601`](../../identity-and-security/security/vendored/DependencyCheck/core/src/main/java/org/owasp/dependencycheck/Engine.java#L601) `analyzeDependencies`. Runs analyzers in ordered phases, in parallel where each allows it, collects non-fatal errors and falls back to older local data if an update fails.
- **Matches evidence to a CPE and version**: [`core/src/main/java/org/owasp/dependencycheck/analyzer/CPEAnalyzer.java:285`](../../identity-and-security/security/vendored/DependencyCheck/core/src/main/java/org/owasp/dependencycheck/analyzer/CPEAnalyzer.java#L285) `determineIdentifiers`. Ranks exact, broad and best-guess matches by how strong the evidence is. Useful when a file has no package manager data.
- **Tolerant version parser**: [`core/src/main/java/org/owasp/dependencycheck/utils/DependencyVersion.java:45`](../../identity-and-security/security/vendored/DependencyCheck/core/src/main/java/org/owasp/dependencycheck/utils/DependencyVersion.java#L45) `DependencyVersion`. Splits messy version text into parts and compares them, treating trailing zeros as equal.
- Use it to: scan Java libraries for CVEs; match a library to its CPE name; run analyzers in phases
- Copy with it: `core/src/main/java/org/owasp/dependencycheck/AnalysisTask.java`
- Needs: Java; NVD API key (recommended); H2 or another SQL database; Lucene
- Change: Use the Maven, Gradle or CLI release with a suppression file. Keep the NVD data directory between CI runs.
- Watch out: Name guessing gives false positives and false negatives, which its own log message states. If an update fails it continues on old data and reports that as an error in the collection. An analyzer may run for 180 minutes by default. DependencyVersion treats 1.0 and 1.0.0 as equal but gives them different hash codes, so do not use it as a hash key.

### external-secrets/external-secrets

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/security/vendored/external-secrets/) · [upstream](https://github.com/external-secrets/external-secrets)

A Kubernetes operator that reads secrets from Vault or a cloud provider and keeps matching Kubernetes Secrets up to date. The local copy has the template engine and commands; controllers and providers are upstream.

- **Main sync loop**: [`pkg/controllers/externalsecret/externalsecret_controller.go:179`](../../identity-and-security/security/vendored/external-secrets/pkg/controllers/externalsecret/externalsecret_controller.go#L179) `Reconcile`. Skips work only when the refresh time has not passed and the target Secret still matches its stored hash, checks ownership before deleting, and keeps template errors vague because they could contain secrets.
- **Puts certificate chains in order**: [`runtime/template/v2/pem_chain.go:62`](../../identity-and-security/security/vendored/external-secrets/runtime/template/v2/pem_chain.go#L62) `fetchX509CertChains`. Sorts a pile of PEM certificates from leaf to root and reports loops or unrelated certificates. Easy to lift into any Go service.
- **Safe rendering of user templates**: [`runtime/template/v2/template.go:419`](../../identity-and-security/security/vendored/external-secrets/runtime/template/v2/template.go#L419) `parseTargetPath`. Missing keys are errors, output size is bounded and array indexes in target paths are capped, so a template cannot use unlimited memory.
- **Undo queue for generated credentials**: [`runtime/statemanager/statemanager.go:43`](../../identity-and-security/security/vendored/external-secrets/runtime/statemanager/statemanager.go#L43) `Manager`. Keeps commit and rollback steps so a failed sync does not leave unused credentials behind.
- Use it to: sync vault secrets into Kubernetes; refresh credentials on a schedule; convert PEM certificates to PKCS12
- Copy with it: `runtime/template/v2`
- Needs: controller-runtime; k8s.io/client-go; Go template engine
- Change: Install the operator with its Helm chart and write SecretStore objects. Copy only the certificate or template helpers for non-Kubernetes code.
- Watch out: Certificate ordering is not trust checking. Certificates without key identifiers are treated as related, and duplicates cause an error. The client cache holds one client per provider type, so alternating stores rebuild it. Templates can still use CPU time.

### falcosecurity/falco

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/security/vendored/falco/) · [upstream](https://github.com/falcosecurity/falco)

Watches Linux system calls and raises alerts from rules, for hosts and Kubernetes. The app shell, config and chart are local; the rule engine and outputs are upstream, and the default rules live in the falcosecurity/rules repository.

- **Safe config reload**: [`userspace/falco/app/restart_handler.cpp:155`](../../identity-and-security/security/vendored/falco/userspace/falco/app/restart_handler.cpp#L155) `watcher_loop`. Waits for file changes to settle, does a trial load and restarts only if it passes and nothing changed meanwhile. A bad config never replaces a working one.
- **Alert queue with a watchdog**: [`userspace/falco/falco_outputs.cpp:18`](../../identity-and-security/security/vendored/falco/userspace/falco/falco_outputs.cpp#L18) `falco_outputs`. Sends alerts from one worker thread through a bounded queue, so a stuck webhook or program cannot stop detection.
- **Macro expansion in rule conditions**: [`userspace/engine/filter_macro_resolver.cpp:42`](../../identity-and-security/security/vendored/falco/userspace/engine/filter_macro_resolver.cpp#L42) `filter_macro_resolver`. Replaces named macros inside a parsed condition and reports unknown names and reference loops.
- **Reports its own data loss**: [`userspace/falco/event_drops.cpp:53`](../../identity-and-security/security/vendored/falco/userspace/falco/event_drops.cpp#L53) `process_event`. Compares drop counters each second and alerts when the share is too high, limited by a token bucket.
- Use it to: alert on suspicious container activity; reload config safely when files change; send alerts without blocking the app; expand macros in a rule language
- Copy with it: `userspace/falco/app/restart_handler.h`; `userspace/falco/app/reload_state.cpp`; `userspace/falco/app/reload_state.h`; `userspace/falco/app/signals.h`
- Needs: falcosecurity/libs; Linux with eBPF or a kernel module; oneTBB queue
- Change: Install with the Helm chart and tune the rules in YAML. For another service, rewrite the reload loop in your language: wait, trial load, then swap.
- Watch out: When the alert queue is full new alerts are dropped, and only the first drop is logged. Reload watching works on Linux only, and its thread stops for good after some errors. It needs high privileges on the host. The engine is not in the local copy.

### github/codeql

**Adapt** · `MIT` · [local copy](../../identity-and-security/security/vendored/codeql/) · [upstream](https://github.com/github/codeql)

The query libraries and security queries behind GitHub code scanning. The local copy holds only config scripts and sample snippets; the query libraries are upstream.

- **Model of routes that lack rate limiting**: [`javascript/ql/lib/semmle/javascript/security/dataflow/MissingRateLimiting.qll:95`](https://github.com/github/codeql/blob/ccd3eda728b17545911a130c6803d9b93aaed12a/javascript/ql/lib/semmle/javascript/security/dataflow/MissingRateLimiting.qll#L95) (upstream) `RateLimitingMiddleware`. Lists what counts as expensive work and which npm limiters protect a route. Extend one class to teach it your own limiter.
- **Template for a source-to-sink check**: [`javascript/ql/lib/semmle/javascript/security/dataflow/SqlInjectionQuery.qll:16`](https://github.com/github/codeql/blob/ccd3eda728b17545911a130c6803d9b93aaed12a/javascript/ql/lib/semmle/javascript/security/dataflow/SqlInjectionQuery.qll#L16) (upstream) `SqlInjectionConfig`. A very short data-flow rule with source, sink and cleaner parts; copy its shape for a company-specific rule.
- **Keeps copied files identical**: [`config/sync-files.py:73`](../../identity-and-security/security/vendored/codeql/config/sync-files.py#L73) `check_group`. A standalone Python script that fails CI when files that must match have drifted, and can copy the newest version over the rest.
- Use it to: find injection bugs in your code; find API routes without rate limits; write a custom code-scanning rule; keep duplicated files in sync
- Copy with it: `config/identical-files.json`
- Needs: CodeQL CLI (separate licence); Python 3 for the script
- Change: Turn on code scanning with the standard query packs, then add a small pack with your own subclass or rule. For the sync script, replace the C# file search and the JSON list.
- Watch out: The MIT licence covers the queries, not the CodeQL engine, whose terms limit use on private code; check them first. The rate-limit rule knows only the listed packages, so a custom or proxy-level limiter is reported as missing until modelled. The sync script overwrites files when given a master file or --latest, leaving a backup ending in ~.

### gitleaks/gitleaks

**Adapt** · `MIT` · [local copy](../../identity-and-security/security/configs/gitleaks-default/) · [core code](../../identity-and-security/security/vendored/gitleaks/) · [upstream](https://github.com/gitleaks/gitleaks)

Scans files and git history for API keys and passwords using a large rule file plus entropy checks. The local copy holds the rule file and config loader; the scanning engine is upstream.

- **Rule set of 222 secret patterns**: [`config/gitleaks.toml`](../../identity-and-security/security/configs/gitleaks-default/config/gitleaks.toml). Each rule has a pattern plus keywords, and many have an entropy limit or allowlist, so it can also feed your own scanner or log redactor.
- **Detection engine**: [`detect/detect.go:276`](../../identity-and-security/security/vendored/gitleaks/detect/detect.go#L276) `DetectContext`. Looks for keywords first and runs only the matching patterns, then applies entropy, allowlists, inline ignore comments and a baseline of known findings.
- **Finds secrets hidden by encoding**: [`detect/codec/decoder.go:10`](../../identity-and-security/security/vendored/gitleaks/detect/codec/decoder.go#L10) `Decoder`. Decodes base64, hex, percent and unicode text in place, repeats to a set depth and maps a hit back to its position in the original text.
- **Config loading with extension**: [`config/config.go:109`](../../identity-and-security/security/configs/gitleaks-default/config/config.go#L109) `Translate`. Lets a project extend the default rules, turn some off and add allowlists without copying the whole file.
- Use it to: find leaked secrets in a repo; block secrets in a pre-commit hook; redact keys from logs or uploads
- Copy with it: `config/allowlist.go`; `config/rule.go`; `config/utils.go`
- Needs: github.com/zricethezav/gitleaks/v8; spf13/viper; Aho-Corasick matcher
- Change: Run the released binary in CI with your own TOML that extends the default. To scan inside a Go service, import the v8 module and turn redaction on.
- Watch out: Config depth is a package-level counter that only goes up, so loading a second config in one process can skip steps. Extending from a URL is an empty stub. A bad custom pattern panics. Raw secrets can appear in debug or trace logs unless redaction is set. Lockfiles and node_modules are skipped by default. Rules use Go regex syntax and may need changes elsewhere.

### smallstep/certificates

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/security/vendored/certificates/) · [upstream](https://github.com/smallstep/certificates)

An online certificate authority for internal TLS and SSH, with ACME and short-lived certificates. The name-policy engine and API are local; the authority, ACME and client code are upstream.

- **Allow and deny rules for certificate names**: [`policy/engine.go:93`](../../identity-and-security/security/vendored/certificates/policy/engine.go#L93) `NamePolicyEngine`. Checks DNS names, IPs, emails, URIs and SSH principals. Deny wins, and once any allow rule exists a name type without a rule is refused.
- **Name checks behind the engine**: [`policy/validate.go:24`](../../identity-and-security/security/vendored/certificates/policy/validate.go#L24) `validateNames`. Handles wildcards and international names, and a wildcard rule matches exactly one level. It has tests beside it.
- **Certificate renewal in the background**: [`ca/renew.go:20`](../../identity-and-security/security/vendored/certificates/ca/renew.go#L20) `TLSRenewer`. Renews at about two thirds of the lifetime with random delay, retries on failure and swaps the certificate while the server runs.
- **ACME challenge checks**: [`acme/challenge.go:152`](../../identity-and-security/security/vendored/certificates/acme/challenge.go#L152) `http01Validate`. Shows correct HTTP, DNS and TLS-ALPN checks with limited body size and constant-time comparison.
- Use it to: run a private certificate authority; renew TLS certificates without restart; limit which names a certificate may have; validate ACME challenges
- Copy with it: `policy/options.go`; `policy/ssh.go`; `policy/x509.go`
- Needs: go.step.sm/crypto; golang.org/x/net/idna; golang.org/x/crypto/ssh
- Change: Run step-ca as a service and use its Go client for renewal. Copy the policy folder if you only need host or name allowlists.
- Watch out: With only deny rules, every other name is allowed. There is no cap on the number of comparisons, as a TODO notes. A client cannot renew once its certificate has expired. Parts of the policy code come from Go's source, so keep that notice.

### tink-crypto/tink

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/security/vendored/tink/) · [upstream](https://github.com/tink-crypto/tink)

Google's crypto library with hard-to-misuse APIs. This repository is retired: work moved to one repository per language under github.com/tink-crypto. The local copy has the PRF package and examples; encryption and key handling are upstream.

- **Envelope encryption with a KMS**: [`go/aead/kms_envelope_aead.go:33`](../../identity-and-security/security/vendored/tink/go/aead/kms_envelope_aead.go#L33) `KMSEnvelopeAEAD`. Uses a fresh data key for each message and lets the KMS wrap only that key, so the master key never leaves the KMS.
- **Decrypt with any key in the set**: [`go/aead/aead_factory.go:40`](../../identity-and-security/security/vendored/tink/go/aead/aead_factory.go#L40) `wrappedAead`. Adds a key ID to each message, encrypts with the primary key and still reads messages made with older keys.
- **Key set management**: [`go/keyset/manager.go:29`](../../identity-and-security/security/vendored/tink/go/keyset/manager.go#L29) `Manager`. Adds, disables and promotes keys with checks that stop you removing the primary one.
- **Command-line envelope encryption sample**: [`python/examples/envelope_aead/envelope_cli.py:43`](../../identity-and-security/security/vendored/tink/python/examples/envelope_aead/envelope_cli.py#L43) `main`. Shows the whole flow from loading KMS credentials to writing an encrypted file.
- Use it to: encrypt database fields with a cloud KMS; rotate encryption keys without re-encrypting; manage a set of keys
- Copy with it: `go/prf`
- Needs: github.com/tink-crypto/tink-go (current home); a cloud KMS account
- Change: Import the current per-language library rather than this repository. Use the code here to understand the design, and pass a record ID as associated data so values cannot be swapped between rows.
- Watch out: No new fixes land here and its pinned dependencies are old. Every encrypt or decrypt makes a KMS call, which adds delay and cost. The key manager has no lock and shares its key set with handles made from it. Local Go code does not compile alone.

### zaproxy/zaproxy

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/security/vendored/zaproxy/) · [upstream](https://github.com/zaproxy/zaproxy)

A web application security scanner. The local copy has the Docker scan scripts used in CI; the Java scanner is upstream.

- **Passive scan script for CI**: [`docker/zap-baseline.py:232`](../../identity-and-security/security/vendored/zaproxy/docker/zap-baseline.py#L232) `main`. Builds a scan plan from command options, crawls the site, and only observes responses rather than sending test attacks. Exit codes tell CI whether to fail.
- **Alert rules file**: [`docker/zap_common.py:148`](../../identity-and-security/security/vendored/zaproxy/docker/zap_common.py#L148) `load_config`. A simple tab-separated file sets each alert to ignore, info, warn or fail, with URL patterns that are out of scope.
- **Hook points in the scan**: [`docker/zap_common.py:117`](../../identity-and-security/security/vendored/zaproxy/docker/zap_common.py#L117) `trigger_hook`. Lets a project add login steps or change options without editing the scan script.
- **Paged alert download**: [`docker/zap_common.py:516`](../../identity-and-security/security/vendored/zaproxy/docker/zap_common.py#L516) `zap_get_alerts`. Fetches alerts in pages, drops informational ones and those out of scope, and groups them by rule.
- Use it to: scan your own web app in CI; set pass or fail rules for scan alerts; add hooks to a scan script
- Copy with it: `docker`
- Needs: ZAP Docker image; python zapv2 client; Java 17 for the core
- Change: Use the official Docker image, keep a rules file in your repo and run the baseline scan against staging. Scan only sites you own or have permission to test.
- Watch out: The scripts turn the API key off and listen on all addresses, so keep that port private. The spider and active-scan loops have no time limit of their own. Later alert pages leave out the base URL filter. A hook with one argument must change it in place because its return value is ignored.

### mCaptcha/mCaptcha

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/mCaptcha/mCaptcha)

A self-hosted CAPTCHA in Rust. The visitor's browser solves a small computing puzzle whose difficulty rises with traffic.

- **Difficulty levels from traffic numbers**: [`src/api/v1/mcaptcha/easy.rs:67`](https://github.com/mCaptcha/mCaptcha/blob/b215a411ed3e53e3c5d77465f73b40d35986ec93/src/api/v1/mcaptcha/easy.rs#L67) (upstream) `calculate`. Turns average, peak and breaking-point traffic into three difficulty steps, so site owners do not choose raw numbers.
- **Checks the solved puzzle**: [`src/api/v1/pow/verify_pow.rs:50`](https://github.com/mCaptcha/mCaptcha/blob/b215a411ed3e53e3c5d77465f73b40d35986ec93/src/api/v1/pow/verify_pow.rs#L50) (upstream) `verify_pow`. Verifies the work and returns a token that your server checks later; it also records solve time to help tune difficulty.
- Use it to: protect a form from bots without tracking; raise puzzle difficulty under heavy traffic
- Needs: mCaptcha server; Postgres or MariaDB
- Change: Run it as a separate service and call its HTTP API from your form handler. Do not copy code into a closed product.
- Watch out: AGPL: changes to a hosted copy must be shared. The timing-based setup path looks wrong as read: it unwraps the top-level value only when that value is missing, which would panic. It uses the direct peer address, so visitors behind a proxy may look like one. Puzzles slow bots but do not prove a human.

### openbao/openbao

**Reference only** · `MPL-2.0` · link only · [upstream](https://github.com/openbao/openbao)

A community fork of HashiCorp Vault: a server that stores secrets, issues short-lived credentials and encrypts data for apps.

- **Splits a key into shares**: [`sdk/helper/shamir/shamir.go:205`](https://github.com/openbao/openbao/blob/dea3e2b824711d4366b9c094e49a9d2612d2a17a/sdk/helper/shamir/shamir.go#L205) (upstream) `Split`. Creates up to 255 shares of which a chosen number rebuild the secret, using a secure random source and arithmetic written to avoid timing leaks.
- **Rebuilds the key from shares**: [`sdk/helper/shamir/shamir.go:264`](https://github.com/openbao/openbao/blob/dea3e2b824711d4366b9c094e49a9d2612d2a17a/sdk/helper/shamir/shamir.go#L264) (upstream) `Combine`. Rejects duplicate or uneven shares before rebuilding.
- Use it to: run a central secret store; split a master key between people
- Needs: OpenBao server; Go client library
- Change: Run the server and use its HTTP API or client library. MPL works per file: if you import the Shamir package, keep its files under MPL and publish any changes to them.
- Watch out: Combine cannot tell that shares are wrong or too few; it just returns wrong bytes, so store a check value beside the secret. Running the server means planning for unsealing, backups and upgrades.

### OWASP/CheatSheetSeries

**Reference only** · `CC-BY-SA-4.0` · link only · [upstream](https://github.com/OWASP/CheatSheetSeries)

Short written guides on how to build common security features correctly. There is no library to install.

- **Password storage settings**: [`cheatsheets/Password_Storage_Cheat_Sheet.md`](https://github.com/OWASP/CheatSheetSeries/blob/6eaae8a8402804ad47bc256de084db8a4d1ad569/cheatsheets/Password_Storage_Cheat_Sheet.md) (upstream). Gives minimum settings for Argon2id, scrypt, bcrypt and PBKDF2, so you can configure a hashing library without guessing.
- **Safe outgoing requests**: [`cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md`](https://github.com/OWASP/CheatSheetSeries/blob/6eaae8a8402804ad47bc256de084db8a4d1ad569/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md) (upstream). Separates the allowlist case from the any-URL case and covers address checks, DNS changes, network rules and cloud metadata.
- Use it to: choose password hashing settings; fetch user-supplied URLs safely; write a security checklist
- Change: Read it while designing and link to it from your docs. Implement the advice in your own code.
- Watch out: The text is share-alike: copied passages need credit and the same licence. Recommended numbers change over time, so check the live page.

### OWASP/Top10

**Reference only** · `CC-BY-SA-4.0` · link only · [upstream](https://github.com/OWASP/Top10)

The OWASP list of the ten most serious web application risks, as Markdown pages for each edition, including 2025. It is a document, not code.

- **Access control risk page**: [`2025/docs/en/A01_2025-Broken_Access_Control.md`](https://github.com/OWASP/Top10/blob/3a31f35346c3f4e90f350395124382fa53af2afe/2025/docs/en/A01_2025-Broken_Access_Control.md) (upstream). The top risk in the 2025 list. Its failure list turns easily into review questions for each API route.
- **Error handling risk page**: [`2025/docs/en/A10_2025-Mishandling_of_Exceptional_Conditions.md`](https://github.com/OWASP/Top10/blob/3a31f35346c3f4e90f350395124382fa53af2afe/2025/docs/en/A10_2025-Mishandling_of_Exceptional_Conditions.md) (upstream). New in 2025: covers code that fails open or leaks details when something goes wrong, which reviews often skip.
- Use it to: build a security review checklist; label findings by risk type
- Change: Use the category codes as labels in your tracker and write your own checklist from the pages.
- Watch out: Share-alike licence applies to copied text. It is an awareness list, not a full test standard. The 2021 and 2025 numbers differ, so always name the edition.

### renovatebot/renovate

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/renovatebot/renovate)

A bot that finds outdated dependencies in a repository and opens pull requests, across many package managers.

- **Holds back risky new releases**: [`lib/workers/repository/process/lookup/filter-checks.ts:125`](https://github.com/renovatebot/renovate/blob/8cb702a6c78a29b65b8e133c6e7d042a669250fe/lib/workers/repository/process/lookup/filter-checks.ts#L125) (upstream) `filterInternalChecks`. Goes from newest to oldest and picks the first release that is old enough and trusted enough, which lowers the chance of taking a bad or hijacked package.
- **Which updates the waiting period covers**: [`lib/workers/repository/process/lookup/filter-checks.ts:28`](https://github.com/renovatebot/renovate/blob/8cb702a6c78a29b65b8e133c6e7d042a669250fe/lib/workers/repository/process/lookup/filter-checks.ts#L28) (upstream) `isMinimumReleaseAgeApplicable`. States plainly that pins, bumps, rollbacks, replacements and lockfile updates are not covered.
- Use it to: update dependencies automatically; wait before taking new releases
- Needs: Renovate app, CLI or Docker image; Node.js
- Change: Install the hosted app or run the container on a schedule, and set minimumReleaseAge in the repo config. Do not copy its source into closed code.
- Watch out: AGPL covers the source. Lockfile updates skip the waiting period, so new transitive packages can still arrive at once. In timestamp-optional mode, a release with no date passes with only a warning.

### semgrep/semgrep

**Reference only** · `LGPL-2.1` · link only · [upstream](https://github.com/semgrep/semgrep)

A fast code scanner for many languages whose rules look like the code they match. The engine is OCaml with a Python command line.

- **Data-flow rule runner**: [`src/engine/OSS_match_tainting_mode.ml:289`](https://github.com/semgrep/semgrep/blob/1ddf67633d7d8330ca701918e1904a750772017c/src/engine/OSS_match_tainting_mode.ml#L289) (upstream) `check_rule`. Runs a source-to-sink rule over each function, object set-up and top-level code, then removes duplicate matches and keeps a trace for the report.
- **How rule matches become sources and sinks**: [`src/engine/Match_taint_spec.ml:24`](https://github.com/semgrep/semgrep/blob/1ddf67633d7d8330ca701918e1904a750772017c/src/engine/Match_taint_spec.ml#L24) (upstream) `Taint_spec_match`. Its opening notes explain why position ranges are compared by containment, which matters when writing accurate rules.
- Use it to: scan code for bug patterns in CI; write a code rule that looks like code; trace user input to a risky call
- Needs: semgrep CLI
- Change: Run the CLI as a separate tool in CI with your own YAML rules and read its JSON or SARIF. Do not copy engine code into your product.
- Watch out: LGPL applies to the engine. Public rule packs have their own licence, so check before selling a service on them. This open engine's cross-file limits were not checked here.

### wazuh/wazuh

**Reference only** · `GPL-2.0 (mixed)` · link only · [upstream](https://github.com/wazuh/wazuh)

A security monitoring platform with an agent on each host and a central server for log analysis, file integrity and vulnerability checks.

- **Live file change monitor**: [`src/syscheckd/src/run_realtime.c:192`](https://github.com/wazuh/wazuh/blob/80fe1c3d01d3be9af206794b4bfc4534336a0048/src/syscheckd/src/run_realtime.c#L192) (upstream) `realtime_process`. Reads Linux file events, merges repeats for the same path and, if the kernel queue overflows, warns and leaves the gap to the next full scan.
- **Adds folders to the watch list**: [`src/syscheckd/src/run_realtime.c:62`](https://github.com/wazuh/wazuh/blob/80fe1c3d01d3be9af206794b4bfc4534336a0048/src/syscheckd/src/run_realtime.c#L62) (upstream) `fim_add_inotify_watch`. Refuses to follow links unless told to and reports clearly when the system watch limit is reached.
- Use it to: detect changed files on servers; collect security events from many hosts
- Needs: Wazuh server and agents
- Change: Deploy it as a separate system and read alerts through its API or index. Use the overflow-then-rescan idea in your own watcher, but write that code yourself.
- Watch out: GPL-2.0 with mixed parts: do not copy code into a closed product. It is a large system to run. Live events can be lost until the next scheduled scan, and very large folder trees can hit the watch limit.

---
[← Application & Supply-Chain Security](./README.md) · [All best parts](../../BEST-PARTS.md)
