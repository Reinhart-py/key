# Best Parts: PDF Generation, Invoices & E-Signature

What to reuse from each project, found by reading its code. 11 projects: 5 reuse as is, 6 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Fill a designed template (invoice, label, certificate) with data | **pdfme/pdfme** [`packages/generator/src/generate.ts:84`](../../business-operations/pdf-and-esignature/examples/pdfme/packages/generator/src/generate.ts#L84) | Users can design the layout as JSON and growing tables move to new pages by themselves. | foliojs/pdfkit when the layout lives in code; easy-invoice-pdf for the invoice maths rules. |
| Draw a PDF from code in Node | **foliojs/pdfkit** [`lib/line_wrapper.js:21`](../../business-operations/pdf-and-esignature/vendored/pdfkit/lib/line_wrapper.js#L21) | Streams output and handles line breaking, tables, embedded fonts and password protection. | LibrePDF/OpenPDF in Java; pdfme when non-developers edit the layout. |
| Turn PDFs and Office files into clean text for AI search | **docling-project/docling** [`docling/document_converter.py:564`](../../business-operations/pdf-and-esignature/vendored/docling/docling/document_converter.py#L564) | Reads layout and tables and gives one document format for many inputs. | Unstructured-IO/unstructured for splitting the result into chunks; apache/tika for very many file types on Java. |
| Split extracted text into chunks for retrieval | **Unstructured-IO/unstructured** [`unstructured/chunking/title.py:183`](../../business-operations/pdf-and-esignature/vendored/unstructured/unstructured/chunking/title.py#L183) | Starts chunks at headings, joins tiny sections and splits big tables on whole rows. | Use docling first when the PDF layout is complex. |
| Detect what an uploaded file really is | **apache/tika** [`tika-core/src/main/java/org/apache/tika/mime/MimeTypes.java:65`](../../business-operations/pdf-and-esignature/vendored/tika/tika-core/src/main/java/org/apache/tika/mime/MimeTypes.java#L65) | Looks at the bytes as well as the name, and has a guard against zip bombs. | docling if you accept only the formats it converts. |
| Add document signing to a product | **documenso/documenso** [`packages/lib/jobs/definitions/internal/seal-document.handler.ts:285`](https://github.com/documenso/documenso/blob/1af80278910157ec04783552cfeafd2ce017fbad/packages/lib/jobs/definitions/internal/seal-document.handler.ts#L285) (upstream) | Of the signing apps read, it has the clearest seal step: certificate pages, signature and log saved together, plus timestamp and cloud key options. Run it as a service (AGPL). | docusealco/docuseal on a Ruby stack or for messy PDFs; OpenSign showed weaker access and key handling in the file read. |
| Check if a signed PDF was changed or can be trusted | **LibrePDF/OpenPDF** [`openpdf-core/src/main/java/org/openpdf/text/pdf/PdfPKCS7.java:805`](https://github.com/LibrePDF/OpenPDF/blob/a059db3eb8079890194a2cde8c052e03160bf8f8/openpdf-core/src/main/java/org/openpdf/text/pdf/PdfPKCS7.java#L805) (upstream) | Checks both the signature and the certificate chain, and can be used as a library. | LibreSign/libresign to study rules for allowed edits after signing. |

## Every project

### apache/tika

**Reuse as is** · `Apache-2.0` · [local copy](../../business-operations/pdf-and-esignature/vendored/tika/) · [upstream](https://github.com/apache/tika)

Detects a file's type from its bytes, name and hints, then routes it to the matching parser and emits text as XHTML events plus metadata. The local copy has mostly build files and examples; the core is upstream.

- **Type detection**: [`tika-core/src/main/java/org/apache/tika/mime/MimeTypes.java:65`](../../business-operations/pdf-and-esignature/vendored/tika/tika-core/src/main/java/org/apache/tika/mime/MimeTypes.java#L65) `MimeTypes`. Matches prioritised magic bytes, reads the XML root element to tell XML formats apart, handles binary data behind a UTF-8 BOM, and downgrades broken XML to HTML or text.
- **Zip bomb guard**: [`tika-core/src/main/java/org/apache/tika/sax/SecureContentHandler.java:43`](../../business-operations/pdf-and-esignature/vendored/tika/tika-core/src/main/java/org/apache/tika/sax/SecureContentHandler.java#L43) `SecureContentHandler`. Stops when output exceeds a ratio of bytes actually read (it does not trust a declared length), or when XML or package nesting gets too deep.
- **Detect-then-parse entry**: [`tika-core/src/main/java/org/apache/tika/parser/AutoDetectParser.java:39`](../../business-operations/pdf-and-esignature/vendored/tika/tika-core/src/main/java/org/apache/tika/parser/AutoDetectParser.java#L39) `AutoDetectParser`. Sets the detected type, rejects empty files, wraps the output in the zip bomb guard and passes itself down so attachments are parsed too.
- **Parser routing**: [`tika-core/src/main/java/org/apache/tika/parser/CompositeParser.java:59`](../../business-operations/pdf-and-esignature/vendored/tika/tika-core/src/main/java/org/apache/tika/parser/CompositeParser.java#L59) `CompositeParser`. Falls back through parent media types to find a parser, and separates parser faults from faults in your own stream or handler.
- Use it to: detect real file type from bytes; extract text from any file in Java; zip bomb protection; parse uploaded documents safely
- Copy with it: `tika-core/src/main`
- Needs: Java; tika-core; tika-parsers-standard-package for real formats
- Change: Use the Maven artifacts or the Tika server over HTTP, not copied classes. Set output limits and a parse timeout through ParseContext.
- Watch out: A parser can still hang or exhaust memory inside your JVM; the code has separate pipes and fork modes for isolation, which I did not read. The zip bomb check starts only after 1,000,000 output characters. With tika-core alone, detection works but there are no real format parsers.

### docling-project/docling

**Reuse as is** · `MIT` · [local copy](../../business-operations/pdf-and-esignature/vendored/docling/) · [upstream](https://github.com/docling-project/docling)

Detects a file's format, picks a backend and pipeline for it, and returns one DoclingDocument that exports to Markdown and other forms. PDFs go through layout, OCR and table models; Office, HTML, email and similar formats use direct parsers.

- **Conversion entry point**: [`docling/document_converter.py:564`](../../business-operations/pdf-and-esignature/vendored/docling/docling/document_converter.py#L564) `DocumentConverter`. Loads each model pipeline once per option set behind a lock, yields results lazily in batches, returns per-file status and errors, and has limits for file size, page count and zip member size, total and count.
- **Selective OCR region finder**: [`docling/models/base_ocr_model.py:394`](../../business-operations/pdf-and-esignature/vendored/docling/docling/models/base_ocr_model.py#L394) `_find_pdf_aware_layout_ocr_rects`. OCRs only regions with a bitmap, no text layer, or shapes the text layer does not explain (glyphs drawn as paths), while ignoring rules and table borders; then merges overlapping boxes.
- **CSV dialect detection**: [`docling/backend/csv_backend.py:87`](../../business-operations/pdf-and-esignature/vendored/docling/docling/backend/csv_backend.py#L87) `_sniff_dialect`. Improves on csv.Sniffer: retries when the first line ends inside a quote, compares against a larger sample, ignores delimiters inside brackets and refuses ':' from time values.
- **Runaway generation stopper**: [`docling/models/utils/generation_utils.py:135`](../../business-operations/pdf-and-esignature/vendored/docling/docling/models/utils/generation_utils.py#L135) `TailRepetitionStopper`. Finds a repeating tail of any unit up to 64 characters using slice compares, then can strip the whole repeated run.
- Use it to: convert PDF or Office files to Markdown; parse documents for RAG; detect CSV delimiter; decide which PDF regions need OCR; stop repeating LLM output
- Needs: docling-core; pydantic; docling-parse or pypdfium2; torch models for PDF layout, OCR and tables; scipy; rtree
- Change: Install docling and use DocumentConverter. Set max_file_size, max_num_pages and raises_on_error=False for user uploads. generation_utils.py's tail functions and the CSV sniffing functions can be copied alone.
- Watch out: File size and page limits default to unlimited. One failed file stops convert_all unless raises_on_error is False. The local copy lacks the PDF pipelines, the Word, Excel, PowerPoint and HTML backends and the model stages, so it will not run by itself.

### foliojs/pdfkit

**Reuse as is** · `MIT` · [local copy](../../business-operations/pdf-and-esignature/examples/pdfkit-examples/) · [core code](../../business-operations/pdf-and-esignature/vendored/pdfkit/) · [upstream](https://github.com/foliojs/pdfkit)

Streams PDF objects from a drawing API. The library code handles Unicode line breaking, font subsetting, tables and PDF encryption; the local copy has only the examples.

- **Line and page wrapper**: [`lib/line_wrapper.js:21`](../../business-operations/pdf-and-esignature/vendored/pdfkit/lib/line_wrapper.js#L21) `LineWrapper`. Uses Unicode line-break rules, splits words wider than the line without cutting a surrogate pair, handles soft hyphens, ellipsis, justified last lines, indents and columns, and moves on when a page fills.
- **PDF password encryption**: [`lib/security.js:16`](../../business-operations/pdf-and-esignature/vendored/pdfkit/lib/security.js#L16) `PDFSecurity`. Implements RC4 40/128-bit, AES-128 and AES-256 handlers with owner and user passwords and permission bits, using pure JS crypto so it also runs in a browser.
- **Table sizing**: [`lib/table/size.js:93`](../../business-operations/pdf-and-esignature/vendored/pdfkit/lib/table/size.js#L93) `measure`. Buffers cells until their rowspan ends, computes the shared row height, and decides on a page break and whether headers can be repeated.
- **Embedded font subsetting**: [`lib/font/embedded.js:51`](../../business-operations/pdf-and-esignature/vendored/pdfkit/lib/font/embedded.js#L51) `EmbeddedFont`. Embeds only the glyphs drawn, keeps a glyph-to-Unicode map so text can be copied, and caches word layouts for speed.
- Use it to: draw PDF in Node; wrap text across PDF pages and columns; password protect a PDF; PDF table with rowspan; embed subset font in PDF
- Copy with it: `lib`
- Needs: fontkit; linebreak; png-js; fflate; @noble/hashes; @noble/ciphers
- Change: Install the pdfkit package instead of copying; the parts share one document object. Set pdfVersion to 1.7ext8 when encrypting to get AES-256.
- Watch out: Encryption defaults to 40-bit RC4 when pdfVersion is not one of the listed values, which is weak. A table row taller than a page is clamped with only a console warning. Very long words split by code point, not by grapheme (marked TODO). The word layout cache has no size limit.

### pdfme/pdfme

**Reuse as is** · `MIT` · [local copy](../../business-operations/pdf-and-esignature/examples/pdfme/) · [core code](../../business-operations/pdf-and-esignature/vendored/pdfme/) · [upstream](https://github.com/pdfme/pdfme)

Lays out positioned fields from a JSON template onto a blank page or an existing PDF, then draws each with a plugin and saves with its own pdf-lib fork. Tables and other growing fields are measured first and rewritten into extra pages before drawing.

- **Page-break layout for growing content**: [`packages/common/src/dynamicTemplate.ts:309`](../../business-operations/pdf-and-esignature/examples/pdfme/packages/common/src/dynamicTemplate.ts#L309) `getDynamicTemplate`. Measures each field, packs row heights into pages, pushes later fields down by the overflow, never leaves a table header alone at a page bottom, and forces an oversized row onto a fresh page instead of looping forever.
- **Sandboxed {expression} evaluator**: [`packages/common/src/expression.ts:513`](../../business-operations/pdf-and-esignature/examples/pdfme/packages/common/src/expression.ts#L513) `replacePlaceholders`. Parses with acorn and walks an allowlist of syntax nodes rather than using eval or Function; blocks constructor/__proto__ access in both dotted and computed form, and leaves a bad expression as literal text.
- **Generate loop**: [`packages/generator/src/generate.ts:84`](../../business-operations/pdf-and-esignature/examples/pdfme/packages/generator/src/generate.ts#L84) `generate`. Embeds a custom base PDF once and reuses it for every input row, offsets for non-zero media boxes, exposes currentPage and totalPages to expressions, and removes the base PDF password before passing options to plugins.
- **Repeated table header heights**: [`packages/schemas/src/tables/dynamicTemplate.ts:15`](../../business-operations/pdf-and-esignature/examples/pdfme/packages/schemas/src/tables/dynamicTemplate.ts#L15) `getDynamicHeightsForTable`. Adds the repeated header's height to the first body row of each new page so the page packer stays correct.
- Use it to: generate PDF from JSON template; split table across PDF pages; safely evaluate template expressions; invoice PDF with page breaks
- Copy with it: `packages/common/src`; `packages/generator/src`; `packages/schemas/src`
- Needs: acorn; @pdfme/pdf-lib; @pdfme/common; @pdfme/schemas
- Change: Install @pdfme/generator, @pdfme/common and @pdfme/schemas for normal use. expression.ts lifts out alone with acorn; dynamicTemplate.ts needs only the shared types and a function that returns row heights.
- Watch out: Page breaking applies only to blank base PDFs; with a custom base PDF long tables are not split. Fields are ordered by schema name, so duplicate names on a page confuse ordering. The expression cache is a module-level Map with no size limit. An unknown field type is skipped silently.

### Unstructured-IO/unstructured

**Reuse as is** · `Apache-2.0` · [local copy](../../business-operations/pdf-and-esignature/vendored/unstructured/) · [upstream](https://github.com/Unstructured-IO/unstructured)

Splits files into typed elements (titles, text, tables) and then groups them into size-limited chunks. It also has a guarded HTTP fetch for user-supplied URLs.

- **SSRF-safe URL fetch**: [`unstructured/safe_http.py:353`](../../business-operations/pdf-and-esignature/vendored/unstructured/unstructured/safe_http.py#L353) `safe_get`. Checks the resolved IP inside the socket connect, so DNS rebinding cannot slip past; re-checks every redirect, unwraps IPv4 hidden in IPv6, blocks cloud metadata hosts and proxies, and drops credentials across origins.
- **Heading-aware chunker**: [`unstructured/chunking/title.py:183`](../../business-operations/pdf-and-esignature/vendored/unstructured/unstructured/chunking/title.py#L183) `_ByTitleChunkingOptions`. Starts a chunk at each title, optionally at page changes, and merges undersized sections so false titles do not produce tiny chunks. Streaming form available.
- **Text splitter with overlap**: [`unstructured/chunking/base.py:349`](../../business-operations/pdf-and-esignature/vendored/unstructured/unstructured/chunking/base.py#L349) `_TextSplitter`. Searches backwards from the limit for the best separator, guarantees each split makes progress even with overlap, and can measure in tokens instead of characters.
- **HTML table splitter**: [`unstructured/chunking/base.py:1783`](../../business-operations/pdf-and-esignature/vendored/unstructured/unstructured/chunking/base.py#L1783) `_HtmlTableSplitter`. Splits large tables on row groups that respect rowspans, and can repeat header rows in each piece.
- Use it to: fetch user URL without SSRF; chunk documents for RAG by heading; split text with overlap; split HTML table into chunks
- Copy with it: `unstructured/chunking`; `unstructured/documents/elements.py`; `unstructured/common/html_table.py`; `unstructured/utils.py`
- Needs: requests; urllib3; regex; lxml
- Change: safe_http.py needs only requests and urllib3: copy it and rename the UNSTRUCTURED_ALLOW_PRIVATE_URL variable. For chunking, install the package; the chunkers depend on its element classes.
- Watch out: The base install is heavy (spacy, numba, numpy). safe_get has no response size limit. Setting the environment variable turns off all URL checks for the process. Overlap from a hard split is by character. I read the table splitter's row grouping and method list, not its full body.

### documenso/documenso

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/documenso/documenso)

Self-hosted document signing platform with templates, teams, API and sealed PDFs.

- **Seal the document when everyone is done**: [`packages/lib/jobs/definitions/internal/seal-document.handler.ts:285`](https://github.com/documenso/documenso/blob/1af80278910157ec04783552cfeafd2ce017fbad/packages/lib/jobs/definitions/internal/seal-document.handler.ts#L285) (upstream) `decorateAndSignPdf`. Flattens the file, adds certificate and audit pages before signing, and saves the new file, status and log in one transaction.
- **Accept one signed field safely**: [`packages/lib/server-only/field/sign-field-with-token.ts:41`](https://github.com/documenso/documenso/blob/1af80278910157ec04783552cfeafd2ce017fbad/packages/lib/server-only/field/sign-field-with-token.ts#L41) (upstream) `signFieldWithToken`. Checks the document is open, not expired and not already signed, then locks the row and checks again before writing.
- **Digital signature with local or cloud key**: [`packages/signing/index.ts:39`](https://github.com/documenso/documenso/blob/1af80278910157ec04783552cfeafd2ce017fbad/packages/signing/index.ts#L39) (upstream) `signPdf`. One entry point for a local certificate or Google Cloud HSM, with optional timestamp and long-term data.
- Use it to: self hosted DocuSign alternative; seal PDF after all signers; sign field with token; PDF audit log and certificate page
- Needs: TypeScript; Prisma; PostgreSQL; @libpdf/core
- Change: AGPL code cannot be pasted into a closed product. Run it as a separate service and use its API and webhooks, or buy its commercial licence.
- Watch out: Timestamps and long-term data need a timestamp server to be set. The signing logic for direct templates is a second copy elsewhere in the repo.

### docusealco/docuseal

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/docusealco/docuseal)

Self-hosted document signing app with templates, several signers and signed PDF output.

- **Build the final signed PDF**: [`lib/submissions/generate_result_attachments.rb:767`](https://github.com/docusealco/docuseal/blob/9147d81883d646429e0f069a3d31e0cda8a376c5/lib/submissions/generate_result_attachments.rb#L767) (upstream) `build_pdf_attachment`. Signs by appending to the file, falls back to repairing and rewriting broken PDFs, and can add a trusted timestamp.
- **Draw answers into PDF fields**: [`lib/submissions/generate_result_attachments.rb:215`](https://github.com/docusealco/docuseal/blob/9147d81883d646429e0f069a3d31e0cda8a376c5/lib/submissions/generate_result_attachments.rb#L215) (upstream) `fill_submitter_fields`. Handles page rotation, relative positions, right-to-left text, masking and shrinking text that does not fit.
- Use it to: self hosted document signing; fill and sign PDF fields; PDF signature with timestamp; DocuSign alternative
- Needs: Ruby on Rails; HexaPDF
- Change: AGPL code cannot be pasted into a closed product. Run DocuSeal as a separate service and use its API and webhooks.
- Watch out: maybe_enable_ltv is an empty stub here, so no long-term validation data is added. Text shrinks in two steps only and can still overflow.

### LibrePDF/OpenPDF

**Reference only** · `LGPL-3.0 / MPL-2.0` · link only · [upstream](https://github.com/LibrePDF/OpenPDF)

Java library that creates, edits, signs and checks PDF files; a fork of old iText.

- **Two-step signing for keys held elsewhere**: [`openpdf-core/src/main/java/org/openpdf/text/pdf/PdfSignatureAppearance.java:1072`](https://github.com/LibrePDF/OpenPDF/blob/a059db3eb8079890194a2cde8c052e03160bf8f8/openpdf-core/src/main/java/org/openpdf/text/pdf/PdfSignatureAppearance.java#L1072) (upstream) `preClose`. Writes the document with reserved space, works out the exact byte ranges to hash, then lets you add a signature made by an external service.
- **Certificate chain check for a signature**: [`openpdf-core/src/main/java/org/openpdf/text/pdf/PdfPKCS7.java:805`](https://github.com/LibrePDF/OpenPDF/blob/a059db3eb8079890194a2cde8c052e03160bf8f8/openpdf-core/src/main/java/org/openpdf/text/pdf/PdfPKCS7.java#L805) (upstream) `verifyCertificates`. Builds a chain to your trusted roots and checks dates and supplied revocation lists per certificate.
- Use it to: Java PDF digital signature; sign PDF with external HSM; verify PDF signature chain; create PDF in Java
- Needs: Java; BouncyCastle
- Change: LGPL/MPL: add it as a normal Maven dependency and call it; do not copy source into closed code.
- Watch out: verify() only proves the bytes match, not that the signer is trusted. Revocation lists are used only if you pass them in. Also check that the signature covers the whole document.

### LibreSign/libresign

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/LibreSign/libresign)

Nextcloud app to sign PDFs and check existing signatures.

- **Detect changes made after a signature**: [`lib/Handler/DocMdpHandler.php:36`](https://github.com/LibreSign/libresign/blob/151a07125b726d4935de1ff76cc2d0c3fc273b2e/lib/Handler/DocMdpHandler.php#L36) (upstream) `extractDocMdpData`. Reads the certification level from the PDF and decides if later edits are allowed, ignoring updates that only add validation data.
- **Read a timestamp token**: [`lib/Handler/SignEngine/TSA.php:135`](https://github.com/LibreSign/libresign/blob/151a07125b726d4935de1ff76cc2d0c3fc273b2e/lib/Handler/SignEngine/TSA.php#L135) (upstream) `extract`. Pulls time, policy, serial, hash and certificates out of a trusted timestamp, with a fallback parser.
- Use it to: check PDF changed after signing; read PDF certification level; parse RFC 3161 timestamp; Nextcloud document signing
- Needs: PHP; Nextcloud; phpseclib
- Change: AGPL code cannot be pasted into a closed product. Run it inside Nextcloud and call it from there.
- Watch out: Loads the whole PDF in memory. Falls back to text matching when the PDF structure cannot be read.

### OpenSignLabs/OpenSign

**Reference only** · `AGPL-3.0 / Custom EE` · link only · [upstream](https://github.com/OpenSignLabs/OpenSign)

Self-hosted document signing app on Parse Server and React.

- **Sign one step and seal at the end**: [`apps/OpenSignServer/cloud/parsefunction/pdf/PDF.js:446`](https://github.com/OpenSignLabs/OpenSign/blob/e0b8490506baa5b8a7c7a30a85e7dbd790e5e3be/apps/OpenSignServer/cloud/parsefunction/pdf/PDF.js#L446) (upstream) `findPendingPriorSigner`. Blocks a signer until everyone earlier in the order is done; the digital signature is added once the last signer finishes.
- **Flatten the form and reserve signature space**: [`apps/OpenSignServer/cloud/parsefunction/pdf/PDF.js:363`](https://github.com/OpenSignLabs/OpenSign/blob/e0b8490506baa5b8a7c7a30a85e7dbd790e5e3be/apps/OpenSignServer/cloud/parsefunction/pdf/PDF.js#L363) (upstream) `processPdf`. Shows the order that matters: flatten fields first, then add the placeholder that will hold the signature.
- Use it to: self hosted e-signature; signing order for several signers; completion certificate PDF
- Needs: Node.js; Parse Server; MongoDB; pdf-lib
- Change: AGPL code cannot be pasted into a closed product. Run it as a separate service. Use the code as a flow example only.
- Watch out: The signer id comes from the request and login is only required when OTP is on, so review access checks. The key file is written to disk under a random name from a small range, which can clash. The audit trail is read, changed and saved without a lock. No trusted timestamp seen in this file.

### VladSez/easy-invoice-pdf

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/VladSez/easy-invoice-pdf)

Browser invoice maker with live PDF preview, line discounts, VAT codes and saved seller/buyer contacts.

- **Line item maths: discount, net, VAT and gross**: [`src/app/(main)/(app)/components/invoice-form/utils/calculate-item-totals.ts:16`](https://github.com/VladSez/easy-invoice-pdf/blob/044486c6d82873625684967377a3fa01d3ead23f/src/app/%28main%29/%28app%29/components/invoice-form/utils/calculate-item-totals.ts#L16) (upstream) `calculateItemTotals`. Takes the percent or fixed discount off before tax, caps a fixed discount at the line value, and treats text VAT codes such as NP as zero tax.
- **Safe merge of imported contacts**: [`src/app/(main)/(app)/utils/contacts-backup.ts:199`](https://github.com/VladSez/easy-invoice-pdf/blob/044486c6d82873625684967377a3fa01d3ead23f/src/app/%28main%29/%28app%29/utils/contacts-backup.ts#L199) (upstream) `mergeImportedContacts`. Checks every imported entry on its own, drops duplicates by id and by details, reports name clashes and leaves existing contacts unchanged.
- Use it to: calculate invoice line totals; discount before VAT; invoice PDF generator; import contacts from backup file
- Needs: TypeScript; zod
- Change: AGPL code cannot be pasted into a closed product. Rebuild the same calculation order from this description, or link users to the hosted app.
- Watch out: Money is held as floating point and rounded to two decimals at each step. No handling of currencies without decimals seen in the files read.

---
[← PDF Generation, Invoices & E-Signature](./README.md) · [All best parts](../../BEST-PARTS.md)
