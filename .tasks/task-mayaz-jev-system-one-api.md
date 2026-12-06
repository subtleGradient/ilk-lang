---
id: task-mayaz-jev-system-one-api
level: low
status: done
blocked_by: []
---

# Serve MayaZ through a Jev-compatible System One HTTP API

Expose `POST /v1/systemone` over the ILK-backed MayaZ model. Start from the
[vendored System One reference](../proto/refs/mayaz-src/server/app/systemone.py)
and its [contract tests](../proto/refs/mayaz-src/tests/server/test_systemone.py).
Verify the wire contract against Jev client requests or published examples
before calling it compatible; record any differences.

Accept one shared state and a map of question IDs. Preserve `choice`,
`noul`, and `score` semantics, answer IDs, probabilities, confidence fields
where applicable, and the expected `model`, `usage`, and `runtime`
envelope. Match the client's validation and error behavior for malformed
and unsupported requests. Route inference through the existing Mayaz path
and reuse model handles safely across requests.

Done when an existing Jev client can use the local endpoint by changing
configuration alone, with end-to-end cases covering each question type, a
multi-question request, and validation failures. Document how to launch the
server and include a working example request.

## Evidence (2026-12-06, gold: M1 Air, Linux aarch64)

- `proto/systemone/server.py` serves `POST /v1/systemone`, plus `/v1/models`, `/decide`, `/healthz`, `/readyz`,
  and `/model`. It uses stdlib `ThreadingHTTPServer` over `mayaz_ctypes.Model` (bin/linux-aarch64-t8103,
  cpu engine) through a pool of reusable handles, one decision per handle at a time.
  The README covers launch, the example request, and the compatibility record.
- Contract sources: the vendored reference; the published TypeSafe OpenAPI spec (api.typesafe.ai/openapi.json
  v0.2.0), docs.typesafe.ai, and jevstation.com/docs; typesafe-sdk 0.7.6 from PyPI (the published Jev client).
  Differences are listed in [proto/systemone/README.md](../proto/systemone/README.md). Added from the published contract: score `legend`;
  null/structured instructions and criteria; zstd/gzip bodies; `/v1/models`; FastAPI-shaped 422.
  Kept from the reference: a minimum of 2 options/levels, at most 50 questions, `runtime`, noul `probabilities`,
  and any `model` accepted. Not served: box, assets, and multipart.
- `TYPESAFE_SDK_PYTHON=<sdk venv> proto/.venv-ref/bin/python -m unittest -v proto/systemone/test_systemone.py`:
  20 tests OK in 1.2 s. The 10 ported reference tests pass. The 9 published-contract tests cover legend, the
  quick-start three-type request, null/structured entries, 422 shapes, 404/405/415, zstd, API key, models,
  and 8 concurrent requests agreeing. The SDK end-to-end test runs unmodified typesafe-sdk with only
  `TYPESAFE_BASE_URL` and `TYPESAFE_API_KEY` set; it covers each type, a three-question request with a
  zstd-compressed body (>1 KiB), `models.list()`, and three 422 validation failures surfaced as
  `TypeSafeUnprocessableEntityError`.
- Standalone launch on port 8079 with curl: the README example returned 200 (142 input tokens, 80 ms, rss 177 MB);
  a one-label choice returned 422 with `loc ["body","questions","q","criteria"]`.
- Not run: the gpu, auto, and npu engines through the server (the cpu engine was the only one exercised), and
  the TypeSafe JavaScript SDK.
