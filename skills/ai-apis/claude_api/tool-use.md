# Tool use (client tools, tool_choice, agentic loop, Tool Runner)

> As of 2026-10-18. Source: platform.claude.com/docs (EN).

Tool use = function calling. Claude never executes anything itself: it emits a structured call, your code (client
tools) or Anthropic (server tools) runs it, and the result goes back into the conversation. Server tools
(`web_search`, `web_fetch`, `code_execution`, `advisor`, `tool_search`, MCP connector) are covered in
[server-tools.md](./server-tools.md); this file covers the shared protocol and client tools. JSON-shape guarantees
(`strict: true`, `output_config.format`) are in [structured-outputs.md](./structured-outputs.md).

## Three kinds of tools

| Kind | Who writes schema | Who executes | Examples |
|---|---|---|---|
| User-defined client tool | You | You | `get_weather`, `save_question` |
| Anthropic-schema client tool | Anthropic (trained-in, more reliable) | You | `memory_20250818`, `bash_20250124`, `text_editor_20250728` (`str_replace_based_edit_tool`), `computer_toolset_20260801`, `browser_toolset_20260801` |
| Server tool | Anthropic | Anthropic | `web_search_20260209`, `web_fetch_20260209`, `code_execution_20260521`, `tool_search_tool_regex_20251119` … |

Client toolsets (computer/browser) are a single `tools` entry with **no `name`**; member calls carry
`toolset_name` (`"computer"`/`"browser"`) and must be dispatched on `(toolset_name, name)`; results must echo
`toolset_name`.

## Defining a client tool

```json
{
  "name": "get_weather",
  "description": "Get the current weather for a location. Use when ... Returns ... Does not return ...",
  "input_schema": {
    "type": "object",
    "properties": {
      "location": {"type": "string", "description": "City and state, e.g. San Francisco, CA"},
      "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]}
    },
    "required": ["location"]
  },
  "input_examples": [{"location": "Tokyo, Japan", "unit": "celsius"}]
}
```

- `name`: regex `^[a-zA-Z0-9_-]{1,128}$`.
- `description`: by far the most important quality lever — what, when (and when not), each param, caveats; aim
  ≥ 3–4 sentences.
- `input_examples` (optional): each must validate against `input_schema` (else 400). Cost ≈ 20–50 tokens per simple
  example, 100–200 per complex nested one. Not allowed on server tools or computer/browser toolsets.
- Best practices: consolidate related ops into one tool with an `action` param; namespace names
  (`github_list_prs`); return only high-signal fields and stable IDs; ask for a short *explanation* param, never
  "reasoning/thinking" (→ `reasoning_extraction` refusal risk).

### Optional properties on any tool definition

| Property | Purpose | Not available on |
|---|---|---|
| `cache_control` | Prompt-cache breakpoint at this tool | — (on toolsets: on the entry, not in `configs`) |
| `strict` | Grammar-guaranteed `name` + `input` | `mcp_toolset`, computer/browser toolsets |
| `defer_loading` | Keep tool out of the initial prompt; loaded when tool search returns a `tool_reference` | toolsets: set per member in `configs` |
| `allowed_callers` | `["direct"]` (default) and/or `"code_execution_20260120"` (programmatic tool calling) | `mcp_toolset`; toolsets accept only `["direct"]` |
| `input_examples` | Example inputs | server tools, toolsets |
| `eager_input_streaming` | Fine-grained input streaming (`true`) / buffered (`false`) | **user-defined tools only** |

### The tool-use system prompt

With `tools` present, the API builds a hidden system prompt: preamble + formatting instructions + tool definitions
in JSON Schema + **your system prompt** + tool configuration. So tool definitions render *before* your `system`
text — this is why `tools` sit first in the cache prefix.

## `tool_choice`

| Value | Meaning | Default when |
|---|---|---|
| `{"type": "auto"}` | Claude decides to call 0..n tools or answer in text | `tools` provided |
| `{"type": "any"}` | Must call some tool | — |
| `{"type": "tool", "name": "x"}` | Must call tool `x` | — |
| `{"type": "none"}` | No tool calls | no `tools` provided |

Each accepts `disable_parallel_tool_use: true` (inside the `tool_choice` object, **not** top-level):
`auto` → at most one tool call; `any`/`tool` → exactly one.

### Per-model / per-setting restrictions on forced use (`any`, `tool`)

| Model / setting | Restriction | Use instead |
|---|---|---|
| **Opus 5.5, Sonnet 5.5, Fable 5.1, Mythos 5.1** | `any`/`tool` → **400** `invalid_request_error`: `tool_choice: type "tool" and "any" are not supported for this model.` (also on `count_tokens`) | `auto` + `strict: true`, or `output_config.format` for a fixed JSON shape; `none` works |
| Manual extended thinking (`thinking: {type: "enabled"}`) | `any`/`tool` → error | `auto` / `none` |
| Adaptive thinking (Opus 5, Haiku 5.5, thinking on by default) | Forced use **allowed**, but thinking is **skipped** (response starts with `tool_use`, no `thinking` block) | `auto` + prompt instruction if you want thinking first |
| Computer/browser toolset | `tool` naming the toolset or a member is rejected | `auto`/`any`/`none` |

Other forced-use behaviors: the API prefills the assistant turn, so **no text before the `tool_use` block** even if
asked. On models that allow it, `any` + `strict: true` = "a tool is guaranteed to be called *and* inputs are valid".

Steering without forcing: system-prompt lines like "Use the tools to investigate before responding." / "Always call a
tool first before responding." raise tool-call rate; "Use your judgment…" lowers it. Sonnet may *infer* missing
required params (e.g. guess a location) where Opus tends to ask.

## Response → result protocol (client tools)

Response: `stop_reason: "tool_use"`, content = optional `text` + one or more `tool_use` blocks
`{type, id: "toolu_…", name, input}` (`input` conforms to schema; with `strict` it's guaranteed).

Reply with a **user** message containing `tool_result` blocks:

```json
{"role": "user", "content": [
  {"type": "tool_result", "tool_use_id": "toolu_01…", "content": "15 degrees"},
  {"type": "tool_result", "tool_use_id": "toolu_02…", "is_error": true,
   "content": "Rate limit exceeded. Retry after 60 seconds."},
  {"type": "text", "text": "Optional follow-up AFTER all results"}
]}
```

- `content` optional: string, or list of `text` / `image` / `document` / `search_result` blocks (toolset member
  results: only `text`/`image` (+ one `browser_state`)).
- Hard formatting rules (violations → 400):
  1. The user message with results must **immediately follow** the assistant `tool_use` message.
  2. All `tool_result` blocks come **first** in that content array; any text after them.
  3. One `tool_result` per `tool_use` id. Error text: `tool_use ids were found without tool_result blocks
     immediately after`.
  4. If the assistant turn also contains a `server_tool_use` with no result yet (server tool called in the same
     parallel group as a client tool), the reply must contain **only** `tool_result` blocks and keep the same
     `tools` array; else 400 `... was found without a corresponding <name>_tool_result block`.
- Send the assistant message back **unchanged** (including `thinking`/`redacted_thinking` blocks) — editing them →
  400 `thinking ... blocks in the latest assistant message cannot be modified`.
- Claude API has no `tool`/`function` role: tools live inside `user`/`assistant` content arrays.

### `is_error`

- Tool raised / failed → `is_error: true` + instructive message (what went wrong, what to try next). Claude
  explains or retries.
- Invalid call (missing param) → return `is_error: true` with the problem; Claude typically retries **2–3 times**
  before apologizing. Root fix: better descriptions or `strict: true`.
- Server tool errors are handled by Claude itself; you never build `is_error` for them.
- Security: tool results carry untrusted content (web, uploads) → keep it inside `tool_result`, not in `system` or
  plain user text (indirect prompt injection). Conversely, *your own* instructions placed inside a `tool_result` may be
  treated as untrusted and ignored/questioned — put them in a user turn after the results.

## The agentic loop and stop reasons

```python
while True:
    resp = client.messages.create(model=..., max_tokens=..., tools=tools, messages=messages)
    messages.append({"role": "assistant", "content": resp.content})
    if resp.stop_reason != "tool_use":
        break                     # end_turn | max_tokens | stop_sequence | refusal | pause_turn
    results = [run(b) for b in resp.content if b.type == "tool_use"]   # ALL tool_use blocks
    messages.append({"role": "user", "content": results})
```

| `stop_reason` | Meaning for tools |
|---|---|
| `tool_use` | Run every client `tool_use` block, send results, continue |
| `end_turn` | Final answer |
| `pause_turn` | Server-side loop hit its iteration cap; work unfinished → re-send conversation **including the paused assistant response** to continue (see server-tools.md) |
| `max_tokens` | Cut off — tool input may be truncated; raise `max_tokens` |
| `refusal` | Safety stop |
| `stop_sequence` | Your stop sequence hit |

When to use tools: side effects, fresh/external data, guaranteed-shape output, calling existing systems ("if you're
regex-parsing a decision out of prose, it should have been a tool call"). Skip tools for pure-knowledge Q&A,
summarization/translation, or when an extra round-trip dominates a trivial reply.

## Parallel tool use

- On by default (Claude 4+): several `tool_use` blocks in one assistant turn.
- Execution order is **your choice**: concurrent (`asyncio.gather`) for independent read-only calls, sequential for
  side effects/ordering. If you skip a call (earlier one failed), still return its `tool_result` with
  `is_error: true`, e.g. `"Not executed: the preceding write_file call failed."`.
- Computer/browser batch actions are stricter: run in order, stop at first failure.
- **All results in ONE user message.** Splitting results into separate user messages "teaches" Claude to stop
  parallelizing (most common cause of lost parallelism).
- Boost with a system prompt: "For maximum efficiency, whenever you need to perform multiple independent operations,
  invoke all relevant tools simultaneously rather than sequentially." (stronger `<use_parallel_tool_calls>` variant
  exists). To discourage dependent calls in one batch: "Only batch tool calls that are independent of each other."
- `disable_parallel_tool_use` must be set on the request that *returns* the tool calls; changing it invalidates the
  messages cache.
- Fable 5.1 tends to issue fewer parallel calls in long agent loops (needs an explicit batching instruction).
- Measure: average `tool_use` blocks per tool-calling message should be > 1.0.

## Tool Runner (SDK, beta)

Automates the loop: runs tools, appends assistant message + results, stops when a reply has no tool calls or at
`max_iterations`. Available in Python, TS, C#, Go, Java, PHP, Ruby.

```python
from anthropic import Anthropic, beta_tool

@beta_tool                               # async client: @beta_async_tool + async def
def get_weather(location: str, unit: str = "fahrenheit") -> str:
    """Get the current weather in a given location.
    Args:
        location: The city and state, e.g. San Francisco, CA
        unit: 'celsius' or 'fahrenheit'
    """
    return json.dumps({"temperature": "20°C"})

runner = client.beta.messages.tool_runner(
    model="claude-sonnet-4-6", max_tokens=1024, max_iterations=10,
    tools=[get_weather], messages=[{"role": "user", "content": "Weather in Paris?"}],
)
final = runner.until_done()             # or: for message in runner: ...
```

- Schema derived from type hints + docstring. Tool returns a string (→ one text block) or content blocks; encode
  structured data as a JSON string.
- Exceptions → `tool_result` with `is_error: true` containing exception type + message (no stack trace sent to
  Claude); Python SDK logs the full traceback via `logging`. `ANTHROPIC_LOG` env enables SDK request logging
  (Python/TS/Java).
- Python hooks inside the loop:
  - `runner.generate_tool_call_response()` — compute/inspect results before they're sent (intercept `is_error`,
    add `cache_control` to large results).
  - `runner.append_messages(message, tool_response, ...)` — **takes over history** for that iteration (runner skips
    auto-append; you must append the assistant message + results yourself; bound with `max_iterations`).
  - `runner.set_messages_params(lambda p: {**p, "max_tokens": 2048})` — change params without taking over history.
- Streaming: `stream=True`; each iteration yields a `BetaMessageStream` (`get_final_message()`).
- Compaction: use server-side `context_management` compaction (works with all runners) or
  `compact_before_next_turn()` — not both. Python SDK ≥ 1.0 has no client-side compaction.
- Use the manual loop when you need human approval, custom logging, conditional execution.
- TS note: inputs aren't validated at runtime by `betaTool()`; Java runner marks tools `strict: true` automatically.

## Fine-grained tool streaming (`eager_input_streaming`)

- Per user-defined tool: `"eager_input_streaming": true` + `stream=True` → input fragments stream as generated,
  **without server-side buffering or JSON validation**. Lower time-to-first-fragment for big params (documents,
  code); fragments longer, fewer mid-word breaks.
- All models, all platforms (Claude API, Bedrock, Claude Platform on AWS, Vertex, Foundry).
- Replaces beta header `fine-grained-tool-streaming-2025-05-14` (header still turns it on for tools leaving the field
  unset; explicit `false` overrides; header cannot be combined with computer/browser toolsets → rejected).
- Accumulation (same as normal tool streaming): `content_block_start` (`tool_use`, placeholder `input: {}`) → append
  every `input_json_delta.partial_json` → parse on `content_block_stop`. **Guard the parse**: result may be invalid or
  truncated (`max_tokens`).
- Unparseable input → return `tool_result` with `is_error: true`, content = JSON string
  `{"INVALID_JSON": "<raw input>"}` built with a JSON library.

## Token overhead and pricing

Billed tokens = normal input/output + `tools` definitions (names, descriptions, schemas) + `tool_use` blocks +
`tool_result` blocks + a hidden tool-use system prompt (only when ≥ 1 tool is provided; `none` with no tools = 0):

| Model | `auto` / `none` | `any` / `tool` |
|---|---|---|
| Opus 5.5 | 286 | — (unsupported) |
| Sonnet 5.5 | 286 | — (unsupported) |
| Opus 5 | 286 | 406 |
| Sonnet 5 | 354 | 474 |
| Haiku 5.5 | 286 | 406 |
| Opus 4.8 | 290 | 410 |
| Opus 4.7 | 675 | 804 |
| Opus 4.6 / Sonnet 4.6 | 497 | 589 |
| Opus 4.5 / Sonnet 4.5 / **Haiku 4.5** | 496 | 588 |
| Opus 4.1 / Opus 4 / Sonnet 4 (retired on API) | 313 | 315 |

Server tools add usage-based fees (e.g. per web search) on top — see server-tools.md.

## Managing tool context

| Approach | Cuts | Use when |
|---|---|---|
| Tool search (`defer_loading`) | Upfront definitions | ≥ ~20 tools, most unused per turn |
| Programmatic tool calling (`allowed_callers`) | `tool_result` round trips | Chains of calls that can run as one script in code execution |
| Prompt caching | Cost of repeated definitions | Stable toolsets (cache writes cost +25 %, pay back on 2nd hit) |
| Context editing | Old `tool_result` blocks | Long loops with stale results |

Rule: at least one tool must be non-deferred (`All tools have defer_loading: true` error); the tool search tool itself
is never deferred.

## Tool use × prompt caching

- Put `cache_control: {"type": "ephemeral"}` on the **last** tool → caches the whole tools prefix. For `mcp_toolset`
  and computer/browser toolsets, put it on the entry. Max 4 breakpoints per request.
- Prefix order is `tools → system → messages`; a change invalidates its level and everything after:

| Change | Invalidates |
|---|---|
| Any tool definition edit / reorder / add at head | everything (tools, system, messages) |
| Toggle web search or citations | system + messages |
| `tool_choice` change | messages |
| `disable_parallel_tool_use` change | messages |
| Images present ↔ absent | messages |
| Thinking params | messages (+ tools/system on models that render thinking config before them) |
| `output_config.effort` | same as thinking (explicitly passing the default = omitting it) |

- `defer_loading: true` tools are stripped before the cache key is computed; discovered tools are expanded inline as
  `tool_reference` blocks in messages → **cache preserved**. Strict-mode grammar is built from the full toolset
  regardless, so grammar cache is preserved too.
- Server tool results get an **automatic 5-minute breakpoint** between server-loop iterations (only if the request
  already has ≥ 1 `cache_control`); shows as `cache_creation.ephemeral_5m_input_tokens` even if you use 1 h TTL.
- Large tool results (search docs) can carry their own `cache_control`.

## Troubleshooting cheat-sheet

| Symptom | Fix |
|---|---|
| Wrong tool picked | Differentiate descriptions by *when* to use each |
| Tool never called | Check duplicate names; overly generic schema; add `input_examples`; steer via system prompt |
| Wrong param types / invented params / out-of-enum values | `strict: true` (if schema in supported subset); shrink enum; `input_examples` |
| No parallelism | All results in one user message; stronger parallel prompt |
| `disable_parallel_tool_use` ignored | Must be on the request that returns the `tool_use` |
| Every request a cache miss | `tool_choice`, thinking config or effort varying → keep constant or put breakpoint before the variation |
| Adding a tool breaks cache | Use `defer_loading` + tool search instead of editing the array |
| `Unsupported regex feature in pattern field` | Simplify `pattern` in strict schema (no backrefs/lookaround/`\b`/big ranges) |
| Thinking-blocks-modified 400 | Send assistant message back verbatim |
| Claude distrusts your instructions | Don't put instructions inside `tool_result`; send them in a user turn |
| String match on tool input fails on newer model | Unicode/`/` escaping differs between versions → always `json.loads`, never compare raw JSON text |

## UzExam notes

- **Forced `tool_choice` (`any`/`tool`) is a 400 on `claude-sonnet-5-5` and `claude-opus-5-5`** (also Fable 5.1,
  Mythos 5.1). Our extractor helper `apps/content_import/ai_ops.py::claude_structured_call()` switches those models to
  `output_config.format` and keeps forced `tool_choice` for Sonnet 4.6 / Opus 5 / Haiku 4.5. Any new "tool as JSON
  extractor" code must go through that helper, not hand-roll `tool_choice`.
- `apps/moderation/management/commands/ai_triage_reports.py` already uses `tool_choice={"type": "auto"}` — fine on
  every model.
- Mentor chat on `claude-sonnet-4-6` with SSE: if we add tools there, keep tool definitions + system prompt stable
  and put the breakpoint on the last tool; varying `tool_choice` per turn kills the messages cache. Sonnet 4.6 tool
  system prompt = 497 tokens (auto) / 589 (forced) on top of definitions.
- Forced tool use skips thinking; for Sonnet 5.5 (thinking on by default) structured outputs keep thinking — another
  reason the 5.5 path uses `output_config.format`.
- Every paid attempt (each loop iteration, retries, `pause_turn` continuations) must be metered with
  `meter_call` *before* the HTTP call — the Tool Runner hides iterations, so prefer the manual loop (or wrap each
  iteration) for billable code paths.
- Return `is_error: true` with an actionable message instead of raising — Claude self-corrects 2–3 times; cap our
  own loop with a max-iteration guard.
- web_search/web_fetch (`*_20260209`) details, `pause_turn` continuation and server-tool billing: see
  [server-tools.md](./server-tools.md).

## Sources

- https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-combinations
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-use-with-prompt-caching
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/troubleshooting-tool-use
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent
- https://platform.claude.com/docs/en/api/errors
