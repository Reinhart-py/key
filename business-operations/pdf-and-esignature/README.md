# PDF Generation, Invoices & E-Signature

> **Domain**: Business Operations · **Path**: `business-operations/pdf-and-esignature/` · **Tags**: `pdf`, `pdfme`, `pdfkit`, `esignature`, `docuseal`, `documenso`, `opensign`, `invoices`

Vendored MIT PDF designer/generator (`pdfme`, `PDFKit`), invoice PDF tools, and open-source e-signature platforms (DocuSeal, Documenso, OpenSign, LibreSign).

## What This Category Contains

- [`examples/pdfme/`](./examples/pdfme/) - Vendored `pdfme` schemas, generator, and common packages (`MIT`)
- [`examples/pdfkit-examples/`](./examples/pdfkit-examples/) - Vendored `PDFKit` Node.js PDF generation examples (`MIT`)

## When to Use What

| Need | Recommended Tool | License | Why |
| :--- | :--- | :--- | :--- |
| **Visual PDF Template Designer (TS/React)** | `pdfme` (vendored) | MIT | Browser & Node PDF generation with drag-and-drop schema |
| **Programmatic Node PDFs** | `PDFKit` (vendored) | MIT | Streamed invoices, reports, vector graphics in Node.js |
| **Java HTML-to-PDF** | `OpenPDF` | LGPL / MPL | JVM invoice/report generation |
| **Self-Hosted E-Signature** | `DocuSeal` / `Documenso` / `OpenSign` / `LibreSign` | AGPL-3.0 | DocuSign alternatives with audit trails |

## How It Works (Architecture)

```mermaid
flowchart LR
  JSON["Invoice / Contract Data"] --> Gen["pdfme / PDFKit Engine"]
  Gen --> PDF["Generated PDF"]
  PDF --> Sign["DocuSeal / Documenso Signing + Audit Trail"]
```

## Dependencies & Prerequisites

- Node.js 20+ (for `pdfme` / `PDFKit`)

## Setup & Quickstart

```bash
# Explore vendored pdfme core packages & PDFKit examples
ls business-operations/pdf-and-esignature/examples/pdfme/packages
ls business-operations/pdf-and-esignature/examples/pdfkit-examples/examples
```

## Curated Upstream Repositories

| Repository | License | Language | Stars | Status / Notes |
| :--- | :--- | :--- | :--- | :--- |
| [pdfme/pdfme](https://github.com/pdfme/pdfme) | `MIT` | TypeScript | 5.2k | **Vendored** at [`examples/pdfme/`](./examples/pdfme/) - Open-source PDF generation library built with TypeScript and React. Features a WYSIWYG template design... |
| [foliojs/pdfkit](https://github.com/foliojs/pdfkit) | `MIT` | JavaScript | 10.8k | **Vendored** at [`examples/pdfkit-examples/`](./examples/pdfkit-examples/) - A JavaScript PDF generation library for Node and the browser |
| [VladSez/easy-invoice-pdf](https://github.com/VladSez/easy-invoice-pdf) | `AGPL-3.0` | TypeScript | 1.1k | Free, open-source invoice generator that runs entirely in your browser. No account, no server: fill in... |
| [LibrePDF/OpenPDF](https://github.com/LibrePDF/OpenPDF) | `LGPL-3.0 / MPL-2.0` | Java | 4.4k | OpenPDF is an open-source Java library for creating, editing, rendering, and encrypting PDF documents,... |
| [docusealco/docuseal](https://github.com/docusealco/docuseal) | `AGPL-3.0` | Ruby | 19.4k | Open source DocuSign alternative. Create, fill, and sign digital documents ✍️ |
| [OpenSignLabs/OpenSign](https://github.com/OpenSignLabs/OpenSign) | `AGPL-3.0 / Custom EE` | JavaScript | 7.5k | 🔥 The free & Open Source DocuSign alternative |
| [documenso/documenso](https://github.com/documenso/documenso) | `AGPL-3.0` | TypeScript | 16.2k | The Open Source DocuSign Alternative. |
| [LibreSign/libresign](https://github.com/LibreSign/libresign) | `AGPL-3.0` | PHP | 850 | Control how your documents get signed |

---
[← Back to Master Index](../../README.md) · [Machine Catalog](../../CATALOG.json)
