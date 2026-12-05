# Contributing

Contribute public material you have a reasonable basis to redistribute, or original templates you are authorized to dedicate under CC0-1.0. Do not submit private communications, working secrets, personal information, unauthorized account exports, or files whose rights are unclear without first raising a metadata-only question.

## Classification

Use community-archive for unverified public copies, open-source-prompt-code for licensed public source, and original-template for newly authored reusable examples. Do not label templates as leaks or promote a public copy to vendor-authenticated status without independent evidence. Provider directories are collection labels, not endorsements.

For licensed source, preserve notices and add a pinned source URL and license in catalog/open-source-origins.json. Follow RIGHTS.md. Do not silently replace prior versions or claim a capture date is a product release date.

## Workflow

1. Add the record in the appropriate corpus/ or templates/ directory.
2. Update relevant snapshot metadata and documentation if counts or collection policy change.
3. Run python tools/catalog.py build.
4. Run python tools/catalog.py verify.
5. Run python -m unittest discover -s tests -v.
6. Run npm ci, install the Playwright Chromium browser, and run npm test.
7. Inspect the catalog, labels, asset links, and generated diff.

The inventory tests intentionally pin the initial snapshot counts. Update them deliberately with an explained import change; do not loosen them just to hide missing files. Never run imported scripts as part of build or validation. Do not add explanatory source comments, telemetry, vendored dependencies, tracking links, or generated cache folders.

The initial edition is a frozen snapshot. A contribution must not imply automatic daily updates, exhaustive coverage, or universal authenticity. Prefer small reviewable batches with a clear rights and provenance rationale.
