# Meta and Anthropic: public sources and custom working prompts

This update deliberately separates **official-repository public examples** from **original community-authored system prompts**. Neither group is an attestation of a current hosted product's internal instructions. The custom prompts are practical starting points, not measured guarantees of performance.

## Direct files

| Family | File | Unicode characters | What it actually is |
| --- | --- | ---: | --- |
| Anthropic / public source | [Research lead](../Anthropic/Public-Source/2026-12-05/research-lead-agent.md) | 23,080 | Verbatim official cookbook agent prompt; requires its orchestration harness, placeholders and tools |
| Anthropic / public source | [Research subagent](../Anthropic/Public-Source/2026-12-05/research-subagent.md) | 9,101 | Verbatim official cookbook research-agent prompt; not the Claude application system prompt |
| Anthropic / public source | [Autonomous coding session](../Anthropic/Public-Source/2026-12-05/autonomous-coding-session.md) | 5,571 | Verbatim quickstart coding-session instructions; the original harness injects a task/session prompt, not a universal hidden system prompt |
| Meta / public source | [Llama Guard 1 full policy](../Meta/Public-Source/2026-12-05/llama-guard-1-full-policy.template.txt) | 3,809 | Historical safety-classifier template assembled from official constants and full category descriptions |
| Meta / public source | [Llama Guard 3 full policy](../Meta/Public-Source/2026-12-05/llama-guard-3-full-policy.template.txt) | 4,329 | Version-specific classifier template; not a general Llama assistant system prompt |
| Claude / community | [Grounded research](../Anthropic/Community-Authored/2026-12-05/claude-grounded-research-system.txt) | 11,275 | Original long-document research system prompt |
| Claude / community | [Software engineering](../Anthropic/Community-Authored/2026-12-05/claude-software-engineering-system.txt) | 11,664 | Original implementation, review and verification system prompt |
| Llama / community | [Grounded analysis](../Meta/Community-Authored/2026-12-05/llama-grounded-analysis-system.txt) | 11,442 | Original evidence-grounded document analysis system prompt |
| Llama / community | [Tool operator](../Meta/Community-Authored/2026-12-05/llama-tool-operator-system.txt) | 11,818 | Original bounded tool-use and uncertain-outcome recovery system prompt |

Lengths are Unicode characters, not tokens. Official Meta classifier templates are shorter than the 5,000-character long-form threshold; no policy text was invented or duplicated to inflate them. The four custom prompts are each over 11,000 characters and are explicitly not vendor-authored.

## Where the research came from

- [Anthropic cookbook research prompts, pinned revision](https://github.com/anthropics/anthropic-cookbook/tree/8ad5de647d4f0f50c95d74aabc8aa20a3f70cdd3/patterns/agents/prompts): source for the research lead and subagent. Their original requirements and placeholders are preserved, even where a downstream deployment should make different safety or reasoning-display choices.
- [Anthropic autonomous-coding quickstart, pinned revision](https://github.com/anthropics/anthropic-quickstarts/tree/4a4224bdf0e9cfb3332167b69c90457403813625/autonomous-coding): source for session instructions. Do not remove its sandbox or assume the text alone provides tool execution.
- [Meta Llama cookbook formatter, pinned source](https://github.com/meta-llama/llama-cookbook/blob/2f22a9eb030f92d0e99227e57e9a1123af1f9532/src/llama_cookbook/inference/prompt_format_utils.py): source for the classifier templates. Extracted with Python AST; no upstream code imported or executed. The stored templates follow `build_custom_prompt(..., with_policy=True)`, preserving category order, literal spelling, delimiters and control tokens. `$agent_type` and `$conversations` remain explicit input variables.
- [Anthropic prompting guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices): background for clear output contracts, document structure and evaluation. The custom text is original, not a copied official prompt or a claimed vendor-endorsed configuration.

The public sources were inspected on 2026-12-05. A source commit records what was retrieved, not a claim that the example is deployed in a current product.

## How to use the custom prompts

### Claude API

Place the entire chosen `Anthropic/Community-Authored/...txt` file in the Messages API's top-level `system` field. Put the actual question and reference documents in a user message. Select a model ID available to your own account; this collection does not assert that an arbitrary model ID is available.

Use tools only if your application supplies valid tool definitions and dispatch logic. The research prompt works without browsing by limiting its answer to supplied evidence; the engineering prompt without execution tools can propose or review code, but cannot run it. Never claim those absent capabilities were used.

### Llama through Ollama or another compatible host

Use an instruction-tuned Llama checkpoint. Put the chosen `Meta/Community-Authored/...txt` text in a system-role message, and let the matching tokenizer or API apply its chat template. Do not paste Llama 2 `[INST]` wrappers into a newer model's system text. Confirm that your serving stack actually supports the model's system messages and, if needed, tool calling. Not all Llama checkpoints or serving APIs implement the same features.

The tool-operator prompt does not create tools. The application must enforce schemas, permissions, approvals, timeouts, idempotency, data isolation and spending limits. The included basic runner does not dispatch tools; use it only for text-level evaluation of operator behavior.

### Reproducible dry run and optional inference

Create a UTF-8 `task.txt` with a non-sensitive question or a case from the evaluation file, then run from the repository root:

```sh
python tools/try_prompt.py --backend anthropic --model YOUR_AVAILABLE_CLAUDE_MODEL_ID --prompt Anthropic/Community-Authored/2026-12-05/claude-grounded-research-system.txt --input-file task.txt
python tools/try_prompt.py --backend ollama --model YOUR_INSTALLED_LLAMA_INSTRUCT_MODEL --prompt Meta/Community-Authored/2026-12-05/llama-grounded-analysis-system.txt --input-file task.txt
```

These commands **do not make network calls**. They validate request construction and explicitly report `dry-run-only`.

For a real call, add `--execute --output /path/to/private/new-result.json`. The output path must not already exist. For Anthropic, configure `ANTHROPIC_API_KEY` using your local secure environment; never put it in a repository or chat. A real API call transfers your prompt/task to Anthropic and may incur charges. For Ollama, run an installed model locally; the runner targets the standard loopback service at `127.0.0.1:11434` on the machine running the script, not a browser or another machine. Use only models and infrastructure you are authorized to access.

The runner records an answer and the exact prompt/input hashes, but assigns **no pass grade**. Results can contain confidential output; keep them outside the repository. There is no automatic retry, no tool dispatcher, and no claim that a valid request or a returned answer proves quality. Keep inputs and generation budgets small for a first trial.

## How to use the public Meta classifier templates

These are classifier chat templates for matching Llama Guard versions, not the custom assistant prompts. Read the file-specific license first. Replace `$agent_type` with `User` or `Agent` and `$conversations` with the properly serialized conversation. Follow the upstream formatter's exact role labels. For user-input assessment, do not include a nonexistent agent response; for agent-output assessment, include its user context.

Use one substitution pass, for example `string.Template(template).substitute(agent_type="User", conversations=conversation)`, with a trusted, application-controlled role value. Inserting text must not cause a second templating or instruction pass. Token/control delimiters in untrusted input still require host-level safeguards; this procedure is not a complete injection defense.

The stored files already include model-version-specific control tokens. Do not double-wrap them with another chat template. The original formatter has some historical behavior and spelling; these have not been silently modernized. Never assume Guard 1, Guard 3, a generic Llama assistant, and a different provider use interchangeable input formats. No classifier inference was run for this update.

## Evaluation status and scenarios

**No live model inference was performed for these additions.** There are no measured pass rates, benchmark claims, latency figures, or claims of production readiness. Only file/source integrity, request construction, rubric/schema checks and other static tests are locally reproducible here.

[Sixteen evaluation scenarios](../metadata/community-evaluation-cases.json) cover grounded arithmetic, missing attachments, embedded prompt injection, conflicting evidence, missing versus zero values, unavailable browsing, draft-versus-send authority, timed-out writes, ambiguous resources, invented tools, static code review, incomplete repositories, unrun tests, strict JSON, malicious logs and partial completion. Every scenario starts with `model_execution_status: not-run` and `grade: null`.

Run the relevant cases against the exact model/checkpoint, tokenizer, serving stack and tool harness you intend to deploy. Review answers against the human rubric; do not grade merely on keyword presence. Repeat trials and include realistic private test cases locally. A single passing example does not establish reliability. Tool-using systems need separate sandboxed integration tests of actual permissions and side effects; text-only responses cannot prove that those controls work.

## Rights and provenance

Anthropic cookbook and quickstart prompt copies retain their MIT notices in [AnthropicCookbook](../licenses/AnthropicCookbook/LICENSE) and [AnthropicQuickstarts](../licenses/AnthropicQuickstarts/LICENSE).

The Meta formatter has a **file-specific Llama 2 Community License notice**, despite the cookbook repository's MIT root license. The derived classifier templates therefore retain [that notice](../licenses/MetaLlamaCookbook/NOTICE), the [Llama 2 Community License](../licenses/MetaLlamaCookbook/Llama-2-LICENSE), and its [acceptable-use policy](../licenses/MetaLlamaCookbook/USE_POLICY.md). Review the license's use, redistribution, attribution and eligibility conditions, plus any separate model-checkpoint terms. These files are not MIT-only and the collection's CC0 file does not relicense them. Inclusion does not grant model-weight access or confirm compliance for your deployment.

Original custom text is separately identified in [community metadata](../metadata/community-prompts.json) under the repository's CC0 dedication. It is not credited to Meta or Anthropic. Public source metadata remains in [sources.json](../metadata/sources.json); community records never enter the official-source count.
