# Catalog guide

## Layout

corpus/public/ contains unverified public community records grouped by provider labels. It includes prompt documents, supporting code, schemas, and assets, not only system prompts. corpus/open-source/Aider/ contains licensed prompt-code copies stored as text. templates/ contains 48 original examples across engineering, security, research, operations, writing, data, product, and agents.

catalog/index.json is the canonical version-1 metadata inventory. catalog/index.csv is a spreadsheet-friendly export. catalog/stats.json holds derived counts. catalog/duplicates.json groups equal stored SHA-256 hashes while preserving all paths. catalog/snapshot.json records import characteristics. catalog/open-source-origins.json records pinned public source links and licenses for the separately attributed open-source material.

index.html is generated from tools/browser.html plus the catalog metadata. It contains no full corpus duplication and makes no external requests. The UI searches metadata only: titles, providers, categories, and paths. Use the CLI content-search option for full-text search. There is no semantic search or model API dependency.

## Run locally

Use Python 3.10 or newer:

```sh
python -m http.server 8080 --bind 127.0.0.1
```

Open http://127.0.0.1:8080 in a browser. Serve from the repository root. Double-clicking index.html may show metadata, but browser file-origin policies can block preview fetches. This is why a local static server is recommended. Keep a server private unless you intentionally want to share every file it serves.

## Command line

```sh
python tools/catalog.py stats
python tools/catalog.py search concurrency --kind original-template
python tools/catalog.py search safety --provider Google --limit 10
python tools/catalog.py search happens-before --kind original-template --content --json
python tools/catalog.py verify
```

Search defaults to metadata and twenty results. --limit accepts 1–1000. Provider matching is case-insensitive and exact; query matching is a case-insensitive substring. --content includes UTF-8 file contents as well as metadata, so it may read much of the collection. Results retain deterministic catalog order rather than relevance ranking.

Find record IDs in the JSON index or search output, then use:

```sh
python tools/catalog.py show RECORD_ID
python tools/catalog.py diff LEFT_RECORD_ID RIGHT_RECORD_ID
```

Replace the uppercase placeholders with actual IDs. diff compares stored file lines and returns a unified diff; it does not infer semantic behavior changes. show strips terminal control/formatting characters, so terminal output is a safe display transformation rather than a byte-for-byte file export. Read the stored file directly when exact bytes are required, without executing it.

All successful commands return 0, including an empty search or a diff containing differences. Invalid usage, unknown IDs, invalid paths, decoding failures, and failed verification return 2. There is no exit-1 regression convention.

## Metadata

Each record has a path-derived stable ID, title, relative path, provider label, classification, category, record type, extension, byte size, SHA-256, UTF-8 preview flag, captured_on date, authenticity label, historical-path flag, and license description. Attributed open-source entries also have a pinned source_url.

A record ID is the first sixteen hexadecimal characters of SHA-256(path), not a content hash. Renaming changes the ID. Content edits change sha256 but preserve the ID when the path stays fixed. The verifier checks uniqueness, paths, byte counts, hashes, and complete inventory coverage.

captured_on is the edition's collection date, not the prompt's publication, extraction, modification, or deployment date. historical is a simple path-name heuristic for directories such as old/ and archive/, not a verified version history. Provider labels are inherited organizational labels rather than identity attestations.

Duplicate detection groups identical stored bytes only. It does not remove records, normalize semantically equivalent prompts, compare model behavior, or prove plagiarism. Paths may intentionally preserve different contexts for identical content.

## Rebuild

```sh
python tools/catalog.py build
python tools/catalog.py verify
python -m unittest discover -s tests -v
```

Build is local, deterministic, and network-free. It never refreshes public sources and never executes corpus files. Individual stored records are capped at 12 MiB by the indexer; browser preview reads at most files of 2 MiB and displays a 12000-character excerpt. Large or binary files remain indexed and linked without active preview.

The browser metadata and CLI index are not independently signed. Review RIGHTS.md and SECURITY.md before redistribution or integration into an agent workflow.
