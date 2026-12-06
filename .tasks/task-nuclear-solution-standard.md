---
id: task-nuclear-solution-standard
level: low
status: done
blocked_by: ["task-nuclear-working-rule"]
---

# Standardize solution documents

Choose a durable location and publish one versioned Markdown template shared
by all cases. Include problem ID and revision, observable and domain, inputs,
units and conventions, model and assumptions, derivation or algorithm,
reference provenance, fit versus held-out data, accepted output form and
tolerance, and known limitations. Record the reproducible command, code and
data revisions, observed error, uncertainty, gas schedule and gas used,
wall-clock timing protocol, and hardware and software details. Link to the
contract, raw results and checker evidence. Put each alternative in its own
receipt under the same case ID; report missing or incomparable results.

Done when a filled example and a blank template show how to reproduce a result
and compare different theories or algorithms under the same question.

## Evidence

Published blank contract/receipt and two filled attempts at `nuclear/solutions/v1/` (972f312). Followed the paired Astra synthesis (`4e8ec39`, FINAL; no DISSENT): authenticate reference identity before comparing methods; keep costs separate from accuracy. On gold, from `examples/toy-centroid`, `sha256sum -c SHA256SUMS` matched all nine artifacts and `python3 -B verify.py` replayed both outputs byte-for-byte. Both same-byte substitution tests denied the affected accuracy claims; swapping a timed output invalidated only wall evidence. Resource numbers in the example are synthetic, not benchmarks. The standard remains UNRATIFIED.
