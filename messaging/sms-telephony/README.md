# SMS & Voice Telephony

> **Domain**: Messaging & Social Platforms · **Path**: `messaging/sms-telephony/` · **Tags**: `sms`, `voice`, `telephony`, `twilio`, `vonage`, `otp`, `india-dlt`

Programmable SMS, OTP, and voice calling SDKs (Twilio, Vonage) with regional gateway notes.

## What This Category Contains

- [`examples/twilio-examples/`](./examples/twilio-examples/) - Twilio Node.js SMS, Voice & webhook examples (`MIT`)

## When to Use What

| Provider | Best For | Notes |
| :--- | :--- | :--- |
| `Twilio` | Global SMS, Verify OTP, programmable voice | Mature Node SDK & webhook TwiML |
| `Vonage` | Global SMS/Voice & Verify API | Apache-2.0 Node SDK |
| `MSG91 / Gupshup` | India DLT-compliant OTPs & regional SMS | Note: cited GitHub links `Wireload/smsg91-php` and `gupshup/gupshup-node` returned 404; use official vendor REST APIs/SDKs |

## How It Works (Architecture)

```mermaid
flowchart LR
  API["App Service"] -->|REST Call| Provider["Twilio / Vonage / Regional Gateway"]
  Provider -->|SMS / Voice| User["End User Phone"]
  Provider -->|Delivery Status Webhook| API
```

## Dependencies & Prerequisites

- Provider Account SID & Auth Token
- DLT registration (required for India A2P SMS)

## Setup & Quickstart

```bash
ls messaging/sms-telephony/examples/twilio-examples/examples
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [twilio/twilio-node](https://github.com/twilio/twilio-node) | `MIT` | TypeScript | 1.5k | **Vendored** at [`examples/twilio-examples/`](./examples/twilio-examples/) - Node.js helper library |
| [Vonage/vonage-node-sdk](https://github.com/Vonage/vonage-node-sdk) | `Apache-2.0` | TypeScript | 400 | Vonage API client for Node.js. API support for SMS, Voice, Text-to-Speech, Numbers, Verify (2FA) and m... |
| [Wireload/smsg91-php](https://github.com/Wireload/smsg91-php) | `Unavailable (gh: Not Found (HTTP 404))` | - | - | Upstream check failed: `gh: Not Found (HTTP 404)` |
| [gupshup/gupshup-node](https://github.com/gupshup/gupshup-node) | `Unavailable (gh: Not Found (HTTP 404))` | - | - | Upstream check failed: `gh: Not Found (HTTP 404)` |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
