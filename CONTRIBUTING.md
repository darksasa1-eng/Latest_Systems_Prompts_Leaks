# Contributing

Keep AI/provider folders at repository root. Put actual public prompt texts, prompt fragments, or licensed prompt-building source under the relevant product folder. Do not substitute newly written role templates for researched system prompts.

Preserve existing versions and use a dated subdirectory for a new researched snapshot. A capture date is not a product release date. Do not call a public-source copy a runtime leak or independently authenticated capture without evidence.

For new public-source material, record its pinned URL, commit, license, capture date, representation, and transformations in metadata/sources.json. Retain required licenses and notices. Follow RIGHTS.md. Never remove mandatory attribution to make copied material appear original.

Existing public-snapshot files and their materialized internal aliases are tracked in metadata/base-inventory.json. Do not silently delete or alter those files. Deliberate rights/privacy removals must update the inventory and accompanying tests transparently.

Run these checks after an intended change:

```sh
python tools/verify.py --rebuild
python tools/verify.py
python -m unittest discover -s tests -v
```

Counts are intentionally pinned for this snapshot. Change expected totals deliberately alongside reviewed additions/removals. The build and verification steps are network-free and never execute provider code. Do not add source comments to the project's own tools, credentials, telemetry, scraped account data, generated caches, or fake leak claims.
