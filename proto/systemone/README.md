# System One API over ILK MayaZ

`server.py` serves `POST /v1/systemone`, the TypeSafe/Jev System One contract, over the MayaZ-17M primitive
through `proto/mayaz_ctypes.py` (pre-built `mayaz.ilk/bin/<platform>/` libraries). Stdlib only
(`ThreadingHTTPServer`); runs in the NumPy env.

## Launch

```sh
proto/.venv-ref/bin/python proto/systemone/server.py --port 8077            # cpu engine, one model handle
proto/.venv-ref/bin/python proto/systemone/server.py --engine auto --handles 2
```

Environment equivalents: `MAYAZ_HOST`, `MAYAZ_PORT`, `MAYAZ_ENGINE` (`cpu | gpu | auto | npu`),
`MAYAZ_HANDLES`. `MAYAZ_API_KEY` makes the server require `Authorization: Bearer <key>` (otherwise any key or
none is accepted). Request text is never logged.

## Point a Jev client at it

The TypeSafe SDKs take the base URL from configuration, so no code changes:

```sh
export TYPESAFE_BASE_URL=http://127.0.0.1:8077 TYPESAFE_API_KEY=local
python my_existing_typesafe_app.py
```

## Example

```sh
curl -s http://127.0.0.1:8077/v1/systemone -H 'Content-Type: application/json' -d '{
  "model": "jev-latest",
  "state": "I was charged twice for my subscription this month. Please refund the extra charge.",
  "questions": {
    "billing": {"type": "noul", "instructions": "Is this message about billing?"},
    "tone": {"type": "choice", "instructions": "What is the tone of this message?",
             "criteria": {"angry": "An upset or hostile message", "calm": "A neutral or polite message",
                          "excited": "An enthusiastic or eager message"}},
    "urgency": {"type": "score", "instructions": "How urgent is this message?",
                "criteria": ["Can wait", "Needs attention this week", "Needs attention today"]}}}'
```

This returns (on gold, cpu engine, 2026-12-06):

```json
{"model": "mayaz-17m",
 "answers": {
  "billing": {"type": "noul", "noul": 0.127, "probabilities": {"true": 0.127, "false": 0.873}},
  "tone": {"type": "choice", "choice": "angry", "probabilities": {"angry": 0.484, "calm": 0.129, "excited": 0.387},
           "confidence": 0.226},
  "urgency": {"type": "score", "score": 0.862, "probabilities": {"0": 0.294, "1": 0.551, "2": 0.155},
              "confidence": 0.326, "legend": {"0": "Can wait", "1": "Needs attention this week", "2": "Needs attention today"}}},
 "usage": {"input_tokens": 142, "output_tokens": 0},
 "runtime": {"server_ms": 80.0, "rss_mb": 177.2, "hwm_mb": 177.2, "ep": "CPUExecutionProvider", "engine": "cpu"}}
```

The answers are MayaZ-17M's, not Jev's. The API is compatible; the model quality is not.

## Tests

```sh
proto/.venv-ref/bin/python -m unittest -v proto/systemone/test_systemone.py
# also run the real TypeSafe SDK end to end (a Python >= 3.10 with `pip install typesafe-sdk`):
TYPESAFE_SDK_PYTHON=/path/to/sdk-venv/bin/python proto/.venv-ref/bin/python -m unittest -v proto/systemone/test_systemone.py
```

`Reference` ports the vendored `refs/mayaz-src/tests/server/test_systemone.py` one for one. `Published` covers the
public contract. `SDK` runs `sdk_e2e.py` under typesafe-sdk with only `TYPESAFE_BASE_URL`/`TYPESAFE_API_KEY` set.

## Compatibility record

Sources: the vendored reference `refs/mayaz-src/server/app/systemone.py`; the published OpenAPI spec
(`api.typesafe.ai/openapi.json`, v0.2.0), docs.typesafe.ai, jevstation.com/docs; typesafe-sdk 0.7.6 (PyPI), all
read 2026-12-06.

Matches the published contract (verified with typesafe-sdk 0.7.6):
- Request `{model, state: string|object|array, questions: {id: question}}` with `choice`, `noul`, and `score`.
  `instructions` and criteria entries may be a string, an object, an array, or null (score levels can't be null).
  Structured values reach the model as compact JSON, the same way the renderer writes a JSON state.
- Answers: noul `{type, noul}`, choice `{type, choice, probabilities, confidence}`, score
  `{type, score, probabilities, confidence, legend}`. `legend` is not in the reference; the SDK requires it.
- `usage.{input_tokens, output_tokens}`. Input tokens count every forward pass; output tokens are 0.
- 422 `{"detail": [{loc, msg, type, input?}]}` for validation failures, the FastAPI/TypeSafe shape.
- Request bodies with `Content-Encoding: zstd` or `gzip`. The SDK on Python 3.14 zstd-compresses bodies of 1 KiB
  or more. The 3.12 NumPy env has no `compression.zstd`, so the server falls back to `zstandard` and then to
  `/usr/bin/zstd`, and returns 415 when none of them is available.
- `GET /v1/models` for the SDK's `client.models.list()`.

Kept from the reference, unlike the published API:
- Choice needs 2–255 labels and score needs 2–10 levels. The published API accepts 1. The reference rejects 1,
  and a MayaZ temperature needs at least 2 options.
- Up to 50 questions per request; the published API states no limit (JevStation allows 12). The reference limits
  also apply to state (20,000 characters), instructions (1,000), labels (80), and descriptions (500). Structured
  entries are measured as JSON. `<OPT>` and `</OPT>` are reserved.
- Noul answers also carry `probabilities` (extra field; the SDK ignores it). Responses add `runtime`
  (`server_ms`, `rss_mb`, `hwm_mb`, `ep`, `engine`).
- Any `model` string is accepted and the response reports `mayaz-17m`. TypeSafe rejects unknown model names.
- A request the renderer can't fit returns 422 `{"detail": "request too long for this server: ..."}`. The ctypes
  path has no per-pass token budget or upstream token-budget tournament; it uses the renderer's own fit.

Not supported: `box` questions, `assets`/images, and `question_set_id` (JevStation) return 422; multipart bodies
return 415. The `TypeSafe-Danger-Zone-*` headers are ignored. The JavaScript SDK has not been tried. JevStation's own endpoint is a different contract
(`/api/v1/systemone`, answers wrapped in `data` with `credits`) and is not served here.
