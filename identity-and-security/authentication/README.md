# Authentication, SSO & Fine-Grained Authorization

> **Domain**: Identity & Security · **Path**: `identity-and-security/authentication/` · **Tags**: `auth`, `sso`, `oauth2`, `oidc`, `rbac`, `rebac`, `casbin`, `openfga`, `better-auth`, `keycloak`

Identity platforms (Keycloak, Authentik, Casdoor, Ory Kratos), app auth (Better Auth, Auth.js), and authorization engines (OpenFGA, Casbin).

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

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
