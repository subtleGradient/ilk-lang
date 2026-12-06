---
id: task-mayaz-web-contract
level: low
status: pending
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
