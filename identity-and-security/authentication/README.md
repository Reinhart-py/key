# Authentication, SSO & Fine-Grained Authorization

> **Domain**: Identity & Security · **Path**: `identity-and-security/authentication/` · **Tags**: `auth`, `sso`, `oauth2`, `oidc`, `rbac`, `rebac`, `casbin`, `openfga`, `better-auth`, `keycloak`

Identity platforms (Keycloak, Authentik, Casdoor, Ory Kratos), app auth (Better Auth, Auth.js), and authorization engines (OpenFGA, Casbin).

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/casbin-models/`](./examples/casbin-models/) - Casbin RBAC, ABAC, ACL, and multi-tenant policy models (`Apache-2.0`)
- [`examples/ory-kratos-quickstart/`](./examples/ory-kratos-quickstart/) - Ory Kratos Docker Compose & identity schema quickstart (`Apache-2.0`)
- [`examples/openfga-models/`](./examples/openfga-models/) - OpenFGA ReBAC assets & authorization references (`Apache-2.0`)

## When to Use What

| Layer | Recommended Option | License | Best For |
| :--- | :--- | :--- | :--- |
| **App Auth (TS)** | `Better Auth` / `Auth.js` | MIT / ISC | Embedded auth, sessions, OAuth, organizations |
| **Full IdP / SSO** | `Keycloak` / `Casdoor` / `Ory Kratos` | Apache-2.0 | Enterprise SAML/OIDC, centralized user directory |
| **Policy AuthZ (RBAC/ABAC)** | `Casbin` | Apache-2.0 | Multi-tenant role & policy enforcement |
| **Relationship AuthZ (ReBAC)** | `OpenFGA` | Apache-2.0 | Google Zanzibar-style document/org sharing permissions |

## How It Works (Architecture)

```mermaid
flowchart LR
  User["User"] --> AuthN["AuthN: Better Auth / Keycloak / Ory Kratos"]
  AuthN -->|JWT / Session (userId, orgId)| API["Backend API"]
  API -->|Check(user, relation, object)| AuthZ["AuthZ: OpenFGA / Casbin"]
```

## Dependencies & Prerequisites

- Docker (for Ory Kratos / Keycloak / OpenFGA)
- PostgreSQL

## Setup & Quickstart

```bash
# Inspect Casbin RBAC/ABAC/multi-tenant policy models
ls identity-and-security/authentication/examples/casbin-models/examples

# Run Ory Kratos quickstart Docker Compose
ls identity-and-security/authentication/examples/ory-kratos-quickstart/contrib/quickstart
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [casdoor/awesome-auth](https://github.com/casdoor/awesome-auth) | `CC0-1.0` | - | 554 | Awesome list for authentication and authorization |
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | `Apache-2.0` | Java | 38.5k | Open Source Identity and Access Management For Modern Applications and Services |
| [goauthentik/authentik](https://github.com/goauthentik/authentik) | `MIT / Custom Enterprise` | Python | 26.7k | The authentication glue you need. |
| [casdoor/casdoor](https://github.com/casdoor/casdoor) | `Apache-2.0` | Go | 15.1k | An open-source Agent-first Identity and Access Management (IAM) /LLM MCP & agent gateway and auth serv... |
| [ory/kratos](https://github.com/ory/kratos) | `Apache-2.0` | Go | 14.1k | **Vendored** at [`examples/ory-kratos-quickstart/`](./examples/ory-kratos-quickstart/) - Headless cloud-native authentication and identity management written in Go. Scales to a billion+ users... |
| [nextauthjs/next-auth](https://github.com/nextauthjs/next-auth) | `ISC` | TypeScript | 28.4k | Authentication for the Web. |
| [better-auth/better-auth](https://github.com/better-auth/better-auth) | `MIT` | TypeScript | 31.2k | The most comprehensive authentication framework |
| [supabase/auth](https://github.com/supabase/auth) | `MIT` | Go | 2.6k | A JWT based API for managing users and issuing JWT tokens |
| [lucia-auth/lucia](https://github.com/lucia-auth/lucia) | `MIT` | TypeScript | 10.4k | Authentication, simple and clean |
| [openfga/openfga](https://github.com/openfga/openfga) | `Apache-2.0` | Go | 6.3k | **Vendored** at [`examples/openfga-models/`](./examples/openfga-models/) - A high-performance and flexible authorization/permission engine built for developers and inspired by G... |
| [casbin/casbin](https://github.com/apache/casbin) | `Apache-2.0` | Go | 20.6k | **Vendored** at [`examples/casbin-models/`](./examples/casbin-models/) - Apache Casbin: an authorization library that supports access control models like ACL, RBAC, ABAC. |
| [Permify/permify](https://github.com/Permify/permify) | `AGPL-3.0` | Go | 6.0k | An open-source authorization as a service inspired by Google Zanzibar, designed to build and manage fi... |
<!-- collection:start -->
## Collected Resources

28 resources from the source collection, 24 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Gateways, auth, and API security

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [nextauthjs/next-auth](https://github.com/nextauthjs/next-auth) | Authentication for Next.js with OAuth providers, sessions, JWT, and database adapters. | `ISC` | 28.4k | [`vendored/next-auth`](../../data-and-backend/apis/vendored/next-auth/) | **In this repo** |
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | Identity and access management with OIDC, SAML, social login, RBAC, and user federation. | `Apache-2.0` | 38.7k | [`vendored/keycloak`](../../data-and-backend/apis/vendored/keycloak/) | **In this repo** |

### Identity providers and authentication platforms

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [goauthentik/authentik](https://github.com/goauthentik/authentik) | Identity provider with SSO, OAuth2, OIDC, SAML, LDAP, proxy outposts, flows, and MFA. | `MIT` | 26.8k | [`vendored/authentik`](vendored/authentik/) | **In this repo** |
| [zitadel/zitadel](https://github.com/zitadel/zitadel) | Event-sourced identity platform with multi-tenancy, OIDC, SAML, passkeys, MFA, and fine-grained permissions. | `AGPL-3.0` | 15.9k | - | Link only (licence) |
| [ory/kratos](https://github.com/ory/kratos) | Headless identity server with registration, login, MFA, passkeys, OIDC, and identity schemas. | `Apache-2.0` | 14.1k | [`vendored/kratos`](vendored/kratos/) | **In this repo** |
| [authelia/authelia](https://github.com/authelia/authelia) | Reverse-proxy SSO portal with OIDC, 2FA, passkeys, access rules, and session management. | `Apache-2.0` | 30.0k | [`vendored/authelia`](vendored/authelia/) | **In this repo** |
| [logto-io/logto](https://github.com/logto-io/logto) | Customer identity platform with OIDC, SAML, social login, MFA, organizations, and RBAC. | `MPL-2.0` | 15.1k | - | Link only (licence) |
| [supertokens/supertokens-core](https://github.com/supertokens/supertokens-core) | Authentication with email/password, social login, passwordless, sessions, MFA, and user roles. | `Apache-2.0` | 15.3k | [`vendored/supertokens-core`](vendored/supertokens-core/) | **In this repo** |
| [better-auth/better-auth](https://github.com/better-auth/better-auth) | TypeScript authentication framework with OAuth, passkeys, 2FA, organizations, API keys, and adapters. | `MIT` | 31.2k | [`vendored/better-auth`](vendored/better-auth/) | **In this repo** |
| [supabase/auth](https://github.com/supabase/auth) | Authentication service with email, phone, OAuth, SAML, MFA, and row-level-security integration. | `MIT` | 2.6k | [`vendored/auth`](vendored/auth/) | **In this repo** |
| [teamhanko/hanko](https://github.com/teamhanko/hanko) | Passwordless authentication with passkeys, email OTP, and a user management API. | `AGPL-3.0` | 9.1k | - | Link only (licence) |
| [ory/polis](https://github.com/ory/polis) | SAML and OIDC bridge that adds enterprise SSO to existing apps. | `Apache-2.0` | 2.3k | [`vendored/polis`](vendored/polis/) | **In this repo**; listed as `boxyhq/jackson` |

### WebAuthn, passkeys, OAuth, and JWT

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [MasterKale/SimpleWebAuthn](https://github.com/MasterKale/SimpleWebAuthn) | WebAuthn and passkey server and browser helpers. | `MIT` | 2.4k | [`vendored/SimpleWebAuthn`](vendored/SimpleWebAuthn/) | **In this repo** |
| [panva/openid-client](https://github.com/panva/openid-client) | Certified OpenID Connect relying-party client with discovery, PKCE, tokens, and DPoP. | `MIT` | 2.5k | [`vendored/openid-client`](vendored/openid-client/) | **In this repo**; listed as `panva/node-openid-client` |
| [oauthlib/oauthlib](https://github.com/oauthlib/oauthlib) | Low-level OAuth 1 and OAuth 2 request signing and validation. | `BSD-3-Clause` | 3.0k | [`vendored/oauthlib`](vendored/oauthlib/) | **In this repo** |
| [panva/jose](https://github.com/panva/jose) | JOSE, JWT, JWE, JWK, and JWKS implementation for JavaScript. | `MIT` | 7.9k | [`vendored/jose`](vendored/jose/) | **In this repo** |
| [auth0/node-jsonwebtoken](https://github.com/auth0/node-jsonwebtoken) | Widely used JWT signing and verification library. | `MIT` | 18.2k | [`vendored/node-jsonwebtoken`](vendored/node-jsonwebtoken/) | **In this repo** |
| [webauthn4j/webauthn4j](https://github.com/webauthn4j/webauthn4j) | WebAuthn server implementation for Java. | `Apache-2.0` | 605 | [`vendored/webauthn4j`](vendored/webauthn4j/) | **In this repo** |
| [pyauth/pyotp](https://github.com/pyauth/pyotp) | TOTP and HOTP generation and verification for Python. | `MIT` | 3.4k | [`vendored/pyotp`](vendored/pyotp/) | **In this repo** |
| [yeojz/otplib](https://github.com/yeojz/otplib) | TOTP and HOTP utilities for JavaScript. | `MIT` | 2.3k | [`vendored/otplib`](vendored/otplib/) | **In this repo**; listed as `yeoman/otplib` |

### Authorization and permissions

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [apache/casbin](https://github.com/apache/casbin) | Policy-based authorization with ACL, RBAC, ABAC, and domain or tenant models. | `Apache-2.0` | 20.6k | [`examples/casbin-models`](examples/casbin-models/) | **In this repo**; listed as `casbin/casbin` |
| [openfga/openfga](https://github.com/openfga/openfga) | Google Zanzibar-inspired relationship authorization with low-latency checks and expand APIs. | `Apache-2.0` | 6.3k | [`vendored/openfga`](vendored/openfga/) | **In this repo** |
| [ory/keto](https://github.com/ory/keto) | Relationship-based access control with Zanzibar-style tuples and permission checks. | `Apache-2.0` | 5.4k | [`vendored/keto`](vendored/keto/) | **In this repo** |
| [Permify/permify](https://github.com/Permify/permify) | Authorization service with schema-based relationships, ABAC attributes, and multi-tenancy. | `AGPL-3.0` | 6.0k | - | Link only (licence) |
| [cerbos/cerbos](https://github.com/cerbos/cerbos) | Policy decision point with YAML policies, RBAC, ABAC, and audit trails. | `Apache-2.0` | 4.7k | [`vendored/cerbos`](vendored/cerbos/) | **In this repo** |
| [authzed/spicedb](https://github.com/authzed/spicedb) | Zanzibar-inspired permissions database used by Google-scale systems. | `Apache-2.0` | 7.3k | [`vendored/spicedb`](vendored/spicedb/) | **In this repo** |
| [open-policy-agent/opa](https://github.com/open-policy-agent/opa) | General-purpose policy engine using Rego for authorization, admission, and compliance. | `Apache-2.0` | 12.6k | [`vendored/opa`](vendored/opa/) | **In this repo** |
| [osohq/oso](https://github.com/osohq/oso) | Embedded authorization framework with policy-as-code in multiple languages. | `Apache-2.0` | 3.5k | [`vendored/oso`](vendored/oso/) | **In this repo**; archived upstream |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
