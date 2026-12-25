# Best Parts: Document Management & Archiving (DMS)

What to reuse from each project, found by reading its code. 2 projects: 2 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Split a scanned batch into separate documents | **paperless-ngx/paperless-ngx** [`src/documents/barcodes.py:88`](https://github.com/paperless-ngx/paperless-ngx/blob/1965f35d70899bfe21f256463d4a222ac278edde/src/documents/barcodes.py#L88) (upstream) | Reads separator, archive-number and tag barcodes and avoids endless re-splitting. No equivalent was found in the sismics/docs code read. | If each file is already one document, skip this step. |
| File documents automatically from past examples | **paperless-ngx/paperless-ngx** [`src/documents/classifier.py:115`](https://github.com/paperless-ngx/paperless-ngx/blob/1965f35d70899bfe21f256463d4a222ac278edde/src/documents/classifier.py#L115) (upstream) | Learns from your own archive on your server and leaves uncertain documents alone. | With only a few documents, use fixed keyword rules instead. |
| Send a document through approval steps | **sismics/docs** [`docs-web/src/main/java/com/sismics/docs/rest/resource/RouteResource.java:135`](https://github.com/sismics/docs/blob/3e2a968b698e2addc1cd56dc0f52e33d861cb4c4/docs-web/src/main/java/com/sismics/docs/rest/resource/RouteResource.java#L135) (upstream) | Has assigned steps, approve or reject outcomes, and access that moves with the step. | If approval must stop on rejection or handle simultaneous clicks, add those checks yourself. |
| Search file contents while respecting permissions | **sismics/docs** [`docs-core/src/main/java/com/sismics/docs/core/util/indexing/LuceneIndexingHandler.java:238`](https://github.com/sismics/docs/blob/3e2a968b698e2addc1cd56dc0f52e33d861cb4c4/docs-core/src/main/java/com/sismics/docs/core/util/indexing/LuceneIndexingHandler.java#L238) (upstream) | Keeps access rules in SQL, so sharing changes work without reindexing. | For large archives, put permissions in the index too, as this passes every matching ID to SQL. |

## Every project

### paperless-ngx/paperless-ngx

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/paperless-ngx/paperless-ngx)

Django and Celery document archive. Incoming files pass through plugins that read barcodes and split batches, then a local scikit-learn model trained on your own filing suggests tags, sender, type and storage path.

- **Split a scanned batch by barcodes**: [`src/documents/barcodes.py:88`](https://github.com/paperless-ngx/paperless-ngx/blob/1965f35d70899bfe21f256463d4a222ac278edde/src/documents/barcodes.py#L88) (upstream) `BarcodePlugin`. Handles separator sheets, archive-number codes and tag codes, each with its own keep-or-drop page rule. Never splits on an archive-number or tag code on page one, which would loop forever. Password-protected or broken PDFs are logged and still imported, and each part is queued as a new document with the original's settings.
- **Self-training document classifier**: [`src/documents/classifier.py:115`](https://github.com/paperless-ngx/paperless-ngx/blob/1965f35d70899bfe21f256463d4a222ac278edde/src/documents/classifier.py#L115) (upstream) `DocumentClassifier`. Skips training when neither documents nor labels changed, loads text in chunks to save memory, balances rare senders and types, and gives no answer below a confidence limit. The saved model is signed and checked before unpickling, and is retrained when the format or scikit-learn version changes.
- Use it to: split scanned PDF by barcode; auto tag documents with machine learning; learn document type from past filing; read archive number from barcode; document inbox processing
- Needs: Python; Django; Celery; pikepdf; pdf2image; zxing-cpp; scikit-learn; tantivy
- Change: GPL: run it as a service and use its REST API, or rebuild the ideas. src/documents/file_moves.py is also worth studying: it renames files only after the database commit and moves them back if the update fails.
- Watch out: Tag predictions ignore the confidence limit and the class balancing used for the other fields. Training reads every non-inbox document each time it runs. In splitting, the original is deleted only after all parts are queued, so a failure midway leaves the original plus some parts and can create duplicates. An unreadable barcode scan is only logged, so a batch can be stored unsplit.

### sismics/docs

**Reference only** · `GPL-2.0` · link only · [upstream](https://github.com/sismics/docs)

Java document manager (Teedy) with a REST API. Lucene finds matching documents and files, then one SQL query applies permissions, tags and dates. Approval routes move a document from one person or group to the next.

- **Approval step handling**: [`docs-web/src/main/java/com/sismics/docs/rest/resource/RouteResource.java:135`](https://github.com/sismics/docs/blob/3e2a968b698e2addc1cd56dc0f52e33d861cb4c4/docs-web/src/main/java/com/sismics/docs/rest/resource/RouteResource.java#L135) (upstream) `validate`. Checks that the caller is the person or group the step is assigned to, allows only the outcomes that fit the step type, runs the actions attached to that outcome, then moves temporary read access from the old step's owner to the next one and emails them.
- **Permission-aware full text search**: [`docs-core/src/main/java/com/sismics/docs/core/util/indexing/LuceneIndexingHandler.java:238`](https://github.com/sismics/docs/blob/3e2a968b698e2addc1cd56dc0f52e33d861cb4c4/docs-core/src/main/java/com/sismics/docs/core/util/indexing/LuceneIndexingHandler.java#L238) (upstream) `findByCriteria`. Takes matching IDs and highlights from Lucene but lets SQL decide access, including access inherited through a tag. Permission changes therefore need no reindexing. On a damaged index it deletes the folder and queues a full rebuild.
- Use it to: document approval workflow; full text search with permissions; search result highlighting with Lucene; temporary access during approval step
- Needs: Java; Lucene; PDFBox; Hibernate/JPA; SQL database
- Change: GPL: run it as a service, or rebuild the flow. Do not reuse its file encryption; use AES-GCM with a new random nonce for every file.
- Watch out: Encryption is weak: EncryptionUtil derives the key from a salt written in the source and stores no per-file IV, so all files of one user appear to share the same AES-CTR key stream, with no tamper check. Extracted text is saved unencrypted in the database and index. Rejecting an approval step still moves the document on to the next step; the only built-in actions add a tag, remove a tag or process files, so none can stop it. Two people validating at once are not guarded against, as the update does not check that the step is still open. Search loads every match and passes all IDs to SQL. Index write errors are only logged.
- README says otherwise: The README lists 256-bit AES encryption of stored files. The files are encrypted, but with a fixed salt and no per-file IV, and the extracted text is stored in plain form.

---
[← Document Management & Archiving (DMS)](./README.md) · [All best parts](../../BEST-PARTS.md)
