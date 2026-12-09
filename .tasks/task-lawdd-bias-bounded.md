---
id: task-lawdd-bias-bounded
level: low
status: pending
blocked_by: []
---

# Earn `bounded` for `bias/aarch64` today, before any proof

Progressive refinement (AGENTS.md): don't wait for the proof to claim more
than `sampled`. Run the real `bias/aarch64` cell natively on cake (M4,
aarch64; never gold) on **every** input in a stated small domain. Compare
each run bit for bit with the law's reference (`maskBias`, through the
drafted law's cross-check path or a direct port checked against it). Also
check the footprint: guard bytes around `bg`, `bl` and the inputs, the
stack below the documented scratch, and callee-saved registers.

Choose the largest domain that runs in minutes. For example: `Lq = 4`,
every `L ≤ 4`, every `seg ∈ {−1, 0, 1, 2}^L`, and every
`pos ∈ {0..130}^L` (or a range that covers the 64-window edges from both
sides), and `ld ∈ {Lq, Lq + 1, Lq + 4}`. Write the domain down exactly,
because the label claims every input in it and nothing beyond.

Done when the run is reproducible with one command, the domain and the
count are in Evidence, the ledger records `bounded` evidence for the cell
(or, if the ledger has no kind for it yet, a committed artifact plus a
note for [task-ilk-honest-labels](task-ilk-honest-labels.md)), and a
mutation (window 63) is caught.
