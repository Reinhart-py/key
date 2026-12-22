# Payment Gateways & Webhook Verification

> **Domain**: Commerce & Business Apps · **Path**: `commerce/payment-gateways/` · **Tags**: `payments`, `stripe`, `razorpay`, `paypal`, `payu`, `upi`, `webhooks`, `hmac`

Stripe, Razorpay, and PayPal SDK examples plus production HMAC-SHA256 webhook signature verifiers.

## What This Category Contains

- [`examples/webhook-verification.ts`](./examples/webhook-verification.ts) — Unified Razorpay + Stripe HMAC-SHA256 verification helper
- [`examples/razorpay-node/`](./examples/razorpay-node/) — Razorpay Node.js SDK & examples (`MIT`)
- [`examples/razorpay-python/`](./examples/razorpay-python/) — Razorpay Python SDK & examples (`MIT`)
- [`examples/stripe-node-samples/`](./examples/stripe-node-samples/) — Stripe Node.js examples (`MIT`)
- [`examples/stripe-samples/`](./examples/stripe-samples/) — 7 vendored `stripe-samples` reference apps (`MIT`: checkout, subscriptions, Link, agents, Workers)

## When to Use What

| Gateway | Best For | Key Strength |
| :--- | :--- | :--- |
| **Stripe** | Global cards, SaaS subscriptions, Connect | Best-in-class API, Checkout, Billing |
| **Razorpay** | India UPI, NetBanking, RuPay, cards, mandates | Essential for Indian SaaS & marketplaces |
| **PayPal** | Global consumer wallet checkout | High buyer trust in US/EU |
| **PayU** | India & emerging markets gateway | Alternative Indian payment aggregator |

## How It Works (Architecture)

```mermaid
sequenceDiagram
  participant Client as Frontend Checkout
  participant Server as Backend API
  participant PG as Stripe / Razorpay
  Client->>Server: POST /checkout/create-order
  Server->>PG: Create Order / Checkout Session
  PG-->>Client: Order ID / Session URL
  Client->>PG: Complete UPI / Card Payment
  PG->>Server: POST /webhooks/payments (HMAC Signature)
  Server->>Server: Verify Signature + Idempotency Check -> Fulfill
```

## Dependencies & Prerequisites

- Test API keys & Webhook Signing Secret
- Raw request body preserved for HMAC verification

## Setup & Quickstart

```bash
# Inspect unified Stripe + Razorpay HMAC verification helper
cat commerce/payment-gateways/examples/webhook-verification.ts
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [razorpay/razorpay-node](https://github.com/razorpay/razorpay-node) | `MIT` | JavaScript | 245 | **Vendored** at [`examples/razorpay-node/`](./examples/razorpay-node/) — Razorpay node.js bindings |
| [razorpay/razorpay-python](https://github.com/razorpay/razorpay-python) | `MIT` | Python | 177 | **Vendored** at [`examples/razorpay-python/`](./examples/razorpay-python/) — Razorpay Python SDK |
| [stripe/stripe-node](https://github.com/stripe/stripe-node) | `MIT` | TypeScript | 4.6k | **Vendored** at [`examples/stripe-node-samples/`](./examples/stripe-node-samples/) — Node.js library for the Stripe API. |
| [stripe/stripe-python](https://github.com/stripe/stripe-python) | `MIT` | Python | 2.1k | Python library for the Stripe API. |
| [paypal/paypal-js](https://github.com/paypal/paypal-js) | `Apache-2.0` | TypeScript | 349 | PayPal JS Monorepo containing a loading wrapper, TypeScript types, and a React library for the PayPal ... |
| [stripe-samples/accept-a-payment](https://github.com/stripe-samples/accept-a-payment) | `MIT` | JavaScript | 862 | **Vendored** at [`examples/stripe-samples/accept-a-payment/`](./examples/stripe-samples/accept-a-payment/) — Learn how to accept a payment from customers around the world with a variety of payment methods. |
| [stripe-samples/checkout-one-time-payments](https://github.com/stripe-samples/checkout-one-time-payments) | `MIT` | CSS | 1.1k | **Vendored** at [`examples/stripe-samples/checkout-one-time-payments/`](./examples/stripe-samples/checkout-one-time-payments/) — Use Checkout to quickly collect one-time payments. |
| [stripe-samples/checkout-single-subscription](https://github.com/stripe-samples/checkout-single-subscription) | `MIT` | CSS | 896 | **Vendored** at [`examples/stripe-samples/checkout-single-subscription/`](./examples/stripe-samples/checkout-single-subscription/) — Learn how to combine Checkout and Billing for fast subscription pages |
| [stripe-samples/subscription-use-cases](https://github.com/stripe-samples/subscription-use-cases) | `MIT` | JavaScript | 911 | **Vendored** at [`examples/stripe-samples/subscription-use-cases/`](./examples/stripe-samples/subscription-use-cases/) — Create subscriptions with fixed prices or usage based billing. |
| [stripe-samples/stripe-node-cloudflare-worker-template](https://github.com/stripe-samples/stripe-node-cloudflare-worker-template) | `MIT` | JavaScript | 112 | **Vendored** at [`examples/stripe-samples/cloudflare-worker-template/`](./examples/stripe-samples/cloudflare-worker-template/) — Use stripe-node in a Cloudflare Worker. |
| [stripe-samples/link](https://github.com/stripe-samples/link) | `MIT` | TypeScript | 26 | **Vendored** at [`examples/stripe-samples/link/`](./examples/stripe-samples/link/) — Demo for accepting payments with Link |
| [stripe-samples/agents](https://github.com/stripe-samples/agents) | `MIT` | TypeScript | 0 | **Vendored** at [`examples/stripe-samples/agents/`](./examples/stripe-samples/agents/) —  |
| [stripe-samples/issuing-treasury](https://github.com/stripe-samples/issuing-treasury) | `MIT` | TypeScript | 102 | Learn the building blocks for working with Stripe Issuing and Treasury APIs. |
| [stripe-samples/issuing](https://github.com/stripe-samples/issuing) | `MIT` | CSS | 13 | Learn how to integrate Stripe Issuing to process real-time authorizations. |
| [stripe-samples/identity](https://github.com/stripe-samples/identity) | `MIT` | TypeScript | 64 | Verify your users' identity documents |
| [stripe-samples/machine-payments](https://github.com/stripe-samples/machine-payments) | `MIT` | TypeScript | 59 | Upstream reference |
| [stripe-samples/crypto-embedded-components-onramp](https://github.com/stripe-samples/crypto-embedded-components-onramp) | `MIT` | TypeScript | 4 | Upstream reference |
| [stripe-samples/push-provisioning-samples](https://github.com/stripe-samples/push-provisioning-samples) | `MIT` | Kotlin | 5 | Sample apps to give Issuing users a pre-certified foundation for developing their own push provisionin... |
| [stripe-samples/terminal-apps-on-devices](https://github.com/stripe-samples/terminal-apps-on-devices) | `Unlicensed / Check Upstream` | Kotlin | 29 | Upstream reference |
| [stripe-samples/webmcp](https://github.com/stripe-samples/webmcp) | `MIT` | TypeScript | 4 | Upstream reference |
| [stripe-samples/samples-list](https://github.com/stripe-samples/samples-list) | `Unlicensed / Check Upstream` | — | 14 | This is a directory of Stripe Samples used by the Stripe CLI |
| [stripe-samples/sample-ci](https://github.com/stripe-samples/sample-ci) | `Unlicensed / Check Upstream` | Ruby | 2 | Repository for abstracting the CI/CD and GitHub action utilities testing Stripe Samples |
| [stripe-samples/.github](https://github.com/stripe-samples/.github) | `MIT` | — | 0 | Stripe uses the Contributor Covenant Code of Conduct for our open-source community. |

## Official Docs & Design Resources

- [PayU Developer Docs](https://docs.payu.in/)

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
