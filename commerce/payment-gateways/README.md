# Payment Gateways & Webhook Verification

> **Domain**: Commerce & Business Apps · **Path**: `commerce/payment-gateways/` · **Tags**: `payments`, `stripe`, `razorpay`, `paypal`, `payu`, `upi`, `webhooks`, `hmac`

Stripe, Razorpay, and PayPal SDK examples plus production HMAC-SHA256 webhook signature verifiers.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

## What This Category Contains

- [`examples/webhook-verification.ts`](./examples/webhook-verification.ts) - Unified Razorpay + Stripe HMAC-SHA256 verification helper
- [`examples/razorpay-node/`](./examples/razorpay-node/) - Razorpay Node.js SDK & examples (`MIT`)
- [`examples/razorpay-python/`](./examples/razorpay-python/) - Razorpay Python SDK & examples (`MIT`)
- [`examples/stripe-node-samples/`](./examples/stripe-node-samples/) - Stripe Node.js examples (`MIT`)
- [`examples/stripe-samples/`](./examples/stripe-samples/) - 7 vendored `stripe-samples` reference apps (`MIT`: checkout, subscriptions, Link, agents, Workers)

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
| [razorpay/razorpay-node](https://github.com/razorpay/razorpay-node) | `MIT` | JavaScript | 245 | **Vendored** at [`examples/razorpay-node/`](./examples/razorpay-node/) - Razorpay node.js bindings |
| [razorpay/razorpay-python](https://github.com/razorpay/razorpay-python) | `MIT` | Python | 177 | **Vendored** at [`examples/razorpay-python/`](./examples/razorpay-python/) - Razorpay Python SDK |
| [stripe/stripe-node](https://github.com/stripe/stripe-node) | `MIT` | TypeScript | 4.6k | **Vendored** at [`examples/stripe-node-samples/`](./examples/stripe-node-samples/) - Node.js library for the Stripe API. |
| [stripe/stripe-python](https://github.com/stripe/stripe-python) | `MIT` | Python | 2.1k | Python library for the Stripe API. |
| [paypal/paypal-js](https://github.com/paypal/paypal-js) | `Apache-2.0` | TypeScript | 349 | PayPal JS Monorepo containing a loading wrapper, TypeScript types, and a React library for the PayPal ... |
| [stripe-samples/accept-a-payment](https://github.com/stripe-samples/accept-a-payment) | `MIT` | JavaScript | 862 | **Vendored** at [`examples/stripe-samples/accept-a-payment/`](./examples/stripe-samples/accept-a-payment/) - Learn how to accept a payment from customers around the world with a variety of payment methods. |
| [stripe-samples/checkout-one-time-payments](https://github.com/stripe-samples/checkout-one-time-payments) | `MIT` | CSS | 1.1k | **Vendored** at [`examples/stripe-samples/checkout-one-time-payments/`](./examples/stripe-samples/checkout-one-time-payments/) - Use Checkout to quickly collect one-time payments. |
| [stripe-samples/checkout-single-subscription](https://github.com/stripe-samples/checkout-single-subscription) | `MIT` | CSS | 896 | **Vendored** at [`examples/stripe-samples/checkout-single-subscription/`](./examples/stripe-samples/checkout-single-subscription/) - Learn how to combine Checkout and Billing for fast subscription pages |
| [stripe-samples/subscription-use-cases](https://github.com/stripe-samples/subscription-use-cases) | `MIT` | JavaScript | 911 | **Vendored** at [`examples/stripe-samples/subscription-use-cases/`](./examples/stripe-samples/subscription-use-cases/) - Create subscriptions with fixed prices or usage based billing. |
| [stripe-samples/stripe-node-cloudflare-worker-template](https://github.com/stripe-samples/stripe-node-cloudflare-worker-template) | `MIT` | JavaScript | 112 | **Vendored** at [`examples/stripe-samples/cloudflare-worker-template/`](./examples/stripe-samples/cloudflare-worker-template/) - Use stripe-node in a Cloudflare Worker. |
| [stripe-samples/link](https://github.com/stripe-samples/link) | `MIT` | TypeScript | 26 | **Vendored** at [`examples/stripe-samples/link/`](./examples/stripe-samples/link/) - Demo for accepting payments with Link |
| [stripe-samples/agents](https://github.com/stripe-samples/agents) | `MIT` | TypeScript | 0 | **Vendored** at [`examples/stripe-samples/agents/`](./examples/stripe-samples/agents/) -  |
| [stripe-samples/issuing-treasury](https://github.com/stripe-samples/issuing-treasury) | `MIT` | TypeScript | 102 | Learn the building blocks for working with Stripe Issuing and Treasury APIs. |
| [stripe-samples/issuing](https://github.com/stripe-samples/issuing) | `MIT` | CSS | 13 | Learn how to integrate Stripe Issuing to process real-time authorizations. |
| [stripe-samples/identity](https://github.com/stripe-samples/identity) | `MIT` | TypeScript | 64 | Verify your users' identity documents |
| [stripe-samples/machine-payments](https://github.com/stripe-samples/machine-payments) | `MIT` | TypeScript | 59 | Upstream reference |
| [stripe-samples/crypto-embedded-components-onramp](https://github.com/stripe-samples/crypto-embedded-components-onramp) | `MIT` | TypeScript | 4 | Upstream reference |
| [stripe-samples/push-provisioning-samples](https://github.com/stripe-samples/push-provisioning-samples) | `MIT` | Kotlin | 5 | Sample apps to give Issuing users a pre-certified foundation for developing their own push provisionin... |
| [stripe-samples/terminal-apps-on-devices](https://github.com/stripe-samples/terminal-apps-on-devices) | `Unlicensed / Check Upstream` | Kotlin | 29 | Upstream reference |
| [stripe-samples/webmcp](https://github.com/stripe-samples/webmcp) | `MIT` | TypeScript | 4 | Upstream reference |
| [stripe-samples/samples-list](https://github.com/stripe-samples/samples-list) | `Unlicensed / Check Upstream` | - | 14 | This is a directory of Stripe Samples used by the Stripe CLI |
| [stripe-samples/sample-ci](https://github.com/stripe-samples/sample-ci) | `Unlicensed / Check Upstream` | Ruby | 2 | Repository for abstracting the CI/CD and GitHub action utilities testing Stripe Samples |
| [stripe-samples/.github](https://github.com/stripe-samples/.github) | `MIT` | - | 0 | Stripe uses the Contributor Covenant Code of Conduct for our open-source community. |

## Official Docs & Design Resources

- [PayU Developer Docs](https://docs.payu.in/)
<!-- collection:start -->
## Collected Resources

30 resources from the source collection, 10 with code in this repo. Licences were read from each repo's licence file, not from its description.

### Payment gateways and processors

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [Stripe](https://stripe.com/) | Excellent REST API, official SDKs for most languages, CLI, test mode, and webhook tooling. | - | - | - | Hosted service or external site |
| [Razorpay](https://razorpay.com/) | REST API, official Node, Python, PHP, Java, Go, and mobile SDKs. Test mode available. | - | - | - | Hosted service or external site |
| [PayPal](https://developer.paypal.com/) | REST APIs, JavaScript SDK, server SDKs, sandbox, and webhooks. | - | - | - | Hosted service or external site |
| [Adyen](https://www.adyen.com/) | Unified REST API, official SDKs, test environment, and strong local-method support. | - | - | - | Hosted service or external site |
| [Paddle](https://www.paddle.com/) | REST API, SDKs, sandbox, webhooks, and merchant-of-record billing. | - | - | - | Hosted service or external site |
| [Lemon Squeezy](https://www.lemonsqueezy.com/) | REST API, JavaScript overlay, webhooks, and test mode. | - | - | - | Hosted service or external site |
| [Cashfree](https://www.cashfree.com/) | REST API, SDKs, sandbox, and webhook verification tools. | - | - | - | Hosted service or external site |
| [PhonePe](https://developer.phonepe.com/) | Payment Gateway API, SDKs, sandbox, and callback verification. | - | - | - | Hosted service or external site |
| [PayU](https://payu.in/) | REST APIs, SDKs, test environment, and hosted checkout. | - | - | - | Hosted service or external site |
| [CCAvenue](https://www.ccavenue.com/) | API, SDKs, hosted checkout, and test account. | - | - | - | Hosted service or external site |
| [Paystack](https://paystack.com/) | REST API, official SDKs, test mode, webhooks, and checkout components. | - | - | - | Hosted service or external site |
| [Flutterwave](https://flutterwave.com/) | REST API, SDKs, sandbox, payment links, and webhooks. | - | - | - | Hosted service or external site |
| [Mollie](https://www.mollie.com/) | REST API, official SDKs, test mode, and hosted checkout. | - | - | - | Hosted service or external site |
| [Square](https://developer.squareup.com/) | REST APIs, SDKs, sandbox, webhooks, and in-person SDKs. | - | - | - | Hosted service or external site |
| [Braintree](https://developer.paypal.com/braintree/) | REST API, client and server SDKs, sandbox, and recurring billing. | - | - | - | Hosted service or external site |
| [Authorize.Net](https://developer.authorize.net/) | XML and REST APIs, SDKs, sandbox, and hosted payment pages. | - | - | - | Hosted service or external site |
| [2Checkout](https://www.2checkout.com/) | REST API, hosted checkout, sandbox, and webhooks. | - | - | - | Hosted service or external site |
| [Wise](https://wise.com/developers/) | REST API, sandbox, webhooks, and multi-currency account APIs. | - | - | - | Hosted service or external site |
| [Airwallex](https://www.airwallex.com/) | REST API, SDKs, sandbox, and webhooks. | - | - | - | Hosted service or external site |
| [Plaid](https://plaid.com/) | REST API, official SDKs, sandbox, and webhooks. | - | - | - | Hosted service or external site |

### Payment orchestration and routing

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [juspay/hyperswitch](https://github.com/juspay/hyperswitch) | Open-source payment orchestration with 100+ connectors, intelligent routing, failover, vaulting, fraud tools, payouts, and reconciliation. | `Apache-2.0` | 47.1k | [`vendored/hyperswitch`](vendored/hyperswitch/) | **In this repo** |
| [velixio/paymux](https://github.com/velixio/paymux) | Self-hosted orchestration for Razorpay, Stripe, Cashfree, PayU, Zoho Payments, and Whop. Unified API, ledger, webhooks, GST invoices, and UPI AutoPay. | `Apache-2.0` | 7 | [`vendored/paymux`](vendored/paymux/) | **In this repo** |

### Official SDKs and checkout components

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [stripe/stripe-js](https://github.com/stripe/stripe-js) | Stripe.js loader for Elements, Payment Requests, and hosted checkout. | `MIT` | 760 | [`vendored/stripe-js`](vendored/stripe-js/) | **In this repo** |
| [stripe/react-stripe-js](https://github.com/stripe/react-stripe-js) | React components and hooks for Stripe Elements and Payment Element. | `MIT` | 2.1k | [`vendored/react-stripe-js`](vendored/react-stripe-js/) | **In this repo** |
| [razorpay/razorpay-node](https://github.com/razorpay/razorpay-node) | Official Razorpay Node.js SDK with orders, payments, refunds, subscriptions, and webhooks. | `MIT` | 245 | [`vendored/razorpay-node`](vendored/razorpay-node/) | **In this repo** |
| [paypal/paypal-js](https://github.com/paypal/paypal-js) | Official PayPal JavaScript SDK loader for buttons, checkout, and subscriptions. | `Apache-2.0` | 349 | [`vendored/paypal-js`](vendored/paypal-js/) | **In this repo** |
| [Adyen/adyen-node-api-library](https://github.com/Adyen/adyen-node-api-library) | Official Adyen Node.js library for payments, checkout, payouts, and webhooks. | `MIT` | 141 | [`vendored/adyen-node-api-library`](vendored/adyen-node-api-library/) | **In this repo** |
| [mollie/mollie-api-node](https://github.com/mollie/mollie-api-node) | Official Mollie Node.js client for payments, customers, subscriptions, and refunds. | `BSD-3-Clause` | 297 | [`vendored/mollie-api-node`](vendored/mollie-api-node/) | **In this repo** |
| [square/square-nodejs-sdk](https://github.com/square/square-nodejs-sdk) | Official Square SDK for payments, orders, customers, invoices, and terminals. | `MIT` | 117 | [`vendored/square-nodejs-sdk`](vendored/square-nodejs-sdk/) | **In this repo** |
| [braintree/braintree-web](https://github.com/braintree/braintree-web) | Braintree client SDK for hosted fields, PayPal, Venmo, and card tokenization. | `MIT` | 461 | [`vendored/braintree-web`](vendored/braintree-web/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
