---
id: task-lawdd-colscale-fmul
level: low
status: pending
blocked_by: []
---

# Put FMUL, FPCR and the four-register loads and stores in the Lean model, and test them on hardware

Four encodings, by Arm's id: `FMUL_asimdsame_only` (`.4S`), `LD1_asisdlse_R4_4v`, `LD1_asisdlsep_I4_i4` and `ST1_asisdlsep_I4_i4`
(`.4S`). Follow "Adding an instruction" in [the model's README](../ilk/lean/IlkLean/A64/README.md). Admit nothing else.

- **The product** is integer arithmetic in core Lean. [fmul.py](../proto/notes/lawdd-retro-2/fmul.py) is a 20-line draft that matched gold
  on a million pairs. It is scratch work: write the Lean version from Arm's `FPMul` pseudocode, and cite it. Keep the rounding step
  separate, because add, subtract and fused multiply-add will use it too.
- **FPCR** becomes part of `State`, since it now changes results. FMUL is defined only when the bits that matter are 0 (AH, FIZ, NEP,
  RMode, FZ, DN, and the trap enables); otherwise it is a fault. No admitted instruction writes FPCR: prove that, as `exec_x` does
  for registers. FPSR stays out, by name.
- **The hardware test** needs: every pair from an edge pool (zeros, subnormals, both sides of the normal border, ones and their
  neighbours, the largest finite, infinities, quiet and signalling NaNs, both signs); products aimed at ties, the subnormal border and the
  overflow border; at least 10 million lane products; FPCR set to 0 before each case and compared after. Then the same cases under
  round-to-zero, flush-to-zero and default-NaN, each of which must **fail**.
- **Teeth:** plant at least six bugs and show each is caught. Include ties rounded up, results below the normal range flushed, double
  rounding, NaN operands swapped, and infinity times zero.
- Compare the Lean product with NumPy on tosh too (a different vendor's chip). Payloads of NaNs may differ there.

A change to `State` voids both proofs. Re-prove `bias` and `gather` with `--fresh` and say what had to change.

Record start and end times, and generated tokens: `opencode api GET /api/session/$OPENCODE_SESSION_ID`, `output` plus `reasoning`,
at the start and at the end. Predicted: 70 trusted lines, 40 minutes. **Stop and report** at 200 trusted lines, 90 minutes, or any mismatch
you can't explain.

Done when the diff test passes on cake for all 38 encodings, the admission is in [ADMISSIONS.md](../ilk/lean/ADMISSIONS.md), and both proofs
check again on cake and tosh.
