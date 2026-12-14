# Stop reasons, refusals, and fallback

> As of 2026-11-17 (Fable 5.2 fallback targets). Source: platform.claude.com/docs (EN).

`stop_reason` comes with every **successful** response. It is not an error. HTTP 4xx and 5xx responses are errors
and carry no `stop_reason`.

When streaming:
- `message_start` has `stop_reason: null`.
- The real value (plus `stop_details`) arrives only on `message_delta`.

## 1. All `stop_reason` values

| Value | Meaning | Action |
|---|---|---|
| `end_turn` | Claude finished naturally | Use the response |
| `max_tokens` | Reached your `max_tokens`. **Thinking tokens count toward it.** | Raise `max_tokens`, lower effort, or continue the response |
| `stop_sequence` | One of your `stop_sequences` fired; `stop_sequence` names it | Read the field |
| `tool_use` | Claude called a client tool (or deferred a server tool) | Run the tools and return `tool_result` blocks |
| `pause_turn` | The server-tool loop (web_search, web_fetch, code execution) hit its iteration limit, **10 by default** | Send the assistant content back as-is to continue |
| `refusal` | A safety classifier declined. Still HTTP 200. | Read `stop_details` and retry on a fallback model (§3) |
| `model_context_window_exceeded` | Generation filled the model's context window | Treat the output as truncated |

### Gotchas per value
- **Empty `end_turn`** (2–3 tokens, no content), usually right after tool results. Causes:
  - you put a `text` block right after the `tool_result` blocks;
  - you re-sent a finished response unchanged.

  Fix the message shape. If that fails, append a new user message such as "Please continue". Never resend the empty
  response.
- **`max_tokens` with an incomplete `tool_use` block:** retry with a higher `max_tokens`; you can't continue a
  half-written tool call.
- **`tool_use` with an unmatched `server_tool_use` or `mcp_tool_use` id:** Claude called a server tool and a client
  tool in the same parallel group. The API deferred the server tool so you can run the client tools first. The next
  request must:
  - contain **only** `tool_result` blocks in the user message, one per `tool_use`, with nothing after them;
  - keep the same `tools` array.

  Extra text after the results ends the turn and gives a 400 naming the unresolved server tool. A missing `tools`
  entry gives a 400 ending ``but no `web_search` tool was provided``. Detect this state by checking ids; there is no
  other marker.
- **Programmatic tool calling:** the same shape means `code_execution` is paused waiting for your results. Also pass
  back the `container` id.
- **`pause_turn`** never occurs when a client `tool_use` is pending; that case is always `tool_use`. Loop until the
  stop reason is something other than `pause_turn`, with a cap on continuations.
- **`model_context_window_exceeded`:** returned without a header on Sonnet 4.5 and newer. Older models need header
  `model-context-window-exceeded-2025-08-26`. The SDK types it only under `client.beta.messages`. It lets you set
  `max_tokens` to the model maximum without computing the input size. On 4.5 and later, input + `max_tokens` above
  the window is accepted; older models return a validation error.
- **Progress-update placeholder:** on newer models a cut-off turn can end with a progress-update block whose text is
  `This part of the response was interrupted before it finished.` (see `thinking-and-effort.md`).

## 2. Refusals and `stop_details`

Classifier refusals (`stop_reason: "refusal"` with structured detail) apply to **Fable 5.1, Fable 5, Opus 5.5,
Opus 5, Sonnet 5.5 and Haiku 5.5**. Streaming classifiers have returned `refusal` since Claude 4. Every model now
includes a `stop_details` object on a refusal.

```json
{"model": "claude-fable-5", "content": [], "stop_reason": "refusal",
 "stop_details": {"type": "refusal", "category": "cyber",
                  "explanation": "This request was declined because it could enable cyber harm."},
 "usage": {"input_tokens": 412, "output_tokens": 0}}
```

`stop_details` fields:
- `type`: always `"refusal"`.
- `category`: the policy area (table below), or `null`.
- `explanation`: human-readable and **not stable**. Display it; don't parse it.
- `recommended_model`: present only when the request set `fallbacks`. It names a model to retry directly when the
  API skipped the fallback (for example, the fallback model was rate limited). It's a hint, not a guarantee.
- `fallback_credit_token` and `fallback_has_prefill_claim`: only with the fallback-credit beta (§5).
- `category` and `explanation` may both be `null`. That is a normal, permanent value.
- `stop_details` itself is `null` for every other stop reason.

| `category` | Trigger | **Billed if refused before any output** |
|---|---|---|
| `cyber` | Malware or exploit work; benign security work can also trigger it | No |
| `bio` | Dangerous biology; benign life-science work can also trigger it | **Yes** |
| `frontier_llm` | Helping build competing AI models (commercial terms); benign ML work can also trigger it | **Yes** |
| `reasoning_extraction` | Asking the model to write its internal reasoning into the output. Seen on Fable 5.1, Opus 5.5, Opus 5, Sonnet 5.5, Fable 5. **No recommended fallback: fix the prompt.** | **Yes** |
| `general_harms` | Any other usage-policy area | No |
| `null` | No named category | No |

What triggers `reasoning_extraction`:
- `<thinking>`, `<reasoning>` or scratchpad sections the model fills in before answering;
- `reasoning`, `thinking` or `trace` fields in JSON output or tool inputs;
- "private notes" or reasoning logs;
- asking for reasoning verbatim or in full.

Check system prompts, skills and tool descriptions too. Asking for a short explanation, the evidence, or a summary of
the actions taken is fine. To see the reasoning itself, use `display: "summarized"` and read the thinking blocks.

Rules:
- A refusal can come **before any output** or **mid-stream after partial output**. Discard any partial output.
- Branch on `stop_reason == "refusal"` (or `stop_details.type`), never on `content` or `category`.
- Retrying on the **same model** usually gets another refusal. Retry on a different model, or rephrase or remove the
  triggering turn. The streaming-refusals guide says you must reset context before continuing on the same model.
- Three kinds of refusal exist:

  | Kind | How it appears |
  |---|---|
  | Classifier refusal | `stop_reason: "refusal"` |
  | Input or copyright validation | 400 error |
  | The model itself declining | Ordinary text with `end_turn`; not machine-detectable via `stop_reason` |

### How refusals are billed (all platforms: Claude API, Bedrock, Claude Platform on AWS, Google Cloud, Foundry)
- **Before any output:** billed like a normal request, at the rates of the model that ran it, **only** for `bio`,
  `frontier_llm` and `reasoning_extraction` (the low false-positive categories as of September 2026; this may change).
  Other categories and `null` are free. `content` is empty, but `usage` still shows the tokens, and the request
  **still counts against rate limits**.
- **Mid-stream:** input tokens plus the output already streamed are billed at normal rates.
- **With fallback:** the refusal is billed (if mid-stream or in a billed category) **in addition to** the fallback
  request. Fallback credit offsets the fallback model's cache-write cost (§5).

## 3. Server-side fallback (`fallbacks` parameter, beta)

**Claude API only.** Not on Bedrock, Google Cloud or Foundry. **Not in Message Batches**: an item containing
`fallbacks` comes back errored. **Haiku 5.5 has no server-side fallback**: `"default"` leaves the refusal in place,
and a list gives a 400.

Two forms. The header must be **exactly** one of the two dates below; any other `server-side-fallback-*` value
makes `fallbacks` a 400.

| Form | Value | Header |
|---|---|---|
| Default routing | `fallbacks="default"`: Anthropic picks a recommended model per refusal category. A category with no recommendation (for example `reasoning_extraction`) means the refusal stands. | `server-side-fallback-2026-07-01` only |
| Explicit list | `fallbacks=[{"model": "claude-opus-4-8"}, ...]`, **up to 3** entries, tried in order | `server-side-fallback-2026-07-01` or `server-side-fallback-2026-06-01` (list only) |

```python
resp = client.beta.messages.create(model="claude-sonnet-5-5", max_tokens=4096, messages=msgs,
                                   fallbacks="default", betas=["server-side-fallback-2026-07-01"])
served_by_fallback = (any(i.type == "fallback_message" for i in (resp.usage.iterations or []))
                      and resp.stop_reason != "refusal")
```

Explicit-list rules:
- Entries must be distinct from each other and from the requested model.
- Each entry must be one of the model's `allowed_fallback_models`, published in the Models API when the
  server-side-fallback header is set. Documented targets:

  | Refused model | Allowed fallback targets |
  |---|---|
  | Fable 5.2, Fable 5.1, Fable 5, Opus 5.5 | `claude-opus-4-8`, `claude-opus-5` |
  | Opus 5 | `claude-opus-4-8` |
  | **Sonnet 5.5** | **`claude-sonnet-5`** |
  | Haiku 5.5 | none |

- An entry may override `max_tokens`, `thinking`, `output_config` and `speed` for that attempt only.
- The request must be valid for **every** named model, or it is rejected up front. Exception under `2026-07-01`:
  Sonnet 5.5 `between_tools` falling back to Sonnet 5 runs with `thinking: disabled` and `display: omitted`. Under
  `2026-06-01` you must set `thinking` on the Sonnet 5 entry yourself.
- Named fallbacks also take part in the `"oversized_image": "error"` pre-check. Default routing instead drops models
  that would resize the image.

Behaviour (both forms):
- **Only a classifier decline triggers fallback.** A 429, 529 or 5xx on the requested model is returned as-is.
- If the fallback model is rate limited or overloaded, no attempt is made. The original refusal comes back with
  `recommended_model` set. Size the fallback model's rate limits for your expected refusal volume.
- The response:
  - The top-level `model` is the model that **served** the answer.
  - A `{"type":"fallback","from":{"model":...},"to":{"model":...}}` content block marks each handoff. `from.model`
    echoes the string you sent; `to.model` is the resolved id.
  - `usage.iterations[]` lists every attempt: a declined hop is `type:"message"`, the serving model is
    `type:"fallback_message"`. If every model declines, you get the last model's refusal.
  - Top-level `usage` covers **only the attempt that produced the returned message**. Tokens from different models are
    never summed. Bill and monitor from `iterations`.
- **Every attempt is billed** per the rules in §2, and each counts against its own model's rate limits.
- **Streaming:**
  - Decline before any output: `message_start` already names the fallback model, the `fallback` block comes first,
    and TTFB includes the declined attempt.
  - Decline mid-output: the open block closes, then a `fallback` block (start/stop, no deltas) appears. The fallback
    model continues from the partial output, but only the partial **text** blocks are passed to it as context. Read
    the serving model from `to.model` or from the final `message_delta`'s `usage.iterations`.
  - Not retried: a streaming decline that fires while any tool-use block is still open. The refusal is returned
    directly, carrying a credit token if the credit header is set.
- **Non-streaming mid-output decline:** the partial output is discarded and the fallback model answers from scratch;
  the declined attempt still appears in `iterations`.
- Completed server-tool results carry over to the fallback model, which can keep calling server tools.
- **Sticky routing:**
  - Later requests in the same conversation that also set `fallbacks` go **straight** to the model that served it.
    Such a turn has no `fallback` block; recognise it by the `fallback_message` entry with no `message` entry.
  - The routing lasts about 1 hour and is scoped to your organization. Only a hash of the conversation prefix is
    stored, not the content.
  - It is best-effort: always handle the requested model being tried again.

**Next turn after a fallback.** Echo the content, applying this table:

| Block | Keep? |
|---|---|
| `fallback` | Keep, in exactly its position. The thinking validation around it depends on it. |
| `text`, and anything after the final `fallback` | Keep |
| `thinking`, `redacted_thinking`, `connector_text` before the final `fallback` | Drop |
| Client `tool_use` before the final `fallback` | Drop |
| `server_tool_use` before the final `fallback` | Keep if paired with its result, otherwise drop |

The thinking blocks of a model the fallback can't read are dropped silently and not billed. For example, Sonnet 5.5
blocks are unreadable by Sonnet 5 (see `thinking-and-effort.md` §5).

## 4. Client-side fallback: SDK middleware (works on every platform)

Use it on Bedrock, Google Cloud, Foundry, and anywhere `fallbacks` isn't available. It is part of the SDK only; the
`ant` CLI and raw curl can't use it.

```python
from anthropic import Anthropic, BetaFallbackState, BetaRefusalFallbackMiddleware
client = Anthropic(middleware=[BetaRefusalFallbackMiddleware([{"model": "claude-opus-4-8"}])])
state = BetaFallbackState()                     # share across one conversation
with state:
    msg = client.beta.messages.create(model="claude-fable-5", max_tokens=1024, messages=msgs)
```

- It only handles calls through `client.beta.messages` (streaming and non-streaming). On streams it splices the
  fallback model's events onto the open stream.
- It walks the list in order. If every model refuses, it returns the **last refusal**; it does not raise.
- It adds the `fallback-credit-2026-07-01` header automatically, so retries are repriced (except after Haiku 5.5
  refusals, which carry no credit).
- `BetaFallbackState` pins follow-up requests to the model that accepted.
- It adds and manages the `fallback` boundary blocks. Thinking blocks pass through unchanged, and the API drops the
  ones the fallback model can't read.
- **Never combine the middleware with server-side `fallbacks` on the same request.** Use a separate client without
  the middleware for `fallbacks` calls.

### Manual retry
1. Detect `stop_reason == "refusal"`.
2. Re-send with `model` set to a fallback model. If the request used `between_tools`, change or omit `thinking`,
   since only Sonnet 5.5 accepts it.
3. Without a credit token, earlier thinking blocks can stay or be stripped to save input tokens. **With** a token,
   send the body unchanged.
4. Stay on the fallback model for later turns.

## 5. Fallback credit (manual retries only; server-side fallback and the middleware apply it automatically)

Prompt caches are per model, so a retry on another model normally pays a full cache write. The credit reprices the
retry as if the conversation had always been on the new model.

- **Header:** `fallback-credit-2026-07-01`, sent on **both** the refused request and the retry.
  - `server-side-fallback-2026-07-01` also grants the fields, except on Bedrock and Google Cloud, which return a 400
    for that header.
  - The old `fallback-credit-2026-06-01` is still accepted.
- **Fields on the refusal:**
  - `stop_details.fallback_credit_token`: an opaque string.
  - `stop_details.fallback_has_prefill_claim`: a bool.
  - Both are `null` when no credit is available.
- **Retry body:** the refused body plus the top-level `fallback_credit_token`, with the new `model`.
  - `fallback_has_prefill_claim: true`: append one assistant message echoing the refused `content`. Strip trailing
    whitespace from a final text block and drop unpaired client `tool_use` blocks. The model continues where the
    refused one stopped, and completed server tools are not re-run.
  - `false`: the unchanged body.
  - Absent (possible on Bedrock, Google Cloud or Foundry): treat it as unknown. Try the continuation shape first.
- **Must match exactly:** `system`, `messages`, `tools`, `tool_choice`, `thinking`, `cache_control`, and when used,
  `output_config`, `mcp_servers`, `context_management`, `container`. Also **the same beta headers**: a header
  difference shows up as a `request body ... does not match` error. Don't strip thinking blocks.
- **May change:** `model`, `max_tokens`, `stop_sequences`, sampling params, `stream`, `metadata`, `service_tier`.
  - Drop the `fallbacks` param and its header on the retry; that is allowed.
  - Don't send `context-1m-2025-08-07` on only one of the two requests. It has no effect on 1M-default models, so
    omit it on both.
- **Rejection ladder:**
  1. Continuation shape rejected (400): resend the unchanged body with the token.
  2. 400 naming `fallback_credit_token`: retry without the token. The credit is forfeited, but **if server tools ran,
     a tokenless retry re-runs and re-bills them**. Surface the error instead.
  3. `redemption temporarily unavailable`: transient. Retry the same request within the token's window.
- **Token scope:** the same organization and workspace (on Bedrock and Google Cloud, the caller identity).
  **Expires 5 minutes** after the refusal. Stateless; it can't be inspected or revoked.
- **Unredeemable case:** the request used `output_config.format` or a forced `tool_choice`, **and** server tools had
  already run. Then neither shape works; discard the token.
- **Verify it applied:** on the retry, `cache_creation_input_tokens` is lower and `cache_read_input_tokens` higher by
  the same amount. A shift of 0 means the cache was already warm.
- **Availability:** beta on the Claude API, Bedrock, Claude Platform on AWS, Google Cloud and Foundry.
  **Batches never mint tokens**, and a token passed in a batch is ignored. **Haiku 5.5 refusals carry no credit.**

## 6. Message Batches
- A refused item comes back as `result.type: "succeeded"` with `stop_reason: "refusal"` and the same
  `stop_details`, but **never** a `fallback_credit_token`.
- `fallbacks` is not supported; such an item comes back errored.
- To retry: collect the refused items, fix `between_tools` if used, then resubmit on a fallback model as a new batch
  or as direct requests. Thinking blocks may stay; unreadable ones are dropped unbilled.

## 7. Common pitfalls (from the docs)
- Budget retries **per request**, not per turn: an agent plus its sub-agents can each refuse.
- Configure fallback on **every** request path: retry handlers, error recovery, background workers.
- `fallbacks` does **not** propagate into model calls made inside tool execution; sub-agents need their own.
- Make fallback a property of the request, not a global flag that can drift.
- Refusals are HTTP 200, so error-rate dashboards miss them. Emit one event per refusal and one per fallback-served
  response (`fallback_message`), and alert on the gap between the two.

---

## UzExam notes
- **Current code** (`apps/content_import/ai_models.py`, `apps/mentor/llm.py`) treats `refusal` as a final,
  non-retryable `ModelCallError` or `ModelRefusal`. Good: it doesn't retry on the same model. The gaps:
  - **Regen on `claude-sonnet-5-5`:** the only documented fallback target is `claude-sonnet-5`. Options:
    - Add `fallbacks=[{"model":"claude-sonnet-5"}]` with header `server-side-fallback-2026-07-01`, via
      `client.beta.messages`. The credit is applied automatically, and our `output_config.format` request must also be
      valid on Sonnet 5.
    - Or skip refused questions and log `stop_details.category`.

    Price the fallback attempt with `usage.iterations`, **not** top-level `usage`, inside `meter_call`, or the
    declined attempt goes unmetered. This matters for the AI-accounting rule: every paid attempt must be recorded.
  - Log `stop_details.category` (mentor already does). `reasoning_extraction` means a prompt or schema bug (for
    example a `reasoning` JSON field); fix the prompt, don't retry. Refusals in `bio`, `frontier_llm` or
    `reasoning_extraction` are **billed even with empty content**, so meter them.
  - If regen runs through Batches: refused items come back `succeeded`, with no fallback or credit. Collect and
    resubmit them.
- **Mentor (`claude-sonnet-4-6`, SSE):** read `stop_reason` and `stop_details` from `message_delta`. On a mid-stream
  refusal, discard the partial text already shown and replace it with our own friendly message. Partial output is
  billed. Before continuing the chat, drop or rephrase the triggering turn, because continuing unchanged keeps
  refusing. No server-side fallback targets are documented for Sonnet 4.6.
- **Web research** (`web_search_20260209` / `web_fetch_20260209`): keep the `pause_turn` continuation loop (default
  limit 10 server iterations per request). If a `tool_use` response leaves a `server_tool_use` unmatched, the
  follow-up must contain only `tool_result` blocks and the same `tools`.
- Always handle `max_tokens` on 5.x models. Hidden thinking counts toward the cap, so a truncated structured-output
  JSON is far more likely than on 4.x.

## Sources
- https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons
- https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback
- https://platform.claude.com/docs/en/build-with-claude/fallback-credit
- https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals
