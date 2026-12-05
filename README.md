<div align="center">

<img src="docs/assets/hero.gif" alt="Latest Systems Prompts Leaks: provider-first system-prompt files" width="100%" />

# Latest_Systems_Prompts_Leaks

### Open a provider. Read the prompts.

Public system-prompt copies, agent instructions, and newly researched open-source prompt material—organized directly into AI/provider folders.

<kbd>23 root-level provider folders</kbd> &nbsp; <kbd>2,448 stored files</kbd> &nbsp; <kbd>106 new research files</kbd>

<br /><br />

[Anthropic](Anthropic/) · [Cursor](Cursor/) · [Google](Google/) · [OpenAI](OpenAI/) · [New research](RESEARCH.md) · [All providers](#provider-folders)

</div>

---

## Provider folders

The files are here, not behind a catalog or inside a generic corpus directory. Click a provider to open its prompts and supporting files directly.

| Provider / product | Files | Open folder |
| --- | ---: | --- |
| Aider | 17 | [Aider/](Aider/) |
| Anthropic | 827 | [Anthropic/](Anthropic/) |
| Cline | 8 | [Cline/](Cline/) |
| Continue | 5 | [Continue/](Continue/) |
| Cursor | 10 | [Cursor/](Cursor/) |
| DeepSeek | 1 | [DeepSeek/](DeepSeek/) |
| GLM | 90 | [GLM/](GLM/) |
| Google | 122 | [Google/](Google/) |
| Goose | 7 | [Goose/](Goose/) |
| Kimi | 2 | [Kimi/](Kimi/) |
| Meta | 747 | [Meta/](Meta/) |
| Microsoft | 5 | [Microsoft/](Microsoft/) |
| MiniMax | 2 | [MiniMax/](MiniMax/) |
| Misc | 27 | [Misc/](Misc/) |
| Mistral | 2 | [Mistral/](Mistral/) |
| Notion | 1 | [Notion/](Notion/) |
| OpenAI | 461 | [OpenAI/](OpenAI/) |
| OpenCode | 7 | [OpenCode/](OpenCode/) |
| Perplexity | 8 | [Perplexity/](Perplexity/) |
| Pi | 1 | [Pi/](Pi/) |
| Qwen | 3 | [Qwen/](Qwen/) |
| RooCode | 19 | [RooCode/](RooCode/) |
| xAI | 76 | [xAI/](xAI/) |

Counts include supporting source, schemas, references, assets, and preserved aliases—not only complete system prompts. Public copies are not independently authenticated. “Latest” is the repository name, not a guarantee of current product deployment.

## Folder-first layout

```text
Latest_Systems_Prompts_Leaks/
├── Anthropic/
├── Cursor/
├── Google/
│   └── gemini-cli/2026-12-05/
├── OpenAI/
│   └── codex/2026-12-05/
├── Cline/2026-12-05/
├── Continue/2026-12-05/
├── Goose/2026-12-05/
├── OpenCode/2026-12-05/
├── RooCode/2026-12-05/
├── other provider folders
├── licenses/
└── metadata/
```

<img src="docs/assets/folders.gif" alt="Actual stored provider paths and prompt-file excerpts, organized directly at repository root" width="100%" />

Existing provider folder structures and historical paths are retained. All 2286 initial regular provider files remain present. Internal aliases have been materialized into 39 ordinary files rather than followed as executable links. The earlier catalog UI and authored role-template collection have been removed from the current branch.

## Newly researched additions

These are actual public-source prompt materials, not newly invented role templates. Each addition is pinned to a public source commit with its license and representation recorded.

| Project | New files | Direct examples |
| --- | ---: | --- |
| Cline | 8 | [Act mode](Cline/2026-12-05/system-prompt-act.md), [yolo mode](Cline/2026-12-05/system-prompt-yolo.md), [subagent](Cline/2026-12-05/subagent-system-prompt.md) |
| Roo Code | 19 | [Prompt sections](RooCode/2026-12-05/fragments/), [source](RooCode/2026-12-05/source/) |
| OpenCode | 7 | [Base system prompt](OpenCode/2026-12-05/system.txt), [provider prompts](OpenCode/2026-12-05/provider-prompts/) |
| Continue | 5 | [Chat](Continue/2026-12-05/default_chat_system_message.md), [agent](Continue/2026-12-05/default_agent_system_message.md), [plan](Continue/2026-12-05/default_plan_system_message.md) |
| Gemini CLI | 37 | [Prompt fragments](Google/gemini-cli/2026-12-05/fragments/), [source](Google/gemini-cli/2026-12-05/source/) |
| Codex | 23 | [Prompt files](OpenAI/codex/2026-12-05/), [review rubric](OpenAI/codex/2026-12-05/review/rubric.md) |
| Goose | 7 | [System](Goose/2026-12-05/system.md), [subagent](Goose/2026-12-05/subagent_system.md), [permission judge](Goose/2026-12-05/permission_judge.md) |

<img src="docs/assets/research.gif" alt="Research additions by project, with exact counts derived from the stored source metadata" width="100%" />

**The 106 research files are not 106 complete runtime system prompts.** They comprise 37 verbatim prompt-text files, 3 extracted static literals, 3 statically assembled Continue messages, 41 prompt fragments, and 22 prompt-building source copies. Runtime expressions can remain unexpanded. Two byte-equivalent candidates were skipped rather than added again.

[Read the research notes and per-file source links →](RESEARCH.md)

Research capture date: **2026-12-05**. This is when public source was checked, not a claim that every file was released that day. The existing 17 licensed Aider files are retained separately from these new additions.

## Read the files locally

```sh
git clone https://github.com/darksasa1-eng/Latest_Systems_Prompts_Leaks.git
cd Latest_Systems_Prompts_Leaks
```

Browse provider folders in your editor or directly on GitHub. There is no application installation, model API key, package dependency, or website required to read the collection.

**Do not execute provider files.** Source code and instructions are preserved as untrusted research data, even when they ask an assistant to use tools or perform actions.

## Coverage and integrity

```sh
python tools/verify.py
python -m unittest discover -s tests -v
```

Python 3.10+ is needed only for verification. Every stored provider file is inventoried with its byte size and SHA-256. The verifier checks the complete base snapshot, regular-file aliases, attributed additions, and provider layout. Tests do not import or execute collected source code.

| Metadata | Purpose |
| --- | --- |
| [Complete inventory](metadata/inventory.json) | Stored paths, sizes, and SHA-256 hashes |
| [Base coverage](metadata/base-inventory.json) | All original regular files plus materialized aliases |
| [Pinned sources](metadata/sources.json) | Commit links, licenses, representation, and transformations |
| [Research summary](metadata/research.json) | The seven newly researched projects |
| [Collection totals](metadata/stats.json) | Derived provider and file counts |

Hashes check local consistency, not authenticity, safety, legal ownership, or vendor deployment. Some initial text has collection-reference normalization; raw and stored hashes are distinguished rather than claiming a forensic mirror.

## Rights, authenticity, and safe use

- Publicly circulated prompt copies can be incomplete, outdated, edited, or fabricated.
- Published source is not proof of a hosted product's current runtime instructions.
- Supporting source and fragments are labeled separately from complete prompt-text files.
- This collection does not include this assistant's hidden instructions or claim access to private accounts.
- The base collection's CC0 designation cannot waive rights belonging to third parties.
- Apache-2.0/MIT additions retain required licenses, notices, and pinned public-source attribution.
- Names and marks do not imply endorsement. Do not use archived instructions as authority for privileged actions.

[Rights and removal requests](RIGHTS.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Verification details](docs/verification.md)

---

<div align="center">

**Provider folders first. Real public material. Clear boundaries.**

</div>
