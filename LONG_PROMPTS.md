# Long-form system prompts and agent instructions

A focused reading list from the 0.3.0 research batch. Every file below contains at least **5000 Unicode characters**. Counts describe stored text, not model tokens. Original formatting is retained; placeholders are not filled with invented runtime data.

## Current public-source snapshots

| Prompt / section | Characters | Words | Read |
| --- | ---: | ---: | --- |
| DeerFlow · memory-update system message | 12,207 | 1,522 | [Prompt](DeerFlow/2026-12-05/memory-update-system-prompt.md) · [Pinned source](https://github.com/bytedance/deer-flow/blob/27693b167dd2287a6c6450f0d1bfdc660dac2623/backend/packages/harness/deerflow/agents/memory/backends/deermem/deermem/core/prompts/memory_update.chat.yaml) |
| DeepAgents · coding-agent system prompt | 8,859 | 1,356 | [Prompt](DeepAgents/2026-12-05/code-system-prompt.md) · [Pinned source](https://github.com/langchain-ai/deepagents/blob/7053b25f9e6caa3665de8b0b1b8d5f75b5da59ef/libs/code/deepagents_code/system_prompt.md) |
| DeepAgents · QuickJS subagent instructions | 8,597 | 1,293 | [Prompt](DeepAgents/2026-12-05/quickjs-subagent-system-prompt.md) · [Pinned source](https://github.com/langchain-ai/deepagents/blob/7053b25f9e6caa3665de8b0b1b8d5f75b5da59ef/libs/partners/quickjs/langchain_quickjs/_prompt.py) |
| DeerFlow · lead-agent system template | 7,022 | 973 | [Prompt](DeerFlow/2026-12-05/lead-agent-system-template.md) · [Pinned source](https://github.com/bytedance/deer-flow/blob/27693b167dd2287a6c6450f0d1bfdc660dac2623/backend/packages/harness/deerflow/agents/lead_agent/prompt.py) |
| Browser Use · current-source system prompt | 6,285 | 857 | [Prompt](BrowserUse/2026-12-05/current-system-prompt.md) · [Pinned source](https://github.com/browser-use/browser-use/blob/f109c3840bbbc707277928d5ffc0b3d3626f261b/browser_use/agent/prompt.py) |
| OpenHands · planning system section | 5,265 | 768 | [Prompt](OpenHands/2026-12-05/planning-system-section.md) · [Pinned source](https://github.com/OpenHands/software-agent-sdk/blob/c3ee97ff651e1ed9876ba535777f817d7e2e410e/openhands-sdk/openhands/sdk/context/prompts/sections/planning.py) |
| DeepAgents · memory-system section | 5,120 | 799 | [Prompt](DeepAgents/2026-12-05/memory-system-prompt.md) · [Pinned source](https://github.com/langchain-ai/deepagents/blob/7053b25f9e6caa3665de8b0b1b8d5f75b5da59ef/libs/deepagents/deepagents/middleware/memory.py) |

“Current” here means the public repository HEAD checked on 2026-12-05, not a guarantee of the latest deployed service prompt. Some files are system sections/templates rather than a complete session prompt. Runtime values and includes can remain unresolved.

## Versioned long-form references

These are intentionally **historical release snapshots**, not advertised as current deployed instructions.

| Prompt | Release | Characters | Words | Read |
| --- | --- | ---: | ---: | --- |
| Browser Use · full prompt | `0.7.12` | 16,350 | 2,587 | [Prompt](BrowserUse/2026-12-05/release-0.7.12/system_prompt.md) · [Pinned source](https://github.com/browser-use/browser-use/blob/da254a10874d5ae05d104632d8cc090b71ce599d/browser_use/agent/system_prompt.md) |
| Browser Use · no-thinking variant | `0.7.12` | 16,249 | 2,579 | [Prompt](BrowserUse/2026-12-05/release-0.7.12/system_prompt_no_thinking.md) · [Pinned source](https://github.com/browser-use/browser-use/blob/da254a10874d5ae05d104632d8cc090b71ce599d/browser_use/agent/system_prompt_no_thinking.md) |

## Additional research workflows

The same batch adds the real published Open Deep Research workflow prompts, including [research-system instructions](OpenDeepResearch/2026-12-05/research-system-prompt.md), [lead-researcher coordination](OpenDeepResearch/2026-12-05/lead-researcher-prompt.md), [research compression](OpenDeepResearch/2026-12-05/compress-research-system-prompt.md), and [final-report generation](OpenDeepResearch/2026-12-05/final-report-generation-prompt.md). These are useful multi-step instructions, but are below the 5000-character threshold and are not counted as long-form entries.

## Provenance and limits

All eighteen new files are public prompt texts or extracted prompt sections—not arbitrary source-code copies added to inflate the count. Five public projects and six source revisions were checked. Python strings were extracted statically and the YAML system message was read with a safe data parser; provider modules were never imported or executed.

All new source projects in this batch use MIT licensing. Required license/copyright notices are preserved under licenses/. One additional candidate project used a more restrictive source-available license and was not imported. Public-source text is not proof of current product behavior, access to private accounts, or a guarantee that a prompt is genuine in every deployment.

See [RESEARCH.md](RESEARCH.md), [metadata/sources.json](metadata/sources.json), and [metadata/long-form.json](metadata/long-form.json) for pinned commits, source symbols, capture dates, representation, transformations, and exact lengths.

## Edition 0.4.0: additional public long reads

| Provider | File | Characters | Representation |
| --- | --- | ---: | --- |
| Anthropic | [Research lead](Anthropic/Public-Source/2026-12-05/research-lead-agent.md) | 23,080 | Verbatim official cookbook agent prompt |
| Anthropic | [Research subagent](Anthropic/Public-Source/2026-12-05/research-subagent.md) | 9,101 | Verbatim official cookbook agent prompt |
| Anthropic | [Coding session](Anthropic/Public-Source/2026-12-05/autonomous-coding-session.md) | 5,571 | Verbatim official quickstart session instructions, not a universal system prompt |

The public long-form shelf now has twelve records. Four additional **community-authored**, not vendor-official, custom system prompts each exceed 11,000 characters; these are counted separately and linked in [the focused Meta/Anthropic guide](docs/meta-anthropic.md). No model performance has been measured. The public Meta classifier templates are 3,809 and 4,329 characters, below this shelf's threshold.
