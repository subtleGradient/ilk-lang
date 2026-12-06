---
id: task-mayaz-web-contract
level: low
status: done
blocked_by: []
---

# Define the Mayaz browser contract and evidence

Inspect the existing C99 model, text/tokenizer path, golden fixtures, ILK
checker and build conventions. Design a browser-facing API for loading
weights and tokenizer assets, making text decisions with probability
distributions, reusing and releasing a model, selecting an engine, and
reporting the engine actually used and fallback reasons. Specify asset
provenance and licensing, configurable local or served assets, memory and
download costs, and a clear failure when assets are missing. Do not require
a native shell, Python, or a remote inference service in the browser.

Define repeatable browser tests against the existing golden/reference results,
including tokenization parity, logits/probabilities, declared tolerances,
model/build identity, and browser/device details. Decide how browser evidence
relates to `ilk check` and `proto/ledger.json`: demos alone are not checker
evidence, and an unrelated native PASS must not certify a browser artifact.
Coordinate with the existing capability and platform-manifest tasks without
assuming their completion.

Done when the design and commands are documented and the implementation tasks
have a common API, asset strategy, and verifiable acceptance criteria.

## Evidence (2026-12-06, gold)

- Contract: [`proto/mayaz.ilk/web/README.md`](../proto/mayaz.ilk/web/README.md) (API: `load`/`loadInWorker`, `decide`/`logits`/`render`/`tokenize`/
  `poison`/`close`, `info.engine {requested, actual, fallback}`, `MayazError` codes; asset manifest
  `proto/mayaz.ilk/web/assets.json` with URL, bytes, sha256, source, license; memory/download costs; the test table
  with tolerances = `decide`'s `\ev` (abs 1e-4, no flips) plus exact tokenizer/render parity and probs abs 2e-4;
  browser evidence kept in `web/evidence/`, never in `ledger.json`, valid only for the recorded wasm/asset hashes).
- The implementation tasks share it: `task-mayaz-web-wasm` implements it (done), `task-mayaz-web-webgpu` plugs in
  as engine `webgpu` (currently reported unavailable with a reason, not in `AUTO` until its own browser evidence),
  demos use `loadInWorker`.
