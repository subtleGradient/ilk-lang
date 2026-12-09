---
id: task-lawdd-bias-bounded
level: low
status: done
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

## Evidence (2026-12-09)

Label earned: **`bounded`** for `mayaz:bias/aarch64` on `darwin-arm64` (cake, M4), cell hash `ade5b4c46ffb9b9e`. Not `proved`.

Reproduce (one command, on cake, never gold): `tools/ilk-remote cake -- ilk-python proto/mayaz.ilk/laws/bias_bounded.py`.
Files sit beside the law's cross-check: [bias_bounded.py](../proto/mayaz.ilk/laws/bias_bounded.py) (driver),
[bias_bounded.c](../proto/mayaz.ilk/laws/bias_bounded.c) (harness, asm trampoline, C port of `maskBias`),
[bias_bounded.result.json](../proto/mayaz.ilk/laws/bias_bounded.result.json) (artifact: domain, count, time, cell hash,
toolchain). They sit with `bias_xcheck.py` because they check this law; they need no Lean.

Domain, exactly: `Lq = 4`; `ld ∈ {4, 5, 8}`; `L ∈ {0..4}`; `seg ∈ {-1,0,1,2}^L`;
for `L ≤ 3`, `pos ∈ {0..130}^L` (every value); for `L = 4`,
`pos ∈ Q^4` with `Q = {0,1,2,3,31,32,33,62,63,64,65,66,67,96,127,128,129,130}`.
Count: **513,080,343 runs, 0 failures, 169.8 s** (harness time; 164 s on the first run).
Nothing outside this domain is claimed (no `Lq > 4`, no `pos > 130` or negative, no `L = 4` pos outside Q).

Per run: every bg/bl cell (`m, j < Lq`) equals the C port bit for bit; 64-byte guards around bg, bl, pos, seg and the
bytes past each region are untouched (guard pattern alternates per run); padding columns `Lq..ld-1` keep their poison;
the alternate stack below the 8·Lq scratch and above the entry SP is untouched; SP, x18, x19–x29 and d8–d15 (loaded with
sentinels) are restored; inputs are unmodified.

Port verified against the reference: the C port equals NumPy `mask_bias` (which `bias_xcheck.py` ties to the Lean
`maskBias`) on the `\ev` cases, the xcheck edge cases and 400 seeded random cases, both layers, every cell.
The cell is assembled the way ilk's unity build includes it (`.set ILK_MACHO, 1`, then `.include impl/aarch64/bias.s`).

Mutants, each assembled from a copy and each caught: window 63 (`bl value`), clobber x19, clobber d8,
stack write below the scratch, write one float before bg.

Limits: reads outside `pos[0:L]`/`seg[0:L]` are only detected if they change the output (no page-protected reads);
x30 is not separately checked (a changed x30 would not return here). The ledger has no `bounded` kind, so no ledger
record was written; the artifact above stands in. For [task-ilk-honest-labels](task-ilk-honest-labels.md): add a
`bounded` evidence kind that holds `{cell, platform, cell_hash, domain, cases, seconds}` as in the artifact's fields.
