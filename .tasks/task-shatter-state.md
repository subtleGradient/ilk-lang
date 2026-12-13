---
id: task-shatter-state
level: low
status: done
blocked_by: ["task-shatter-channels"]
---

# U1, U4, U5 · What information determines the next physical observation?

Start from the [same-tensor witnesses](../proto/amtflow/AMT-SPIN-FLUX.md#same-a-same-u-same-stored-state), [topology](../proto/amtflow/AMT-TOPOLOGY.md) and [thermal history](../proto/amtflow/SC1-RELAX.md). Distinguish equal skew field, equal U, equal stored state and physical equivalence. Under orthogonality **and** fixed load split, seek a same-U counterexample or a uniqueness condition. Check source constraints, transport, frame, boundary data and actual observables, not just a choice of potential.

For each ambiguity compare absence, derived constraint, independent history and nonphysical observable. At q→0 separate failure of a chart, loss of order and missing material. Do not store a new variable just because a formula refers to it.

Done with matched-history or exact witnesses, a reconstruction/ambiguity table by assumption, and the smallest remaining state alternatives with a discriminating measurement. A scoped impossibility is a result.

## Evidence · 2026-12-12

**Done, as a scoped result.** [AMT-STATE](../proto/amtflow/AMT-STATE.md) · [checks](../proto/amtflow/shatter/amt_state_check.py) 6/6 OK on tosh (exact; 6/6 mutations caught).

- **W3 (exact):** same U, same split (`|L|`, `|R|`) and orthogonal pairs with `|Dλ| > 0` on both lifts, plus Faraday-consistent data.
  - The proposed face powers, `S_a` couple and `T_c` differ between the lifts.
  - `P_c(U−η)`, κM and PP 155's radius agree.
   - This construction uses a special profile (`Λ′P = κ₀Λ²`); global isolation is unproved.
- **Uniqueness conditions:**
  - First-order variations are β-remaps.
  - The Hamilton–Jacobi boundary argument: the same R on a surface transverse to R fixes R on its R-line tube.
  - The missing datum is therefore boundary or history data plus a sign.
- **H1 (exact, R1):** equal density and stress, unequal heat, energy density and wave speeds. An isotropic single-q reading cannot carry it.
- **Supporting results:** ambiguity table by assumption; q→0 split into chart, order and material; four smallest state alternatives with discriminating measurements.
- **Open:** whether the split is observable through CM's channel inertias; physical equivalence of same-U lifts, which needs a lift law.
