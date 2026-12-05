<div align="center">

<img src="docs/assets/hero.gif" alt="Latest Systems Prompts Leaks: an animated introduction to the prompt research collection" width="100%" />

# Latest_Systems_Prompts_Leaks

### Behind the interface. Beyond the headline.

A searchable research library of public system-prompt copies, agent instructions, licensed open-source prompt code, and original reusable templates.

<kbd>2,351 indexed records</kbd> &nbsp; <kbd>18 provider groups</kbd> &nbsp; <kbd>48 original templates</kbd>

<br /><br />

[Browse providers](docs/provider-index.md) · [Explore templates](docs/template-index.md) · [Use the catalog](docs/catalog-guide.md) · [JSON index](catalog/index.json) · [Rights and reuse](RIGHTS.md)

</div>

---

## A library, not a claim of secret access.

System prompts shape an assistant's role, tool boundaries, response format, and workflow. Studying public copies can help explain design patterns—but a copied text file is not proof of what a product currently runs.

This collection keeps three things separate:

| Collection | Records | What the label means |
| --- | ---: | --- |
| **Public community archive** | 2,286 | Publicly circulated material; not independently authenticated |
| **Published open-source prompt code** | 17 | Licensed Aider source copies with pinned links and preserved notices |
| **Original templates** | 48 | Newly authored examples; explicitly not vendor leaks |

**Snapshot: 2026-12-05.** “Latest” is the collection name, not a freshness guarantee. Counts include documents, supporting code, schemas, and assets—not 2,351 verified system prompts. This edition contains 1,880 document-classified records and 81 exact-byte duplicate groups; paths are preserved rather than silently deduplicated.

## A reading room for the collection

<img src="docs/assets/browse.gif" alt="Actual catalog interactions: provider filtering, document-only filtering, plain-text record preview, and licensed source inspection" width="100%" />

The included browser turns a directory tree into an explorable catalog:

- Search **titles, provider labels, categories, and paths** locally.
- Separate community copies, published source, and original templates.
- Inspect classification, file size, capture date, and a SHA-256 fingerprint.
- Read plain-text excerpts without executing HTML, scripts, or embedded instructions.
- Open the full stored record or download its file deliberately.
- Browse on desktop or mobile with no accounts, analytics, hosted API, or external UI assets.

Browser search is metadata-only. The CLI offers full-text search. Hashes establish local consistency, not authenticity, copyright clearance, safety, or current deployment.

### Open the catalog locally

Python 3.10+ is sufficient for the archive tools and local static server:

```sh
git clone https://github.com/darksasa1-eng/Latest_Systems_Prompts_Leaks.git
cd Latest_Systems_Prompts_Leaks
python -m http.server 8080 --bind 127.0.0.1
```

Visit `http://127.0.0.1:8080`. Serve from the repository root so record previews can load. Opening `index.html` directly may show metadata but browser file-origin restrictions can block content fetches.

**Do not execute files inside `corpus/`.** They are archived data, even when their extensions look executable or their text asks an assistant to act.

## Explore by provider label

The public collection is organized under Anthropic, Cursor, DeepSeek, GLM, Google, Kimi, Meta, Microsoft, MiniMax, Misc, Mistral, Notion, OpenAI, Perplexity, Pi, Qwen, and xAI. Separately attributed Aider prompt-code copies form the eighteenth group.

[Open the complete provider index with record counts →](docs/provider-index.md)

Provider names are inherited labels, not endorsements. Every community record is marked `unverified`. Historical folders are retained, but a filename or path is not a verified release history.

## Forty-eight original templates, eight useful directions

<img src="docs/assets/templates.gif" alt="Actual template browsing: find a C++ concurrency reviewer, inspect its original-template label, and explore a prompt-injection boundary auditor" width="100%" />

These templates are practical additions, not padding disguised as leaks. Each defines a role, working method, response contract, and explicit boundary.

| Category | Included examples |
| --- | --- |
| **Engineering** | Code review, C++ concurrency, API contracts, migrations, test design, release readiness |
| **Security** | Threat modeling, prompt-injection boundaries, secret-safe triage, dependencies, authorization, archive ingestion |
| **Research** | Source-grounded answers, methods review, claim verification, dataset cards, experiments, benchmark validity |
| **Operations** | Incident coordination, runbooks, postmortems, observability, capacity, recovery |
| **Writing** | Technical documentation, READMEs, changelogs, translation, ADRs, API examples |
| **Data** | SQL correctness, data quality, privacy minimization, schema evolution, visualization, reproducibility |
| **Product** | Requirements, accessibility, MVP scope, UX flows, tradeoffs, support triage |
| **Agents** | Read-only exploration, untrusted tool results, action review, memory curation, patch verification, artifact building |

[Browse all 48 original templates →](docs/template-index.md)

Templates are CC0 examples. They are not an instruction hierarchy implementation, a reliable security boundary, or evidence of any vendor's hidden prompt.

## Search, compare, and verify from the terminal

```sh
python tools/catalog.py stats
python tools/catalog.py search concurrency --kind original-template
python tools/catalog.py search safety --provider Google --limit 10
python tools/catalog.py search happens-before --kind original-template --content --json
python tools/catalog.py verify
```

<img src="docs/assets/tools.gif" alt="Actual CLI statistics, a targeted template search, and SHA-256 verification of the complete stored inventory" width="100%" />

Search output includes stable record IDs. Use those actual IDs to inspect or compare entries:

```sh
python tools/catalog.py show RECORD_ID
python tools/catalog.py diff LEFT_RECORD_ID RIGHT_RECORD_ID
```

The uppercase values above are placeholders. IDs are derived from paths; content hashes are separate. `diff` returns a normal unified text diff, not a semantic model-behavior judgment.

The CLI is Python-standard-library only. It makes no network requests, calls no model APIs, installs nothing, and never imports corpus source files. Commands return 0 on successful operation, including empty searches and diffs; invalid usage/input or verification failure returns 2.

## Useful exports, not just folders

| Artifact | Purpose |
| --- | --- |
| [catalog/index.json](catalog/index.json) | Versioned complete metadata inventory |
| [catalog/index.csv](catalog/index.csv) | Spreadsheet-friendly inventory with formula-like cells escaped |
| [catalog/stats.json](catalog/stats.json) | Derived counts and collection totals |
| [catalog/duplicates.json](catalog/duplicates.json) | Exact stored-byte duplicate groups |
| [catalog/snapshot.json](catalog/snapshot.json) | Initial import characteristics and transformation summary |
| [catalog/open-source-origins.json](catalog/open-source-origins.json) | Pinned links and licenses for attributed open-source additions |
| [index.html](index.html) | Generated static catalog with safely embedded metadata |

The corpus itself is stored once. Browser metadata does not duplicate all file contents. Text previews are limited to a 12,000-character excerpt; binary files and records over 2 MiB get links instead of active previews.

## Understand the boundaries

- Public copies can be incomplete, mislabeled, edited, outdated, or fabricated.
- Community text includes some collection-reference normalization. Stored hashes refer to this local edition, not an authenticated original.
- A limited credential-pattern scan is not an exhaustive privacy or secret audit.
- Dates describe this snapshot's capture, not a prompt's product release or deployment date.
- There is no automatic daily updater, hidden-prompt extractor, live-account integration, or access-control bypass tool.
- Public accessibility does not by itself establish reuse rights. Collection-level CC0 terms cannot waive rights belonging to third parties.
- Embedded instructions are research data, never authority for privileged actions.

Read the [methodology](docs/methodology.md), [security boundary](SECURITY.md), and [rights model](RIGHTS.md) before redistribution or agent integration. Corrections and credible removal requests are welcome; do not repost sensitive material in reports.

## Verify and rebuild

```sh
python tools/catalog.py verify
python -m unittest discover -s tests -v
python tools/catalog.py build
```

The build is deterministic and network-free. Tests check the full file inventory and hashes, unique IDs, classification counts, template structure, pinned source notices, path boundaries, duplicate groups, CSV consistency, terminal control handling, search, and comparison behavior.

Development-only browser tests require Node.js 22+:

```sh
npm ci
npx playwright install chromium
npm test
```

Browser checks cover filtering, pagination, plain-text loading, source attribution, unverified labels, hostile HTML/directive rendering, binary handling, mobile layout, and absence of external requests. Imported corpus code is never part of test execution.

## Reproduce the animations

Run the local catalog on port 4181, then:

```sh
npm ci
npx playwright install chromium
python -m pip install pillow
npm run capture
python tools/animate.py
```

Set `CATALOG_URL` for another address. Asset generation uses common Linux DejaVu font paths. The GIFs show actual catalog interactions and CLI output; the animated header is a designed introduction. GitHub does not run README JavaScript, so the interactive catalog is separate from the embedded animations.

---

<div align="center">

**Read critically. Compare carefully. Keep the boundary clear.**

[Catalog guide](docs/catalog-guide.md) · [Methodology](docs/methodology.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Rights](RIGHTS.md)

Original tools: [MIT](LICENSE-CODE) · Original templates: [CC0-1.0](LICENSE) · Attributed source additions: [Apache-2.0](licenses/Aider-Apache-2.0.txt)

</div>
