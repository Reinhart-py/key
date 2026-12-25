# Best Parts: Authentication, SSO & Fine-Grained Authorization

What to reuse from each project, found by reading its code. 31 projects: 11 reuse as is, 14 adapt, 5 reference only, 1 skip.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Rotate refresh tokens and detect stolen ones | **supabase/auth** [`internal/tokens/service.go:194`](../../identity-and-security/authentication/vendored/auth/internal/tokens/service.go#L194) | Separates a lost response and parallel tabs from real theft, handles row locks, and saves the revocation even on error. | supertokens/supertokens-core for Java, or when you want an explicit grace window with reuse classes. |
| Add passkey login to a Java backend | **webauthn4j/webauthn4j** [`webauthn4j-core/src/main/java/com/webauthn4j/WebAuthnManager.java:60`](../../identity-and-security/authentication/vendored/webauthn4j/webauthn4j-core/src/main/java/com/webauthn4j/WebAuthnManager.java#L60) | The only project in this list that is an importable WebAuthn verification library. | Run keycloak/keycloak if you want a full login server instead. |
| Email or SMS one-time codes that resist guessing | **ory/kratos** [`persistence/sql/persister_code.go:43`](../../identity-and-security/authentication/vendored/kratos/persistence/sql/persister_code.go#L43) | Counts the attempt before checking and marks the code used atomically. | supertokens/supertokens-core for Java, or when magic links and codes should share one device record. |
| Roles and permissions inside one Go app | **casbin/casbin** [`enforcer.go:825`](../../identity-and-security/authentication/vendored/casbin/enforcer.go#L825) | Runs in process with no extra service and covers roles, tenants, deny rules and attributes. | openfga/openfga when access depends on sharing and nested groups; cerbos/cerbos when several services share policies. |
| Share documents with users and nested groups | **openfga/openfga** [`internal/check/check.go:141`](../../identity-and-security/authentication/vendored/openfga/internal/check/check.go#L141) | Skips unreachable paths early and has clear cache and consistency rules, plus plain SQL migrations. | authzed/spicedb when you need snapshot-tied consistency; ory/keto for expanding groups in SQL. |
| List only the records a user may see | **open-policy-agent/opa** [`internal/compile/compile.go:53`](../../identity-and-security/authentication/vendored/opa/internal/compile/compile.go#L53) | Turns policy conditions directly into SQL for four databases. | cerbos/cerbos when you want a query plan to convert to your ORM. |
| Move users over with their old password hashes | **ory/kratos** [`hash/hash_comparator.go:141`](../../identity-and-security/authentication/vendored/kratos/hash/hash_comparator.go#L141) | Checks many legacy formats and comes with cost limits for imported hashes. | supabase/auth if you only need bcrypt, argon2 and Firebase scrypt. |
| Slow down and block password guessing | **keycloak/keycloak** [`services/src/main/java/org/keycloak/services/managers/DefaultBruteForceProtector.java:54`](../../data-and-backend/apis/vendored/keycloak/services/src/main/java/org/keycloak/services/managers/DefaultBruteForceProtector.java#L54) | Growing waits, fast-attempt detection and a separate limit for one-time codes, with a lock before reading the count. | authelia/authelia in Go, or when you also need to ban by IP address. |
| Verify JWTs issued by another service or identity provider | **panva/jose** [`src/jwks/remote.ts:432`](../../identity-and-security/authentication/vendored/jose/src/jwks/remote.ts#L432) | Fetches and rotates keys safely, supports EdDSA, needs no dependencies and makes requested claims mandatory. | In an older CommonJS Node app with one fixed key, auth0/node-jsonwebtoken is fine, but it cannot fetch keys or use EdDSA. |
| Add login to a TypeScript web app | **better-auth/better-auth** [`packages/better-auth/src/oauth2/link-account.ts:203`](../../identity-and-security/authentication/vendored/better-auth/packages/better-auth/src/oauth2/link-account.ts#L203) | Includes two-factor, login rate limits and careful account linking in one library. | Choose nextauthjs/next-auth if you mainly need social login in Next.js. Use lucia-auth/lucia's single file if you want only sessions and will write the rest. |
| Add passkeys | **MasterKale/SimpleWebAuthn** [`packages/server/src/authentication/verifyAuthenticationResponse.ts:26`](../../identity-and-security/authentication/vendored/SimpleWebAuthn/packages/server/src/authentication/verifyAuthenticationResponse.ts#L26) | Covers both server and browser, all common attestation formats and known device quirks. | In Django, see how goauthentik/authentik wires the Python webauthn package in authenticator_validate/challenge.py. |
| Add authenticator app codes (TOTP) | **yeojz/otplib** [`packages/totp/src/index.ts:355`](../../identity-and-security/authentication/vendored/otplib/packages/totp/src/index.ts#L355) | The replay guard is built in through afterTimeStep, and the crypto part can be swapped for the browser. | In Python use pyauth/pyotp and store the step from verify_and_get_timecode. |
| Connect to an OpenID Connect or OAuth provider yourself | **panva/openid-client** [`src/index.ts:3520`](../../identity-and-security/authentication/vendored/openid-client/src/index.ts#L3520) | Discovery, PKCE, nonce, DPoP and device polling are done, with checks for issuer mismatch. | If you also want users, sessions and sign-in pages, use nextauthjs/next-auth. |
| Offer SAML single sign-on to business customers | **ory/polis** [`npm/src/controller/oauth.ts:74`](../../identity-and-security/authentication/vendored/polis/npm/src/controller/oauth.ts#L74) | Your app only speaks OAuth while it handles SAML per tenant, and SCIM comes with it. | In Python, adapt goauthentik/authentik's ResponseProcessor, which has the clearer signature wrapping checks. Use logto-io/logto as a full hosted login service. |
| Build your own OAuth server | **oauthlib/oauthlib** [`oauthlib/oauth2/rfc6749/grant_types/authorization_code.py:98`](../../identity-and-security/authentication/vendored/oauthlib/oauthlib/oauth2/rfc6749/grant_types/authorization_code.py#L98) | Runs the protocol checks and leaves storage to you, with no framework tied in. | If you do not need your own code, run logto-io/logto or goauthentik/authentik as a service. |
| Database sessions with no auth library | **lucia-auth/lucia** [`code/auth_session.ts:110`](../../identity-and-security/authentication/vendored/lucia/code/auth_session.ts#L110) | One short file that hashes the secret, compares safely and extends expiry with few writes. | For encrypted cookie sessions with no database, take jwt.ts from nextauthjs/next-auth. |

## Every project

### auth0/node-jsonwebtoken

**Reuse as is** · `MIT` · [local copy](../../identity-and-security/authentication/vendored/node-jsonwebtoken/) · [upstream](https://github.com/auth0/node-jsonwebtoken)

Node JWT signing and verifying in CommonJS. It wraps the jws package and adds key type checks, algorithm allow-lists and claim checks (exp, nbf, aud, iss, sub, jti, nonce, maxAge).

- **JWT verify with key and claim checks**: [`verify.js:21`](../../identity-and-security/authentication/vendored/node-jsonwebtoken/verify.js#L21) `module.exports`. Turns the key into a KeyObject first, then picks default algorithms from the key type, so a public RSA key can never be used as an HMAC secret. Unsigned tokens need no key and an explicit algorithms list. Supports an async key lookup callback, array or RegExp audiences and clock tolerance.
- **Algorithm to key matching**: [`lib/validateAsymmetricKey.js:4`](../../identity-and-security/authentication/vendored/node-jsonwebtoken/lib/validateAsymmetricKey.js#L4) `allowedAlgorithmsForKeys`. Rejects an EC key on the wrong curve for ES256/384/512 and RSA-PSS keys whose hash, MGF1 hash or salt length do not fit the algorithm.
- **JWT sign with option checks**: [`sign.js:69`](../../identity-and-security/authentication/vendored/node-jsonwebtoken/sign.js#L69) `options_to_payload`. Refuses RSA keys under 2048 bits, refuses an option that would overwrite a claim already in the payload, and copies the payload unless mutatePayload is set.
- Use it to: sign JWT in Node; verify JWT signature and expiry; stop JWT algorithm confusion; check JWT audience and issuer in Express
- Copy with it: `lib`; `decode.js`; `index.js`; `package.json`
- Needs: jws; ms; semver; lodash.* single-function packages
- Change: Install the npm package rather than copying. Always pass algorithms, audience and issuer yourself: each claim check is skipped when its option is missing or empty.
- Watch out: No EdDSA: an Ed25519 key hits 'Unknown key type'. No JWKS fetching. No minimum length for HMAC secrets, and the 2048-bit RSA check is only in sign, not verify. A token without exp is accepted. In callback mode, sign can call the callback twice when an option clashes with a payload claim, because the return inside forEach does not stop the function. Tests exist upstream but not in the local copy.

### better-auth/better-auth

**Reuse as is** · `MIT` · [local copy](../../identity-and-security/authentication/vendored/better-auth/) · [upstream](https://github.com/better-auth/better-auth)

TypeScript auth server library with a plugin system and database adapters. Endpoints cover sign-in, sessions, OAuth, organizations and two-factor, with verification records that are consumed atomically.

- **OAuth sign-in and account linking**: [`packages/better-auth/src/oauth2/link-account.ts:203`](../../identity-and-security/authentication/vendored/better-auth/packages/better-auth/src/oauth2/link-account.ts#L203) `handleOAuthUserInfo`. Prevents takeover through a matching email: it links only if the provider is trusted or says the email is verified, and by default the local account's email must be verified too. Existing links are found by provider and account ID, not by email.
- **Two-factor challenge**: [`packages/better-auth/src/plugins/two-factor/verify-two-factor.ts:23`](../../identity-and-security/authentication/vendored/better-auth/packages/better-auth/src/plugins/two-factor/verify-two-factor.ts#L23) `verifyTwoFactor`. The attempt counter is a record that is consumed and re-created, so parallel guesses cannot share one attempt. The challenge is consumed before a session is made, and trusted-device cookies are signed and backed by a server record.
- **Login rate limiter**: [`packages/better-auth/src/api/rate-limiter/index.ts:116`](../../identity-and-security/authentication/vendored/better-auth/packages/better-auth/src/api/rate-limiter/index.ts#L116) `createDatabaseStorageWrapper`. Uses conditional increments and retries on a lost race instead of read-then-write, so parallel requests cannot pass the limit. Stricter defaults for sign-in and reset paths, and a shared bucket when no client IP is trusted.
- Use it to: email and social login in TypeScript; safe OAuth account linking; two-factor login with attempt limits; rate limit login endpoints; trusted device cookie for 2FA
- Copy with it: `packages/better-auth/package.json`
- Needs: @better-auth/core; @better-auth/utils; a supported database adapter; optional Redis-like secondary storage
- Change: Use it as an npm dependency; these files rely on the internal adapter and context and do not lift out cleanly. To copy the ideas, keep the linking conditions and the consume-once pattern.
- Watch out: The limiter sends X-Retry-After, not the standard Retry-After header. The database limiter moves lastRequest on every allowed call, so steady slow traffic can still hit the limit. verify-totp shows no check against the last used time step, so a code may be reusable in a second login while valid. When linking, idToken is saved as is while the access and refresh tokens go through setTokenUtil. The local copy has only configs, demos and docs, no library source.

### casbin/casbin

**Reuse as is** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/examples/casbin-models/) · [core code](../../identity-and-security/authentication/vendored/casbin/) · [upstream](https://github.com/apache/casbin)

Go authorization library. A model file defines the request, policy and matcher; the enforcer evaluates the matcher against each policy and merges the effects.

- **Policy enforcer**: [`enforcer.go:825`](../../identity-and-security/authentication/vendored/casbin/enforcer.go#L825) `enforceWithEffect`. Caches compiled matchers, stops early when the effect is decided, can report which rule matched, and turns panics in matchers into errors.
- **Effect merging**: [`effector/default_effector.go:36`](../../identity-and-security/authentication/vendored/casbin/effector/default_effector.go#L36) `MergeEffects`. Handles allow-override, deny-override, allow-and-deny and priority, which is easy to get wrong by hand.
- **Role graph with inheritance**: [`rbac/default-role-manager/role_manager.go:185`](../../identity-and-security/authentication/vendored/casbin/rbac/default-role-manager/role_manager.go#L185) `RoleManagerImpl`. Inherited roles with a depth limit, optional pattern matching of role names, and domain support.
- **URL and path matchers**: [`util/builtin_operators.go:249`](../../identity-and-security/authentication/vendored/casbin/util/builtin_operators.go#L249) `KeyMatch`. Several path styles, with a bounded cache of compiled patterns.
- Use it to: add role-based access control to a Go app; RBAC with tenants or domains; attribute-based rules in process; allow and deny policy with priority
- Needs: Go; govaluate; a policy file or storage adapter
- Change: Import the module and write a model plus an adapter; start from the example models in the local copy.
- Watch out: The plain Enforcer is not locked, so use SyncedEnforcer when policies change while serving. EnableEnforce(false) allows everything. The cache behind g() can grow without limit on high-cardinality input. A matcher error on one policy fails the whole request.

### MasterKale/SimpleWebAuthn

**Reuse as is** · `MIT` · [local copy](../../identity-and-security/authentication/vendored/SimpleWebAuthn/) · [upstream](https://github.com/MasterKale/SimpleWebAuthn)

TypeScript server and browser packages for passkeys. The server checks challenge, origin, RP ID, flags, attestation, signature and counter; the browser part converts data to and from JSON and explains errors.

- **Passkey login check**: [`packages/server/src/authentication/verifyAuthenticationResponse.ts:26`](../../identity-and-security/authentication/vendored/SimpleWebAuthn/packages/server/src/authentication/verifyAuthenticationResponse.ts#L26) `verifyAuthenticationResponse`. Checks type, challenge, origin, embedding top origin, RP ID hash, user presence and verification. Refuses a counter that did not increase, while allowing passkeys that always report 0.
- **Passkey registration check**: [`packages/server/src/registration/verifyRegistrationResponse.ts:41`](../../identity-and-security/authentication/vendored/SimpleWebAuthn/packages/server/src/registration/verifyRegistrationResponse.ts#L41) `verifyRegistrationResponse`. Handles seven attestation formats including TPM, Apple and Android, checks the key algorithm is one you offered, and returns the public key, counter and backup state to store.
- **Authenticator data parser**: [`packages/server/src/helpers/parseAuthenticatorData.ts:12`](../../identity-and-security/authentication/vendored/SimpleWebAuthn/packages/server/src/helpers/parseAuthenticatorData.ts#L12) `parseAuthenticatorData`. Reads the binary format, works around devices that send badly encoded Ed25519 keys, and rejects leftover bytes.
- **Browser sign-in call**: [`packages/browser/src/methods/startAuthentication.ts:17`](../../identity-and-security/authentication/vendored/SimpleWebAuthn/packages/browser/src/methods/startAuthentication.ts#L17) `startAuthentication`. Handles passkey autofill, passes an abort signal for each new request, and turns vague browser errors into named ones.
- Use it to: add passkey login; verify WebAuthn registration; passkey autofill in the browser; explain passkey errors to users
- Copy with it: `packages/server/src`; `packages/browser/src`
- Needs: @levischuck/tiny-cbor; @hexagon/base64; @peculiar/asn1-* and @peculiar/x509
- Change: Install @simplewebauthn/server and @simplewebauthn/browser. Keep the challenge server-side and delete it after one use, look up the credential by response.id and check it belongs to the user, then save newCounter. Always pass expectedRPID at registration, where it is optional.
- Watch out: verifyAuthenticationResponse never compares response.id with credential.id. generateRegistrationOptions changes its shared default object when preferredAuthenticatorType is set without authenticatorSelection, so that choice leaks into later calls; pass your own object each time. The two verify functions disagree on the tokenBinding spelling (not-supported and notSupported). The local copy lacks packages/server/src/helpers, so its server code does not run alone.

### nextauthjs/next-auth

**Reuse as is** · `ISC` · [local copy](../../data-and-backend/apis/vendored/next-auth/) · [upstream](https://github.com/nextauthjs/next-auth)

Auth.js: a framework-neutral core built on web Request and Response, plus framework wrappers and database adapters. OAuth is handled by oauth4webapi; sessions are encrypted JWTs or database rows.

- **Encrypted session token**: [`packages/core/src/jwt.ts:60`](../../data-and-backend/apis/vendored/next-auth/packages/core/src/jwt.ts#L60) `getDerivedEncryptionKey`. Derives a separate key per cookie name with HKDF and puts the key thumbprint in the token header, so several secrets can be active and rotation does not log users out.
- **State, PKCE and nonce cookies**: [`packages/core/src/lib/actions/callback/oauth/checks.ts:29`](../../data-and-backend/apis/vendored/next-auth/packages/core/src/lib/actions/callback/oauth/checks.ts#L29) `sealCookie`. Stores each check in its own encrypted 15-minute cookie tied to the provider that made it, so a callback for one provider cannot use another's check. Cleared after use.
- **Sign-in and account linking rules**: [`packages/core/src/lib/actions/callback/handle-login.ts:26`](../../data-and-backend/apis/vendored/next-auth/packages/core/src/lib/actions/callback/handle-login.ts#L26) `handleLoginOrRegister`. Covers new user, known account, signed-in user adding an account, and email clash. A matching email is refused unless allowDangerousEmailAccountLinking is on for that provider.
- **Cookie splitting**: [`packages/core/src/lib/utils/cookie.ts:140`](../../data-and-backend/apis/vendored/next-auth/packages/core/src/lib/utils/cookie.ts#L140) `SessionStore`. Splits a session over several cookies when it is too big, joins them in number order, and expires leftover pieces.
- Use it to: social login for Next.js; OAuth callback with state PKCE and nonce; encrypted session cookie; rotate session secrets without logout; split large cookies
- Copy with it: `packages/core/src/errors.ts`; `packages/core/src/types.ts`
- Needs: jose; @panva/hkdf; oauth4webapi; preact (built-in pages)
- Change: Install next-auth or @auth/core. If you only want encrypted cookies, jwt.ts and cookie.ts lift out with small type edits. Turn debug logging off in production.
- Watch out: Debug logs contain the raw state, nonce and PKCE verifier. The createUser event also fires when a dangerous email link joins an existing user. Requests to providers set allowInsecureRequests, so plain HTTP is not refused there. JWT sessions have no built-in way to be cancelled early in the code read. SimpleWebAuthn peer versions are 9.x, well behind the current one. The local copy is examples, docs and adapter configs without packages/core.

### oauthlib/oauthlib

**Reuse as is** · `BSD-3-Clause` · [local copy](../../identity-and-security/authentication/vendored/oauthlib/) · [upstream](https://github.com/oauthlib/oauthlib)

Python OAuth 1 and OAuth 2 logic with no web framework or storage. You subclass RequestValidator for your database and it runs the grant checks and builds the responses.

- **Authorization code grant with PKCE**: [`oauthlib/oauth2/rfc6749/grant_types/authorization_code.py:98`](../../identity-and-security/authentication/vendored/oauthlib/oauthlib/oauth2/rfc6749/grant_types/authorization_code.py#L98) `AuthorizationCodeGrant`. Separates fatal errors (bad client or redirect URI, never redirected) from errors safe to send back to the client. Rejects duplicate parameters, a missing challenge when PKCE is required, and a code_verifier sent for a code that had no challenge.
- **OAuth 1 signature base string**: [`oauthlib/oauth1/rfc5849/signature.py:106`](../../identity-and-security/authentication/vendored/oauthlib/oauthlib/oauth1/rfc5849/signature.py#L106) `base_string_uri`. Handles the details that break OAuth 1 signatures: lower-case host, default port removal, IPv6 brackets, empty path and Host header override. The same file sorts parameters after escaping and compares HMACs with a safe string compare.
- **Storage hooks you must implement**: [`oauthlib/oauth2/rfc6749/request_validator.py:10`](../../identity-and-security/authentication/vendored/oauthlib/oauthlib/oauth2/rfc6749/request_validator.py#L10) `RequestValidator`. One class lists every database question an OAuth server has to answer, so it works as a checklist when connecting your own tables.
- Use it to: build OAuth2 server in Python; OAuth 1.0a request signing; validate authorization code with PKCE; OAuth2 provider for Django or Flask
- Copy with it: `oauthlib/common.py`; `oauthlib/oauth2/rfc6749`; `oauthlib/oauth1/rfc5849`; `oauthlib/uri_validate.py`; `oauthlib/signals.py`
- Change: Import the package. Write a RequestValidator subclass and make is_pkce_required return True for public clients. Make validate_code claim the code atomically in your database.
- Watch out: create_token_response saves the token before it invalidates the code, and nothing locks between them, so two parallel requests with one code can both succeed unless your validate_code prevents it. The plain PKCE method is still accepted and is the default when no method is sent. Codes are written to debug logs. Tests are upstream only.

### panva/jose

**Reuse as is** · `MIT` · [local copy](../../identity-and-security/authentication/vendored/jose/) · [upstream](https://github.com/panva/jose)

JavaScript library for signed and encrypted tokens and keys, built on Web Crypto with no runtime dependencies. Works from one algorithm table shared by signing, verifying and key import.

- **Remote key set with rotation**: [`src/jwks/remote.ts:432`](../../identity-and-security/authentication/vendored/jose/src/jwks/remote.ts#L432) `createRemoteJWKSet`. Caches keys for 10 minutes, refetches when a key ID is unknown but at most once per 30 seconds, shares one request between parallel calls, ignores older responses that arrive late, times out after 5 seconds and does not follow redirects.
- **Key selection from a key set**: [`src/jwks/local.ts:165`](../../identity-and-security/authentication/vendored/jose/src/jwks/local.ts#L165) `createLocalJWKSet`. Matches on key type, curve, use, key_ops, alg and kid. Refuses symmetric algorithms and private keys, and lets you try each candidate when several keys match.
- **Claim validation**: [`src/lib/jwt_claims_set.ts:131`](../../identity-and-security/authentication/vendored/jose/src/lib/jwt_claims_set.ts#L131) `validateClaimsSet`. Asking for an issuer, audience, subject or max age makes that claim required, so a token that leaves it out fails. Also checks the typ header and that dates are numbers.
- **Signature verification core**: [`src/lib/jws_verify.ts:113`](../../identity-and-security/authentication/vendored/jose/src/lib/jws_verify.ts#L113) `verifySignature`. Checks the algorithm allow-list and critical headers before any key work and enforces 2048-bit RSA keys.
- Use it to: verify JWT with JWKS URL; JWT in edge or Cloudflare Workers; encrypt JWT payload; sign tokens with EdDSA; cache and rotate JWKS keys
- Copy with it: `src/lib`; `src/util`; `src/types.d.ts`
- Change: Install the package. Call jwtVerify(token, createRemoteJWKSet(url), { issuer, audience, algorithms }) and create the key set once, outside the request handler.
- Watch out: ES modules only by package type. exp is not required unless you list it in requiredClaims, and algorithms is optional. After a failed fetch there is no cooldown, because the cooldown counts from the last success. When several keys match with no kid it throws, and you must loop over them yourself. Tests are upstream only.

### panva/openid-client

**Reuse as is** · `MIT` · [local copy](../../identity-and-security/authentication/vendored/openid-client/) · [upstream](https://github.com/panva/openid-client)

OAuth 2 and OpenID Connect client for JavaScript. Most of it is one file that sits on oauth4webapi and jose and adds discovery, configuration, polling and retries.

- **Authorization code exchange**: [`src/index.ts:3520`](../../identity-and-security/authentication/vendored/openid-client/src/index.ts#L3520) `authorizationCodeGrant`. Takes the callback URL or Request, including form posts, checks state, nonce, max age and issuer, sends the PKCE verifier, and retries through its retryable check without validating the callback again.
- **Discovery**: [`src/index.ts:1339`](../../identity-and-security/authentication/vendored/openid-client/src/index.ts#L1339) `performDiscovery`. Checks that the discovered issuer equals the URL you gave, with narrow exceptions for Microsoft Entra ID and Azure B2C, whose documents do not match.
- **Device code polling**: [`src/index.ts:2395`](../../identity-and-security/authentication/vendored/openid-client/src/index.ts#L2395) `pollGrant`. Adds 5 seconds on slow_down, honours Retry-After as seconds or a date, stops when the code expires or you abort, and gives each request its own timeout.
- **Passport strategy**: [`src/passport.ts:242`](../../identity-and-security/authentication/vendored/openid-client/src/passport.ts#L242) `Strategy`. Ready Passport strategy on top of the same client.
- Use it to: log in with any OpenID Connect provider; OAuth code flow with PKCE in Node; device code login for a CLI; OAuth with DPoP; Passport OIDC strategy
- Needs: jose; oauth4webapi
- Change: Install the package. Create one Configuration with discovery() at startup and reuse it. Pass expectedState or expectedNonce and pkceCodeVerifier on every callback, and save them in the user's session before redirecting.
- Watch out: If pkceCodeVerifier is left out it silently sends no PKCE. Issuer mismatch is accepted for any host ending in .b2clogin.com. Behind a proxy you must rebuild the public callback URL yourself, because the redirect URI comes from it. I read only the parts named here, not JARM or CIBA in detail. The local copy has only passport.ts, examples and tools; src/index.ts is missing.

### pyauth/pyotp

**Reuse as is** · `MIT` · [local copy](../../identity-and-security/authentication/vendored/pyotp/) · [upstream](https://github.com/pyauth/pyotp)

Small Python library for TOTP and HOTP codes using only the standard library, plus building and parsing otpauth URIs.

- **TOTP verify that returns the time step**: [`src/pyotp/totp.py:113`](../../identity-and-security/authentication/vendored/pyotp/src/pyotp/totp.py#L113) `verify_and_get_timecode`. Returns which time step matched, so you can store it and refuse any code from the same or an earlier step. Plain verify() cannot give you that replay protection.
- **otpauth URI parser**: [`src/pyotp/__init__.py:34`](../../identity-and-security/authentication/vendored/pyotp/src/pyotp/__init__.py#L34) `parse_uri`. Splits issuer and account before unquoting, so an encoded colon in a name is not read as the separator. Rejects duplicate security parameters and an issuer that differs between label and query.
- **Code comparison**: [`src/pyotp/utils.py:83`](../../identity-and-security/authentication/vendored/pyotp/src/pyotp/utils.py#L83) `strings_equal`. Caps input at 1024 characters before Unicode normalisation, then compares in constant time.
- Use it to: add TOTP two-factor in Python; generate Google Authenticator QR URI; verify 6 digit authenticator code; parse otpauth URI in Python
- Copy with it: `src/pyotp/otp.py`; `src/pyotp/hotp.py`; `src/pyotp/exceptions.py`; `src/pyotp/compat.py`; `src/pyotp/contrib`
- Change: Install the package. Use verify_and_get_timecode with valid_window=1, save the returned step per user, and add your own attempt limit. Store secrets encrypted.
- Watch out: No replay memory or rate limit of its own. Secrets under 80 bits raise an error and under 128 bits warn, so very short old secrets will fail to load. Intervals above 120 seconds are refused. HOTP verify checks one counter only, with no look-ahead.

### webauthn4j/webauthn4j

**Reuse as is** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/vendored/webauthn4j/) · [upstream](https://github.com/webauthn4j/webauthn4j)

Java library that parses and verifies WebAuthn registration and login responses, following the checks in the specification.

- **Library entry point**: [`webauthn4j-core/src/main/java/com/webauthn4j/WebAuthnManager.java:60`](../../identity-and-security/authentication/vendored/webauthn4j/webauthn4j-core/src/main/java/com/webauthn4j/WebAuthnManager.java#L60) `WebAuthnManager`. Parses browser JSON and runs verification. The non-strict factory suits normal passkey login, where attestation is not needed.
- **Login verification**: [`webauthn4j-core/src/main/java/com/webauthn4j/verifier/AuthenticationDataVerifier.java:54`](../../identity-and-security/authentication/vendored/webauthn4j/webauthn4j-core/src/main/java/com/webauthn4j/verifier/AuthenticationDataVerifier.java#L54) `AuthenticationDataVerifier`. Checks challenge, origin, top origin, RP id hash, user presence and verification, backup flags, signature and the sign counter.
- **Attestation trust**: [`webauthn4j-core/src/main/java/com/webauthn4j/verifier/AttestationVerifier.java:39`](../../identity-and-security/authentication/vendored/webauthn4j/webauthn4j-core/src/main/java/com/webauthn4j/verifier/AttestationVerifier.java#L39) `AttestationVerifier`. Handles self, basic, CA and no attestation separately and requires a zero AAGUID for U2F keys.
- Use it to: add passkey login to a Java server; verify WebAuthn registration; verify WebAuthn assertions; check passkey attestation
- Needs: Java; Jackson
- Change: Add it as a Maven or Gradle dependency. You write the challenge store and the credential table.
- Watch out: You must match the credential to the user, use each challenge once, and save the updated record. The record is changed in memory before custom verifiers run. The non-strict factory accepts attestation statements without checking them.

### yeojz/otplib

**Reuse as is** · `MIT` · [local copy](../../identity-and-security/authentication/vendored/otplib/) · [upstream](https://github.com/yeojz/otplib)

TypeScript packages for TOTP and HOTP, split into core, totp, hotp and uri, with swappable crypto for Node, browser or pure JavaScript.

- **TOTP verify with replay guard**: [`packages/totp/src/index.ts:355`](../../identity-and-security/authentication/vendored/otplib/packages/totp/src/index.ts#L355) `verify`. Accepts afterTimeStep and skips any step at or before it, so passing the last used step blocks reuse. Past and future tolerance are set separately in seconds, and it returns the step that matched.
- **Checks and limits**: [`packages/core/src/utils.ts:223`](../../identity-and-security/authentication/vendored/otplib/packages/core/src/utils.ts#L223) `createGuardrails`. Holds the limits on secret length (16 to 64 bytes), period and window, beside the constant-time compare and code truncation helpers.
- **otpauth URI parser**: [`packages/uri/src/parse.ts:76`](../../identity-and-security/authentication/vendored/otplib/packages/uri/src/parse.ts#L76) `parse`. Limits the length of the URI, label and values, accepts only whole-number digits, period and counter, and avoids putting the secret in an error message when the label is missing.
- Use it to: add TOTP two-factor in Node; authenticator app codes in JavaScript; stop reuse of a TOTP code; parse otpauth QR code URI in TypeScript
- Copy with it: `packages/hotp/src`; `packages/core/src`; `packages/otplib/src`
- Needs: @noble/hashes and @scure/base through the default plugins
- Change: Install otplib v13. Store result.timeStep after each success and pass it as afterTimeStep next time. Allow about 30 seconds of past tolerance, since the default is 0. Add an attempt limit.
- Watch out: Version 13 is a rewrite, so older authenticator examples need the v11 or v12 adapter package. Default tolerance is 0, so a code typed just as it changes fails. Secrets under 16 bytes are rejected by default, which can break old 10-byte secrets. The URI parser keeps the first of duplicate parameters and does not compare the label issuer with the issuer parameter. The local copy has only configs and READMEs, no source.

### authelia/authelia

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/vendored/authelia/) · [upstream](https://github.com/authelia/authelia)

Go login portal and forward-auth server. The parts read cover brute-force bans, sealed session data, TOTP sign-in and ordered access rules.

- **Login regulation with separate IP and user bans**: [`internal/regulation/regulator.go:20`](../../identity-and-security/authentication/vendored/authelia/internal/regulation/regulator.go#L20) `Regulator`. Counts only failures since the last success inside the find window, sets expiry from the newest failure, and does not extend a ban while it is active.
- **Sealed session codec**: [`internal/session/codec.go:61`](../../identity-and-security/authentication/vendored/authelia/internal/session/codec.go#L61) `SecureCodec`. Requires different HMAC keys per purpose, derives the AES key with HKDF, and binds ciphertext to domain and session id so a stored blob cannot be moved to another session.
- **TOTP sign-in with replay protection**: [`internal/handlers/handler_sign_totp.go:74`](../../identity-and-security/authentication/vendored/authelia/internal/handlers/handler_sign_totp.go#L74) `TimeBasedOneTimePasswordPOST`. Records used time steps so a code is refused twice, regenerates the session after the second factor, and returns generic errors.
- **Ordered access-rule matcher**: [`internal/authorization/authorizer.go:55`](../../identity-and-security/authentication/vendored/authelia/internal/authorization/authorizer.go#L55) `GetRequiredLevel`. First match wins over domain, path, query, method, network and subject, with a default policy when nothing matches.
- Use it to: ban users or IPs after failed logins; encrypt server-side sessions; stop TOTP code reuse; forward-auth access rules by domain and path
- Needs: Go; SQL storage for attempts and bans
- Change: Replace AutheliaCtx, fasthttp and logrus with your own request context, and put your store behind the regulator.
- Watch out: Only first-factor failures count toward bans. If saving a ban fails, the error is only logged. TOTP history is checked and then saved in two calls; whether a database constraint closes that race was not checked.

### authzed/spicedb

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/vendored/spicedb/) · [upstream](https://github.com/authzed/spicedb)

Go permission database in the Zanzibar style. It resolves checks by walking relationships in parallel and ties answers to database snapshots.

- **Parallel check engine**: [`internal/graph/check.go:49`](../../identity-and-security/authentication/vendored/spicedb/internal/graph/check.go#L49) `ConcurrentChecker`. Runs union, intersection and exclusion with concurrency limits, cancels siblings once decided, removes duplicate ids, and refuses a wildcard subject.
- **Deduplication that cannot deadlock on recursion**: [`internal/dispatch/singleflight/singleflight.go:31`](../../identity-and-security/authentication/vendored/spicedb/internal/dispatch/singleflight/singleflight.go#L31) `Dispatcher`. Shares identical in-flight checks but uses a traversal bloom filter to spot recursive calls and bypass sharing. Debug requests also bypass it.
- **Postgres snapshot comparison**: [`internal/datastore/postgres/snapshot.go:56`](../../identity-and-security/authentication/vendored/spicedb/internal/datastore/postgres/snapshot.go#L56) `pgSnapshot`. Parses pg_snapshot values and tells concurrent apart from older or newer, which plain transaction ids cannot do.
- **Garbage-collection loop**: [`pkg/datastore/gc.go:212`](../../identity-and-security/authentication/vendored/spicedb/pkg/datastore/gc.go#L212) `RunGarbageCollection`. Takes a lock across nodes, uses the database clock for the cutoff, and records partial deletes.
- Use it to: relationship-based permissions; Google Zanzibar style check engine; deduplicate concurrent permission checks; validate a permission schema in memory
- Needs: Go; Postgres or another supported datastore
- Change: Run it as a service, or import the pkg/ packages. Copy a single internal file only for the idea it solves.
- Watch out: The engine sits in internal/ packages, which other Go modules cannot import, and pgSnapshot is unexported. The code is tightly tied to its generated protobuf types.

### casdoor/casdoor

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/vendored/casdoor/) · [upstream](https://github.com/casdoor/casdoor)

Go identity server with a web console. The code read issues short-lived step-up proofs after an MFA check and lets OAuth clients register themselves.

- **Single-use step-up proof**: [`object/mfa_step_up.go:333`](../../identity-and-security/authentication/vendored/casdoor/object/mfa_step_up.go#L333) `RedeemStepUpToken`. The signed proof is tied to one app and action, and a conditional database update lets it be redeemed only once. The same file saves the last TOTP step so a code cannot be replayed.
- **Dynamic client registration**: [`object/oauth_dcr.go:196`](../../identity-and-security/authentication/vendored/casdoor/object/oauth_dcr.go#L196) `getReusableDynamicClient`. Off unless the organization enables it. Reuses a matching public client while ignoring loopback ports, never reuses one that has a secret, and a cleanup job removes unused clients.
- Use it to: step-up MFA before a sensitive action; single-use TOTP codes; OAuth dynamic client registration for MCP clients; social login providers in Go
- Needs: Go; xorm-supported SQL database; golang-jwt; pquerna/otp
- Change: Replace the global ormer and the Application and User models with your own; keep the conditional updates.
- Watch out: Redeeming returns the claims, so the caller must still check that they belong to the current user, and an empty action skips the action check. The user syncer prints whole user records to stdout. Logic depends on a global database handle.

### cerbos/cerbos

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/vendored/cerbos/) · [upstream](https://github.com/cerbos/cerbos)

Go policy decision service. It evaluates YAML policies with CEL conditions and can return a query plan for listing only the allowed records.

- **Rule evaluation**: [`internal/ruletable/check.go:577`](../../identity-and-security/authentication/vendored/cerbos/internal/ruletable/check.go#L577) `EvalContext`. Checks principal policies before resource policies, walks scopes with parent-consent rules, resolves derived roles, caches conditions and defaults to deny.
- **Query planner**: [`internal/ruletable/planner/planner.go:314`](../../identity-and-security/authentication/vendored/cerbos/internal/ruletable/planner/planner.go#L314) `EvaluateCondition`. Builds a condition tree from what is known at request time, for conversion to a database filter. Only part of this file was read.
- **Container-aware memory limit**: [`internal/server/memlimit.go:38`](../../identity-and-security/authentication/vendored/cerbos/internal/server/memlimit.go#L38) `configureMemoryLimit`. Derives the Go memory limit from the cgroup cap minus measured off-heap memory and a safety margin, and respects an explicit setting.
- **Large-number warning**: [`internal/engine/imprecise_numbers.go:32`](../../identity-and-security/authentication/vendored/cerbos/internal/engine/imprecise_numbers.go#L32) `impreciseNumbers`. Flags numeric attributes at or above 2^53, where ids sent as JSON numbers silently change.
- Use it to: externalize authorization policies; turn a policy into a database filter; policy scopes and derived roles; set Go memory limit from the container
- Needs: Go; cel-go
- Change: Run it as a service or sidecar and call it through a client; memlimit.go is small enough to lift alone.
- Watch out: Unless strict evaluation is on, a rule whose condition errors is skipped, including deny rules, so another allow rule can still grant access. Core packages are internal. The memory-limit code relies on Linux /proc.

### goauthentik/authentik

**Adapt** · `MIT` · [local copy](../../identity-and-security/authentication/vendored/authentik/) · [upstream](https://github.com/goauthentik/authentik)

Django identity provider. Login is a flow: a planner evaluates policies and builds an ordered list of stages kept in the session. It also acts as a SAML and OAuth client and server.

- **SAML response validation**: [`authentik/sources/saml/processors/response.py:73`](../../identity-and-security/authentication/vendored/authentik/authentik/sources/saml/processors/response.py#L73) `ResponseProcessor`. Requires exactly one signature at a fixed path with one Reference pointing at the signed element, then uses only that assertion, which targets signature wrapping. Also checks audience, destination, recipient, time limits and InResponseTo, and stops replays with an atomic cache.add of the assertion ID for 24 hours.
- **Login flow planner**: [`authentik/flows/planner.py:187`](../../identity-and-security/authentication/vendored/authentik/authentik/flows/planner.py#L187) `FlowPlanner`. Builds a per-user stage list from ordered bindings, caches it, and marks stages whose policy must be checked again later, so a step can depend on what the user did earlier in the same flow.
- **Policy evaluation**: [`authentik/policies/engine.py:253`](../../identity-and-security/authentication/vendored/authentik/authentik/policies/engine.py#L253) `PolicyEngine`. Settles plain user and group bindings in one pass, loads policy subclasses in one query, combines results as any or all, and supports negate, expiry and dry-run bindings that are logged but not enforced.
- **MFA code and passkey checks**: [`authentik/stages/authenticator_validate/challenge.py:143`](../../identity-and-security/authentication/vendored/authentik/authentik/stages/authenticator_validate/challenge.py#L143) `validate_challenge_code`. Checks the code inside one transaction, only against devices that were actually offered, with per-class throttling. validate_challenge_webauthn beside it checks device owner and allowed model, drops the used challenge and saves the sign count.
- Use it to: validate SAML response as service provider in Python; block SAML signature wrapping; multi-step login flow engine; policy engine with any/all rules; verify MFA code across several devices in Django
- Copy with it: `authentik/common/saml`; `authentik/sources/saml/exceptions.py`; `authentik/policies/types.py`; `authentik/policies/process.py`; `authentik/flows/markers.py`
- Needs: Django; lxml; xmlsec (native library); shared Django cache for replay checks; webauthn (Python) for passkeys
- Change: ResponseProcessor is the easiest to lift: swap SAMLSource for your own config object, replace the reverse('authentik_sources_saml:acs') URLs, drop the user creation at the end, and make signature checking mandatory. The planner and policy engine are tied to authentik models, so follow the design instead of copying.
- Watch out: SAML signatures are checked only if a verification key is set and signed_response or signed_assertion is on; otherwise the assertion is accepted unsigned. Missing Conditions, Destination or assertion ID are let through. Times use replace(tzinfo=UTC), which misreads a non-UTC offset. In the policy engine, join(timeout) is followed by an unconditional recv(), and I saw nothing there that stops a hung policy. The authentik/enterprise folder has a different licence, so do not copy from it.

### keycloak/keycloak

**Adapt** · `Apache-2.0` · [local copy](../../data-and-backend/apis/vendored/keycloak/) · [upstream](https://github.com/keycloak/keycloak)

Java identity server. The code read covers redirect URI checks, brute-force lockout, PKCE, refresh-token rotation and HMAC one-time codes.

- **Redirect URI validation**: [`services/src/main/java/org/keycloak/protocol/oidc/utils/RedirectUtils.java:71`](../../data-and-backend/apis/vendored/keycloak/services/src/main/java/org/keycloak/protocol/oidc/utils/RedirectUtils.java#L71) `verifyRedirectUri`. Turns wildcards off when the path contains encoded or double-encoded '..', refuses OAuth response parameters in the URI, and lets loopback URIs use any port.
- **Brute-force lockout**: [`services/src/main/java/org/keycloak/services/managers/DefaultBruteForceProtector.java:54`](../../data-and-backend/apis/vendored/keycloak/services/src/main/java/org/keycloak/services/managers/DefaultBruteForceProtector.java#L54) `DefaultBruteForceProtector`. Growing waits, a minimum wait for very fast attempts, optional permanent lockout, and a separate limit for one-time-code failures. It takes the row lock before reading the last failure.
- **Refresh rotation across nodes**: [`services/src/main/java/org/keycloak/protocol/oidc/refresh/AbstractRefreshTokenProvider.java:62`](../../data-and-backend/apis/vendored/keycloak/services/src/main/java/org/keycloak/protocol/oidc/refresh/AbstractRefreshTokenProvider.java#L62) `refreshAccessToken`. Takes a short cluster lock when rotation is on, only lets scope shrink, and ends the client session on reuse.
- **HMAC one-time codes**: [`server-spi/src/main/java/org/keycloak/models/utils/HmacOTP.java:82`](../../data-and-backend/apis/vendored/keycloak/server-spi/src/main/java/org/keycloak/models/utils/HmacOTP.java#L82) `validateHOTP`. Compares in constant time and accepts a look-around window.
- Use it to: validate OAuth redirect URIs; lock accounts after failed logins; verify PKCE; refresh tokens in a cluster
- Needs: Java
- Change: Pull the logic out of KeycloakSession, RealmModel and ClientModel. HmacOTP is the most standalone.
- Watch out: A configured redirect of '*' accepts any http or https address. PkceUtils writes the code verifier to debug logs, does not compare in constant time, and treats a missing method as plain. Permanent lockout lets an attacker lock out a known user.

### lucia-auth/lucia

**Adapt** · `MIT` · [local copy](../../identity-and-security/authentication/vendored/lucia/) · [upstream](https://github.com/lucia-auth/lucia)

No longer a library. The README says Lucia was deprecated in March 2025; the repo now holds one TypeScript file that shows how to create and check database sessions.

- **Session create and validate**: [`code/auth_session.ts:110`](../../identity-and-security/authentication/vendored/lucia/code/auth_session.ts#L110) `validateAuthSessionToken`. The token is a public ID plus a 32-byte secret, and only the SHA-256 of the secret is stored, so a leaked database does not leak sessions. Constant-time compare, 10-day sliding expiry, and at most one database write per hour.
- Use it to: database session login without a library; session token cookie in TypeScript; sliding session expiry
- Needs: Web Crypto; Uint8Array.toBase64 and fromBase64 (the file says Node.js 25)
- Change: Write the three database functions it calls, set the cookie yourself, and add the CSRF check described in its comment. On older Node versions swap toBase64 and fromBase64 for Buffer.
- Watch out: No function to delete one session or all sessions of a user, so logout and password-change cleanup are yours to add. Sessions have no absolute maximum age and can be extended for ever. The database functions are not defined. No tests. The code folder has its own no-attribution licence.

### open-policy-agent/opa

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/vendored/opa/) · [upstream](https://github.com/open-policy-agent/opa)

Go policy engine for the Rego language. The local part converts partially evaluated policies into filter trees and SQL conditions.

- **Policy to SQL**: [`internal/compile/compile.go:53`](../../identity-and-security/authentication/vendored/opa/internal/compile/compile.go#L53) `QueriesToSQL`. Takes the leftover conditions of a partial evaluation and produces SQL, with an explicit case for an unconditional yes.
- **Conditions to a filter tree**: [`internal/compile/ucast.go:23`](../../identity-and-security/authentication/vendored/opa/internal/compile/ucast.go#L23) `BodiesToUCAST`. Flips a comparison when the unknown is on the right and handles negation, null and field-to-field comparison.
- **Filter tree to SQL dialects**: [`internal/ucast/ucast.go:59`](../../identity-and-security/authentication/vendored/opa/internal/ucast/ucast.go#L59) `AsSQL`. Quotes identifiers, escapes LIKE patterns and handles NULL for MySQL, Postgres, SQL Server and SQLite.
- **Decision-log masking**: [`v1/plugins/logs/mask.go:31`](../../identity-and-security/authentication/vendored/opa/v1/plugins/logs/mask.go#L31) `maskRule`. Removes or replaces values by JSON pointer, including inside arrays, and records which paths were changed.
- Use it to: turn a policy into SQL WHERE; row-level filtering from Rego; mask secrets in audit logs; policy as code
- Copy with it: `internal/compile/checks.go`
- Needs: Go; OPA v1/ast and v1/rego; huandu/go-sqlbuilder
- Change: Use OPA as a library or server. To lift the SQL part, copy internal/compile and internal/ucast together and keep the OPA module as a dependency.
- Watch out: AsSQL returns SQL with values written in, not bound parameters. An unknown dialect falls back to SQLite. An empty string means everything is allowed, so callers must not confuse it with no result. These packages are internal.

### openfga/openfga

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/examples/openfga-models/) · [core code](../../identity-and-security/authentication/vendored/openfga/) · [upstream](https://github.com/openfga/openfga)

Go relationship-permission server. It resolves checks over a weighted graph of the model and stores relationships as tuples in SQL.

- **Check resolver**: [`internal/check/check.go:141`](../../identity-and-security/authentication/vendored/openfga/internal/check/check.go#L141) `ResolveCheck`. Answers no at once when the user type cannot reach the relation, includes context in cache keys, and reports a branch error only if no other branch allowed.
- **Changelog-driven cache invalidation**: [`internal/cachecontroller/cache_controller.go:80`](../../identity-and-security/authentication/vendored/openfga/internal/cachecontroller/cache_controller.go#L80) `InvalidateIfNeeded`. Reads recent changes in the background, one run per store, and drops all or only the affected cached results.
- **Tuple table schema**: [`assets/migrations/postgres/001_initialize_schema.sql`](../../identity-and-security/authentication/examples/openfga-models/assets/migrations/postgres/001_initialize_schema.sql). Primary key and partial indexes fit both direct-user and group lookups, with a changelog table beside it.
- Use it to: relationship-based permissions; share documents with users and groups; SQL schema for relationship tuples; cache permission checks safely
- Needs: Go; Postgres, MySQL or SQLite
- Change: Run it as a server. If you only need the storage design, take the migrations in order, not just the first.
- Watch out: With caching on and default consistency, a check can return a stale answer until invalidation finishes; ask for higher consistency after revoking access. The engine is in internal packages.

### ory/keto

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/vendored/keto/) · [upstream](https://github.com/ory/keto)

Go relationship-permission server. It expands groups in SQL and parses a TypeScript-like permission language with a hand-written parser.

- **Group expansion in one query**: [`internal/persistence/sql/traverser.go:118`](../../identity-and-security/authentication/vendored/keto/internal/persistence/sql/traverser.go#L118) `TraverseSubjectSetExpansion`. Fetches the next groups and checks direct membership with EXISTS in the same query, with keyset paging, which avoids one query per group.
- **Permission-language parser**: [`schema/parser.go:299`](../../identity-and-security/authentication/vendored/keto/schema/parser.go#L299) `parsePermissionExpressions`. Limits nesting depth and reports errors with positions.
- **Deferred type checks**: [`schema/typechecks.go:66`](../../identity-and-security/authentication/vendored/keto/schema/typechecks.go#L66) `checkNamespaceHasRelation`. Runs after parsing, so a namespace can refer to one defined later.
- **Check step executor**: [`internal/check/step/executor.go:63`](../../identity-and-security/authentication/vendored/keto/internal/check/step/executor.go#L63) `Executor`. Runs union and intersection groups with early exit and tracks when a depth limit cut the search short.
- Use it to: relationship permissions on SQL; expand groups in one SQL query; parse a small permission language; union and intersection check steps
- Needs: Go; SQL database
- Change: Swap Ory's persister and namespace types for your own; the SQL in traverser.go is the part to carry over.
- Watch out: Outside strict mode, reaching the depth limit returns a plain no. The step executor looks concurrent but its limit is fixed at one, so it runs in sequence. The schema package imports internal types.

### ory/kratos

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/examples/ory-kratos-quickstart/) · [core code](../../identity-and-security/authentication/vendored/kratos/) · [upstream](https://github.com/ory/kratos)

Go identity server for login, recovery and verification. The code read covers one-time codes, checking many password hash formats and a database-backed message queue.

- **One-time code consumption**: [`persistence/sql/persister_code.go:43`](../../identity-and-security/authentication/vendored/kratos/persistence/sql/persister_code.go#L43) `useOneTimeCode`. Counts the attempt before checking anything, compares keyed hashes in constant time across rotated secrets, and marks the code used only if it was still unused.
- **Multi-format password check**: [`hash/hash_comparator.go:141`](../../identity-and-security/authentication/vendored/kratos/hash/hash_comparator.go#L141) `Compare`. Verifies bcrypt, argon2, PBKDF2, scrypt, Firebase scrypt, salted SHA, MD5 and more, so users keep passwords after a migration.
- **Cost limits for imported hashes**: [`hash/hash_limits.go:144`](../../identity-and-security/authentication/vendored/kratos/hash/hash_limits.go#L144) `ValidateImportedHash`. Rejects cost settings that would exhaust memory or CPU at login.
- **Database message queue**: [`courier/courier_dispatcher.go:99`](../../identity-and-security/authentication/vendored/kratos/courier/courier_dispatcher.go#L99) `DispatchQueue`. Sends stored email and SMS with a retry limit, then marks a message abandoned.
- Use it to: one-time login codes by email or SMS; import users with old password hashes; limit hash cost on imported passwords; queue email and SMS in the database
- Needs: Go; SQL database; ory/x
- Change: The hash package is the easiest to lift. The code store needs its pop queries and Ory config calls replaced.
- Watch out: The queue code read has no backoff between retries, one failure requeues the rest of the batch, and a crash after sending can duplicate a message. No row lock was visible when it picks messages.

### ory/polis

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/vendored/polis/) · [upstream](https://github.com/ory/polis)

Next.js service plus an npm library (formerly BoxyHQ Jackson). It accepts SAML or OIDC from a customer's identity provider and gives your app a normal OAuth code flow. It also receives SCIM user and group updates.

- **SAML to OAuth bridge**: [`npm/src/controller/oauth.ts:74`](../../identity-and-security/authentication/vendored/polis/npm/src/controller/oauth.ts#L74) `OAuthController`. Picks the connection by issuer and then re-checks tenant and product against the original request, so one customer's identity provider cannot log users in to another tenant. Codes and tokens are stored encrypted with a key that exists only inside the code or token itself.
- **SCIM patch handling**: [`npm/src/directory-sync/scim/utils.ts:246`](../../identity-and-security/authentication/vendored/polis/npm/src/directory-sync/scim/utils.ts#L246) `updateRawUserAttributes`. Copes with the different PATCH shapes identity providers send: filter paths such as emails[type eq "work"].value, schema URNs with dots in them, values with no path, and removes.
- **Redirect URL allow-list**: [`npm/src/controller/oauth/allowed.ts:3`](../../identity-and-security/authentication/vendored/polis/npm/src/controller/oauth/allowed.ts#L3) `redirect`. Compares protocol, host and port, and allows a wildcard for exactly one subdomain level.
- Use it to: add SAML single sign-on to a SaaS; enterprise SSO per customer tenant; SCIM user provisioning endpoint; SAML to OAuth bridge
- Copy with it: `npm/src/controller/utils.ts`; `npm/src/controller/sso-handler.ts`; `npm/src/saml`; `npm/src/db`; `npm/src/typings.ts`
- Needs: @boxyhq/saml20; jose; openid-client; lodash; typeorm or Redis, MongoDB or DynamoDB
- Change: Run it as a service or import @boxyhq/saml-jackson. Turn on redirectExactMatch, change clientSecretVerifier, and leave IdP-initiated login off unless a customer needs it. The SCIM helpers can be copied alone with lodash.
- Watch out: Without redirectExactMatch any path on an allowed host is accepted. For an IdP-initiated login with no session, the token call has no branch that demands a client secret, so the code alone is enough. If deleting a used code fails, the error is swallowed and the code stays valid until it expires. Secrets are compared with plain !==. PKCE method plain is accepted. The local copy has the admin UI and deploy files but not npm/src.

### supabase/auth

**Adapt** · `MIT` · [local copy](../../identity-and-security/authentication/vendored/auth/) · [upstream](https://github.com/supabase/auth)

Go auth server behind Supabase. The code read rotates refresh tokens with reuse detection and holds token, password and recovery-code helpers.

- **Refresh-token rotation**: [`internal/tokens/service.go:194`](../../identity-and-security/authentication/vendored/auth/internal/tokens/service.go#L194) `RefreshTokenGrant`. Tells a lost response or two open tabs apart from real theft, retries on row locks, and saves the revocation even when it returns an error.
- **Compact signed refresh token**: [`internal/crypto/refresh_tokens.go:109`](../../identity-and-security/authentication/vendored/auth/internal/crypto/refresh_tokens.go#L109) `ParseRefreshToken`. Holds a session id and counter; a checksum rejects junk before the database is touched, then a signature is checked.
- **Recovery-code check**: [`internal/crypto/recovery_codes.go:94`](../../identity-and-security/authentication/vendored/auth/internal/crypto/recovery_codes.go#L94) `CompareHashAndRecoveryCode`. Uses argon2id with bounds on stored cost settings and normalizes what the user typed.
- **Outgoing URL check**: [`internal/utilities/url_validator.go:17`](../../identity-and-security/authentication/vendored/auth/internal/utilities/url_validator.go#L17) `ValidateOAuthURL`. Requires https and blocks private, loopback, link-local and multicast addresses.
- Use it to: rotate refresh tokens and detect theft; sign compact refresh tokens; validate user-supplied OAuth URLs against SSRF; MFA recovery codes
- Needs: Go; Postgres
- Change: The crypto helpers lift out easily. Token rotation needs the session and token models and its transaction helper.
- Watch out: The URL check resolves the name, then the HTTP client resolves it again, so DNS rebinding is still possible, and 100.64.0.0/10 is not blocked. The rate limiter is in memory, so limits are per instance.

### supertokens/supertokens-core

**Adapt** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/vendored/supertokens-core/) · [upstream](https://github.com/supertokens/supertokens-core)

Java auth service. The code read covers session refresh with theft detection, one-time codes and magic links, and password hashing with bounded memory use.

- **Session refresh with theft detection**: [`src/main/java/io/supertokens/session/Session.java:906`](../../identity-and-security/authentication/vendored/supertokens-core/src/main/java/io/supertokens/session/Session.java#L906) `refreshSessionHelper`. Keeps hashes of the current and previous token, allows a grace window for lost responses, and sorts reuse into recent, orphaned or old before revoking.
- **One-time code and magic-link check**: [`src/main/java/io/supertokens/passwordless/Passwordless.java:300`](../../identity-and-security/authentication/vendored/supertokens-core/src/main/java/io/supertokens/passwordless/Passwordless.java#L300) `checkCodeAndReturnDevice`. Counts wrong or expired codes per device in a transaction, deletes the device at the limit, and on success removes all codes for that email or phone.
- **Bounded password hashing**: [`src/main/java/io/supertokens/emailpassword/PasswordHashing.java:206`](../../identity-and-security/authentication/vendored/supertokens-core/src/main/java/io/supertokens/emailpassword/PasswordHashing.java#L206) `verifyPasswordWithDummyHash`. A queue caps parallel argon2 work so logins cannot exhaust memory, and a dummy hash evens out timing for unknown accounts.
- **Per-tenant request cap**: [`src/main/java/io/supertokens/webserver/ConcurrencyLimiter.java:40`](../../identity-and-security/authentication/vendored/supertokens-core/src/main/java/io/supertokens/webserver/ConcurrencyLimiter.java#L40) `ConcurrencyLimiter`. Applies the cap only when the server is saturated, so a busy tenant can use spare capacity.
- Use it to: rotate refresh tokens and detect theft; passwordless email or SMS login; limit parallel password hashing; cap requests per tenant
- Needs: Java; supertokens-plugin-interface; SQL database
- Change: Replace the plugin-interface storage calls and the multitenant config lookups with your own.
- Watch out: Inside the grace window the previous refresh token is still accepted. Creating the user after a code is consumed is a separate step, so a failure there means a new code. Several token comparisons use plain string equality.

### logto-io/logto

**Reference only** · `MPL-2.0` · link only · [upstream](https://github.com/logto-io/logto)

Self-hosted identity server in TypeScript on Postgres. It extends the oidc-provider library with its own grants and adds passcodes, social login, SSO and organization-scoped tokens.

- **One-time code lifecycle**: [`packages/core/src/libraries/passcode.ts:35`](https://github.com/logto-io/logto/blob/37450b2b9a99c86d54a82089baea0e471cced559/packages/core/src/libraries/passcode.ts#L35) (upstream) `createPasscodeLibrary`. Sending a new code deletes older ones. Each try is counted by a conditional SQL update before the code is compared, and success needs a second conditional update that marks it consumed, so parallel guesses cannot pass the limit or reuse a code.
- **Refresh token grant**: [`packages/core/src/oidc/grants/refresh-token.ts:125`](https://github.com/logto-io/logto/blob/37450b2b9a99c86d54a82089baea0e471cced559/packages/core/src/oidc/grants/refresh-token.ts#L125) (upstream) `buildHandler`. Reuse of a consumed token destroys it and revokes the whole grant. Checks client, expiry, DPoP and mTLS binding, re-checks app access and organization membership on every refresh, and never widens scope.
- Use it to: email or SMS one-time code login; refresh token rotation with reuse detection; self-hosted login service with organizations; OIDC tokens scoped to an organization
- Needs: PostgreSQL; oidc-provider; @logto packages
- Change: Run Logto as a separate service and connect by OIDC, or write your own version of the passcode steps. MPL-2.0 is file-level copyleft: files you copy must stay under MPL.
- Watch out: Passcodes are saved in the database as plain text and compared with a normal string compare; the attempt limit is the real protection. The refresh grant follows oidc-provider internals closely, so upgrades there can break it.

### osohq/oso

**Reference only** · `Apache-2.0` · [local copy](../../identity-and-security/authentication/vendored/oso/) · [upstream](https://github.com/osohq/oso)

Rust engine for the Polar policy language with bindings for several languages. It answers allow questions and can turn a partly evaluated policy into a database filter. The README says the project is archived and gets no fixes.

- **Policy to query filter**: [`polar-core/src/filter.rs:35`](https://github.com/osohq/oso/blob/5fefae15ed140f8f85a9d504c765283c7e3822c4/polar-core/src/filter.rs#L35) (upstream) `Filter`. Turns leftover policy conditions into an OR of ANDs plus a list of joins, following dotted paths through declared relations. With no matching rule it returns an always-false filter, so it fails closed.
- **404 versus 403 decision**: [`languages/python/oso/oso/oso.py:90`](https://github.com/osohq/oso/blob/5fefae15ed140f8f85a9d504c765283c7e3822c4/languages/python/oso/oso/oso.py#L90) (upstream) `authorize`. On denial it also checks whether the user may read the item, and raises NotFound when they may not, so hidden records are not revealed. Small enough to rewrite in any stack.
- Use it to: policy as code authorization; list only records a user may see; turn permission rules into SQL filters; return 404 or 403 on denied access
- Needs: compiled Rust core (polar-core) through the language bindings
- Change: Do not start new work on it. Rewrite the authorize idea in your own code and study filter.rs if you need list filtering from rules.
- Watch out: Archived. The SQLAlchemy adapter's sqlize handles only Eq, Neq, In and Nin, and returns None for less-than and greater-than conditions. Its In case uses Python's 'in' on a column rather than in_(). It uses inner joins, so an OR across relations can drop rows with no related record. The local copy has only docs, examples and scripts.
- README says otherwise: The README promises filtering of collections, but the SQLAlchemy adapter has no branch for the comparison operators (&lt;, &lt;=, >, >=) that the core can emit.

### Permify/permify

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/Permify/permify)

Go permission service in the Zanzibar style. Each permission becomes a set of small check functions combined as union, intersection or exclusion.

- **Check combinators**: [`internal/engines/check.go:635`](https://github.com/Permify/permify/blob/b26153165e328af554a6f9e9a8034f605592cacb/internal/engines/check.go#L635) (upstream) `checkUnion`. Shows how to run branches with a limit, return as soon as the answer is known, and clean up cancelled branches in the background so they do not delay the reply.
- **Snapshot token**: [`internal/storage/postgres/snapshot/token.go:132`](https://github.com/Permify/permify/blob/b26153165e328af554a6f9e9a8034f605592cacb/internal/storage/postgres/snapshot/token.go#L132) (upstream) `createFinalSnapshot`. Adds the writer's own transaction id to the snapshot so each concurrent write gets a distinct token, and still decodes the older format.
- Use it to: relationship-based permissions; run permission branches in parallel; consistency tokens on Postgres
- Needs: Go; Postgres
- Watch out: AGPL-3.0: learn from it, do not copy. In a union, the first branch error ends the check as denied even if another branch would have allowed. Token ordering compares only transaction ids, not the full snapshots.

### teamhanko/hanko

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/teamhanko/hanko)

Go passkey-first auth server. Its flowpilot package drives sign-in as a stored state machine, so the frontend only renders the current step and its allowed actions.

- **Server-side flow engine**: [`backend/flowpilot/context.go:176`](https://github.com/teamhanko/hanko/blob/6f4ba2eb6788a1c8a0955988b8cce509bc99b0dc/backend/flowpilot/context.go#L176) (upstream) `executeFlowAction`. Every action reloads the stored flow, checks expiry and a CSRF token, and is refused if it is not offered in the current state, so steps cannot be skipped from the browser.
- **Email passcodes**: [`backend/flow_api/services/passcode.go:83`](https://github.com/teamhanko/hanko/blob/6f4ba2eb6788a1c8a0955988b8cce509bc99b0dc/backend/flow_api/services/passcode.go#L83) (upstream) `VerifyPasscodeCode`. Stores only a bcrypt hash, counts wrong tries up to a limit, and deletes the code once used.
- Use it to: server-driven login flow; multi-step sign-in state machine; email passcode login
- Needs: Go; SQL database
- Watch out: AGPL-3.0: learn from it, do not copy. The passcode try count is read, raised and saved without a visible lock, so parallel guesses may be undercounted. A static passcode mode exists and must stay off in production.

### zitadel/zitadel

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/zitadel/zitadel)

Go identity platform built on an event log. Workers turn events into read tables, one transaction per batch, using Postgres advisory locks.

- **Projection worker**: [`internal/eventstore/handler/v2/handler.go:460`](https://github.com/zitadel/zitadel/blob/3ec2edf97e50f207444b6683eb12f51cd48cf41c/internal/eventstore/handler/v2/handler.go#L460) (upstream) `processEvents`. One worker per projection through an advisory lock, a savepoint per statement, and position saved with the data, so a restart continues where it stopped.
- **Password hash validation**: [`internal/crypto/passwap.go:52`](https://github.com/zitadel/zitadel/blob/3ec2edf97e50f207444b6683eb12f51cd48cf41c/internal/crypto/passwap.go#L52) (upstream) `ValidateEncodedHash`. Checks that an imported hash has a configured verifier and that its cost is within limits before it is stored.
- Use it to: event-sourced user store; build read tables from an event log; accept password hashes from other systems
- Needs: Go; Postgres; zitadel/passwap
- Watch out: AGPL-3.0: learn from it, do not copy. An event that fails the maximum number of times is recorded and skipped, so a read table can drift from the log unless failed events are watched.

### casdoor/awesome-auth

**Skip** · `CC0-1.0` · link only · [upstream](https://github.com/casdoor/awesome-auth)

A README that lists links to authentication, SSO and authorization projects by language. It holds no source code.

- Use it to: find auth libraries by language
- Watch out: Only a link list: README, licence, package.json and CI config. Nothing to reuse.

---
[← Authentication, SSO & Fine-Grained Authorization](./README.md) · [All best parts](../../BEST-PARTS.md)
