# Structured outputs (JSON outputs + strict tool use)

> As of 2026-10-29. Source: platform.claude.com/docs (EN).

Structured outputs = **grammar-constrained sampling**: the API compiles your JSON Schema into a grammar and only lets
Claude emit tokens that keep the output schema-valid. Two independent features share the same pipeline, limits and
schema subset:

| Feature | Where | Constrains | Result location |
|---|---|---|---|
| **JSON outputs** | `output_config.format = {"type": "json_schema", "schema": {...}}` | Claude's final reply (what it *says*) | JSON string in the response's `text` content block |
| **Strict tool use** | `"strict": true` on a tool definition (top level, next to `name`/`input_schema`) | Tool `name` + `input` (how it *calls* your functions) | `tool_use` block `.input` |

Both can be used in the same request (agent calls tools with guaranteed inputs, then returns a structured final answer).

Status: **GA**, no beta header. ZDR-eligible (except "covered models"). HIPAA-eligible with a caveat (see Data retention).

## Supported models / platforms

- Models: Fable 5.1 / 5, Mythos 5.1 / 5 / preview, **Opus 5.5**, Opus 5, Opus 4.8, 4.7, 4.6, 4.5, **Sonnet 5.5**,
  Sonnet 5, **Sonnet 4.6**, Sonnet 4.5, Haiku 5.5, **Haiku 4.5**. (All four UzExam Claude models are covered.)
- Platforms: Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed — new 2026-10-22 —
  and Google managed, ex-Vertex), Microsoft Foundry — GA.
- Amazon Bedrock: the 10-18 docs allowed it only on the *legacy* Bedrock integration (Opus 4.6, Sonnet 4.6, Sonnet 4.5,
  Opus 4.5, Haiku 4.5), **not** on "Claude in Amazon Bedrock". The 10-29 docs list both Bedrock integrations as GA and
  the Bedrock page names structured outputs among supported features (no release note) — verify before relying on it.
  Irrelevant for us (first party).

## Request shape (raw JSON schema)

```python
resp = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Extract ... from: ..."}],
    output_config={
        "format": {
            "type": "json_schema",
            "schema": {
                "type": "object",
                "properties": {"name": {"type": "string"}, "demo_requested": {"type": "boolean"}},
                "required": ["name", "demo_requested"],
                "additionalProperties": False,   # mandatory on every object
            },
        }
    },
)
text = next(b.text for b in resp.content if b.type == "text")
data = json.loads(text)
```

- `output_config` is the same object that carries `effort` — they combine: `{"format": {...}, "effort": "low"}`.
- Output arrives as a normal `text` block; you `json.loads` it yourself (or use the SDK helper below).

## SDK helpers and schema transformation (Python)

| Helper | What it does |
|---|---|
| `client.messages.parse(..., output_format=PydanticModel)` | Recommended. Transforms the model's schema, sends it as `output_config.format`, validates the reply against the **original** schema (incl. constraints the API dropped), returns object in `response.parsed_output`. |
| `anthropic.transform_schema(schema_or_pydantic_model)` | Returns the transformed schema dict (does **not** send). Use with plain `messages.create` + raw schema. Does not validate responses — you must re-check dropped constraints yourself. |

Transformation steps performed by SDK helpers:

1. Remove unsupported constraints (`minimum`, `maximum`, `minLength`, `maxLength`, …).
2. Append each removed constraint to the field's `description` (e.g. `{minimum: 100}`), so Claude still sees it as a hint.
3. Add `additionalProperties: false` to all objects.
4. Filter string `format` values to the supported list.
5. (Validating helpers only, e.g. `parse()`) validate the response against the full original schema.

Other SDKs (for reference): TS `zodOutputFormat()` (validates) / `jsonSchemaOutputFormat()` (transforms, does not
validate; `{transform:false}` sends as-is); Java validates locally and **rejects** unsupported constraints rather than
transforming (`JsonSchemaLocalValidation.NO` to disable); PHP `#[Constrained]` splits API-enforced vs SDK-validated
constraints; Go struct schemas are beta (`client.Beta.Messages.New`).

## Strict tool use (`strict: true`)

```python
tools=[{
    "name": "search_flights",
    "strict": True,
    "input_schema": {
        "type": "object",
        "properties": {"destination": {"type": "string"},
                       "departure_date": {"type": "string", "format": "date"},
                       "passengers": {"type": "integer", "enum": [1, 2, 3, 4]}},
        "required": ["destination", "departure_date"],
        "additionalProperties": False,
    },
}]
```

Guarantees: `input` always validates against `input_schema` (no `"2"` instead of `2`, no missing required fields, no
invented params); `name` is always a provided tool (or a server tool).

- Not accepted on `mcp_toolset`, `computer_toolset_20260801`, `browser_toolset_20260801` (request rejected).
- Strict does **not** force a call — combine with `tool_choice: {"type":"any"}` only on models that allow forced tool
  use (NOT Opus 5.5 / Sonnet 5.5 / Fable 5.1 / Mythos 5.1 — see tool-use.md).
- Grammar is built from the **full** toolset even when some tools have `defer_loading: true`, so grammar cache and
  prompt cache both survive dynamic tool loading.

## JSON Schema subset (applies to both features)

**Supported**

- Types: `object`, `array`, `string`, `integer`, `number`, `boolean`, `null`.
- `enum` of strings/numbers/bools/nulls only (no objects/arrays inside enums); `const`.
- `anyOf`, `allOf` (but **not** `allOf` with `$ref`).
- `$ref`, `$defs`/`definitions` (internal only; external `http://...` refs rejected).
- `default`; `required`; `additionalProperties` — must be `false` on objects.
- String `format`: `date-time`, `time`, `date`, `duration`, `email`, `hostname`, `uri`, `ipv4`, `ipv6`, `uuid`.
- Arrays: `minItems` **only 0 or 1**.
- `pattern` regex: anchored (`^...$`) or partial match; `*`, `+`, `?`, simple `{n,m}`; `[]`, `.`, `\d`, `\w`, `\s`;
  groups `(...)`.

**Not supported** (→ 400 with details)

- Recursive schemas.
- Numeric constraints `minimum`, `maximum`, `multipleOf`.
- String `minLength`, `maxLength`.
- Array constraints beyond `minItems` 0/1 (so no `maxItems`, no `minItems: 3`).
- `additionalProperties` other than `false` (no `true`, no schema → free-form `dict` fields are impossible).
- Regex: backreferences (`\1`), lookahead/lookbehind, `\b`/`\B`, large `{n,m}` ranges. Error text:
  `Unsupported regex feature in pattern field: ...`.

## Complexity limits

Combined across **all** strict schemas in one request (every strict tool + the `output_config.format` schema):

| Limit | Value | Notes |
|---|---|---|
| Strict tools per request | **20** | Non-strict tools don't count |
| Optional parameters (not in `required`) | **24** total | e.g. 4 strict tools × 6 optional = limit hit |
| Parameters with union types (`anyOf` or `"type": ["string","null"]`) | **16** total | Exponential compile cost |
| Grammar compilation timeout | **180 s** | Final stop-gap |

Beyond these there are internal grammar-size limits → 400 `Schema is too complex for compilation.` even when each
explicit limit passes. Reduction strategy, in order: mark only critical tools strict → make params `required`
(each optional param roughly doubles part of the grammar state space; have Claude emit the default explicitly) →
flatten nested optional objects → split tools across requests/sub-agents.

Inference for Pydantic users (not stated in docs, follows from the rules): `Optional[str] = None` renders as a
not-required field typed `anyOf [string, null]`, so it likely counts against **both** the 24-optional and
16-union budgets. Prefer required fields with sentinel values (`""`, `[]`).

## Grammar compilation & 24 h grammar cache

- **First request with a new schema pays extra latency** while the grammar compiles.
- Compiled grammars are cached **24 hours from last use** (sliding), keyed per schema; subsequent requests are fast.
- Cache is invalidated by changing the **schema structure** or the **set of tools** (when JSON outputs + tools are
  combined). Changing only `name` or `description` fields does **not** invalidate it.
- This grammar cache is separate from prompt caching and free; it is also where the schema is retained (≤ 24 h).

## Injected system prompt → token cost & prompt-cache impact

- With `output_config.format`, the API silently adds an extra system prompt describing the expected format.
  - Input tokens go up slightly; billed like any system prompt tokens (it shows in `usage.input_tokens`).
- **Changing `output_config.format` invalidates the prompt cache** for that conversation thread (the injected text
  sits in the prefix). Keep the schema byte-stable across a batch if you rely on caching a large fixed system prompt.
- Strict tools: the schema is part of the `tools` prefix, so editing a tool definition invalidates the entire cache
  (tools → system → messages).
- `token_counting` works with structured outputs and does not trigger compilation.

## Property ordering

Output keeps schema order **except required properties come first, then optional ones** (each group in schema
order). Schema `{notes, name, email, age}` with `required: [name, email]` → output order `name, email, notes, age`.
If order matters (e.g. you want a short "explanation" before the "answer" field so the model commits after
reasoning), make all properties required.

## Invalid outputs — when the JSON can still be wrong

| Case | Signal | What to do |
|---|---|---|
| Safety refusal | `stop_reason: "refusal"`, HTTP **200**, tokens **billed** | Output may not match schema (refusal text wins). Check `stop_reason` before parsing. |
| `reasoning_extraction` refusal | refusal | Triggered by a property asking for the model's "thinking"/"step-by-step reasoning". Ask for a *short explanation* instead; keep reasoning in thinking blocks. |
| Truncation | `stop_reason: "max_tokens"` | JSON incomplete → retry with higher `max_tokens`. With thinking on (Sonnet 5.5 default), thinking tokens consume the same budget. |
| Enum/const capitalization | none — normal completion | Claude may change case (typically first letter of a word after a space: `"Conversation topic 3"` → `"Conversation Topic 3"`). Compare enums case-insensitively; never use enum values differing only by case. Applies to strict tools too. |

## Feature compatibility

| Works with | Notes |
|---|---|
| Batch API | 50 % discount applies |
| Streaming | Streams like a normal text response; accumulate before parsing |
| Token counting | No grammar compilation |
| Extended/adaptive thinking | Grammar applies only to Claude's direct output — **not** to thinking, tool calls or tool results; grammar state resets between sections so thinking is free-form |
| JSON outputs + strict tools together | Yes |

| Incompatible | Effect |
|---|---|
| **Citations** | 400 if citations enabled together with `output_config.format` |
| **Assistant message prefill** | Incompatible with JSON outputs |

## Migrating from the beta (`output_format`)

- Old: top-level `output_format={...}` + beta header `structured-outputs-2025-11-13`.
- New: `output_config.format`, **no beta header**.
- `output_format` is deprecated; without the beta header the API returns **400**. Python SDK ≥ 1.0 raises `TypeError`
  for `output_format={...}` on `client.beta.messages.create()` / `count_tokens()`.
- Note the naming trap: `client.messages.parse(output_format=PydanticModel)` is still the *SDK helper argument* name
  and is fine — the SDK sends it as `output_config.format`.

## Data retention

- Prompts/responses processed under ZDR; the **schema itself** is cached up to 24 h since last use.
- HIPAA: never put PHI in schemas — property names, `enum`/`const` values, `pattern` regexes are cached outside
  the PHI-protected path. (For us: never put user names/phone numbers/real answers into enum values.)

## Structured outputs vs. "forced tool as JSON extractor"

| | `output_config.format` | Single tool + forced `tool_choice` | Strict tool + `tool_choice: auto` |
|---|---|---|---|
| Guarantees shape | Yes (grammar) | Only if also `strict` | Yes for inputs, but call not guaranteed |
| Works on Sonnet/Opus 5.5, Fable/Mythos 5.1 | **Yes** | **No — 400** | Yes |
| Extra system tokens | format prompt | tool-use prompt (any/tool variant: e.g. 406–589 tokens on older models) | tool-use prompt (286 on 5.5 models) |
| Thinking before output | Yes | Skipped (forced call starts with `tool_use`) | Yes |

## UzExam notes

- **Our pattern:** `apps/content_import/ai_ops.py::claude_structured_call()` — for `claude-sonnet-5-5`,
  `claude-opus-5-5`, `claude-fable-5-1` it builds `output_config={"format": {"type": "json_schema", "schema":
  transform_schema(tool["input_schema"])}, "effort": ...}`; other Claude models keep `tools=[tool]` + forced
  `tool_choice={"type":"tool"}`. `claude_structured_result()` reads either a `tool_use.input` or `json.loads` of the
  text block. Used by essay_checker, verify_questions, latex_normalize and the regen pipeline.
- **Forced `tool_choice` (`any`/`tool`) is a 400 on Sonnet 5.5 / Opus 5.5** (`tool_choice: type "tool" and "any"
  are not supported for this model.`) — also on the token-counting endpoint. Fable 5.1 and **Mythos 5.1** too;
  `_NO_FORCED_TOOL_MODELS` currently lacks `claude-mythos-5-1` — add it if we ever route there.
- `transform_schema` drops `minimum`/`maximum`/`maxItems`/`minLength` into descriptions — **our code must re-check**
  those bounds (e.g. option count = 4, difficulty 1–5) after parsing; the API no longer enforces them.
- Never ship `dict`/free-form object fields (`additionalProperties` must be `false`) or recursive schemas; both 400.
- Keep the regen schema **byte-stable**: any schema edit (a) recompiles the grammar (first-call latency spike across
  ~35k calls/month is negligible once warm — 24 h sliding cache) and (b) invalidates the prompt cache that covers our
  ~1.5k-token fixed system prompt. Description-only edits don't recompile the grammar but *do* change the prompt.
- Always check `stop_reason` before parsing: `refusal` (billed, 200) and `max_tokens` (Sonnet 5.5 thinking shares
  `max_tokens`) both yield non-conforming JSON → treat as failed attempt, still `meter_call` it.
- Don't name a field `reasoning`/`step_by_step_thinking` → `reasoning_extraction` refusal risk; use
  `short_explanation`.
- Enum comparisons (e.g. `"verdict": ["correct","wrong","ambiguous"]`) — lower-case before comparing.
- Order: required fields come first; to make the model write an explanation before `correct_index`, keep both
  required and list explanation first.
- Batch API + structured outputs is supported (50 % off) — viable for non-urgent regen runs.
- Do not enable citations with `output_config.format` (400); web_search research calls that need citations must be a
  separate, unstructured step.

## Sources

- https://platform.claude.com/docs/en/build-with-claude/structured-outputs
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools (forced tool use table)
- https://platform.claude.com/docs/en/api/errors (Forced tool use not supported)
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-use-with-prompt-caching
