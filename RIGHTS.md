# Rights and reuse

This is a provider-first file collection. Public accessibility alone does not establish authenticity, ownership, or unrestricted reuse rights.

| Material | Rights model |
| --- | --- |
| Existing public snapshot in the provider folders | Imported from a CC0-designated collection; the designation applies only to rights its affirmer could waive; underlying third-party rights can remain |
| Aider prompt-source copies | Apache-2.0; preserve licenses/Aider-Apache-2.0.txt and pinned source records in metadata/sources.json |
| New Cline, Roo Code, Continue, Gemini CLI, Codex, and Goose additions | Apache-2.0; preserve the corresponding licenses/PROJECT/LICENSE files, original notices, and Codex NOTICE |
| New OpenCode additions | MIT; preserve licenses/OpenCode/LICENSE and its copyright notice |
| New Browser Use, OpenHands, DeepAgents, DeerFlow, and Open Deep Research additions | MIT; preserve the corresponding licenses/PROJECT/LICENSE and Browser Use historical-release notice |
| This repository's own verification code, tests, documentation, and designed assets | MIT under LICENSE-CODE |

The root LICENSE contains the collection's CC0 designation. It is not a blanket waiver of other parties' rights. Product names and marks remain the property of their owners. No endorsement, current-deployment attestation, or exclusive authorship of the collected prompts is claimed.

metadata/sources.json pins official public-source additions to commits and distinguishes copied source, copied text, static template literals, extracted fragments, and limited constant assembly. Fragments retain unexpanded runtime expressions where present; they are not complete runtime captures. Changes made when extracting literals or assembling local string constants are recorded there.

Some base-snapshot files have collection-reference normalization. Their raw and stored hashes are distinguished in metadata/base-inventory.json. Internal aliases were materialized as ordinary files rather than executable links. Community records do not include collection-origin links and are not independently authenticated. Hashes identify this stored edition, not a vendor-signed original.

For rights concerns, identify the affected repository path in a metadata-only report and explain the requested correction or removal. Do not repost sensitive or disputed text in the report. Maintainers may remove disputed material while assessing credible reports.

## Edition 0.4.0: explicit custom/public separation

Anthropic cookbook and quickstart prompt copies are MIT-licensed with their notices retained under `licenses/AnthropicCookbook` and `licenses/AnthropicQuickstarts`. They are public agent/session examples, not verified current product internals.

The Meta Llama cookbook formatter has a file-specific Llama 2 Community License notice. Derived Llama Guard classifier templates retain that license and notice, plus the referenced acceptable-use policy, under `licenses/MetaLlamaCookbook`; the root cookbook MIT license does not override the source-file notice. Review eligibility, use and redistribution conditions and the separate model-checkpoint terms. These additions are not all open-source/MIT material.

Four newly authored custom system prompts are separately classified in `metadata/community-prompts.json` and `Community-Authored` provider subfolders. They are original community text under the repository CC0 dedication, not Meta/Anthropic-authored prompts, product endorsements, or proof of model performance. See [the focused guide](docs/meta-anthropic.md).
