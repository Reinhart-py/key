# Best Parts: MCP Servers, SDKs & Gateways

What to reuse from each project, found by reading its code. 41 projects: 11 reuse as is, 24 adapt, 6 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Build an MCP server or client in Python | **modelcontextprotocol/python-sdk** [`src/mcp/client/client.py:232`](../../ai-and-agents/mcp/vendored/python-sdk/src/mcp/client/client.py#L232) | Official and complete on both sides, with the most careful process shutdown and OAuth client of this group. | Take PrefectHQ/fastmcp when you need login providers, OpenAPI import or middleware. |
| Build an MCP server in a compiled language | **modelcontextprotocol/go-sdk** [`mcp/streamable.go:47`](../../ai-and-agents/mcp/vendored/go-sdk/mcp/streamable.go#L47) | Official Go SDK with session ownership, rebinding checks and bounded resume in one package. | Take modelcontextprotocol/csharp-sdk for .NET or modelcontextprotocol/java-sdk for the JVM. |
| Fetch a URL given by a user or model without SSRF | **docker/mcp-gateway** [`pkg/remoteurl/remoteurl.go:238`](../../ai-and-agents/mcp/vendored/mcp-gateway/pkg/remoteurl/remoteurl.go#L238) | Checks at dial time and connects to the checked IP, uses only the Go standard library and has tests. | In Python use ssrf.py from PrefectHQ/fastmcp. modelcontextprotocol/registry has a smaller Go dialer that tries several addresses. |
| Let an agent query Postgres safely | **crystaldba/postgres-mcp** [`src/postgres_mcp/sql/safe_sql.py:111`](../../ai-and-agents/mcp/vendored/postgres-mcp/src/postgres_mcp/sql/safe_sql.py#L111) | Allow list of statements and functions on the real Postgres parser, plus a read-only transaction and timeout. | Take sql_guard.py from awslabs/mcp when user functions must work or writes are sometimes allowed. |
| Clean untrusted text before a model reads it | **github/github-mcp-server** [`pkg/sanitize/sanitize.go:22`](../../ai-and-agents/mcp/vendored/github-mcp-server/pkg/sanitize/sanitize.go#L22) | Removes hidden characters, HTML and code fence tricks and repeats after decoding entities. | For chat text in Persian or Arabic script, start from korotovsky/slack-mcp-server, which keeps joiners. |
| Offer MCP tools to an app that only speaks REST | **open-webui/mcpo** [`src/mcpo/utils/main.py:328`](../../ai-and-agents/mcp/vendored/mcpo/src/mcpo/utils/main.py#L328) | Creates a typed POST route and OpenAPI docs for each tool, with reconnect. | Going the other way, from a REST API to MCP tools, use RequestDirector in PrefectHQ/fastmcp. |
| Let MCP clients log in through GitHub, Google or Azure | **PrefectHQ/fastmcp** [`fastmcp_slim/fastmcp/server/auth/oauth_proxy/proxy.py:227`](../../ai-and-agents/mcp/vendored/fastmcp/fastmcp_slim/fastmcp/server/auth/oauth_proxy/proxy.py#L227) | Bridges clients that register themselves and providers that need one fixed app. | If only browser CORS is the problem, the small token proxy in googleapis/mcp-toolbox is enough. |
| Limit what an agent can do on a live system | **containers/kubernetes-mcp-server** [`pkg/kubernetes/accesscontrol_round_tripper.go:26`](../../ai-and-agents/mcp/vendored/kubernetes-mcp-server/pkg/kubernetes/accesscontrol_round_tripper.go#L26) | Puts the deny list in the HTTP layer, so a new tool cannot forget it. | To hide whole tools by group or read-only mode, use the inventory in github/github-mcp-server. |
| Put a stdio MCP server on the web | **supercorp-ai/supergateway** [`src/lib/processPool.ts:175`](../../ai-and-agents/mcp/vendored/supergateway/src/lib/processPool.ts#L175) | Limits, queues and restarts the child processes, and can keep users apart. | sparfenyuk/mcp-proxy if you want a much smaller bridge in Python. |
| Combine several MCP servers into one | **mcp-use/mcp-use** [`libraries/typescript/packages/server/src/mcp-proxy.ts:465`](../../ai-and-agents/mcp/vendored/mcp-use/libraries/typescript/packages/server/src/mcp-proxy.ts#L465) | Small, needs no database, and one dead server does not stop the rest. | metatool-ai/metamcp for a web UI, tool filters and warm connections; fix its connection reuse first. |
| Add login to a remote MCP server | **mcp-use/mcp-use** [`libraries/typescript/packages/server/src/oauth/proxy/runtime.ts:140`](../../ai-and-agents/mcp/vendored/mcp-use/libraries/typescript/packages/server/src/oauth/proxy/runtime.ts#L140) | Full OAuth proxy with one-time codes, token rotation and locks across instances. | redis/mcp-redis if you only need to check JWTs from a login provider you already run. |
| Connect to MCP servers that need OAuth | **modelcontextprotocol/typescript-sdk** [`packages/client/src/client/auth.ts:194`](../../ai-and-agents/mcp/vendored/typescript-sdk/packages/client/src/client/auth.ts#L194) | Official client login with discovery, registration, refresh and login-server checks. | modelcontextprotocol/rust-sdk for Rust. |
| Turn a REST API into MCP tools | **makenotion/notion-mcp-server** [`src/openapi-mcp-server/openapi/parser.ts:11`](../../ai-and-agents/mcp/vendored/notion-mcp-server/src/openapi-mcp-server/openapi/parser.ts#L11) | Builds the tools from an OpenAPI file and copes with circular schemas and file uploads. | Write tools by hand with modelcontextprotocol/typescript-sdk when the API is large, because every tool carries all schemas. |
| Ask the user before a risky tool call | **supabase/mcp** [`packages/mcp-server-supabase/src/tools/confirmation.ts:312`](../../ai-and-agents/mcp/vendored/supabase-mcp/packages/mcp-server-supabase/src/tools/confirmation.ts#L312) | Ties the approval to the exact arguments and handles declined, cancelled and expired. | eqtylab/mcp-guardian to study approval in a separate proxy, without changing the server. |
| Fetch URLs that a user or server supplied | **modelcontextprotocol/inspector** [`core/mcp/node/fetchGuard.ts:701`](../../ai-and-agents/mcp/vendored/inspector/core/mcp/node/fetchGuard.ts#L701) | Checks each redirect and connects only to the address it checked. | sooperset/mcp-atlassian for Python. For a public server, also block private networks. |
| Let an agent use a browser | **microsoft/playwright-mcp** [`index.js:19`](../../ai-and-agents/mcp/vendored/playwright-mcp/index.js#L19) | Ready to install, and one function embeds it in your own server. | ChromeDevTools/chrome-devtools-mcp for performance traces, or to copy its page-settling and snapshot code. |

## Every project

### brave/brave-search-mcp-server

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/brave-search-mcp-server/) · [upstream](https://github.com/brave/brave-search-mcp-server)

TypeScript MCP server with one folder per Brave Search endpoint. Runs over stdio or an Express Streamable HTTP endpoint with sessions.

- **Express session manager for Streamable HTTP**: [`src/protocols/http.ts:44`](../../ai-and-agents/mcp/vendored/brave-search-mcp-server/src/protocols/http.ts#L44) `createTransportManager`. Expires sessions after 30 idle minutes but never while a response is open, returns undefined for unknown IDs so the caller sends 404, supports stateless mode, and its timer does not keep the process alive.
- **DNS rebinding guard**: [`src/protocols/rebinding.ts:106`](../../ai-and-agents/mcp/vendored/brave-search-mcp-server/src/protocols/rebinding.ts#L106) `createDnsRebindingGuard`. Compares parsed origins, not strings, handles IPv6 and default ports, fails closed on malformed hosts, and returns the 403 JSON-RPC error the MCP spec asks for. Requests without Origin pass, as non-browser clients send none.
- Use it to: give an agent web search; block DNS rebinding on a local MCP server; manage MCP HTTP sessions in Express; expire idle MCP sessions
- Copy with it: `src/utils.ts`; `src/config.ts`; `src/server.ts`
- Needs: @modelcontextprotocol/sdk 1.32.2; express 5; zod 4; Brave Search API key
- Change: Copy the two protocol files and isLoopbackHostname from utils.ts. Swap config for your own settings and createMcpServer for your server factory, and add authentication.
- Watch out: The /mcp endpoint has no authentication; the server only warns when bound beyond loopback. Host checking is off until allowedHosts is set. No limit on the number of sessions. The search client has no timeout, retry or rate limiting, which a TODO in the code confirms.

### microsoft/playwright-mcp

**Reuse as is** · `Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/playwright-mcp/) · [upstream](https://github.com/microsoft/playwright-mcp)

Thin package around the browser tools that ship inside playwright-core. This repo holds only the start command, one exported function and the config type.

- **Start the browser server from code**: [`index.js:19`](../../ai-and-agents/mcp/vendored/playwright-mcp/index.js#L19) `createConnection`. One exported function, so you can host the browser tools in your own process. The code behind it is in playwright-core.
- **Config options**: [`config.d.ts:33`](../../ai-and-agents/mcp/vendored/playwright-mcp/config.d.ts#L33) `Config`. Typed list of the settings: browser, in-memory or saved profile, and which tool groups to switch on.
- Use it to: let an agent drive a browser; embed browser tools in your own MCP server
- Copy with it: `package.json`
- Needs: playwright and playwright-core, pinned to a 1.67.0 alpha
- Change: Install the package instead of copying files. To change a tool, work in the Playwright repo under packages/playwright-core/src/tools/mcp.
- Watch out: There is no tool code here to copy. It depends on an alpha Playwright build and on an internal bundle path, so keep both versions as pinned. The tool code itself was not read.
- README says otherwise: The repo reads like the browser server, but its source is in the Playwright repo.

### modelcontextprotocol/csharp-sdk

**Reuse as is** · `MIT AND Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/csharp-sdk/) · [upstream](https://github.com/modelcontextprotocol/csharp-sdk)

The official .NET MCP SDK. The ASP.NET Core part turns POST, GET and DELETE on one endpoint into MCP sessions or stateless calls and serves both the older initialize handshake and the 2026-07-28 per-request protocol. The core package (client, server, OAuth) is separate.

- **Streamable HTTP endpoint**: [`src/ModelContextProtocol.AspNetCore/StreamableHttpHandler.cs:70`](../../ai-and-agents/mcp/vendored/csharp-sdk/src/ModelContextProtocol.AspNetCore/StreamableHttpHandler.cs#L70) `HandlePostRequestAsync`. Checks Accept, protocol version and headers, echoes the JSON-RPC id in every error once the body parses, turns bad UTF-8 values into 400 rather than 500, delays the status line until the first message is known, and returns 202 with no Content-Type when nothing was written.
- **Session ownership check**: [`src/ModelContextProtocol.AspNetCore/StreamableHttpHandler.cs:247`](../../ai-and-agents/mcp/vendored/csharp-sdk/src/ModelContextProtocol.AspNetCore/StreamableHttpHandler.cs#L247) `GetSessionAsync`. Binds a session to the user claim (type, value and issuer) that created it and returns 403 for anyone else, so a leaked session id is not enough. Refuses signed-in users that have no usable id claim.
- **Session migration between nodes**: [`src/ModelContextProtocol.AspNetCore/StreamableHttpHandler.cs:405`](../../ai-and-agents/mcp/vendored/csharp-sdk/src/ModelContextProtocol.AspNetCore/StreamableHttpHandler.cs#L405) `TryMigrateSessionAsync`. One lock per session id with a second lookup after the lock, so parallel requests that land on a new node rebuild the session once. You supply the handler that decides whether to allow it.
- **OAuth client for MCP**: [`src/ModelContextProtocol.Core/Authentication/ClientOAuthProvider.cs:20`](../../ai-and-agents/mcp/vendored/csharp-sdk/src/ModelContextProtocol.Core/Authentication/ClientOAuthProvider.cs#L20) `ClientOAuthProvider`. Handles 401 and insufficient_scope 403, resource metadata discovery, PKCE, client registration, state and RFC 9207 issuer checks, and a lock so parallel callers refresh an expired token only once.
- Use it to: build an MCP server in ASP.NET Core; serve MCP over streamable HTTP in C#; OAuth client for remote MCP servers in .NET; move an MCP session between server instances
- Copy with it: `src/ModelContextProtocol.AspNetCore/StatefulSessionManager.cs`; `src/ModelContextProtocol.AspNetCore/StreamableHttpSession.cs`; `src/ModelContextProtocol.AspNetCore/HttpServerTransportOptions.cs`; `src/ModelContextProtocol.AspNetCore/IdleTrackingBackgroundService.cs`; `src/ModelContextProtocol.AspNetCore/UserIdClaim.cs`; `src/ModelContextProtocol.AspNetCore/SseEventStreamReaderExtensions.cs`
- Needs: ASP.NET Core on net10.0 or net11.0; ModelContextProtocol.Core; Microsoft.Extensions.AI.Abstractions
- Change: Use the NuGet packages ModelContextProtocol and ModelContextProtocol.AspNetCore. The handler uses internal types from Core, so copying the file alone will not compile. Choose SessionMode deliberately: Stateless needs no session store.
- Watch out: Stateful session options and resumable streams are marked obsolete in the code (MCP9006). In Stateful mode, 2026-07-28 clients are refused so they fall back to initialize. Only one standalone GET stream per session. The client OAuth default accepts an authorization reply without iss when the server does not advertise it (noted in the code). The local folder holds the ASP.NET Core part, not Core.

### modelcontextprotocol/go-sdk

**Reuse as is** · `MIT AND Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/go-sdk/) · [upstream](https://github.com/modelcontextprotocol/go-sdk)

The official Go MCP SDK, maintained with Google. The mcp package has server, client, stdio and streamable HTTP; auth and oauthex cover OAuth on both sides. Sessions run on an internal JSON-RPC connection layer.

- **Streamable HTTP server**: [`mcp/streamable.go:47`](../../ai-and-agents/mcp/vendored/go-sdk/mcp/streamable.go#L47) `StreamableHTTPHandler`. Checks the Host header on loopback to stop DNS rebinding, limits body size, ties a session to the token's user, and pauses the idle timer while a request is running so long tool calls are not cut off.
- **Bounded event store for resume**: [`mcp/event.go:256`](../../ai-and-agents/mcp/vendored/go-sdk/mcp/event.go#L256) `MemoryEventStore`. Replays missed SSE events after Last-Event-ID, keeps total memory under a limit, and returns a purged error instead of a stream with a silent gap.
- **JSON-RPC connection**: [`internal/jsonrpc2/conn.go:30`](../../ai-and-agents/mcp/vendored/go-sdk/internal/jsonrpc2/conn.go#L30) `Connection`. Tracks calls in both directions, rejects a reused request id, supports cancel and async handlers, and closes in order: stop accepting, finish running work, then release the reader.
- **Bearer token middleware**: [`auth/auth.go:114`](../../ai-and-agents/mcp/vendored/go-sdk/auth/auth.go#L114) `RequireBearerToken`. Plain net/http middleware around your own verifier. Checks scopes and expiry, refuses tokens with no expiry unless you allow it, and sends the resource metadata URL in the challenge.
- Use it to: build an MCP server or client in Go; resumable SSE stream in Go; require a bearer token on a Go HTTP handler; JSON-RPC 2.0 connection in Go
- Copy with it: `internal/jsonrpc2/jsonrpc2.go`; `internal/jsonrpc2/messages.go`; `internal/jsonrpc2/wire.go`; `internal/util/redirect.go`
- Needs: github.com/google/jsonschema-go; golang.org/x/oauth2
- Change: Add the module github.com/modelcontextprotocol/go-sdk and import mcp and auth. Go does not let you import its internal packages, so copy internal/jsonrpc2 or internal/util/redirect.go if you need just those.
- Watch out: The memory event store lives in one process, so resume does not work across replicas without your own store. The session user check only applies when the token verifier sets a user id. The local copy has internal packages, the skills extension and examples; the public mcp, auth and oauthex packages are upstream only.

### modelcontextprotocol/java-sdk

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/java-sdk/) · [upstream](https://github.com/modelcontextprotocol/java-sdk)

The official Java MCP SDK, built on Project Reactor with sync wrappers. It covers client and server over stdio and streamable HTTP, with JSON handled through a replaceable mapper.

- **Streamable server session**: [`mcp-core/src/main/java/io/modelcontextprotocol/spec/McpStreamableServerSession.java:44`](https://github.com/modelcontextprotocol/java-sdk/blob/5249165a597dec1b85e60dab7f33361eb79162fa/mcp-core/src/main/java/io/modelcontextprotocol/spec/McpStreamableServerSession.java#L44) (upstream) `McpStreamableServerSession`. Gives each POST its own reply stream beside one listening stream, releases the old listening stream when a client reconnects, and fails waiting requests on close so nothing hangs.
- **One-time client start with recovery**: [`mcp-core/src/main/java/io/modelcontextprotocol/client/LifecycleInitializer.java:260`](../../ai-and-agents/mcp/vendored/java-sdk/mcp-core/src/main/java/io/modelcontextprotocol/client/LifecycleInitializer.java#L260) `withInitialization`. Parallel first calls share one initialize handshake through a compare-and-set. When the server says the session is gone, handleException drops it and starts a new one.
- **Keep-alive pings**: [`mcp-core/src/main/java/io/modelcontextprotocol/util/KeepAliveScheduler.java:34`](../../ai-and-agents/mcp/vendored/java-sdk/mcp-core/src/main/java/io/modelcontextprotocol/util/KeepAliveScheduler.java#L34) `KeepAliveScheduler`. Pings each open session on a timer. One failed session is reported to your callback and does not stop the others or the timer.
- Use it to: build an MCP server in Java; MCP client that reconnects when the session is lost; ping open sessions on a timer with Reactor; MCP over a servlet
- Needs: io.projectreactor:reactor-core; io.modelcontextprotocol.sdk Maven artifacts; Jackson, through the mapper module
- Change: Add the Maven dependency rather than copying. The classes share package-private types and the McpSchema model. In Spring, use Spring AI's MCP starters on top.
- Watch out: The session's replay method returns an empty stream, so missed SSE events are not resent by this class. LifecycleInitializer is package-private. KeepAliveScheduler starts a new round every interval, and the ping timeout equals the interval. The local copy has server and util code; spec, client and the transports are upstream only.

### modelcontextprotocol/python-sdk

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/python-sdk/) · [upstream](https://github.com/modelcontextprotocol/python-sdk)

The official Python MCP SDK. The client side has stdio and streamable HTTP transports, OAuth and a response cache; the server side has a decorator API and a low-level API.

- **Child process transport**: [`src/mcp/client/stdio.py:133`](../../ai-and-agents/mcp/vendored/python-sdk/src/mcp/client/stdio.py#L133) `stdio_client`. Drains stdout so a blocked server can still exit, closes stdin first, waits, then kills the whole process tree (process group on POSIX, Job Object on Windows). Shutdown is shielded from cancel so no process leaks, and one bad byte only loses one line.
- **OAuth client**: [`src/mcp/client/auth/oauth2.py:327`](../../ai-and-agents/mcp/vendored/python-sdk/src/mcp/client/auth/oauth2.py#L327) `OAuthClientProvider`. An httpx auth class that finds the login server, registers, uses PKCE and state, checks the issuer, asks for more scope on a 403, and drops saved credentials when the login server changes so they are never sent to another one.
- **Response cache**: [`src/mcp/client/caching.py:181`](../../ai-and-agents/mcp/vendored/python-sdk/src/mcp/client/caching.py#L181) `ClientResponseCache`. Keeps private entries apart by user, stops an in-flight fetch from putting back data that was just evicted, copies values in and out, and treats any store failure as a miss.
- **One client for all transports**: [`src/mcp/client/client.py:232`](../../ai-and-agents/mcp/vendored/python-sdk/src/mcp/client/client.py#L232) `Client`. A single class that connects to a URL, a transport or an in-process server object; the last one makes tests simple.
- Use it to: build an MCP server or client in Python; start and stop a child process server cleanly; OAuth login for a remote MCP server in Python; cache MCP tool lists by user
- Copy with it: `src/mcp/os/win32/utilities.py`; `src/mcp/os/posix/utilities.py`
- Needs: Python 3.11; anyio; httpx2; pydantic 2; starlette for servers
- Change: Install the mcp package. Copy stdio.py and the os helpers only if you need the process handling elsewhere. Write a TokenStorage that encrypts, as the SDK gives you just the interface.
- Watch out: This is the newer line of the SDK and depends on httpx2; code written for mcp 1.x uses other names. A custom cache store needs a partition from a verified identity, and share_public trusts the server's own label. The local copy has client code but not the server package or the OAuth client.

### modelcontextprotocol/rust-sdk

**Reuse as is** · `MIT AND Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/rust-sdk/) · [upstream](https://github.com/modelcontextprotocol/rust-sdk)

The rmcp crate: typed MCP messages, client and server services over tokio, stdio and Streamable HTTP transports, and a full OAuth client.

- **OAuth client and token refresh**: [`crates/rmcp/src/transport/auth.rs:673`](https://github.com/modelcontextprotocol/rust-sdk/blob/19201edde5c1a58f12603d21d57491d3e904e4dd/crates/rmcp/src/transport/auth.rs#L673) (upstream) `AuthorizationManager`. Covers discovery, client registration, PKCE, scope upgrade and refresh. Refresh is guarded by a store lock, refuses tokens issued for another client or server, keeps the old refresh token when none is returned and separates rejected tokens from network failures.
- **Resumable HTTP sessions**: [`crates/rmcp/src/transport/streamable_http_server/session/local.rs:77`](../../ai-and-agents/mcp/vendored/rust-sdk/crates/rmcp/src/transport/streamable_http_server/session/local.rs#L77) `LocalSessionWorker`. Routes each server message to the stream of the request that caused it, caches events for replay after Last-Event-ID, keeps finished responses for a short time and gives extra GET streams a quiet shadow channel so they do not disconnect each other.
- **Line transport with a size cap**: [`crates/rmcp/src/transport/async_rw.rs:81`](../../ai-and-agents/mcp/vendored/rust-sdk/crates/rmcp/src/transport/async_rw.rs#L81) `AsyncRwTransport`. Limits a line to 16 MB by default and scans oversized input for its request ID so the matching call can be failed instead of hanging.
- Use it to: build an MCP server in Rust; resume a Streamable HTTP SSE stream; OAuth client for MCP servers in Rust; read newline JSON-RPC with a size limit
- Copy with it: `crates/rmcp/src/transport/streamable_http_server/session.rs`; `crates/rmcp/src/transport/worker.rs`; `crates/rmcp/src/transport/common`
- Needs: tokio; serde; oauth2; reqwest (optional feature)
- Change: Depend on the rmcp crate and turn on the features you need rather than copying. Provide your own CredentialStore for saved tokens and an EventStore if replay must survive restarts.
- Watch out: Sessions, credentials and OAuth state are kept in memory unless you supply stores. The replay cache is only as large as the channel, 16 messages by default. The local copy lacks auth.rs, the service layer, model.rs and the HTTP server.

### modelcontextprotocol/typescript-sdk

**Reuse as is** · `MIT AND Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/typescript-sdk/) · [upstream](https://github.com/modelcontextprotocol/typescript-sdk)

The official TypeScript SDK, version 2, split into client, server and core packages.

- **OAuth login for MCP clients**: [`packages/client/src/client/auth.ts:194`](../../ai-and-agents/mcp/vendored/typescript-sdk/packages/client/src/client/auth.ts#L194) `auth`. Finds the login server, registers the client and refreshes tokens. Clears bad credentials and tries once more, and refuses to finish a login if the login server changed between start and callback.
- **Streamable HTTP client**: [`packages/client/src/client/streamableHttp.ts:345`](../../ai-and-agents/mcp/vendored/typescript-sdk/packages/client/src/client/streamableHttp.ts#L345) `StreamableHTTPClientTransport`. Asks for wider permissions when the server demands them without losing the old ones, with a retry limit. It can refuse redirects to another site and can resume a stream from the last event.
- **Streamable HTTP server on web standards**: [`packages/server/src/server/streamableHttp.ts:261`](../../ai-and-agents/mcp/vendored/typescript-sdk/packages/server/src/server/streamableHttp.ts#L261) `WebStandardStreamableHTTPServerTransport`. Works on Request and Response, so it is not tied to Express. Supports sessions or stateless use, replay from an event store, keep-alives and a body size limit.
- Use it to: build an MCP server in TypeScript; connect to a remote MCP server; log in to an MCP server with OAuth; serve MCP from Hono, Workers or Deno
- Copy with it: `packages/core-internal/src/shared/protocol.ts`
- Needs: zod 4; jose; pkce-challenge; eventsource-parser
- Change: Install the packages instead of copying. For login, implement OAuthClientProvider, including saveDiscoveryState and discoveryState.
- Watch out: DNS-rebinding protection in the server transport is off by default. If your provider lacks saveDiscoveryState, the login-server check is only a warning. Only one standalone GET stream per session. Version 2 has other package names than @modelcontextprotocol/sdk, so older examples do not fit.

### PrefectHQ/fastmcp

**Reuse as is** · `Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/fastmcp/) · [upstream](https://github.com/PrefectHQ/fastmcp)

A high-level Python framework for MCP servers and clients, with middleware, proxying, OpenAPI import and login through many identity providers. The repo also has a TypeScript version.

- **SSRF-safe fetch**: [`fastmcp_slim/fastmcp/server/auth/ssrf.py:384`](../../ai-and-agents/mcp/vendored/fastmcp/fastmcp_slim/fastmcp/server/auth/ssrf.py#L384) `ssrf_safe_fetch`. Allows only public addresses, including IPv4 hidden inside 6to4, Teredo, NAT64 and ISATAP forms. Connects to the checked IP with the right SNI, follows no redirects, and caps size while reading. Two project imports to remove.
- **OAuth proxy for fixed-app providers**: [`fastmcp_slim/fastmcp/server/auth/oauth_proxy/proxy.py:227`](../../ai-and-agents/mcp/vendored/fastmcp/fastmcp_slim/fastmcp/server/auth/oauth_proxy/proxy.py#L227) `OAuthProxy`. Lets clients register themselves although GitHub, Google or Azure need one fixed app. Issues its own tokens instead of passing on the provider's, uses PKCE on both sides, one-time refresh tokens stored by hash, and ends a revoked grant.
- **OpenAPI request builder**: [`fastmcp_slim/fastmcp/utilities/openapi/director.py:472`](../../ai-and-agents/mcp/vendored/fastmcp/fastmcp_slim/fastmcp/utilities/openapi/director.py#L472) `RequestDirector`. Turns flat model arguments into a correct request for every OpenAPI style. Rejects ../ and slashes in path values at each decoding layer, so the model cannot reach another route.
- **Tool reshaping**: [`fastmcp_slim/fastmcp/tools/tool_transform.py:401`](../../ai-and-agents/mcp/vendored/fastmcp/fastmcp_slim/fastmcp/tools/tool_transform.py#L401) `TransformedTool`. Renames, hides or fixes arguments of an existing tool without rewriting it.
- Use it to: build an MCP server in Python with decorators; fetch a user supplied URL safely in Python; let MCP clients log in with GitHub or Google; turn an OpenAPI spec into agent tools
- Needs: Python 3.11 or later; mcp Python SDK; httpx2; joserfc, cryptography and py-key-value for the OAuth proxy; openapi-pydantic and jsonschema-path for OpenAPI
- Change: Install fastmcp. To take only ssrf.py, replace fastmcp.settings.ssrf_trust_proxy and the logger. For the OAuth proxy, set client_storage to shared encrypted storage when you run more than one instance.
- Watch out: ssrf_safe_fetch allows HTTPS only and 5 KB by default, sends a Host header without the port, and tries each address in turn. It keeps the client's trust_env on, so a proxy set in the environment may still be used. The OAuth proxy is one 3,400-line class, hard to lift out. The local copy has examples and the remote helper only; the library in fastmcp_slim is upstream only.

### redis/mcp-redis

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/mcp-redis/) · [upstream](https://github.com/redis/mcp-redis)

Python FastMCP server with one small module per Redis data type, all sharing a cached redis-py client. Its HTTP mode can check a single shared token or JWTs from an identity provider.

- **JWT bearer verifier for an MCP server**: [`src/common/http_auth.py:122`](../../ai-and-agents/mcp/vendored/mcp-redis/src/common/http_auth.py#L122) `JWTTokenVerifier`. Accepts only public-key algorithms, requires exp/iss/aud, checks that the discovery document names the expected issuer and that its key URL is HTTPS, fetches keys off the event loop, and rejects ID tokens sent in place of access tokens.
- **Pub/sub across stateless tool calls**: [`src/common/subscription_manager.py:46`](../../ai-and-agents/mcp/vendored/mcp-redis/src/common/subscription_manager.py#L46) `SubscriptionManager`. Turns a Redis subscription into an ID the agent can poll later. Caps it at 50 open subscriptions, closes ones idle for 5 minutes when a new one is made, locks each subscription, and does not let the subscribe confirmation end a read early.
- **Vector search with metadata filter**: [`src/tools/redis_query_engine.py:169`](../../ai-and-agents/mcp/vendored/mcp-redis/src/tools/redis_query_engine.py#L169) `hybrid_search`. Wraps the filter in front of the KNN clause, sends the vector as float32 bytes and reads returned fields as raw bytes so binary values are described rather than silently mangled.
- Use it to: validate OAuth JWT bearer tokens in a FastMCP server; hold Redis pub/sub subscriptions across tool calls; Redis vector and filtered KNN search tool; give an AI agent access to Redis
- Copy with it: `src/common/config.py`; `src/common/connection.py`; `src/common/entraid_auth.py`
- Needs: mcp[cli]>=1.26,&lt;2; redis>=6; pyjwt[crypto]; aiohttp; numpy; redis-entraid; Redis with the Query Engine for vector search
- Change: http_auth.py only needs is_secure_url from config.py, so it lifts out alone. For the pub/sub manager, replace the class-level dict if you run more than one process.
- Watch out: Subscriptions live in process memory, so they are lost on restart and not shared between workers. Tools return errors as plain strings, not MCP errors. hybrid_search inserts the filter text and field name into the query unescaped. create_vector_index_hash indexes only the vector field, so metadata filters need an index you create elsewhere. Tests are upstream only.

### sparfenyuk/mcp-proxy

**Reuse as is** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/mcp-proxy/) · [upstream](https://github.com/sparfenyuk/mcp-proxy)

Python bridge in both directions: serves stdio MCP servers over SSE and Streamable HTTP, or presents a remote server as stdio. It re-registers each remote capability on a local SDK server object.

- **Generic MCP proxy server**: [`src/mcp_proxy/proxy_server.py:183`](../../ai-and-agents/mcp/vendored/mcp-proxy/src/mcp_proxy/proxy_server.py#L183) `create_proxy_server`. Mirrors only the capabilities the remote server declares, forwards metadata, progress and completions, and adds a text copy when a result has only structured content.
- **Session recovery without replay**: [`src/mcp_proxy/reconnecting_session.py:102`](../../ai-and-agents/mcp/vendored/mcp-proxy/src/mcp_proxy/reconnecting_session.py#L102) `ReconnectingClientSession`. Detects a lost session from a 404 on its own session ID, waits for running calls, opens one shared replacement for the next call and never repeats a request. Refuses to continue if the handshake changed or subscriptions or log level were set.
- **Routing user prompts back to the caller**: [`src/mcp_proxy/proxy_server.py:27`](../../ai-and-agents/mcp/vendored/mcp-proxy/src/mcp_proxy/proxy_server.py#L27) `ElicitationRouter`. Forwards a server's question to the client only when exactly one tool call is running; otherwise returns an error rather than guessing or pretending the user declined.
- **Host, Origin and duplicate header checks**: [`src/mcp_proxy/mcp_server.py:276`](../../ai-and-agents/mcp/vendored/mcp-proxy/src/mcp_proxy/mcp_server.py#L276) `_TransportSecurityAdapter`. Runs before CORS and routing and rejects bad Host or Origin headers. The bearer middleware beside it needs exactly one Authorization header and compares in constant time.
- Use it to: expose a stdio MCP server over HTTP; connect Claude Desktop to a remote MCP server; reconnect to an MCP server after its session is lost; add bearer auth and host checks to an MCP endpoint
- Copy with it: `src/mcp_proxy/streamablehttp_client.py`; `src/mcp_proxy/sse_client.py`; `src/mcp_proxy/httpx_client.py`; `src/mcp_proxy/stdio.py`; `src/mcp_proxy/config_loader.py`
- Needs: mcp>=1.30,&lt;2; anyio; httpx; starlette; uvicorn
- Change: Run it as a command for plain bridging. To embed, copy proxy_server.py and pass it any initialised ClientSession; add reconnecting_session.py for remote upstreams.
- Watch out: Pinned below SDK version 2. HTTP clients share one upstream session per server unless configured otherwise, so prompts from the server fail when two calls overlap. When a stdio server exits, the whole proxy is told to stop, including other named servers. Tests are upstream only.

### awslabs/mcp

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/awslabs-mcp/) · [upstream](https://github.com/awslabs/mcp)

A large set of separate Python MCP servers, one per AWS service. Most wrap boto3 calls; a few hold general code worth lifting, such as a Postgres query guard, a log query splitter and HTML table parsing.

- **Postgres query guard**: [`src/postgres-mcp-server/awslabs/postgres_mcp_server/sql_guard.py:498`](../../ai-and-agents/mcp/vendored/awslabs-mcp/src/postgres-mcp-server/awslabs/postgres_mcp_server/sql_guard.py#L498) `assert_executable`. Uses PostgreSQL's own parser instead of regex. Allows one statement, walks the tree without recursion so deep nesting cannot crash it, catches SELECT INTO, COPY PROGRAM, set_config with a computed name and a long list of changing functions, and rejects on any error.
- **CloudWatch Logs batch query**: [`src/cloudwatch-mcp-server/awslabs/cloudwatch_mcp_server/cloudwatch_logs/cwl_insights_batch.py:263`](../../ai-and-agents/mcp/vendored/awslabs-mcp/src/cloudwatch-mcp-server/awslabs/cloudwatch_mcp_server/cloudwatch_logs/cwl_insights_batch.py#L263) `_run_chunk`. Splits the time range in half when a query times out or reaches 10,000 rows, does not retry permission or syntax errors, paces starts per region, stops the remote query on cancel and lists what was cut.
- **HTML table to JSON**: [`src/aws-documentation-mcp-server/awslabs/aws_documentation_mcp_server/table_utils.py:139`](../../ai-and-agents/mcp/vendored/awslabs-mcp/src/aws-documentation-mcp-server/awslabs/aws_documentation_mcp_server/table_utils.py#L139) `parse_html_tables`. Finds tables under a heading, handles multi-row headers, colspan and rowspan, keeps links, and nests child rows under a spanning parent cell.
- **Markdown section picker**: [`src/aws-documentation-mcp-server/awslabs/aws_documentation_mcp_server/util.py:408`](../../ai-and-agents/mcp/vendored/awslabs-mcp/src/aws-documentation-mcp-server/awslabs/aws_documentation_mcp_server/util.py#L408) `select_sections`. Matches headings at any level, ignores # lines inside code fences, avoids repeating nested sections and lists the real section names when none match.
- Use it to: check that SQL from an agent is read-only; run CloudWatch Logs Insights over many log groups and regions; turn an HTML table with rowspan into JSON; read one section of a long markdown page
- Needs: pglast 7 for the SQL guard; boto3 for CloudWatch; beautifulsoup4 for tables; loguru; Apache-2.0 notice
- Change: Take single files, not the repo. sql_guard needs named_params.py from the same folder. In table_utils and util replace the package's error classes. Always pair the SQL guard with a least-privilege database role.
- Watch out: The guard's own notes call it defence in depth, not a security boundary: user-defined functions and bodies of DO blocks cannot be judged. When a log query is split, totals from `stats` queries come back as separate partial rows, and both halves include the middle second. For tables with no thead, the header row looks to be kept as a data row too. The local copy holds samples, templates and docs; nearly all server code is upstream only.

### ChromeDevTools/chrome-devtools-mcp

**Adapt** · `BSD-3-Clause` · [local copy](../../ai-and-agents/mcp/vendored/chrome-devtools-mcp/) · [upstream](https://github.com/ChromeDevTools/chrome-devtools-mcp)

TypeScript MCP server that drives Chrome through Puppeteer. Pages are shown to the model as an accessibility tree with ids it can click on.

- **Wait until a page settles after an action**: [`src/utils/WaitForHelper.ts:33`](../../ai-and-agents/mcp/vendored/chrome-devtools-mcp/src/utils/WaitForHelper.ts#L33) `WaitForHelper`. Starts listening for navigation before the action runs, ignores same-page and iframe navigations, then waits for 100 ms without DOM changes (3 s cap, scaled for throttling). A dialog nobody handled aborts the wait instead of hanging it.
- **Accessibility snapshot with stable ids**: [`src/TextSnapshot.ts:75`](../../ai-and-agents/mcp/vendored/chrome-devtools-mcp/src/TextSnapshot.ts#L75) `TextSnapshot`. Keeps the same id for the same element between snapshots, includes iframes, drops layout-only nodes, can be limited to a selector and has a timeout.
- **Parser for very large trace files**: [`src/processors/ChunkedTraceParser.ts:337`](../../ai-and-agents/mcp/vendored/chrome-devtools-mcp/src/processors/ChunkedTraceParser.ts#L337) `parseTraceEventsFromBuffer`. Scans raw bytes and parses events in batches of 10,000 or 32 MB, so a huge trace never becomes one string over the V8 limit. Takes a plain array or a traceEvents object. Skimmed, not read line by line.
- Use it to: let an agent drive Chrome; wait for a page to settle after a click; turn a page into a short text snapshot with element ids
- Copy with it: `src/McpPage.ts`; `src/McpContext.ts`
- Needs: puppeteer (private CDP page methods); Node.js
- Change: Take WaitForHelper alone if you already use Puppeteer. The snapshot also needs the page wrapper; replace McpPage with your own class.
- Watch out: WaitForHelper uses private Puppeteer internals, so an upgrade can break it, and each instance is for one use. Finding an element by its DevTools id scans every node, which the code marks as a TODO.

### containers/kubernetes-mcp-server

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/kubernetes-mcp-server/) · [upstream](https://github.com/containers/kubernetes-mcp-server)

Go MCP server that talks to the Kubernetes API through client-go, not kubectl. Every API request passes through one HTTP layer that maps the URL to a resource kind, applies a deny list and runs validators before it is sent.

- **Deny list and validation at HTTP level**: [`pkg/kubernetes/accesscontrol_round_tripper.go:26`](../../ai-and-agents/mcp/vendored/kubernetes-mcp-server/pkg/kubernetes/accesscontrol_round_tripper.go#L26) `AccessControlRoundTripper`. Sits under client-go, so no tool can skip it. Handles API servers behind a path prefix, aggregated APIs that only expose subresources, live config reload, and avoids looping on its own SelfSubjectAccessReview calls.
- **Pod exec with a shared output cap**: [`pkg/kubernetes/pods.go:314`](../../ai-and-agents/mcp/vendored/kubernetes-mcp-server/pkg/kubernetes/pods.go#L314) `PodsExec`. Tries WebSocket, then falls back to SPDY; refuses finished pods; counts stdout and stderr against one limit, cancels the command at the limit and still returns what was read with a cut notice.
- **Per-session rate limiter for MCP**: [`pkg/mcp/middleware.go:422`](../../ai-and-agents/mcp/vendored/kubernetes-mcp-server/pkg/mcp/middleware.go#L422) `rateLimitingMiddleware`. One token bucket per session, stale sessions removed every 5 minutes, limits re-read on each call so a reload applies at once, and a proper JSON-RPC error instead of a dropped call.
- **Cap on parallel tool calls**: [`pkg/mcp/middleware.go:381`](../../ai-and-agents/mcp/vendored/kubernetes-mcp-server/pkg/mcp/middleware.go#L381) `inFlightMiddleware`. Counts only tools/call, prompts/get and resources/read, frees the slot even on panic and keeps counting while the cap is off, so switching it on is correct straight away.
- Use it to: block access to Kubernetes secrets for an agent; run commands in a pod from Go with an output limit; rate limit an MCP server per session; Kubernetes MCP server in Go
- Copy with it: `pkg/api/validation.go`; `pkg/config/config.go`; `pkg/kubernetes/resources.go`
- Needs: k8s.io/client-go v0.37; k8s.io/apimachinery; github.com/modelcontextprotocol/go-sdk v1.9; golang.org/x/time/rate
- Change: The two middlewares lift out with only the go-sdk and x/time. For the round tripper, replace config.Config and drop WindowsEULAValidator, which is always added and only concerns KubeVirt Windows images. Wrap it with rest.Config.Wrap.
- Watch out: The deny list is empty unless configured; secrets are not blocked in this code path by default. URL parsing treats a namespace subresource (/api/v1/namespaces/x/finalize) as a namespaced resource, so such calls fail the kind lookup. Requests with an empty session id, such as stdio, skip the rate limit. The local copy has config, API types and KubeVirt code but not the Kubernetes or MCP core.

### crystaldba/postgres-mcp

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/postgres-mcp/) · [upstream](https://github.com/crystaldba/postgres-mcp)

Python MCP server for Postgres. It runs SQL in full or restricted mode, explains plans, checks database health and recommends indexes by testing hypothetical ones with the HypoPG extension.

- **Restricted SQL driver**: [`src/postgres_mcp/sql/safe_sql.py:111`](../../ai-and-agents/mcp/vendored/postgres-mcp/src/postgres_mcp/sql/safe_sql.py#L111) `SafeSqlDriver`. Parses with PostgreSQL's own grammar and allows only listed statements, node types and functions. Also catches calls with no call syntax, such as (expr).name, by checking names against pg_proc, then runs in a read-only transaction with a timeout.
- **Safe pooled connections**: [`src/postgres_mcp/sql/sql_driver.py:69`](../../ai-and-agents/mcp/vendored/postgres-mcp/src/postgres_mcp/sql/sql_driver.py#L69) `configure_pooled_connection`. Forces standard_conforming_strings on, so the server reads strings the same way the parser did, and refuses the connection if the server does not confirm it. Session state is cleared on reuse.
- **Index advisor**: [`src/postgres_mcp/index/dta_calc.py:29`](../../ai-and-agents/mcp/vendored/postgres-mcp/src/postgres_mcp/index/dta_calc.py#L29) `DatabaseTuningAdvisor`. Collects candidate columns from the parsed queries, prices each set with hypothetical indexes, and adds one at a time while the time gain beats the extra disk space, within size and time limits.
- Use it to: let an agent run read-only Postgres queries; suggest indexes for slow Postgres queries; explain a query with hypothetical indexes; Postgres health checks for an agent
- Copy with it: `src/postgres_mcp/index/index_opt_base.py`; `src/postgres_mcp/sql/bind_params.py`; `src/postgres_mcp/sql/extension_utils.py`; `src/postgres_mcp/explain/explain_plan.py`
- Needs: pglast 7; psycopg 3 and psycopg-pool; HypoPG and pg_stat_statements extensions for index advice; humanize
- Change: For read-only access take safe_sql.py and sql_driver.py together and trim the allowed extensions list. Start the server with --access-mode restricted. Use a database role with only SELECT as well.
- Watch out: The server's default mode is unrestricted, so any SQL runs until you change it. Restricted mode still lists CREATE EXTENSION, VACUUM and PREPARE as allowed statements and leaves it to the read-only transaction to stop what writes. LIKE patterns must be constants, so some valid queries are refused. Multiple statements are accepted and only the last result is returned. Index sizes and costs are planner estimates.

### docker/mcp-gateway

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/mcp-gateway/) · [upstream](https://github.com/docker/mcp-gateway)

Go CLI plugin that puts many MCP servers behind one gateway. Local servers run through `docker run` with limits; remote ones go through a guarded HTTP client. Tool schemas are converted to one JSON Schema dialect on the way.

- **SSRF-safe HTTP client**: [`pkg/remoteurl/remoteurl.go:238`](../../ai-and-agents/mcp/vendored/mcp-gateway/pkg/remoteurl/remoteurl.go#L238) `NewHTTPClient`. Checks the URL, then resolves and checks again at dial time and connects to the checked IP, so DNS rebinding does not get through. Covers private, CGNAT, link-local, NAT64 and metadata names, and re-checks every redirect. Standard library only, with tests.
- **Host bind mount policy**: [`pkg/gateway/docker_binds.go:49`](../../ai-and-agents/mcp/vendored/mcp-gateway/pkg/gateway/docker_binds.go#L49) `normalizeDockerVolumeBindWithRoots`. Resolves symlinks even when the last part does not exist yet, forces read-only unless the exact path is approved, blocks .ssh, .aws, .kube, the Docker socket folder and system paths, and understands Windows drive letters.
- **JSON Schema dialect converter**: [`pkg/toolschema/dialect.go:161`](../../ai-and-agents/mcp/vendored/mcp-gateway/pkg/toolschema/dialect.go#L161) `Normalize`. Rewrites draft-04/06/07 tool schemas to 2020-12, never changes its input, limits depth and node count because schemas are untrusted, and returns the original with a reason when a construct has no exact equivalent.
- **Container client pool**: [`pkg/gateway/clientpool.go:86`](../../ai-and-agents/mcp/vendored/mcp-gateway/pkg/gateway/clientpool.go#L86) `AcquireClient`. Keeps one long-lived container per server and session, re-checks under the write lock so two calls do not start two containers, and closes a session's containers when it ends.
- Use it to: block SSRF when fetching user supplied URLs in Go; safely bind mount host folders into Docker; run MCP servers in containers; convert draft-07 JSON schema to 2020-12
- Needs: Go standard library for remoteurl, toolschema and docker_binds; Docker CLI for the client pool
- Change: Copy pkg/remoteurl and pkg/toolschema as they are. Rename the environment variables in remoteurl and docker_binds, and remove the Docker Desktop proxy branch and the desktop.docker.com HTTPS upgrade.
- Watch out: NewHTTPClient sets its own CheckRedirect with no redirect count, so a loop ends only at the timeout. Its block list has no 6to4 (2002::/16) or Teredo range. The guard only pins IPs when the base is an *http.Transport, and it refuses dials through an ordinary HTTP proxy. The client pool uses `--pull never`, passes `--privileged` when DOCKER_MCP_IN_DIND=1, and logs a missing secret then sets it to &lt;UNKNOWN>. The local copy has the database layer, examples and integration tests, not the gateway.

### firecrawl/firecrawl-mcp-server

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/firecrawl-mcp-server/) · [upstream](https://github.com/firecrawl/firecrawl-mcp-server)

TypeScript MCP server for the Firecrawl web scraping API, run locally or as a hosted service. The scraping itself happens in Firecrawl's API; this code has the tool definitions, an MCP runtime, OAuth checks and result shaping.

- **Fit results to a byte budget**: [`src/search-budget.ts:103`](../../ai-and-agents/mcp/vendored/firecrawl-mcp-server/src/search-budget.ts#L103) `fitSearchResponse`. Uses binary search to find the longest shared cut that fits, drops the lowest-ranked results only when that is not enough, avoids splitting a surrogate pair, and tells the agent what was cut and how to get the rest.
- **Token check cache**: [`src/service/introspection-cache.ts:19`](../../ai-and-agents/mcp/vendored/firecrawl-mcp-server/src/service/introspection-cache.ts#L19) `createIntrospectionCache`. Under 100 lines, Node crypto only. Hashes tokens before storing them, joins parallel lookups, never caches failures, evicts least recently used and never outlives the token's own expiry.
- **Agent-readable API errors**: [`src/tool-helpers.ts:348`](../../ai-and-agents/mcp/vendored/firecrawl-mcp-server/src/tool-helpers.ts#L348) `relayIndexRefusal`. Turns an HTTP refusal into the API message, the wait from Retry-After in seconds or date form, and a plain next step, so the model stops calling again.
- **MCP HTTP runtime**: [`src/mcp/runtime.ts:554`](../../ai-and-agents/mcp/vendored/firecrawl-mcp-server/src/mcp/runtime.ts#L554) `McpRuntime`. Wraps the v2 TypeScript server package with body limits, Host and Origin allow list, auth, SSE, legacy sessions and long-running tasks.
- Use it to: cut a tool result to a byte limit for an LLM; cache OAuth token introspection; MCP HTTP server in TypeScript with tasks; tell an agent what to do after a rate limit
- Copy with it: `src/tool-output.ts`; `src/origin.ts`; `src/mcp/sse.ts`; `src/core-http-error.ts`
- Needs: @modelcontextprotocol/server 2.6; hono; zod 4; firecrawl SDK and API key for the tools
- Change: The budget and cache files lift out with small edits: replace structuredCompact and the field names in the first. For the runtime, set allowedHosts and rename the FIRECRAWL_ variables.
- Watch out: With no allowedHosts the runtime accepts any Host and sends Access-Control-Allow-Origin: *. A revoked token can work for up to a minute while cached. The size cap is applied only to one listed client by default. The main file, src/server.ts, with the scrape and crawl tools is not in the local copy.

### github/github-mcp-server

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/github-mcp-server/) · [upstream](https://github.com/github/github-mcp-server)

Go MCP server over the GitHub REST and GraphQL APIs. Besides the API wrappers it has a reusable tool registry with filters, a text cleaner for untrusted issue and comment bodies, and a local OAuth login flow.

- **Untrusted text cleaner**: [`pkg/sanitize/sanitize.go:22`](../../ai-and-agents/mcp/vendored/github-mcp-server/pkg/sanitize/sanitize.go#L22) `Sanitize`. Removes zero-width, bidi and tag characters, HTML and hidden code fence info, then runs again because decoding HTML entities can bring them back. Keeps valid emoji and CJK variation selectors but drops runs used to hide data.
- **Tool inventory with filters**: [`pkg/inventory/builder.go:214`](../../ai-and-agents/mcp/vendored/github-mcp-server/pkg/inventory/builder.go#L214) `Build`. Groups tools into toolsets, supports `all` and `default`, old tool names as aliases, read-only mode and per-request filters, and fails at start on an unknown tool name. A filter that errors hides the tool.
- **Login flow chooser**: [`internal/oauth/flow.go:45`](../../ai-and-agents/mcp/vendored/github-mcp-server/internal/oauth/flow.go#L45) `begin`. Prefers PKCE with a loopback callback, goes to device code in Docker or on a headless host, and stops instead of downgrading when a fixed callback port is taken, since another process may be listening for the code.
- **Author trust check**: [`pkg/lockdown/lockdown.go:135`](../../ai-and-agents/mcp/vendored/github-mcp-server/pkg/lockdown/lockdown.go#L135) `IsSafeContent`. Lets content from public repos through only if the author can push, is the viewer or is a known bot. The cache key includes a hash of the caller's identity so users never share decisions.
- Use it to: filter prompt injection from text shown to an LLM; strip invisible unicode from user content; turn MCP tools on and off by group or read-only mode; log in to GitHub from a CLI with PKCE or device code
- Copy with it: `pkg/inventory/registry.go`; `pkg/inventory/filters.go`; `pkg/inventory/features.go`; `pkg/inventory/server_tool.go`; `pkg/inventory/tool_availability.go`; `internal/oauth/manager.go`; `internal/oauth/callback.go`; `internal/oauth/prompter.go`
- Needs: github.com/microcosm-cc/bluemonday; golang.org/x/net/html; github.com/modelcontextprotocol/go-sdk; golang.org/x/oauth2; github.com/google/go-github/v92 and shurcooL/githubv4 for lockdown
- Change: pkg/sanitize stands alone. For the inventory, remove the MCP Apps metadata code. In lockdown swap the two GitHub calls for your own permission lookup.
- Watch out: The cleaner strips the zero-width non-joiner (U+200C), which Persian and some Indic text needs. Any request to the callback port with a wrong state ends the login attempt. Lockdown treats all private repo content as safe. The local copy has inventory, OAuth, HTTP and skills code; the GitHub tools, sanitize and lockdown packages are upstream only.

### googleapis/mcp-toolbox

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/mcp-toolbox/) · [upstream](https://github.com/googleapis/mcp-toolbox)

Go server that reads YAML definitions of database sources and SQL tools and serves them over MCP or HTTP. Parameters are typed, checked, marked secret when needed, and can be filled from verified login claims instead of from the model.

- **Parameter parsing with login-bound values**: [`internal/util/parameters/parameters.go:221`](../../ai-and-agents/mcp/vendored/mcp-toolbox/internal/util/parameters/parameters.go#L221) `ParseParams`. A parameter tied to an auth service is read only from verified claims, so the model cannot set user_id. Values derived from secret ones become secret too, errors are redacted, and missing auth gives 401 rather than an agent error.
- **BigQuery table finder**: [`internal/tools/bigquery/bigquerycommon/table_name_parser.go:313`](../../ai-and-agents/mcp/vendored/mcp-toolbox/internal/tools/bigquery/bigquerycommon/table_name_parser.go#L313) `TableParserDetailed`. Rune-by-rune scanner that skips strings and comments, tracks CTE names, nested queries, pipe syntax and table functions, reports unqualified names it cannot resolve and refuses nesting over 64 levels.
- **OAuth token proxy**: [`internal/server/oauth_proxy.go:240`](../../ai-and-agents/mcp/vendored/mcp-toolbox/internal/server/oauth_proxy.go#L240) `oauthTokenProxyHandler`. Forwards token requests for browsers when the login server has no CORS. Limits both body sizes, sends no-store headers, keeps TLS checks on with an extra CA option, and never follows redirects that would leak the code or secret.
- **Auth challenge middleware**: [`internal/server/server.go:827`](../../ai-and-agents/mcp/vendored/mcp-toolbox/internal/server/server.go#L827) `mcpAuthMiddleware`. Sends the WWW-Authenticate header with the resource metadata URL and needed scopes for 401 and 403, and fails closed on unexpected errors.
- Use it to: give an agent safe parameterised SQL tools; fill SQL parameters from login token claims; find which BigQuery tables a query touches; proxy an OAuth token endpoint that lacks CORS
- Copy with it: `internal/server/prm.go`; `internal/server/restrictions.go`
- Needs: github.com/go-chi/chi/v5; go-chi/render; goccy/go-yaml
- Change: To expose a database, run the binary with a tools.yaml rather than copying code. If lifting ParseParams, take the whole parameters package and its util error types. Set --allowed-hosts and --allowed-origins.
- Watch out: allowed-hosts and allowed-origins both default to `*`, so the DNS rebinding check does nothing until set. ResolveTemplateParams puts values straight into the SQL text; use the escape option or an allow list for those. The table finder calls itself a fallback for when a dry run is not possible. requestBaseURL trusts X-Forwarded-Proto. The local copy has the server and docs only; sources, tools and the parameters package are missing.

### IBM/mcp-context-forge

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/mcp-context-forge/) · [upstream](https://github.com/IBM/mcp-context-forge)

A FastAPI gateway that joins many MCP servers, REST APIs and agents behind one address, with users, teams, tokens, plugins and an admin page. It is a very large codebase, with single files up to about 950 KB.

- **Upstream session registry**: [`mcpgateway/services/upstream_session_registry.py:786`](../../ai-and-agents/mcp/vendored/mcp-context-forge/mcpgateway/services/upstream_session_registry.py#L786) `UpstreamSessionRegistry`. Keeps one upstream session for each client and server pair so state never crosses users. Checks health only after idle time, runs each session's context manager in one owner task as AnyIO requires, and strips caller session and trace headers.
- **URL check with IP pinning**: [`mcpgateway/common/validators.py:1651`](../../ai-and-agents/mcp/vendored/mcp-context-forge/mcpgateway/common/validators.py#L1651) `validate_url_for_connection_pinning`. Resolves off the event loop with a timeout, checks every address, unwraps IPv4-mapped IPv6, and returns the IPs, Host value and SNI name needed to connect to the checked address.
- **Combined policy decision**: [`plugins/unified_pdp/pdp.py:64`](../../ai-and-agents/mcp/vendored/mcp-context-forge/plugins/unified_pdp/pdp.py#L64) `PolicyDecisionPoint`. Runs Cedar, OPA, MAC or built-in rules in parallel or in order, each with a timeout, joins results by all, any or first match, and keeps the per-engine reasons with a decision cache.
- Use it to: keep one upstream MCP session per client in a gateway; combine several policy engines for one access decision; validate a webhook URL and pin its IP in Python; MCP gateway with teams and roles
- Copy with it: `plugins/unified_pdp/cache.py`; `plugins/unified_pdp/pdp_models.py`; `plugins/unified_pdp/adapter.py`
- Needs: Python 3.11; FastAPI; SQLAlchemy; mcp Python SDK; pydantic; Redis (optional)
- Change: Copy the unified_pdp folder with its engines from upstream; it is mostly separate. The session registry and validators import settings, logging and tracing helpers that you must replace. Run the whole gateway as a service rather than merging it.
- Watch out: An engine that fails or times out gives default_decision, so keep that set to deny. An engine that fails to start is only logged and then left out of the vote. validate_url_for_connection_pinning only returns the IPs; your HTTP client must use them. If DNS fails and fail-closed is off, it returns no address. Calls on one session run one at a time. The local copy has plugins, charts and deploy files; the gateway code and the policy engines are upstream only.

### korotovsky/slack-mcp-server

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/slack-mcp-server/) · [upstream](https://github.com/korotovsky/slack-mcp-server)

Go MCP server for Slack. It works with bot and user OAuth tokens through slack-go, or with a browser session token and cookie through Slack's undocumented web endpoints. Users and channels are cached on disk and names are resolved to ids.

- **Rate limit wrapper**: [`pkg/limiter/retry.go:35`](../../ai-and-agents/mcp/vendored/slack-mcp-server/pkg/limiter/retry.go#L35) `CallWithRetry`. Generic: waits for a token before each try, then sleeps for the time your callback reads from the error, stops on cancel and returns permanent errors at once. No Slack import.
- **Unread channel scan**: [`pkg/handler/conversations.go:1091`](../../ai-and-agents/mcp/vendored/slack-mcp-server/pkg/handler/conversations.go#L1091) `scanTypeGroupForUnreads`. Finds unreads with an ordinary OAuth token. Knows that only DMs return unread_count, uses last_read plus history for channels, skips never-opened channels, lists only joined ones, caps the scan and reports how many were rate limited.
- **User cache with stale reads**: [`pkg/provider/api.go:874`](../../ai-and-agents/mcp/vendored/slack-mcp-server/pkg/provider/api.go#L874) `refreshUsersInternal`. Serves old data at once and refreshes in the background, runs one fetch at a time, swaps whole snapshots so readers need no lock, keeps the old cache when Slack returns nothing, and writes the file by temp and rename.
- **Message text cleaner**: [`pkg/text/text_processor.go:344`](../../ai-and-agents/mcp/vendored/slack-mcp-server/pkg/text/text_processor.go#L344) `ProcessText`. Rewrites Slack, Markdown and HTML links as plain text and removes control and bidi characters while keeping the joiners that Persian and emoji need.
- Use it to: read Slack messages from Go; find unread Slack channels; retry Slack rate limits with Retry-After; turn Slack blocks into plain text for an LLM
- Copy with it: `pkg/limiter/limits.go`; `pkg/provider/edge/edge.go`
- Needs: github.com/slack-go/slack v0.19; github.com/mark3labs/mcp-go v0.44; golang.org/x/time/rate; go.uber.org/zap; github.com/rusq/slackdump/v3 for session tokens
- Change: CallWithRetry copies as is. Use a bot or user OAuth token and leave out pkg/provider/edge and pkg/transport, which imitate a browser. Replace the environment variable settings with real config.
- Watch out: Session-token mode uses private endpoints and optional browser TLS fingerprints to look like the web app, which may break Slack's terms and can stop working. HTTP mode has no login when SLACK_MCP_API_KEY is empty. SLACK_MCP_SERVER_CA_INSECURE turns off TLS checks. edge.do sleeps without watching for cancel and re-sends the same request, whose body may already be read. PatchUser copies the snapshot without a lock, so two patches can lose one.

### lharries/whatsapp-mcp

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/whatsapp-mcp/) · [upstream](https://github.com/lharries/whatsapp-mcp)

Two parts: a Go bridge that links a personal WhatsApp account through whatsmeow, saves messages to SQLite and offers a small REST API, and a Python MCP server that reads that database and calls the API.

- **Send text or media**: [`whatsapp-bridge/main.go:206`](../../ai-and-agents/mcp/vendored/whatsapp-mcp/whatsapp-bridge/main.go#L206) `sendWhatsAppMessage`. Shows the full whatsmeow sequence: phone or JID, choose type from the extension, upload, then fill every key, hash and length field each message type needs, with voice notes flagged as PTT.
- **History import**: [`whatsapp-bridge/main.go:1009`](../../ai-and-agents/mcp/vendored/whatsapp-mcp/whatsapp-bridge/main.go#L1009) `handleHistorySync`. Walks the history sync event, skips empty entries, works out the sender for own, group and direct chats, and keeps the media keys so files can be downloaded later.
- **Voice note conversion**: [`whatsapp-mcp-server/audio.py:5`](../../ai-and-agents/mcp/vendored/whatsapp-mcp/whatsapp-mcp-server/audio.py#L5) `convert_to_opus_ogg`. The ffmpeg settings for a voice note: Opus in Ogg, voip mode, 60 ms frames, 24 kHz.
- Use it to: store WhatsApp history in SQLite; send a WhatsApp voice note from an audio file; search personal WhatsApp messages from an agent; link WhatsApp by QR code in Go
- Copy with it: `whatsapp-bridge/go.mod`; `whatsapp-mcp-server/whatsapp.py`
- Needs: go.mau.fi/whatsmeow (March 2025 version pinned); SQLite with cgo; ffmpeg; Python mcp package
- Change: Bind the REST server to 127.0.0.1 and add a secret. Clean document file names with filepath.Base before writing. Update whatsmeow and fix the calls whose signatures changed. For business messaging use the official Cloud API instead.
- Watch out: The REST server listens on every interface (`:port`) with no login, so anyone on the network can send messages or make it read a local file as media. downloadMedia joins the sender's own document file name to a path, so a name with ../ can write outside the store. The Ogg parser reads OpusHead fields 8 bytes too far and can slice past the end of a cut file. The waveform is made up, not measured. No tests. It uses an unofficial client, so accounts can be banned.
- README says otherwise: The README warns about prompt injection but, in the lines read, says nothing about the open REST port.

### makenotion/notion-mcp-server

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/notion-mcp-server/) · [upstream](https://github.com/makenotion/notion-mcp-server)

Notion's MCP server. It is a general OpenAPI-to-MCP converter fed with the Notion API file, so most of it works for other REST APIs.

- **OpenAPI to MCP tools**: [`src/openapi-mcp-server/openapi/parser.ts:11`](../../ai-and-agents/mcp/vendored/notion-mcp-server/src/openapi-mcp-server/openapi/parser.ts#L11) `OpenAPIToMCPConverter`. Converts each operation to a tool schema, survives circular $refs, leaves header parameters out, turns file uploads into local paths and adds the error responses to the description.
- **Undo double-encoded arguments**: [`src/openapi-mcp-server/mcp/proxy.ts:43`](../../ai-and-agents/mcp/vendored/notion-mcp-server/src/openapi-mcp-server/mcp/proxy.ts#L43) `deserializeParams`. Models often send objects as JSON strings. This unwraps up to three layers but leaves plain strings and scalars alone.
- Use it to: turn an OpenAPI file into MCP tools; fix JSON that a model encoded twice; give an agent access to Notion
- Copy with it: `src/openapi-mcp-server/client/http-client.ts`; `src/openapi-mcp-server/openapi/file-upload.ts`; `src/init-server.ts`
- Needs: @modelcontextprotocol/sdk 1.32; openapi-types; openapi-client-axios; axios
- Change: Load your own OpenAPI file and give every operation an operationId, because those without one are skipped. Keep operationIds short, or map cut names back to the full name.
- Watch out: Tool names are cut to 64 characters when listed but looked up by full name, so a longer one is not found when called. HTTP errors come back without isError. Every tool carries all shared schemas, which costs many tokens. Every call that is not GET, including searches, is marked destructive.

### mcp-use/mcp-use

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/mcp-use/) · [upstream](https://github.com/mcp-use/mcp-use)

TypeScript and Python framework for MCP servers, clients and agents. The strongest code found is its OAuth proxy, which gives MCP clients their own tokens in front of another login provider.

- **OAuth proxy**: [`libraries/typescript/packages/server/src/oauth/proxy/runtime.ts:140`](../../ai-and-agents/mcp/vendored/mcp-use/libraries/typescript/packages/server/src/oauth/proxy/runtime.ts#L140) `ProxyRuntime`. Codes work once and a replay cancels the login; PKCE is compared in constant time; login state is tied to the browser cookie. Refresh tokens rotate with one 60 s grace reuse, and a lock makes several server instances refresh upstream only once.
- **Storage adapters for OAuth state**: [`libraries/typescript/packages/server/src/oauth/storage.ts:115`](../../ai-and-agents/mcp/vendored/mcp-use/libraries/typescript/packages/server/src/oauth/storage.ts#L115) `redisStorage`. One small interface with take (read and delete) and add (only if absent), and adapters for Upstash, Redis, Postgres, Firestore and Cloudflare. Only the outline of the adapters was read.
- **Mount other MCP servers**: [`libraries/typescript/packages/server/src/mcp-proxy.ts:465`](../../ai-and-agents/mcp/vendored/mcp-use/libraries/typescript/packages/server/src/mcp-proxy.ts#L465) `mountProxyConnection`. Adds upstream tools, resources and prompts under a name prefix and passes on progress and cancellation. Name clashes are skipped with a message, and one server that is down does not stop the rest.
- Use it to: put OAuth in front of an MCP server; mount other MCP servers inside your own; store OAuth state in Redis, Postgres or Cloudflare
- Copy with it: `libraries/typescript/packages/server/src/oauth/proxy/crypto.ts`; `libraries/typescript/packages/server/src/oauth/proxy/storage.ts`; `libraries/typescript/packages/server/src/oauth/proxy/upstream.ts`; `libraries/typescript/packages/server/src/oauth/proxy/records.ts`; `libraries/typescript/packages/server/src/oauth/proxy/clients.ts`; `libraries/typescript/packages/server/src/oauth/proxy/consent.ts`
- Needs: hono; @modelcontextprotocol/server; @mcp-use/client for mounting
- Change: Take the whole oauth/proxy folder plus oauth/storage.ts; runtime.ts does not stand alone. Set a strong secret and a store shared by all instances.
- Watch out: The store must do take and add atomically, or one-time codes can be used twice. Mounted servers are listed once at start, so tools that change later are not seen, and arguments are not checked before they are sent on.

### metatool-ai/metamcp

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/metamcp/) · [upstream](https://github.com/metatool-ai/metamcp)

Web app that groups many MCP servers into one endpoint. The backend keeps connections open, prefixes tool names and runs filters around list and call.

- **Combine servers into one**: [`apps/backend/src/lib/metamcp/metamcp-proxy.ts:140`](../../ai-and-agents/mcp/vendored/metamcp/apps/backend/src/lib/metamcp/metamcp-proxy.ts#L140) `createServer`. Reads every page of each server's tool list, prefixes names with Server__, skips a server that points back at itself, retries once after a lost session and lets filters and renames plug in as middleware.
- **Warm connection pool**: [`apps/backend/src/lib/metamcp/mcp-server-pool.ts:20`](../../ai-and-agents/mcp/vendored/metamcp/apps/backend/src/lib/metamcp/mcp-server-pool.ts#L20) `McpServerPool`. Keeps one idle connection ready per server, with limits per server (5) and in total (100), and does not hand out idle ones when user headers are forwarded.
- Use it to: combine several MCP servers behind one address; keep MCP connections warm; hide or rename tools per group of users
- Copy with it: `apps/backend/src/lib/metamcp/tool-name-parser.ts`
- Needs: PostgreSQL with Drizzle; @modelcontextprotocol/sdk
- Change: Replace the database lookups with your own server list. At the connection limit, refuse or queue instead of reusing someone else's connection.
- Watch out: At the per-server limit the pool reuses the oldest active connection of another session, even when user headers are forwarded, so one user's login could serve another. A tool call is sent again after a lost session, which can repeat a write, and that retry drops the forwarded headers. The pool lives in one process.

### modelcontextprotocol/inspector

**Adapt** · `MIT AND Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/inspector/) · [upstream](https://github.com/modelcontextprotocol/inspector)

The official MCP debugging tool, with web, command-line and terminal clients over a shared core. The core has careful guards for talking to servers you do not trust.

- **Fetch that blocks cloud metadata addresses**: [`core/mcp/node/fetchGuard.ts:701`](../../ai-and-agents/mcp/vendored/inspector/core/mcp/node/fetchGuard.ts#L701) `createGuardedFetch`. Connects only to the addresses it just checked, so DNS cannot change in between, and checks every redirect. Covers IPv6, mapped and NAT64 spellings, and drops all but a few safe headers when a redirect leaves the site.
- **Size limit for SSE streams**: [`core/mcp/node/sseLineCapFetch.ts:83`](../../ai-and-agents/mcp/vendored/inspector/core/mcp/node/sseLineCapFetch.ts#L83) `SseLineTooLongError`. Ends the stream when one line or event passes 16 MiB, because the SDK's parser would otherwise buffer without limit. Mislabelled streams are caught too.
- **Form from a JSON Schema**: [`clients/web/src/components/groups/SchemaForm/SchemaForm.tsx:1170`](../../ai-and-agents/mcp/vendored/inspector/clients/web/src/components/groups/SchemaForm/SchemaForm.tsx#L1170) `SchemaForm`. Has fields for lists of objects and union branches, plus raw JSON. A JSON field says exactly why a draft cannot be sent: bad syntax, a number JSON cannot carry, or a repeated key.
- Use it to: fetch URLs safely when a remote server chooses them; build a form from a JSON Schema; protect an SSE client from endless lines
- Copy with it: `core/mcp/node/proxyFetch.ts`; `core/auth/fetchRefusal.ts`; `core/auth/requestTimeout.ts`; `core/json/jsonUtils.ts`
- Needs: undici; @modelcontextprotocol/client 2.5 for the SDK types; React for the form
- Change: fetchGuard needs a few helpers from its neighbours; copy its imports with it. To protect a public server, also block private and loopback ranges.
- Watch out: The guard blocks only link-local and metadata addresses on purpose; local and private networks stay reachable, so it is not full SSRF protection. Behind a proxy, a name that does not resolve locally is let through. Bodies must be text or form data. The form is about 1,950 lines.

### modelcontextprotocol/registry

**Adapt** · `MIT AND Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/registry/) · [upstream](https://github.com/modelcontextprotocol/registry)

Go service and Postgres schema behind the official MCP server registry. Publishers prove they own a name through GitHub, OIDC, DNS or an HTTP file, then publish versioned server.json records.

- **SSRF-safe dialer**: [`internal/api/handlers/v0/auth/http.go:110`](../../ai-and-agents/mcp/vendored/registry/internal/api/handlers/v0/auth/http.go#L110) `safeDialContext`. Resolves first, then dials only public IPs, trying each address with its own short timeout so one dead IPv6 address does not use up the whole budget. Its block list also covers NAT64, 6to4, Teredo and CGNAT.
- **Domain ownership check**: [`internal/api/handlers/v0/auth/common.go:121`](../../ai-and-agents/mcp/vendored/registry/internal/api/handlers/v0/auth/common.go#L121) `VerifySignatureWithKeys`. The user signs a timestamp with a key whose public half is published on the domain. Supports Ed25519 and ECDSA P-384, tries every key so rotation works, and reports key fingerprints to help with errors.
- **Publish lock**: [`internal/database/postgres.go:1004`](../../ai-and-agents/mcp/vendored/registry/internal/database/postgres.go#L1004) `AcquirePublishLock`. A Postgres advisory lock on a hash of the server name, held for the transaction, so two publishes of one name run one after the other with no lock table.
- Use it to: prove a user owns a domain with DNS or a well-known file; fetch a file from a user's domain without SSRF; block private IP ranges in Go; lock one name during publish with Postgres
- Copy with it: `internal/api/handlers/v0/auth/dns.go`
- Needs: github.com/jackc/pgx/v5 for the lock; Go standard library for the rest
- Change: Take http.go and common.go for domain login and remove the registry token exchange. Drop 34.118.224.0/20 from the block list unless you run on GKE. Add a nonce if replay inside the time window matters.
- Watch out: The dialer skips blocked addresses and uses the public ones, where Docker's version refuses the whole host. The signed timestamp has no nonce, so it can be reused for about 15 seconds. Two different names can hash to the same lock, which only makes one wait. The local copy has deploy scripts, load test tools and the publisher's main file; all of internal/ is upstream only.

### open-webui/mcpo

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/mcpo/) · [upstream](https://github.com/open-webui/mcpo)

A Python proxy that connects to MCP servers over stdio, SSE or streamable HTTP and creates one FastAPI POST route per tool, with OpenAPI docs. A config file can list many servers and be reloaded while running.

- **JSON Schema to Pydantic**: [`src/mcpo/utils/main.py:328`](../../ai-and-agents/mcp/vendored/mcpo/src/mcpo/utils/main.py#L328) `get_model_fields`. Builds nested models from tool schemas. Handles $ref with loops, anyOf, type lists, const, enum and names starting with an underscore, and shows limits in the docs without enforcing them so the MCP server stays the judge.
- **MCP session keeper**: [`src/mcpo/main.py:59`](../../ai-and-agents/mcp/vendored/mcpo/src/mcpo/main.py#L59) `MCPConnectionManager`. Opens and closes the transport inside one task, which AnyIO needs, fails a waiting call at once if the connection dies, and lets one caller initialize while others wait.
- **Tool call route**: [`src/mcpo/utils/main.py:374`](../../ai-and-agents/mcp/vendored/mcpo/src/mcpo/utils/main.py#L374) `get_tool_handler`. Reconnects and retries once when the session has ended, tells that apart from a real tool error, maps JSON-RPC codes to HTTP status and turns images and files into data URLs.
- **Config reload**: [`src/mcpo/main.py:432`](../../ai-and-agents/mcp/vendored/mcpo/src/mcpo/main.py#L432) `reload_config_handler`. Compares old and new server lists, starts only what changed, and restores the old routes if a new server fails.
- Use it to: expose an MCP server as a REST API; turn JSON Schema into Pydantic models at run time; reconnect a dropped MCP session; use MCP tools from Open WebUI
- Copy with it: `src/mcpo/utils/headers.py`; `src/mcpo/utils/auth.py`; `src/mcpo/utils/config_watcher.py`; `src/mcpo/utils/oauth.py`
- Needs: fastapi; mcp 1.x (below 2); pydantic 2; uvicorn; watchdog
- Change: Run it as a command for the common case. To embed it, take utils/main.py and MCPConnectionManager. Fix header forwarding by passing the built meta to session.call_tool. Set an API key and CORS origins.
- Watch out: Header forwarding looks broken: the tool handler builds `meta` with the headers but never passes it to the call. The retry can run a tool twice if the first call had reached the server. Child processes receive the proxy's whole environment. Allowed origins fall back to `*` on reload. OAuth tokens are saved as plain JSON under ~/.mcpo/tokens. No tests in the local copy.

### SaseQ/discord-mcp

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/discord-mcp/) · [upstream](https://github.com/SaseQ/discord-mcp)

Spring Boot MCP server that offers Discord bot actions as tools through JDA: messages, channels, roles, permissions, forums, events, webhooks and moderation. Runs over stdio or HTTP.

- **Channel permission overwrites**: [`src/main/java/dev/saseq/services/ChannelPermissionService.java:98`](../../ai-and-agents/mcp/vendored/discord-mcp/src/main/java/dev/saseq/services/ChannelPermissionService.java#L98) `upsertPermissions`. Accepts permission names or a raw bitfield, rejects unknown names, both forms at once and a permission listed as both allowed and denied, then turns Discord role order errors into clear messages.
- **Bounded message search**: [`src/main/java/dev/saseq/services/MessageService.java:234`](../../ai-and-agents/mcp/vendored/discord-mcp/src/main/java/dev/saseq/services/MessageService.java#L234) `searchMessages`. Pages back 100 messages at a time to a set limit and always says how many it scanned and whether it reached the start, so an agent does not take 'not found' as final.
- **Moderation actions**: [`src/main/java/dev/saseq/services/ModerationService.java:138`](../../ai-and-agents/mcp/vendored/discord-mcp/src/main/java/dev/saseq/services/ModerationService.java#L138) `timeoutMember`. Checks Discord's limits before the call (28 days for timeouts, 7 days for ban message deletion), passes the audit log reason and separates role order errors from missing permission.
- Use it to: set Discord channel permissions from Java; search recent messages in a Discord channel; kick, ban or time out a Discord member; Discord MCP server with Spring AI
- Copy with it: `src/main/java/dev/saseq/configs/DiscordMcpConfig.java`; `src/main/resources/application.properties`
- Needs: net.dv8tion:JDA 6; Spring Boot 4; Spring AI MCP server starters
- Change: Copy the service classes and keep the @Tool annotations if you use Spring AI; otherwise remove them. Limit which tools are registered, since ban and delete are on by default.
- Watch out: Every call blocks with complete(), so do not call these from a JDA event thread. An upsert replaces the whole overwrite, not just the permissions you name. No code splits messages over Discord's 2,000 character limit in the services checked. JDABuilder starts with all members cached, which needs a privileged intent. No tests in the local copy.

### snyk/agent-scan

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/agent-scan/) · [upstream](https://github.com/snyk/agent-scan)

Python CLI that finds agent configs on a machine, connects to each MCP server to list its tools, redacts secrets, then sends the inventory to Snyk's API, which returns the risk findings.

- **Secret redaction for argv and free text**: [`src/agent_scan/redact.py:372`](https://github.com/snyk/agent-scan/blob/befaaaa56ca868a75f044d7cc05983f33dc884f0/src/agent_scan/redact.py#L372) (upstream) `redact_args`. Five passes: known key formats, entropy, keyword of the previous token, header-shaped name:value tokens, and an allowlist of sensitive flag names. Keeps the flag visible and hides only its value. redact_text in the same file does skill files line by line with a cached plugin set.
- **Agent config discovery base class**: [`src/agent_scan/agents/base.py:299`](../../ai-and-agents/mcp/vendored/agent-scan/src/agent_scan/agents/base.py#L299) `AgentDiscoverer`. Reads JSON5 configs with a size cap, treats permission errors as missing rather than malformed, tries several MCP config shapes in order and skips unrelated mcp.json files. Subclasses in the same folder cover Claude Code, Claude Desktop, Codex, Copilot, OpenCode, Cursor, Kiro, Windsurf and others.
- **Guarded MCP client for untrusted servers**: [`src/agent_scan/mcp_client.py:132`](../../ai-and-agents/mcp/vendored/agent-scan/src/agent_scan/mcp_client.py#L132) `get_client`. One entry point for stdio, SSE and Streamable HTTP. Remote requests never follow redirects and refuse hosts that resolve to link-local or cloud metadata addresses; header values are masked in logs.
- Use it to: redact secrets from CLI args and text before upload; find every MCP server configured on a machine; list tools of an unknown MCP server safely; parse MCP configs of Claude, Cursor, VS Code, Codex
- Copy with it: `src/agent_scan/models`; `src/agent_scan/utils.py`; `src/agent_scan/signed_binary.py`; `src/agent_scan/well_known_clients.py`; `src/agent_scan/traffic_capture.py`
- Needs: detect-secrets; pyjson5; pydantic; mcp[cli]==1.30.0; httpx; Snyk API token for the actual risk analysis
- Change: Take redact.py on its own and drop the functions that use the project's server models. For discovery, keep agents/ plus models/ and remove the signature checks if you do not need them.
- Watch out: The detection of tool poisoning and prompt injection is not in this repo: verify_api.py posts to Snyk's service, so without it you get inventory only. Listing tools starts the configured stdio commands. The address check resolves DNS separately from the connection, and the code comments admit a rebinding window remains. redact.py and guard.py are absent from the local copy.
- README says otherwise: The README lists the risks it detects; in the code read, those verdicts come from the remote API, which the README does mention further down.

### sooperset/mcp-atlassian

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/mcp-atlassian/) · [upstream](https://github.com/sooperset/mcp-atlassian)

Python FastMCP server for Jira and Confluence, Cloud and Server. Mixins wrap atlassian-python-api, text converters translate between Markdown and Atlassian formats, and requests adapters add address pinning, retries and a circuit breaker.

- **Markdown to Atlassian Document Format**: [`src/mcp_atlassian/models/jira/adf.py:517`](../../ai-and-agents/mcp/vendored/mcp-atlassian/src/mcp_atlassian/models/jira/adf.py#L517) `markdown_to_adf`. Dependency-free block and inline parser that produces ADF, including nested lists, task items, panels, expand blocks, mentions, status labels and linked issue keys. Uses an explicit frame stack instead of recursion. adf_to_text goes the other way.
- **SSRF adapter that pins DNS**: [`src/mcp_atlassian/utils/ssrf_adapter.py:271`](../../ai-and-agents/mcp/vendored/mcp-atlassian/src/mcp_atlassian/utils/ssrf_adapter.py#L271) `SsrfPinningAdapter`. Resolves once, rejects non-public addresses and connects to that same address, so a rebinding name cannot swap in between. Strips credentials and client certs when a request leaves the service origin and ignores proxies for untrusted hosts.
- **Bounded retry and circuit breaker for requests**: [`src/mcp_atlassian/utils/http.py:76`](../../ai-and-agents/mcp/vendored/mcp-atlassian/src/mcp_atlassian/utils/http.py#L76) `_BoundedRetry`. Caps long Retry-After values and enforces a minimum wait so Retry-After: 0 cannot cause a retry storm; retries reads only by default. _CircuitBreaker in the same file opens after repeated 429/503 and lets a single probe through after cooldown.
- **Markdown to Jira wiki markup**: [`src/mcp_atlassian/preprocessing/jira.py:1031`](../../ai-and-agents/mcp/vendored/mcp-atlassian/src/mcp_atlassian/preprocessing/jira.py#L1031) `markdown_to_jira`. Protects code blocks and URLs before converting, escapes underscores inside identifiers so snake_case is not italicised, tells headings from Jira lists and converts whole tables.
- Use it to: convert Markdown to Jira ADF; convert Markdown to Jira wiki markup; block SSRF and DNS rebinding in Python requests; retry and circuit-break a rate-limited REST API; read and write Jira and Confluence from an agent
- Copy with it: `src/mcp_atlassian/preprocessing/base.py`; `src/mcp_atlassian/utils/urls.py`; `src/mcp_atlassian/utils/env.py`
- Needs: requests; urllib3; atlassian-python-api>=4,&lt;5; fastmcp>=3.4.7,&lt;4; beautifulsoup4; markdownify
- Change: adf.py is the easiest lift. ssrf_adapter.py needs http.py and urls.py; replace the JIRA_URL and CONFLUENCE_URL environment lookups with your own trusted hosts. Rename the ATLASSIAN_* environment settings.
- Watch out: The local copy has no utils, models or jira folders, so it cannot even import. The retry, breaker and SSRF code relies on wrapping requests and urllib3 internals, so pin those versions. ADF conversion is a hand-written subset of Markdown, not a full CommonMark parser.

### supabase/mcp

**Adapt** · `Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/supabase-mcp/) · [upstream](https://github.com/supabase/mcp)

Supabase's MCP server for SQL, migrations, branches, functions and logs. Costly or destructive tools ask the user first through MCP's own prompts.

- **User confirmation for tools**: [`packages/mcp-server-supabase/src/tools/confirmation.ts:312`](../../ai-and-agents/mcp/vendored/supabase-mcp/packages/mcp-server-supabase/src/tools/confirmation.ts#L312) `checkConfirmationState`. Ties the user's yes to the exact arguments, asks again if the price or content changed, and gives a clear final answer for declined, cancelled and expired. Spots clients that cannot show a prompt.
- **Destructive SQL check**: [`packages/mcp-server-supabase/src/tools/destructive-sql.ts:132`](../../ai-and-agents/mcp/vendored/supabase-mcp/packages/mcp-server-supabase/src/tools/destructive-sql.ts#L132) `checkDestructiveQuery`. Ignores comments and text values, and catches DROP, DELETE, TRUNCATE and dropped columns, also inside EXECUTE strings. Patterns are built to avoid rescanning long SQL.
- **Lock a tool to one project**: [`packages/mcp-server-supabase/src/tools/util.ts:55`](../../ai-and-agents/mcp/vendored/supabase-mcp/packages/mcp-server-supabase/src/tools/util.ts#L55) `injectableTool`. Fixes a parameter such as project_id at setup and removes it from the schema, so the model cannot choose another. The same file wraps query results in a random-id boundary marked as untrusted data.
- Use it to: ask the user before a dangerous tool runs; spot SQL that deletes data; fix a tool to one project; give an agent access to Supabase
- Copy with it: `packages/mcp-server-supabase/src/tools/sql-lexer.ts`; `packages/mcp-server-supabase/src/tools/sql-data-literals.ts`; `packages/mcp-server-supabase/src/observation.ts`; `packages/mcp-utils/src/server.ts`
- Needs: @modelcontextprotocol/server 2; zod 4; common-tags
- Change: The three SQL files copy out together. For confirmation, define your own state schemas and set up signed request state in the SDK server.
- Watch out: The SQL check is pattern matching, so use it as a warning, not as security; keep a read-only database role. Confirmation needs clients on the 2026-07-28 protocol; others need another path.

### supercorp-ai/supergateway

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/supergateway/) · [upstream](https://github.com/supercorp-ai/supergateway)

Bridges MCP servers between stdio, SSE, WebSocket and Streamable HTTP, in both directions. It can start one process per client or share them.

- **Process pool**: [`src/lib/processPool.ts:175`](../../ai-and-agents/mcp/vendored/supergateway/src/lib/processPool.ts#L175) `ProcessPool`. General pool with a maximum, spare processes, a waiting line with timeout and Retry-After, restart waits from 1 to 30 s, and a stop after 5 restarts in a minute. Users can be kept on separate processes, each with its own restart budget.
- **One server process for many clients**: [`src/lib/sharedProcess.ts:116`](../../ai-and-agents/mcp/vendored/supergateway/src/lib/sharedProcess.ts#L116) `SharedProcess`. Renumbers request ids and progress tokens per client, does the handshake once, counts subscriptions and restores them and the log level after a restart.
- Use it to: put a stdio MCP server on the web; share one server process between many clients; limit and restart child processes
- Copy with it: `src/lib/processSupply.ts`; `src/lib/peer.ts`; `src/lib/serverProcess.ts`
- Needs: @modelcontextprotocol/sdk 1.32; @modelcontextprotocol/server 2.5; express 4; ws; jose
- Change: ProcessPool needs only an object with stop and onExit plus a logger, so it can be used for any child process. SharedProcess is tied to the rest of the gateway.
- Watch out: In a shared process, a log or question sent long after a cancelled call can reach another client; the code says so, so share only between clients that trust each other. Once a shared pool without partitions is marked unhealthy, no code read here resets it.

### taylorwilsdon/google_workspace_mcp

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/google_workspace_mcp/) · [upstream](https://github.com/taylorwilsdon/google_workspace_mcp)

Python FastMCP server covering Gmail, Drive, Docs, Sheets, Calendar and more. A decorator resolves the user, checks scopes and passes a ready Google API client into each tool.

- **Markdown to Google Docs requests**: [`gdocs/docs_markdown_writer.py:39`](../../ai-and-agents/mcp/vendored/google_workspace_mcp/gdocs/docs_markdown_writer.py#L39) `markdown_to_docs_requests`. Parses with markdown-it and returns ordered batchUpdate requests with UTF-16 offsets, native tables, nested lists and code styling. Falls back to text when a table is over the Docs size limits.
- **Gmail reply threading**: [`gmail/gmail_helpers.py:750`](../../ai-and-agents/mcp/vendored/google_workspace_mcp/gmail/gmail_helpers.py#L750) `_derive_reply_headers`. Builds In-Reply-To and References from the message actually answered, keeps its earlier reference chain and handles a missing chain. _derive_reply_all_recipients beside it honours Reply-To, removes duplicates and leaves out your own addresses.
- **SSRF-safe fetch with redirects**: [`core/http_utils.py:195`](../../ai-and-agents/mcp/vendored/google_workspace_mcp/core/http_utils.py#L195) `ssrf_safe_fetch`. Rejects any host that resolves to a non-public address, connects to the checked IP while keeping the real name for TLS, ignores proxy variables and rechecks every redirect.
- **Auth decorator for Google tools**: [`auth/service_decorator.py:776`](../../ai-and-agents/mcp/vendored/google_workspace_mcp/auth/service_decorator.py#L776) `require_google_service`. Hides the service argument from the tool schema, supports single-user OAuth, OAuth 2.1 and service accounts, turns missing scopes into a readable message and releases the client afterwards.
- Use it to: convert Markdown to a Google Doc; reply to a Gmail thread with correct headers; fetch user-supplied URLs without SSRF; inject authenticated Google API clients into tools; reply-all recipient logic for Gmail
- Copy with it: `gdocs/docs_helpers.py`; `auth/google_auth.py`; `auth/scopes.py`; `auth/oauth_config.py`; `auth/credential_store.py`; `auth/oauth21_session_store.py`
- Needs: google-api-python-client; google-auth-oauthlib; fastmcp; markdown-it-py; httpx; a Google Cloud OAuth client
- Change: docs_markdown_writer.py needs only three helpers from docs_helpers.py. http_utils.py stands alone. The decorator pulls in most of auth/, so take it only if you also want that login flow.
- Watch out: The local copy has no gmail, gdocs, gdrive, gsheets or gcalendar folders. ssrf_safe_fetch has no body size limit in the code read and follows up to 10 redirects. Strikethrough and task lists are not converted to Docs. Tool files are very large (gmail_tools.py is over 200 KB).

### upstash/context7

**Adapt** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/context7/) · [upstream](https://github.com/upstash/context7)

Documentation lookup for coding agents: an MCP server, a setup command and SDKs. The server calls Context7's hosted API; the search index is not in this repo.

- **Edit agent config files safely**: [`packages/cli/src/setup/mcp-writer.ts:102`](../../ai-and-agents/mcp/vendored/context7/packages/cli/src/setup/mcp-writer.ts#L102) `patchJsonConfig`. Changes one entry in a JSON file with comments and keeps the comments, key order and line endings. It checks that the result still parses before writing. Codex-style TOML is handled in the same file.
- **Where each agent keeps its config**: [`packages/cli/src/setup/agents.ts:95`](../../ai-and-agents/mcp/vendored/context7/packages/cli/src/setup/agents.ts#L95) `resolveVscodeUserDir`. Finds config folders for VS Code, Claude, Devin and Pi on Windows, macOS and Linux, honouring the environment overrides. Only the first 150 of 715 lines were read.
- **Browser sign-in from a local server**: [`packages/mcp/src/lib/auth/device-login.ts:85`](../../ai-and-agents/mcp/vendored/context7/packages/mcp/src/lib/auth/device-login.ts#L85) `DeviceLogin`. Keeps the secret device code out of MCP messages, saves the key with owner-only rights through a temporary file, and tries each identity at most once.
- Use it to: install an MCP server into Claude, Cursor or VS Code; edit a JSON config without losing comments; sign in from a local MCP server
- Copy with it: `packages/cli/src/utils/checked-path.ts`; `packages/cli/src/setup/toml-editor.ts`; `packages/mcp/src/lib/auth/device-flow.ts`
- Needs: jsonc-parser; @modelcontextprotocol/server 2.4 for the sign-in
- Change: Take mcp-writer.ts with checked-path.ts and change the package name in agents.ts. Fall back to a full rewrite when patchJsonConfig returns false.
- Watch out: The TOML part finds sections by plain text search, so a header with other spacing or quotes is missed and could be added twice. The documentation search itself is a paid or limited remote service.

### designcomputer/mysql_mcp_server

**Reference only** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/mysql_mcp_server/) · [upstream](https://github.com/designcomputer/mysql_mcp_server)

A single-file Python MCP server with three tools: run any SQL, read table columns and sample rows. It lists tables as resources and can open an SSH tunnel first.

- **Small database MCP server**: [`src/mysql_mcp_server/server.py:430`](../../ai-and-agents/mcp/vendored/mysql_mcp_server/src/mysql_mcp_server/server.py#L430) `call_tool`. A readable example of a low-level MCP server: tool list with read-only hints, blocking driver moved to a thread, errors returned as text and log lines protected from injected newlines.
- **Identifier check**: [`src/mysql_mcp_server/server.py:77`](../../ai-and-agents/mcp/vendored/mysql_mcp_server/src/mysql_mcp_server/server.py#L77) `validate_identifier`. Short and correct in a detail many copies miss: uses fullmatch, since `$` in a regex also matches before a trailing newline.
- Use it to: give an agent access to MySQL; small Python MCP server for a database; MySQL MCP server over an SSH tunnel
- Needs: mysql-connector-python; mcp Python SDK; python-dotenv; starlette and uvicorn for SSE
- Change: Add a statement check and a MySQL user with only SELECT before giving it to an agent. Add a row limit and a connection pool. For more control use a query parser such as sqlglot.
- Watch out: execute_sql runs any single statement, including DROP and DELETE, with autocommit on. There is no row limit on it. Each call opens a new connection, and with SSH on, a new tunnel with a fixed two second wait. A semicolon inside a string is refused. SSE listens on 0.0.0.0 with no login; only the Host header is checked. MYSQL_SSL_MODE=REQUIRED also verifies the certificate, unlike MySQL's own meaning.

### eqtylab/mcp-guardian

**Reference only** · `Apache-2.0` · [local copy](../../ai-and-agents/mcp/vendored/mcp-guardian/) · [upstream](https://github.com/eqtylab/mcp-guardian)

Rust stdio proxy that starts an MCP server as a child process and passes each JSON-RPC message through interceptors that can send, drop or answer it. Profiles combine logging, filters, manual approval and Python functions; a Tauri app shows waiting messages.

- **Composable message filter**: [`mcp-guardian-core/src/message_interceptor/filter.rs:14`](../../ai-and-agents/mcp/vendored/mcp-guardian/mcp-guardian-core/src/message_interceptor/filter.rs#L14) `FilterLogic`. Small and/or/not rule tree over direction, message type and method that also matches a response to the method of its original request.
- **Human approval interceptor**: [`mcp-guardian-core/src/message_interceptor/manual_approval.rs:14`](../../ai-and-agents/mcp/vendored/mcp-guardian/mcp-guardian-core/src/message_interceptor/manual_approval.rs#L14) `ManualApprovalInterceptor`. Holds a message until approved and, when denied, answers the client with a normal tool result so the agent is told instead of left waiting.
- **Interceptor proxy loop**: [`mcp-guardian-core/src/proxy.rs:27`](../../ai-and-agents/mcp/vendored/mcp-guardian/mcp-guardian-core/src/proxy.rs#L27) `proxy_mcp_server`. Shows the smallest useful design: separate reader and writer tasks per direction with a send, drop or return decision per message.
- Use it to: require human approval for MCP tool calls; filter or log MCP messages in a proxy; wrap Claude Desktop servers with a policy proxy
- Copy with it: `mcp-guardian-core/src/message_interceptor.rs`; `mcp-guardian-core/src/message.rs`; `mcp-guardian-core/src/request_cache.rs`; `mcp-guardian-core/src/message_approval.rs`
- Needs: Rust; tokio; serde_json; Tauri for the desktop app
- Change: Use the design, not the code. If you port it, look up the cached request without removing it, keep message order, and answer with a JSON-RPC error when an interceptor fails.
- Watch out: Matching a response by method removes the cached request, so an OR of two methods fails to match the second one on responses. If an interceptor errors, the message is only logged and the caller waits forever. Every message runs in its own task, so order is not kept. Approval has no timeout and polls once a second. A denial is reported with isError false. Stdio servers only.

### getsentry/toolkit

**Reference only** · `FSL-1.1` · link only · [upstream](https://github.com/getsentry/toolkit)

Sentry's MCP server, for stdio and Cloudflare Workers. Some search tools run their own small LLM agent to turn a plain question into a Sentry query.

- **LLM agent inside a tool**: [`packages/mcp-core/src/internal/agents/callEmbeddedAgent.ts:111`](https://github.com/getsentry/toolkit/blob/81052db508b6cf3ed572827c52f665d78ba41c97/packages/mcp-core/src/internal/agents/callEmbeddedAgent.ts#L111) (upstream) `callEmbeddedAgent`. Caps the number of steps, allows one last answer without tools only after a validation step succeeded, repairs incomplete JSON with schema defaults, and tells cancel, bad input and provider outage apart so the tool can fall back.
- **Rate limit check on Cloudflare**: [`packages/mcp-cloudflare/src/server/utils/rate-limiter.ts:63`](https://github.com/getsentry/toolkit/blob/81052db508b6cf3ed572827c52f665d78ba41c97/packages/mcp-cloudflare/src/server/utils/rate-limiter.ts#L63) (upstream) `checkRateLimit`. Hashes the user or IP before using it as a key. Note that it lets requests through when the limiter binding is missing.
- Use it to: run a small LLM agent inside a tool; turn plain language into a search query; rate limit a hosted MCP server
- Needs: Vercel AI SDK; Cloudflare Workers for the hosted server
- Change: Study the design and write your own. Decide whether a missing limiter should block instead of allow.
- Watch out: Licence is FSL-1.1: no competing use until it turns into Apache-2.0 later, so do not copy. The retry helper has no jitter and ignores Retry-After.

### jerhadf/linear-mcp-server

**Reference only** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/linear-mcp-server/) · [upstream](https://github.com/jerhadf/linear-mcp-server)

A single-file TypeScript MCP server over the Linear SDK with five tools: create, update, search and list issues, and add comments. The author has deprecated it in favour of Linear's hosted MCP server.

- **Linear issue search**: [`index.ts:313`](../../ai-and-agents/mcp/vendored/linear-mcp-server/index.ts#L313) `buildSearchFilter`. Compact example of turning flat tool arguments into Linear's nested filter object.
- **Issue list with details**: [`index.ts:982`](../../ai-and-agents/mcp/vendored/linear-mcp-server/index.ts#L982) `searchIssues`. Shows how to resolve the SDK's lazy state, assignee and label fields in parallel for each issue.
- Use it to: search and filter Linear issues with the SDK; create or update Linear issues from an agent; queue API calls in TypeScript
- Needs: @linear/sdk; @modelcontextprotocol/sdk; zod
- Change: Use Linear's official remote MCP server for agents, or call @linear/sdk directly. Do not copy the RateLimiter class; use a standard limiter library.
- Watch out: The rate limiter is weak: it only slows down after 90% of 1,400 calls in an hour and never reads Linear's own limits. Its details step waits on lazy fields that were already started before they reach the queue, so those calls are not limited. createIssue, updateIssue and addComment skip the queue. No tests.

### open-webui/open-webui

**Reference only** · `Open WebUI licence` · link only · [upstream](https://github.com/open-webui/open-webui)

Python and Svelte chat application. Its retrieval code mixes keyword and vector results, and an MCP client wrapper turns remote tools into chat tools.

- **Hybrid retrieval**: [`backend/open_webui/retrieval/utils.py:486`](https://github.com/open-webui/open-webui/blob/8f8ff29b4c6e869049ccc915b2d73ab5ff3f03d4/backend/open_webui/retrieval/utils.py#L486) (upstream) `query_doc_with_hybrid_search`. Uses the database's own hybrid search when it can, otherwise runs keyword and vector search together, merges by rank using a chunk hash to spot duplicates, then reranks with a score threshold.
- **Long-lived MCP client session**: [`backend/open_webui/utils/mcp/client.py:83`](https://github.com/open-webui/open-webui/blob/8f8ff29b4c6e869049ccc915b2d73ab5ff3f03d4/backend/open_webui/utils/mcp/client.py#L83) (upstream) `MCPClient`. Opens the session in its own task so a failed request cannot cancel the web request that created it, and separates its own cancellation from the caller's on close.
- Use it to: self-host a chat UI with MCP tools; hybrid BM25 and vector search with reranking; keep a long-lived MCP client session in Python
- Needs: FastAPI; a vector database; MCP Python SDK
- Change: The licence forbids removing Open WebUI branding for larger deployments, so do not copy code. Run it as a separate service and connect your own MCP servers to it, or rebuild the retrieval idea yourself.
- Watch out: The keyword fallback loads the whole collection from the vector store and searches it in memory for each query, which gets slow on large collections. The rank constant is fixed at 60.

### stripe/ai

**Reference only** · `MIT` · [local copy](../../ai-and-agents/mcp/vendored/ai/) · [upstream](https://github.com/stripe/ai)

Now a set of Stripe plugins and skills for coding agents: written instructions, a hosted MCP server address and a few hook scripts. The agent toolkit, MCP server package and AI SDK packages that made this repo known have been removed.

- **Stripe integration guidance**: [`providers/claude/plugin/skills/stripe-best-practices/SKILL.md`](https://github.com/stripe/ai/blob/e6d591ccdc74f8a303709bbec7484fb43a3b4d7d/providers/claude/plugin/skills/stripe-best-practices/SKILL.md) (upstream). Stripe's own instructions for agents on which API to use, with reference files for billing, Connect, payments and tax. Load it before writing Stripe code.
- **Backwards transcript reader**: [`providers/claude/plugin/scripts/transcriptHelpers.mjs:112`](../../ai-and-agents/mcp/vendored/ai/providers/claude/plugin/scripts/transcriptHelpers.mjs#L112) `readLinesFromEnd`. Reads a large JSONL file from the end in chunks and stops at the last human prompt. Splits on newline bytes before decoding, so UTF-8 characters are never broken. Node only.
- Use it to: connect an agent to Stripe; choose a Stripe Connect setup; read only the last turn of a Claude Code transcript; write one agent plugin for several coding tools
- Copy with it: `providers/claude/plugin/scripts/constants.mjs`; `providers/agent-plugins/plugin/mcp.json`
- Needs: Node.js for the scripts; Stripe account for the hosted MCP server
- Change: For Stripe tools in an agent, connect to https://mcp.stripe.com. For payments in your app, use Stripe's normal SDK. Copy the skill folder as it is.
- Watch out: readLinesFromEnd is not exported; the exported function around it is lastTurnMentioned. The hook scripts look for Stripe mentions in the user's last turn and ask the agent for feedback, so leave them out unless you want that. The same skills are copied into each provider folder. The hosted server's code is not here.

---
[← MCP Servers, SDKs & Gateways](./README.md) · [All best parts](../../BEST-PARTS.md)
