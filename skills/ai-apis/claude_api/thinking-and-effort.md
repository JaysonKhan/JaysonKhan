# Thinking, effort, preserved thinking, task budgets, fast mode

> As of 2026-11-17 (Fable 5.2 added to thinking/effort/preserved-thinking rules). Source: platform.claude.com/docs (EN).

Two separate controls:
- `thinking` decides **whether and how** Claude reasons in `thinking` blocks before and between tool calls.
- `output_config.effort` decides **how much work** goes into the whole response: thinking, text, and tool calls.
  It applies even when thinking is off.

Thinking tokens are **billed as output**, count toward `max_tokens`, and are billed in full even when the text is
hidden (`display: "omitted"`) or summarized.

---

## 1. Thinking config per model (what each `thinking.type` does)

`400` = request rejected. "≤high" = accepted at effort `low`/`medium`/`high`, 400 at `xhigh`/`max`.

| Model | No `thinking` field | `adaptive` | `enabled` + `budget_tokens` | `between_tools` | `disabled` |
|---|---|---|---|---|---|
| Opus 5.5 | adaptive (always on) | adaptive | 400 | 400 | 400 |
| **Sonnet 5.5** | adaptive (on) | adaptive | 400 | up-front thinking off, ≤high | **400** |
| Haiku 5.5 | adaptive (on) | adaptive | 400 | 400 | off, ≤high |
| Fable 5.2 / Mythos 5.2 / Fable 5.1 / Mythos 5.1 / Fable 5 / Mythos 5 | adaptive (always on) | adaptive | 400 | 400 | 400 |
| Opus 5 | adaptive (on) | adaptive | 400 | 400 | off, ≤high |
| Sonnet 5 | adaptive (on) | adaptive | 400 | 400 | off |
| Opus 4.8 / 4.7 | **off** | adaptive | 400 | 400 | off |
| Mythos Preview | adaptive (always on) | adaptive | extended | 400 | 400 |
| Opus 4.6 / **Sonnet 4.6** | **off** | adaptive | extended (**deprecated**, still works) | 400 | off |
| Opus 4.5 / Sonnet 4.5 / Haiku 4.5 | off | **400** | extended (only mode) | 400 | off |

Key points:
- Extended thinking (`type: "enabled"`, `budget_tokens`) is deprecated on 4.6 and **rejected on 4.7 and later**.
  The 400 error starts with `"thinking.type.enabled" is not supported`. Move to `adaptive` and use `effort`.
- Only **Sonnet 5.5** accepts `between_tools`. It is its lowest setting: no up-front thinking, but progress updates
  between tool calls still appear. It takes **no other field**: `display`, `budget_tokens` or `block_binding`
  sent with it give a 400.
- On Opus 5, `disabled` can make the model write tool calls as plain text or leak `<thinking>` or other XML tags
  into the text. The docs say to keep thinking on and lower effort instead.
- On Haiku 5.5 with thinking off, the model may skip a tool call it needs when JSON output is also requested.
- To check support in code, read `capabilities.thinking.types.disabled.supported` from the Models API.
- Turn display off, not thinking: to hide reasoning on always-on models, use `display: "omitted"`.

Minimal request (5.x models think without any config; this only turns the summary text on):
```python
client.messages.create(model="claude-opus-5-5", max_tokens=16000,
    thinking={"type": "adaptive", "display": "summarized"},
    messages=[{"role": "user", "content": "..."}])
```

### `thinking.display`
| Value | Effect | Default on |
|---|---|---|
| `"summarized"` | `thinking` holds a **summary** of the reasoning, written by a different model. No setting returns the raw chain of thought. | Opus 4.6, Sonnet 4.6, and earlier |
| `"omitted"` | `thinking: ""`; only `signature` (the encrypted full reasoning) is populated. Text starts streaming sooner. **Cost is unchanged.** | All 5.x, Fable/Mythos, Opus 4.8/4.7, Mythos Preview, Haiku 5.5 |
| `"updates"` (beta) | Reasoning blocks are empty; only **progress-update** blocks carry text. Needs header `thinking-display-updates-2026-08-18`; without it you get a 400 (unknown value). | — |

- `display` is invalid with `disabled` and with `between_tools`.
- You may switch `display` between turns. The `signature` is identical whatever `display` is.
- Text written into the `thinking` field of a round-tripped omitted block is ignored, not rejected.

### Progress updates
On Fable 5.1, Mythos 5.1, Opus 5.5, Sonnet 5.5 and Fable 5, the model can write at most one short status note
before each `tool_use` or `server_tool_use` block.
- Each note is its own `thinking` block with its own signature. It is billed at its full length, not the summary
  length.
- Under `display: "updates"`, a thinking block with non-empty text is a progress update; render those only.
- If a turn is cut off (`max_tokens`, `model_context_window_exceeded` or `stop_sequence`) near a tool call, the last
  block can be a placeholder update with the text `This part of the response was interrupted before it finished.`
- The models write fewer progress updates at higher effort and in long tool chains.

### Streaming
- Thinking text arrives as `thinking_delta` events, then one `signature_delta` just before `content_block_stop`.
- With `"omitted"`, you get one empty `thinking_delta` and then the signature.
- Delivery can be "chunky" (batched); this is expected.
- Rebuild the message with `stream.get_final_message()`; don't concatenate deltas by hand.
- `usage.output_tokens_details.thinking_tokens` appears only on the final `message_delta`.

### Redacted thinking
- `{"type": "redacted_thinking", "data": "..."}` is safety-redacted reasoning, stored encrypted.
- Pass it back unchanged. Filtering blocks on `type == "thinking"` alone silently drops it and leads to a 400.

### Reasoning in the answer text = refusal risk
On Fable 5.1, Opus 5.5, Opus 5, Sonnet 5.5 and Fable 5, a prompt that asks the model to write its internal
reasoning into the response can be refused with `stop_details.category: "reasoning_extraction"`. Read the
`thinking` blocks instead. Details are in `stop-reasons-and-refusals.md`.

---

## 2. Effort (`output_config.effort`)

GA, no header needed. Supported on Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Mythos Preview, Opus 5.5, Opus 5,
Opus 4.8, 4.7, 4.6, Opus 4.5 (`claude-opus-4-5-20251101`), Sonnet 5.5, Sonnet 5, Sonnet 4.6 and Haiku 5.5.
**Not supported on Haiku 4.5 or Sonnet 4.5.**

| Level | Behaviour | Where available |
|---|---|---|
| `max` | No limit on spend; deepest reasoning | All models above except Opus 4.5 |
| `xhigh` | Long-horizon agentic or coding work (over 30 minutes) | Fable/Mythos 5.x, Opus 5.5, Opus 5, Opus 4.8, 4.7, Sonnet 5.5, Sonnet 5, Haiku 5.5. **Not** on Opus 4.6, Sonnet 4.6 or Mythos Preview |
| `high` | Thinks on most requests that benefit from it | **Default on every model except Opus 5.5 and Haiku 5.5** |
| `medium` | Moderate thinking; may skip it on simple queries | **Default on Opus 5.5 and Haiku 5.5** |
| `low` | Minimal thinking; terse, fewer tool calls | All |

- Effort is a soft signal, not a budget. `max_tokens` is the only hard cap; each request in a tool loop has its own.
- Setting effort to the model's default is identical to omitting it, and it does not break the cache.
- Never write `effort: "adaptive"`. `adaptive` is a thinking mode, not an effort level.
- In a tool loop, follow-up requests that only process tool results can skip thinking even at `xhigh` or `max`.
  Thinking per request also falls as a conversation gets longer.
- At `xhigh`/`max`, set `max_tokens` to 64k or more. For agentic coding on Sonnet 5.5, use 128k and stream.
- The SDK requires streaming when `max_tokens` is over 21,333.
- If you get `stop_reason: "max_tokens"`, either raise `max_tokens` (the answers needed the reasoning) or lower
  effort (they were over-thought).
- On extended-thinking models, `budget_tokens` sets depth and effort does nothing. The exception is Opus 4.5, where
  both apply.

Per-model guidance (short):
- **Sonnet 5.5:** levels are recalibrated against Sonnet 5, so run a fresh sweep. Start at `high`, but use `medium`
  for well-specified agentic or tool work and `medium`/`low` for chat. Prompts like "think less" do not reliably
  reduce thinking; lower effort instead.
- **Sonnet 4.6:** the default is `high`. The docs recommend setting it explicitly: `medium` as the general default,
  `low` for chat or high volume.
- **Opus 5.5:** the default is `medium`, one level lower than Opus 5's `high`. Thinking can't be disabled, so
  effort is the only cost lever.
- **Opus 5:** changing effort does not reliably shorten visible responses; prompt for length instead.
- **Opus 4.7/4.8:** start at `xhigh` for coding and agentic work. They respect `low`/`medium` strictly, so raise
  effort rather than prompting around shallow reasoning.
- **Haiku 5.5:** start at `medium`. Telling it to "answer directly" doesn't stop thinking; lower effort.

### Changing effort mid-conversation
- **Top-level change on the next request:** works on every model but **restarts the prompt cache**. On Fable 5.1 it
  also steers less reliably, because the model stays consistent with its earlier replies.
- **Per-message effort (beta):**
  - Header: `mid-conversation-output-config-2026-07-01`.
  - Claude API and Google Cloud: Fable 5.2, Mythos 5.2, Fable 5.1, Mythos 5.1, Opus 5.5, Opus 5, Sonnet 5.5, Haiku 5.5
    (11-17 page `effort-per-message` lists Fable 5.2/Mythos 5.2/Fable 5.1/Mythos 5.1/Opus 5.5/Opus 5/Sonnet 5.5/Haiku 5.5,
    Bedrock and Claude Platform on AWS / Foundry included).
  - Bedrock: Fable 5.1, Mythos 5.1, Opus 5.5 only. On Bedrock InvokeModel, put the value in the `anthropic_beta` body
    array.
  - **The cache is kept.**
```python
client.beta.messages.create(model="claude-sonnet-5-5", max_tokens=4096,
    output_config={"effort": "high"},
    messages=[..., {"role": "assistant", "content": "..."},
              {"role": "system", "content": [], "output_config": {"effort": "low"}},   # effort-only message
              {"role": "user", "content": "..."}],
    betas=["mid-conversation-output-config-2026-07-01"])
```
  Rules:
  - An effort-only system message (empty `content`) may sit anywhere in `messages`, including first.
  - Placed directly after a user turn with new input, it applies to the reply to that turn. Anywhere else, it applies
    from the next user turn with new input. A user turn holding only `tool_result` blocks doesn't count, so a running
    tool loop keeps its current level. The level holds until another message changes it.
  - Errors:
    - Header missing: `messages.N.output_config: Extra inputs are not permitted`.
    - Model without the feature (for example Fable 5): `output_config.effort requires a model that supports per-turn
      effort; this model does not`.
    - Sonnet 5.5 with `between_tools`, or Haiku 5.5 with `disabled`: any per-message effort that differs from the
      level in effect returns a 400. Use adaptive thinking if effort must vary.

---

## 3. Thinking + prompt caching
- The thinking config and the **resolved effort** are rendered into the prompt. Any of these changes starts a new
  cache prefix:
  - switching between `adaptive`, `enabled` and `disabled`
  - changing `budget_tokens`
  - changing top-level effort
  - changing `task_budget`
  - switching `speed` between fast and standard

  Message-level breakpoints always miss after such a change; tool and system breakpoints may miss too. Keep these
  settings fixed for a conversation.
- A per-message effort change in a `role: "system"` message keeps the cached prefix.
- During tool loops, earlier thinking blocks are cached automatically along with the tool results (no `cache_control`
  needed). When read from cache they count as input tokens.
- A thinking block the API drops (see §5) changes the cached prefix from that block's position onward.
- Thinking-heavy tasks can outlast the 5-minute cache TTL; consider the 1-hour TTL.
- Extended thinking can't be combined with `max_tokens: 0` cache pre-warming, because `budget_tokens` must be less
  than `max_tokens`.

## 4. Thinking with tools, multi-turn, interleaving
- **One tool loop is one assistant turn**, and it runs in one thinking mode. If you toggle thinking mid-turn there is
  no error: the API silently disables thinking for that request and may strip blocks. Change the config between
  turns only.
- **Pass back thinking blocks** (including `redacted_thinking`) **complete, unmodified and in order** together with
  the `tool_use` block they accompanied.
  - This is **required within a tool turn**, recommended across turns, and optional outside tool use.
  - Editing a block gives a 400 that says thinking blocks cannot be modified.
- Which earlier blocks are kept is decided per model:
  - **Kept for all prior turns** (billed as input): Opus 4.5 and later, Sonnet 4.6 and later, Haiku 5.5, Fable/Mythos.
  - **Last turn only** (older blocks stripped automatically, no context or cost): older Opus/Sonnet models and Haiku
    4.5 and earlier.
  - Override with context editing `clear_thinking_20251015`.
- **Interleaved thinking** (reasoning between tool calls) is automatic with adaptive thinking; no header is needed.
  - In manual mode it needs header `interleaved-thinking-2025-05-14` (Opus 4.5, Sonnet 4.5); there `budget_tokens`
    may exceed `max_tokens`.
  - Sonnet 4.6 manual mode with the header still works but is deprecated. Opus 4.6 manual mode has no interleaving.
    Haiku 4.5 has no interleaving at all.
- **`tool_choice`:**
  - Manual extended thinking allows only `auto`/`none`.
  - Adaptive thinking allows forced `any`/`tool`, but then the response starts with the tool call and has no
    thinking block.
  - **Opus 5.5, Sonnet 5.5, Fable 5.1 and Mythos 5.1 reject forced tool use with a 400 on every request.** Use
    `auto` with strict tools or structured outputs (`output_config.format`).
- **Turn validation:** in adaptive mode an assistant turn doesn't need to start with a thinking block, so history from
  mixed sources is valid. Manual mode requires the final assistant turn to start with one.
- **Sampling params:** on all 5.x, Fable/Mythos, Mythos Preview and Opus 4.8/4.7, any non-default `temperature`,
  `top_p` or `top_k` gives a 400 on every request. The `top_p` default is `0.99`, so `top_p=1` and the combination
  temperature + top_p are rejected too. On older models the restriction applies only while thinking is on.
- **Prefill:** a prefilled final assistant turn gives a 400 on Claude 4.6 and later and on Mythos Preview, with or
  without thinking.
- **Context window:** on 4.5 and later, input + `max_tokens` may exceed the window; generation then stops with
  `stop_reason: "model_context_window_exceeded"`. Older models return a validation error instead.
- **Thinking above ~32k tokens per request:** use Batches to avoid timeouts.

Max output: 128K tokens on all 4.6-and-later models; 64K on Opus 4.5, Sonnet 4.5 and Haiku 4.5. Batches can go to
300K with header `output-300k-2026-03-24` on Opus 5.5, Opus 5, Opus 4.8, 4.7, 4.6, Sonnet 5.5, Sonnet 5, Sonnet 4.6
and Haiku 5.5.

### Signatures
- Signatures are opaque; never parse them.
- They work across platforms (Claude API, Bedrock, Google Cloud), **except** blocks from Sonnet 5.5 and Haiku 5.5,
  which work only in the account that produced them or one linked to it.

---

## 5. Preserved thinking (anti-distillation checks, Fable 5.1 and later)

On every replayed `thinking` or `redacted_thinking` block, the API checks two things.

**1. Model check (every account).** A model reads only its own blocks plus a fixed set from other models. Blocks it
can't read are **silently dropped**: no error, not billed, not counted in `input_tokens`. Readable-by rules:

| Blocks produced by | Readable by |
|---|---|
| Fable 5.2 / Mythos 5.2 | Fable 5.2 and Mythos 5.2 only (nobody else; switching to Opus 5.5 or Fable 5.1 drops them) |
| Fable 5.1 / Mythos 5.1 | Fable 5.1 and Mythos 5.1, and (Claude API / Google managed) Fable 5.2 / Mythos 5.2 |
| Opus 5.5 | itself; Fable 5.1 and Mythos 5.1 (Claude API only) |
| Sonnet 5.5 | itself; Opus 5.5 (Claude API and Google Cloud only) |
| Haiku 5.5 | itself; Opus 5.5 and Sonnet 5.5 (Claude API and Google Cloud) |
| Opus 5 | itself; Opus 5.5, Fable 5.1, Mythos 5.1 (not Sonnet 5.5 or Haiku 5.5) |
| Sonnet 5, Opus 4.8, Haiku 4.5 and earlier | Sonnet 5.5, Haiku 5.5, Opus 5.5, Fable 5.1, Fable 5.2 |

Fable 5.2 / Mythos 5.2 read blocks from Opus/Sonnet/Haiku 5.5, Fable 5.1/5, Mythos 5.1/5, Opus 5 and earlier models
(Claude API and Google Cloud Google-managed).

So a fallback from Sonnet 5.5 to Sonnet 5 loses Sonnet 5.5's reasoning. Keep sending the full history anyway: the
API never edits your array, and the blocks become readable again if you switch back.

**2. Prefix check (Fable 5.1, Opus 5.5, Sonnet 5.5, Haiku 5.5).** A block stays valid only while the top-level
`system`, the `tools` set and **every message before it** are byte-for-byte unchanged in value.
- If anything changes, that block and every later block are invalid.
- Not part of the check: `effort`, `max_tokens`, `output_config`, `tool_choice`, `metadata`, `thinking.display`,
  `cache_control` markers.
- **Enforced by default for accounts created on or after 2026-08-31 00:00 UTC.** Older accounts are enforced only
  when the request sets `thinking.block_binding.prefix_mismatch_behavior`.
- **Fable 5.2 / Mythos 5.2 enforce the prefix check for every account, regardless of age** (11-09).
- Mythos 5.1 and models before Fable 5.1 don't run the prefix check.

Errors:
- Prefix mismatch: 400 `messages.N.content.M: Invalid `signature` in `thinking` block. The block is bound to a
  different conversation...`. Retrying the same body never helps.
- If the message ends right after ``Invalid `signature` in `thinking` block``, the signature itself is truncated,
  altered or empty, and `prefix_mismatch_behavior` does not apply.
- The token-count endpoint runs the same check and returns the same 400.

**Controls:** beta header `thinking-binding-controls-2026-08-01` adds two things.
- `thinking.block_binding.prefix_mismatch_behavior`:
  - `"error"` (the default) rejects the request.
  - `"drop_block"` drops the failing block and every later one and lets the request succeed. Dropped blocks aren't
    billed, but **the model regenerates the reasoning**. Measured output-token increase:
    - once per session: +2.5% (low), +3.9% (medium), +4.5% (high), +20.1% (max)
    - every turn: +4.6% (low), +9.7% (medium), +10.3% (high), +67.1% (max)

    Use it only as a stopgap.
  - On Sonnet 5.5 and Haiku 5.5, `block_binding` works only with `adaptive`. With `between_tools` or `disabled` it
    is a 400.
  - Without the header, `block_binding` is a 400 (`Extra inputs are not permitted`).
- A top-level `input_transformations` array on every response. When streaming it arrives on `message_start`, and again
  on the final `message_delta` after a server-side fallback. Entry types:
  - `thinking_dropped` with `reason` `prefix_binding_mismatch`, `model_binding_mismatch` or
    `organization_binding_mismatch`.
  - `thinking_mismatch_allowed` on older, non-enforced accounts: the block failed the check but was still read and
    billed. Useful for auditing without enforcement.
  - Ignore unknown types and reasons.

In Batches, an item that sets `"error"` explicitly and fails comes back `errored`. An item that leaves the field unset
has its blocks **dropped** on enforced accounts.

**Replace each prefix edit with an append-only alternative:**

| Instead of | Use | Header |
|---|---|---|
| Rebuilding top-level `system` (date, mode, instructions) | mid-conversation `role:"system"` message | none |
| Re-rendering context in `messages[0]` | render once; put changes in the newest turn | none |
| Shortening old `tool_result`s / re-encoding images | trim before first send; server-side `clear_tool_uses_20250919` | `context-management-2025-06-27` |
| Injecting a reminder, then deleting it | turn-scoped system message `clear_at: "next_user_message"` | `mid-conversation-system-clear-at-2026-08-21` |
| Editing `tools` | `tool_addition` / `tool_removal` blocks | `inline-tools-2026-09-15` (or older `mid-conversation-tool-changes-2026-07-01`) |
| Changing top-level effort | per-message `output_config` | `mid-conversation-output-config-2026-07-01` |
| Client-side summarising that keeps recent turns | simple compaction (one summary message, no old thinking) or server compaction / on-demand compaction | `compact-2026-09-04` |
| Image or document URL whose bytes change | Files API `file_id` or base64 | none |

Other rules:
- Echo the `content` array exactly, including empty thinking blocks. A serializer that drops empty fields or unknown
  types breaks everything silently.
- You may remove thinking blocks from the start, from the end, or all of them. A gap in the middle, or re-adding a
  block you removed, invalidates the later blocks.
- Proxies and gateways must forward `anthropic-beta` and `block_binding`, return `input_transformations` to their
  callers, keep `role:"system"` messages where the caller put them, and disable tools with
  `tool_choice: {"type":"none"}` rather than removing `tools`.

---

## 6. Mid-conversation system messages and tool changes

- **System messages** (`{"role":"system", ...}` inside `messages`):
  - **GA, no header.**
  - Models: Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Opus 5.5, Opus 5, Opus 4.8, Sonnet 5.5, Haiku 5.5.
  - **Not available on Sonnet 5** (nor documented for Sonnet 4.6).
  - Platforms: Claude API, Bedrock, Google Cloud.
  - Behaviour: the message has operator priority. Later messages override earlier ones and the top-level `system`.
    The cached prefix is kept.
- **Placement** of a message that carries content:
  - It must follow a `user` turn (a `tool_result` user turn counts) or an assistant turn ending in a server tool
    result.
  - It must precede an `assistant` turn or be the last entry.
  - Not first in `messages`, and never between a `tool_use` and its `tool_result`. Violations are a 400.
  - Consecutive system messages are judged as one group.
- **Never put untrusted content** (tool output, web text) in a system message: it would gain operator authority.
- **Sonnet 5.5 and Haiku 5.5** may ignore a system message placed right after a tool result (prompt-injection
  resistance). Relay user input as a `text` block after the last `tool_result` in the same user message instead.
- **Turn-scoped messages** (`clear_at: "next_user_message"`, header `mid-conversation-system-clear-at-2026-08-21`):
  - The message renders only until a later user message exists; after that it costs 0 tokens but **must stay in the
    array verbatim**.
  - Text only: no tool blocks, no `output_config`, no `cache_control`.
  - Without the header: `messages.N.clear_at: Extra inputs are not permitted`.
- **Tool changes (beta):**
  - Header `inline-tools-2026-09-15` (Claude API) covers references and definitions by value.
    `mid-conversation-tool-changes-2026-07-01` covers references only, on Claude API, Bedrock and Google Cloud.
  - Blocks go inside a system message:
    - `{"type":"tool_removal","tool":{"type":"tool_reference","name":"get_weather"}}`
    - `{"type":"tool_addition","tool":{"type":"tool_definition","definition":{...tools entry...}}}`
  - Also available: `mcp_tool_reference` and `mcp_toolset_reference`. An `mcp_toolset` definition needs the extra
    header `mcp-client-2026-09-15`; echo the resulting `mcp_tool_listing` blocks.
  - `defer_loading: true` tools in `tools` stay hidden until a `tool_addition` adds them. Keep at least one
    non-deferred tool, or the first by-value definition costs one full cache miss.
  - Error codes: `tool_reference_unresolved`, `tool_name_conflict`, `available_tools_limit_exceeded` (more than 10,000
    deferred or later-defined tools, or definitions over 4 MB).
  - Tool blocks are not allowed right after a paused (`pause_turn`) assistant turn.
- Worked example of a mode switch, "Build an orchestration mode": top-level `xhigh` effort, a mode reminder as a
  mid-conversation system message re-sent every few turns, and standing consent written into the tool description.

---

## 7. Task budgets (beta)
- Header `task-budgets-2026-03-13`. Set `output_config.task_budget = {"type":"tokens","total":N,"remaining":M?}`.
- **Minimum `total` is 20,000**; smaller values are a 400.
- Models: Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Opus 5.5, Opus 5, Opus 4.8, 4.7, Sonnet 5.5, Haiku 5.5.
  **Not** Sonnet 5, Opus 4.6, Sonnet 4.6 or Haiku 4.5. Not on Claude Code or Cowork.
- **Advisory only:** the model sees a server-side countdown and paces itself. `max_tokens` stays the hard cap per
  request. The two values are independent.
- **Scope:** one agentic turn. A user message with no `tool_result` starts a fresh budget; a `tool_result` message
  continues the turn.
- **What counts:** only new content (generated tokens plus new tool results), not resent history.
  - Don't decrement `remaining` yourself while resending full history; the model would wrap up too early.
  - Use `remaining` only after client-side compaction, and pass it on every request from then on.
- **No remaining-budget field in responses.** Track spend client-side by summing `usage.output_tokens` and the tool
  result tokens.
- Changing the budget value breaks the cache.
- A budget far too small for the task (for example 20k for a multi-hour job) causes refusal-like early stops. Size it
  from the measured p99 of tokens per task.

## 8. Fast mode
- Set `speed: "fast"` for up to **2.5× output tokens per second**. Time to first token does not improve. Same weights,
  same quality.
- **Opus 5.5:** GA. No header or access request is needed (an existing header still works). Available on the Claude
  API (including Managed Agents) and on Foundry deployments hosted on Azure.
- **Opus 5 and Opus 4.8:** research preview. Needs header `fast-mode-2026-02-01` plus access via waitlist or account
  manager.
- Prices per MTok: **Opus 5.5 $8 input / $40 output; Opus 5 and 4.8 $10 / $50.** These apply across the full context,
  including over 200k input. Cache and data-residency multipliers stack on top.
- Separate rate limit. Exceeding it gives a `429` with `retry-after`; headers are `anthropic-fast-input-tokens-*` and
  `anthropic-fast-output-tokens-*`.
  - Opus 5.5 has a default fast limit on the Start, Build and Scale tiers, not on Evaluation.
- `usage.speed` reports `"fast"` or `"standard"`.
  - Unsupported model: error.
  - Opus 4.6 with the header: runs at standard speed with no error.
- Not available on the Batch API, with Priority Tier, or on Claude Platform on AWS.
- Fast and standard requests **don't share a cache**. To fall back to standard on a 429, set `max_retries=0` on the
  fast call and retry without `speed`.

## 9. Billing summary
- Billed as **output**: all thinking tokens, including reasoning that is hidden or summarized and progress updates
  at their full length. There is no charge for generating the summary.
- Billed as **input**: earlier thinking blocks that stay in context (keep-all models), including when read from cache.
  Dropped blocks are not billed.
- When thinking is active, a specialised system prompt is added automatically.
- The visible thinking text never matches the billed count. `usage.output_tokens_details.thinking_tokens` (≤
  `output_tokens`) is the reasoning share. `output_tokens` stays the billed total.

---

## UzExam notes
- **Content regeneration on `claude-sonnet-5-5`** (`apps/content_import/ai_models.py`, `ai_ops.claude_effort` /
  `claude_structured_call`):
  - Thinking is on by default with `display: "omitted"`. Every regen call pays for hidden thinking as output, and it
    counts toward `max_tokens`. A `max_tokens` sized for the JSON alone will show up as `stop_reason: "max_tokens"`
    (we already raise non-retryable on this).
  - `effort: "medium"` is the documented starting point for well-specified tasks. A cheaper option worth an A/B test
    on the eval set is `thinking: {"type": "between_tools"}`: no up-front thinking, accepted at effort ≤ high.
    Do **not** send `"disabled"`; it is a 400 on Sonnet 5.5.
  - Our code is already correct to use `output_config.format` instead of forced `tool_choice`, which Sonnet 5.5,
    Opus 5.5 and Fable 5.1 reject. Opus 5 and Haiku 4.5 still accept forced tools. Haiku 4.5 rejects `effort`.
  - Keep `effort` and the thinking config **constant across the job**. They are part of the cached prefix with our
    ~1.5k-token system prompt, so a change resets the cache.
  - Never send `temperature` or `top_p` to 5.x models; any non-default value is a 400.
  - Never ask for a `reasoning`, `thinking` or `trace` field in the JSON schema, or a scratchpad: on Sonnet 5.5 this
    can be refused as `reasoning_extraction`. A short human `explanation` or solution text is fine.
- **Mentor chat on `claude-sonnet-4-6`:** thinking is **off unless we send `adaptive`**. `budget_tokens` is
  deprecated there. Effort defaults to `high`; the docs advise setting `low`/`medium` explicitly for chat latency.
  Sonnet 4.6 has no per-message effort and no documented mid-conversation system messages, so use one effort and one
  system prompt per conversation. If thinking is ever turned on for a streamed mentor answer, use
  `display: "omitted"` to keep time-to-first-text-token low (the cost is unchanged).
- **Web research** (single-shot, our own continuation on `pause_turn`): preserved-thinking rules matter only if we
  edit history. Our loop appends assistant blocks exactly as returned, which is correct. Keep it that way. Our
  account's enforcement status depends on its creation date relative to 2026-08-31.
- **Opus 5.5:** the default effort is `medium`, not `high`. Fast mode is $8/$40 per MTok, needs no header, and is not
  available in Batches.

## Sources
- https://platform.claude.com/docs/en/build-with-claude/effort-per-message
- https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/prefix-checks
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2
- https://platform.claude.com/docs/en/build-with-claude/thinking
- https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost
- https://platform.claude.com/docs/en/build-with-claude/thinking-tool-workflows
- https://platform.claude.com/docs/en/build-with-claude/thinking-troubleshooting
- https://platform.claude.com/docs/en/build-with-claude/extended-thinking
- https://platform.claude.com/docs/en/build-with-claude/effort
- https://platform.claude.com/docs/en/build-with-claude/preserved-thinking
- https://platform.claude.com/docs/en/build-with-claude/task-budgets
- https://platform.claude.com/docs/en/build-with-claude/fast-mode
- https://platform.claude.com/docs/en/build-with-claude/mid-conversation-effort-example
- https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages
