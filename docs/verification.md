# Coverage and integrity

Run the read-only verifier with Python 3.10 or newer:

```sh
python tools/verify.py
```

The tool checks provider directories, regular-file inventory, byte sizes, SHA-256 hashes, the full base snapshot, materialized aliases, and pinned attribution metadata. It returns 0 on success and 2 when checks fail. It never executes, imports, renders, or evaluates a provider file.

For a deliberate reviewed collection change, regenerate derived metadata and run the tests:

```sh
python tools/verify.py --rebuild
python -m unittest discover -s tests -v
```

The collection tests cover root-level provider layout, initial regular-file coverage, aliases, twelve researched projects, source pins, representation counts, licenses/notices, absence of the removed catalog/templates, deterministic generation, read-only verification, symlink rejection, long-form character/word counts, edition totals, and historical-release labels. Collection checks run in GitHub Actions on Linux.

metadata/inventory.json is the complete provider-file inventory. metadata/base-inventory.json records the retained initial snapshot and raw/stored hashes. metadata/sources.json records attributed public-source additions. metadata/research.json summarizes the researched public projects. metadata/research-duplicates-skipped.json documents two already-present candidates. metadata/stats.json contains derived totals.

These records are local integrity evidence, not signed provenance, legal clearance, an authenticity certificate, or a guarantee that a prompt is deployed by a named product. A capture date is not a release date. Read RIGHTS.md and SECURITY.md before reuse.
