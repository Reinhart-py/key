# Progress Log & Checklist

Resume rule: run the commands in [README.md](./README.md#rebuild-or-resume). Finished packages are recorded in `manifest.json` and skipped.

## Checklist

- [x] Read the whole source document (18 sections)
- [x] Extract every resource to `resources.json` and cross-check it against the document's links
- [x] Audit every GitHub repo: metadata, licence text, file tree
- [x] Look for the current home of listed repos that no longer exist
- [x] Read ambiguous licence files by hand and record the result in `scripts/collection_common.py`
- [x] Fetch permitted code into department folders
- [x] Rebuild category, department and master indexes
- [x] Verify hashes, licences, links and secrets locally
- [x] Push and verify the remote copy

## Log (IST)

| When | What |
| :-- | :-- |
| 25 Dec 2026 00:22 | Started. Repo already held 44 categories and 61 packages, all kept. |
| 25 Dec 2026 00:28 | Extracted 913 listings: 795 GitHub repos and 64 other resources. |
| 25 Dec 2026 00:35 | Audited all repos. 20 listed URLs returned 404; 10 current homes found. |
| 25 Dec 2026 01:00 | First fetch stopped at about 120 repos: source folders named after the project were being missed. Fixed and restarted from zero. |
| 25 Dec 2026 01:12 | Second fetch finished: 528 of 528 packages, no failures. 23 more were already in the repo. |
| 25 Dec 2026 01:20 | Review found 15 large repos with too little source, and one upstream `ATTRIBUTION.md` that was overwritten. Rules fixed, those 16 refetched. |
| 25 Dec 2026 01:38 | Local checks passed: 55,547 files match their upstream Git blobs, no broken index links, no credentials in collected code. |
| 25 Dec 2026 01:38 | Pushed. A fresh clone from GitHub passed the validator, the hash check and `git fsck`. |
| 25 Dec 2026 01:43 | GitHub's secret scanner flagged a mock key in two Resend SDK unit tests. All 23 files with it were removed, and that key format added to the filter. |
| 25 Dec 2026 01:46 | Final push verified against a clone from GitHub. Collection complete. |
| 25 Dec 2026 10:03 | Reopened to finish the leftovers. Scripts now handle projects hosted outside GitHub. |
| 25 Dec 2026 10:10 | Added Code Hike, Hero Patterns, GitLab (CI templates) and GlitchTip. Garage (AGPL-3.0) and Conversations (GPL-3.0) are linked to their real homes. Seven listed repos have no public source repo; their official sources are linked. |
