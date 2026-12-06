---
id: task-mayaz-jev-system-one-api
level: low
status: pending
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
