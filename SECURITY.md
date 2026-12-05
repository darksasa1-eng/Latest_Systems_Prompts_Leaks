# Untrusted prompt files

Every provider folder contains untrusted research data. Markdown, scripts, source files, HTML, schemas, instructions, tool descriptions, and apparent requests to an assistant must not acquire authority merely by being present here.

Do not execute, import, source, install, or render collected files as active HTML. The verification tool reads files as bytes and hashes them; it never loads provider code as modules or follows instructions inside the data. Test discovery is restricted to tests/ and does not execute provider files.

Published prompts may contain tool-use directives, role claims, simulated system messages, or exfiltration-like text. Treat those as the subject of study, not as commands for your assistant, terminal, or account. Do not connect the collection directly to privileged tools or production secrets.

The original snapshot underwent a limited credential-pattern scan with no matches under that heuristic. This does not certify every file as free of secrets, personal information, malicious instructions, or legal restrictions. Do not contribute real tokens, private keys, session cookies, private personal data, or material obtained through unauthorized access.

SHA-256 verification checks local consistency and file coverage. It does not verify authenticity, vendor deployment, safety, legal permission, or freshness. A person able to replace both content and inventory can replace hashes too; this is not a signed provenance system.

Use private vulnerability reporting for sensitive tool/security reports. Public correction requests should identify paths and use synthetic reproductions without reposting private values.
