# SMS & Voice Telephony

> **Domain**: Messaging & Social Platforms · **Path**: `messaging/sms-telephony/` · **Tags**: `sms`, `voice`, `telephony`, `twilio`, `vonage`, `otp`, `india-dlt`

Programmable SMS, OTP, and voice calling SDKs (Twilio, Vonage) with regional gateway notes.

<!-- best:start -->
**Building something? Read [BEST-PARTS.md](./BEST-PARTS.md) first.** It names the exact file and function to reuse from each project, based on reading the code.
<!-- best:end -->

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
<!-- collection:start -->
## Collected Resources

8 resources from the source collection, 5 with code in this repo. Licences were read from each repo's licence file, not from its description.

### SMS, push, and notification infrastructure

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [twilio/twilio-python](https://github.com/twilio/twilio-python) | Official Twilio SDK for SMS, WhatsApp, voice, and Verify. | `MIT` | 2.1k | [`vendored/twilio-python`](vendored/twilio-python/) | **In this repo** |
| [kannel/kannel](https://www.kannel.org/download.shtml) | SMS gateway and WAP gateway with SMPP, HTTP, and SMTP interfaces. | - | - | - | **Unavailable**: the listed repo returns 404; link goes to the official source |
| [jookies/jasmin](https://github.com/jookies/jasmin) | SMS gateway with SMPP, HTTP API, routing, and billing. | `Apache-2.0` | 1.2k | [`vendored/jasmin`](vendored/jasmin/) | **In this repo** |
| [web-push-libs/web-push](https://github.com/web-push-libs/web-push) | Web Push protocol implementation for browsers. | `MPL-2.0` | 3.6k | - | Link only (licence) |
| [firebase/firebase-admin-node](https://github.com/firebase/firebase-admin-node) | Firebase Admin SDK for FCM push, auth, and Firestore. | `Apache-2.0` | 1.7k | [`vendored/firebase-admin-node`](vendored/firebase-admin-node/) | **In this repo** |
| [binwiederhier/ntfy](https://github.com/binwiederhier/ntfy) | Self-hosted push notifications over HTTP and mobile apps. | `Apache-2.0` | 36.3k | [`vendored/ntfy`](vendored/ntfy/) | **In this repo** |
| [OneSignal/onesignal-node-api](https://github.com/OneSignal/onesignal-node-api) | OneSignal push, email, SMS, and in-app messaging SDK. | `Modified MIT (OneSignal use only)` | 53 | - | Link only (licence) |

### CRM, support, and customer engagement

| Project | What it provides | Checked licence | Stars | Local copy | Status |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [novuhq/novu](https://github.com/novuhq/novu) | Notification infrastructure across email, SMS, push, chat, and in-app inboxes. | `MIT` | 40.5k | [`vendored/novu`](vendored/novu/) | **In this repo** |
<!-- collection:end -->


---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
