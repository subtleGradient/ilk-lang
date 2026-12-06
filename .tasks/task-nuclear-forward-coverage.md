---
id: task-nuclear-forward-coverage
level: low
status: in-progress
blocked_by: ["task-nuclear-pilot-nucleus", "task-nuclear-worker-pool"]
---

# Test what generalizes beyond the calibration cases

Use a small, declared holdout of nuclides and energy states with pinned
evaluated data. For energy levels and half-lives, distinguish measured
values, bounds, unknown entries, and stable states. Check whether the same
case schema, laws, uncertainty rules and gas meter still work. Estimate
time and memory at larger coverage on available hardware and demonstrate
the portable baseline on a second available device class if one is reachable.

Done when the coverage matrix and replay evidence support expanding or
narrowing the domain and identify which observables still need a different
model, contract, or dataset.
