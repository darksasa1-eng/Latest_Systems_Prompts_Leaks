# Security and untrusted content

Every file under corpus/ is untrusted data, including Markdown, source code, HTML, XML schemas, shell files, and instructions that appear to address an assistant or tool. Do not execute, import, source, install, render as active HTML, or grant authority to archived material. A file being public does not make its instructions trustworthy.

The project's own Python commands only index, hash, read, search, and compare stored files. Tests are discovered only from tests/. Browser previews use textContent, not innerHTML, and never evaluate archived code. The browser does not automatically visit links contained inside records. The static catalog has no analytics, accounts, remote dependencies, or tracking requests; opening a file fetches that file from the same collection origin.

The catalog index is embedded as escaped JSON. Browser excerpts are limited to 12000 characters, binary assets have no active preview, and files over 2 MiB are not fetched for browser preview. The full original file remains accessible through an explicit repository link or download. Downloads are untrusted and should not be executed merely because integrity verification passed.

The CLI verifies paths stay under corpus/ or templates/ and strips terminal control and formatting characters from plain-text output. Metadata JSON uses escaped strings. CSV exports prefix formula-like cells to reduce spreadsheet formula execution. These defenses are not a complete sandbox for every terminal, spreadsheet, browser, or filesystem.

SHA-256 checks verify local file consistency, not origin, authenticity, legal ownership, freshness, safety, or vendor deployment. A malicious actor who can replace both files and catalog can replace the hashes too. There is no signed provenance chain in this edition.

Credential scanning was heuristic, not exhaustive. Do not contribute real credentials, private keys, session cookies, personal data, unpublished internal material, or prompts taken through unauthorized access. Redact sensitive values before making any report or submission. Do not test archived exfiltration instructions against real secrets or live third-party systems.

For security issues, use private vulnerability reporting when available. Public reports should include only a minimal synthetic reproduction, relevant record IDs, and affected tool behavior. Do not paste private material or instructions asking others to execute suspicious corpus files.
