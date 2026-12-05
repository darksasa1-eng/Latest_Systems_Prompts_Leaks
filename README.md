<div align="center">

<img src="docs/assets/hero.gif" alt="System prompts and AI agent instructions: a provider-first public research archive" width="100%" />

# System Prompts & AI Agent Instructions

### Read the layer behind the answer.

**Latest_Systems_Prompts_Leaks** is a folder-first collection of public system-prompt copies, agent workflows, and source-pinned open-source prompt research. Browse Claude/Anthropic, ChatGPT/OpenAI, Gemini/Google, Cursor, and the agents building on them—without installing an app.

<img src="docs/assets/collection-badges.svg" alt="28 provider folders, 2475 stored files, 129 researched additions, 12 public long-form selections" width="750" />

<br /><br />

[**Browse providers**](#the-provider-directory) &nbsp; / &nbsp; [**Read long prompts**](LONG_PROMPTS.md) &nbsp; / &nbsp; [**What is new**](#a-longer-read-a-better-starting-point) &nbsp; / &nbsp; [**Research notes**](RESEARCH.md)

<br />

<a href="https://github.com/darksasa1-eng/Latest_Systems_Prompts_Leaks/actions/workflows/tests.yml"><img src="https://github.com/darksasa1-eng/Latest_Systems_Prompts_Leaks/actions/workflows/tests.yml/badge.svg" alt="Prompt-file integrity checks" /></a>
&nbsp;
<a href="CHANGELOG.md">Edition 0.4.0 · prepared locally</a>
&nbsp; · &nbsp;
<a href="CHANGELOG.md">Changelog</a>
&nbsp; · &nbsp;
<a href="RIGHTS.md">Rights &amp; attribution</a>

</div>

<br />

> **An archive, not an authenticity certificate.** Public copies can be incomplete, edited, or outdated. Counts include supporting files, not only complete system prompts. Capture date: **2026-12-05**. “Latest” is the collection name—not a guarantee of the latest deployed instructions.

<br />

## New: Meta and Anthropic, clearly separated

**Five official-repository public examples and four original long custom prompts** now live directly inside the existing provider folders. The custom prompts are each over **11,000 characters**; they are community-authored, not claimed vendor system prompts. No live model inference has been performed.

| Family | Public-source examples | Original custom system prompts |
| --- | --- | --- |
| **Anthropic / Claude** | [Research lead: 23,080 characters](Anthropic/Public-Source/2026-12-05/research-lead-agent.md), [research subagent](Anthropic/Public-Source/2026-12-05/research-subagent.md), [coding-session instructions](Anthropic/Public-Source/2026-12-05/autonomous-coding-session.md) | [Grounded research](Anthropic/Community-Authored/2026-12-05/claude-grounded-research-system.txt), [software engineering](Anthropic/Community-Authored/2026-12-05/claude-software-engineering-system.txt) |
| **Meta / Llama** | [Llama Guard 1 full-policy template](Meta/Public-Source/2026-12-05/llama-guard-1-full-policy.template.txt), [Llama Guard 3 full-policy template](Meta/Public-Source/2026-12-05/llama-guard-3-full-policy.template.txt) | [Grounded analysis](Meta/Community-Authored/2026-12-05/llama-grounded-analysis-system.txt), [tool operator](Meta/Community-Authored/2026-12-05/llama-tool-operator-system.txt) |

The Meta source templates are version-specific safety classifiers, not general assistant system prompts, and retain their **file-specific Llama 2 Community License**. They are not padded to meet a length target. Anthropic examples need their original harness; the coding file is a session prompt rather than a hidden Claude application prompt.

[**Read the usage guide, exact lengths, licensing and evaluation status**](docs/meta-anthropic.md) · [Community metadata](metadata/community-prompts.json) · [16 unexecuted evaluation scenarios](metadata/community-evaluation-cases.json)

The collection now contains **129 researched public additions across fifteen projects, plus 4 separately labeled community-authored prompts**. Static checks and a dry-run request builder are included; “working” is not asserted without an actual model/harness evaluation.

## Choose your starting point

<table>
<tr>
<td width="50%" valign="top">
<h3>01 &nbsp; The major assistants</h3>
<p>Open the provider folders directly. Historical paths and supporting material stay with their original collection context.</p>
<p><a href="Anthropic/"><b>Anthropic</b></a> &nbsp; · &nbsp; <a href="OpenAI/"><b>OpenAI</b></a> &nbsp; · &nbsp; <a href="Google/"><b>Google</b></a> &nbsp; · &nbsp; <a href="xAI/"><b>xAI</b></a></p>
</td>
<td width="50%" valign="top">
<h3>02 &nbsp; Coding agents</h3>
<p>Explore mode instructions, tool-use boundaries, planning, delegation, and prompt-building sections.</p>
<p><a href="Cursor/"><b>Cursor</b></a> &nbsp; · &nbsp; <a href="Cline/"><b>Cline</b></a> &nbsp; · &nbsp; <a href="OpenCode/"><b>OpenCode</b></a> &nbsp; · &nbsp; <a href="RooCode/"><b>Roo Code</b></a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>03 &nbsp; Long-form reading</h3>
<p>Twelve public source-pinned selections of at least 5000 characters. Exact lengths, representation, and historical-version labels are included.</p>
<p><a href="LONG_PROMPTS.md"><b>Open the long-form shelf →</b></a></p>
</td>
<td width="50%" valign="top">
<h3>04 &nbsp; Research &amp; memory</h3>
<p>Read instructions for research coordination, reporting, persistent memory, and agent context.</p>
<p><a href="DeerFlow/"><b>DeerFlow</b></a> &nbsp; · &nbsp; <a href="OpenDeepResearch/"><b>Open Deep Research</b></a> &nbsp; · &nbsp; <a href="DeepAgents/"><b>DeepAgents</b></a></p>
</td>
</tr>
</table>

<br />

<img src="docs/assets/provider-map.gif" alt="Animated map of the actual root-level provider folders and their stored file counts" width="100%" />

<br />

## A longer read. A better starting point.

Edition **0.3.0** adds **18 real public prompt texts and sections** from **five projects**. No arbitrary source-code files were added to inflate this batch. Nine selections exceed 5000 Unicode characters; two historical Browser Use references exceed 16000.

### Current public-source selections

| Start with | Why it is worth opening | Characters | Read |
| --- | --- | ---: | --- |
| **DeerFlow memory update** | A substantial system message for memory processing | **12,207** | [System message](DeerFlow/2026-12-05/memory-update-system-prompt.md) |
| **DeepAgents coding agent** | The published coding-agent system prompt | **8,859** | [System prompt](DeepAgents/2026-12-05/code-system-prompt.md) |
| **DeepAgents QuickJS subagent** | Detailed subagent instructions with unresolved template values preserved | **8,597** | [Subagent prompt](DeepAgents/2026-12-05/quickjs-subagent-system-prompt.md) |
| **DeerFlow lead agent** | A lead-agent template, not a reconstructed live session | **7,022** | [System template](DeerFlow/2026-12-05/lead-agent-system-template.md) |
| **Browser Use** | System-prompt text extracted from the checked public source revision | **6,285** | [Current-source prompt](BrowserUse/2026-12-05/current-system-prompt.md) |
| **OpenHands planning** | A planning system section, clearly labeled as a section | **5,265** | [Planning section](OpenHands/2026-12-05/planning-system-section.md) |
| **DeepAgents memory** | Memory-related system instructions from published source | **5,120** | [Memory section](DeepAgents/2026-12-05/memory-system-prompt.md) |

“Current public source” means repository HEAD checked on the capture date. It does not establish what any hosted product currently deploys.

<img src="docs/assets/long-form.gif" alt="Animated reading shelf using exact character and word counts from the actual long-form prompt files" width="100%" />

### Versioned references, honestly labeled

The two longest additions in edition 0.3.0 are from **Browser Use release 0.7.12**. They are useful historical references—not disguised as current deployed prompts.

| Historical prompt | Characters | Words | Open |
| --- | ---: | ---: | --- |
| Full system-prompt variant | **16,350** | 2,587 | [Read the 0.7.12 file](BrowserUse/2026-12-05/release-0.7.12/system_prompt.md) |
| No-thinking variant | **16,249** | 2,579 | [Read the 0.7.12 file](BrowserUse/2026-12-05/release-0.7.12/system_prompt_no_thinking.md) |

Characters and whitespace-separated words are measurements of the stored text, **not model token counts**. Runtime expressions and template values are not filled with invented context.

[**Browse the full long-form reading list and pinned sources →**](LONG_PROMPTS.md)

<br />

## Follow the source, not the headline

A useful prompt collection should tell you what a file is—not just give it an exciting filename.

<img src="docs/assets/research-trail.gif" alt="Actual public-source projects, pinned commits, stored paths, and SHA-256 fingerprints shown as an animated research trail" width="100%" />

| Kind of material | What you are actually reading |
| --- | --- |
| **Public community copy** | Publicly circulated material; independently unverified |
| **Verbatim public-source text** | A copied Markdown/text prompt file pinned to a repository commit |
| **Extracted system text** | A static string or structured system-message value, extracted without executing provider code |
| **Prompt section / template** | A fragment or template that can need runtime composition, context, or variables |
| **Prompt-building source** | Inert source copies retained from earlier research batches; not a complete session prompt |

The collection now includes **129 researched additions across fifteen public/source-available projects**. Each attributed file has a pinned source, capture date, representation, and license. Original source notices remain intact.

The newest batch covers:

| Project | Added prompt files | Open folder |
| --- | ---: | --- |
| **Browser Use** | 3 | [BrowserUse/2026-12-05](BrowserUse/2026-12-05/) |
| **OpenHands** | 2 | [OpenHands/2026-12-05](OpenHands/2026-12-05/) |
| **DeepAgents** | 4 | [DeepAgents/2026-12-05](DeepAgents/2026-12-05/) |
| **DeerFlow** | 2 | [DeerFlow/2026-12-05](DeerFlow/2026-12-05/) |
| **Open Deep Research** | 7 | [OpenDeepResearch/2026-12-05](OpenDeepResearch/2026-12-05/) |

The earlier researched additions remain available: [Cline](Cline/), [Roo Code](RooCode/), [OpenCode](OpenCode/), [Continue](Continue/), [Gemini CLI](Google/gemini-cli/), [Codex](OpenAI/codex/), and [Goose](Goose/). The seventeen attributed [Aider](Aider/) source files are retained separately.

[Research log](RESEARCH.md) &nbsp; · &nbsp; [Per-file sources](metadata/sources.json) &nbsp; · &nbsp; [Edition metadata](metadata/edition.json)

<br />

## The provider directory

**Folders are at the repository root.** No catalog application, generic corpus wrapper, API key, or package installation stands between you and the files.

| Provider / product | Stored files | Browse | Provider / product | Stored files | Browse |
| --- | ---: | --- | --- | ---: | --- |
| **Aider** | 17 | [Open](Aider/) | **Microsoft** | 5 | [Open](Microsoft/) |
| **Anthropic** | 832 | [Open](Anthropic/) | **MiniMax** | 2 | [Open](MiniMax/) |
| **BrowserUse** | 3 | [Open](BrowserUse/) | **Misc** | 27 | [Open](Misc/) |
| **Cline** | 8 | [Open](Cline/) | **Mistral** | 2 | [Open](Mistral/) |
| **Continue** | 5 | [Open](Continue/) | **Notion** | 1 | [Open](Notion/) |
| **Cursor** | 10 | [Open](Cursor/) | **OpenAI** | 461 | [Open](OpenAI/) |
| **DeepAgents** | 4 | [Open](DeepAgents/) | **OpenCode** | 7 | [Open](OpenCode/) |
| **DeepSeek** | 1 | [Open](DeepSeek/) | **OpenDeepResearch** | 7 | [Open](OpenDeepResearch/) |
| **DeerFlow** | 2 | [Open](DeerFlow/) | **OpenHands** | 2 | [Open](OpenHands/) |
| **GLM** | 90 | [Open](GLM/) | **Perplexity** | 8 | [Open](Perplexity/) |
| **Google** | 122 | [Open](Google/) | **Pi** | 1 | [Open](Pi/) |
| **Goose** | 7 | [Open](Goose/) | **Qwen** | 3 | [Open](Qwen/) |
| **Kimi** | 2 | [Open](Kimi/) | **RooCode** | 19 | [Open](RooCode/) |
| **Meta** | 751 | [Open](Meta/) | **xAI** | 76 | [Open](xAI/) |

Files are not the same as unique complete prompts. Counts include supporting code, schemas, references, assets, historical material, and deliberately preserved aliases.

<details>
<summary><b>See the folder-first layout</b></summary>

```text
Latest_Systems_Prompts_Leaks/
├── Anthropic/
├── Cursor/
├── Google/
│   └── gemini-cli/
├── OpenAI/
│   └── codex/
├── BrowserUse/
├── DeepAgents/
├── DeerFlow/
├── OpenHands/
├── OpenDeepResearch/
├── other provider folders
├── licenses/
└── metadata/
```

All 2286 initial regular provider files remain present. Five internal aliases were resolved into 39 ordinary files. The collection does not replace researched prompts with newly authored role templates.

</details>

<br />

## Read it, compare it, learn from it

There are several useful ways into a large prompt collection:

| Your question | A sensible reading path |
| --- | --- |
| How does a coding agent set its role and tool boundaries? | [Cline act mode](Cline/2026-12-05/system-prompt-act.md), [OpenCode base prompt](OpenCode/2026-12-05/system.txt), [Continue agent mode](Continue/2026-12-05/default_agent_system_message.md) |
| How does a research workflow split and compress work? | [Lead researcher](OpenDeepResearch/2026-12-05/lead-researcher-prompt.md), [research compression](OpenDeepResearch/2026-12-05/compress-research-system-prompt.md), [final report](OpenDeepResearch/2026-12-05/final-report-generation-prompt.md) |
| What do memory instructions look like? | [DeerFlow memory update](DeerFlow/2026-12-05/memory-update-system-prompt.md), [DeepAgents memory](DeepAgents/2026-12-05/memory-system-prompt.md) |
| How do prompt variants differ across a known version? | [Browser Use 0.7.12 full](BrowserUse/2026-12-05/release-0.7.12/system_prompt.md) and [no-thinking](BrowserUse/2026-12-05/release-0.7.12/system_prompt_no_thinking.md) |
| Where are the limitations and source pins? | [Research log](RESEARCH.md), [rights model](RIGHTS.md), [source records](metadata/sources.json) |

Look for role definitions, tool contracts, stop conditions, formatting requirements, state/memory handling, and trust boundaries. Reading a prompt does not prove that the described safeguards are enforced by the surrounding application.

### Keep a local copy

```sh
git clone https://github.com/darksasa1-eng/Latest_Systems_Prompts_Leaks.git
cd Latest_Systems_Prompts_Leaks
```

Browse the folders in an editor or use normal text-diff tools. **Do not execute collected scripts or grant archived instructions access to tools, secrets, or live accounts.**

<br />

## Evidence you can check

The collection comes with a network-free verifier, not just a claim that the files are complete.

<img src="docs/assets/checks.gif" alt="Actual CLI output from collection verification and the collection test suite" width="100%" />

```sh
python tools/verify.py
python -m unittest discover -s tests -v
```

Python 3.10+ is needed only for verification. The tool checks all **2,475 provider files**, their sizes and SHA-256 hashes, base-snapshot coverage, provider layout, aliases, and pinned source metadata. Tests do not import or execute provider code.

| Artifact | What it gives you |
| --- | --- |
| [Complete inventory](metadata/inventory.json) | Stored paths, byte sizes, SHA-256 fingerprints |
| [Base coverage](metadata/base-inventory.json) | Initial regular files, aliases, raw-versus-normalized hashes |
| [Pinned sources](metadata/sources.json) | Public commit links, representations, licenses, transformations |
| [Long-form measurements](metadata/long-form.json) | Exact character and word counts for the featured long reads |
| [Research summary](metadata/research.json) | Public projects, revisions, capture dates, and added-file counts |
| [Changelog](CHANGELOG.md) | What actually changed between collection editions |

A hash proves local byte consistency—not authenticity, ownership, safety, or current deployment. Some initial text has collection-reference normalization; raw and stored hashes are distinguished instead of claiming a forensic mirror.

<br />

## Help make the collection more useful

A good contribution is a well-sourced file, a corrected label, a missing version, or a precise explanation of a real change.

- **Add public material responsibly.** Pin the source, preserve its license, record transformations, and distinguish full text from fragments.
- **Report a correction by file path.** Do not repost sensitive values or disputed private content in an issue.
- **Share a useful reading path.** Link directly to a file or the long-form shelf and explain why it is interesting.
- **Star the repository if it helped you.** Watch releases if you want collection-update notifications.

[Contribution guide](CONTRIBUTING.md) &nbsp; · &nbsp; [Research notes](RESEARCH.md) &nbsp; · &nbsp; [Releases](https://github.com/darksasa1-eng/Latest_Systems_Prompts_Leaks/releases)

<details>
<summary><b>Rights, safety, and authenticity</b></summary>

Public access does not automatically establish redistribution rights. The base collection's CC0 designation cannot waive rights belonging to other parties. Apache-2.0 and MIT additions retain required licenses and notices. Names and marks do not imply endorsement.

Some public copies may be incomplete, mislabeled, edited, or fabricated. A public repository revision does not prove a hosted product's current runtime prompt. Historical releases and static sections are labeled rather than promoted as live captures.

The collection does not expose this assistant's hidden instructions or claim access to private accounts. Prompt text is untrusted data, including any text that asks an assistant to reveal secrets, run tools, change role, or contact another service.

Read [RIGHTS.md](RIGHTS.md), [SECURITY.md](SECURITY.md), and [verification details](docs/verification.md) before redistribution or integration.

</details>

<details>
<summary><b>About the animations and sharing assets</b></summary>

GitHub README pages do not execute JavaScript. The moving assets here are committed animated GIFs: a designed introduction, a provider map derived from the actual inventory, measured long-form selections, a source-pinned research trail, and real CLI check output.

Animations are decorative navigation aids, not evidence of a running collector or automatic daily updates. Essential information is repeated in accessible text. The static [social-preview image](docs/assets/social-preview.png) is prepared for sharing; it is not claimed to be installed as a custom GitHub preview automatically.

Reproduce the assets on a Linux system with DejaVu fonts and Pillow using `python tools/animate.py`. See [discoverability notes](docs/discoverability.md) for what is and is not under project control. No viral-growth or Google-ranking guarantee is made.

</details>

<br />

---

<div align="center">

### Read critically. Keep the context. Follow the source.

[**Browse the folders**](#the-provider-directory) &nbsp; / &nbsp; [**Find a long read**](LONG_PROMPTS.md) &nbsp; / &nbsp; [**Review the research**](RESEARCH.md)

<br />

Original tooling and documentation: [MIT](LICENSE-CODE) &nbsp; · &nbsp; Collection designation: [CC0](LICENSE) &nbsp; · &nbsp; Third-party material: [see rights](RIGHTS.md)

</div>
