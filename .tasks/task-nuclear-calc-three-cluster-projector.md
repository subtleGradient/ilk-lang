---
id: task-nuclear-calc-three-cluster-projector
level: low
status: done
blocked_by: []
---

# Test the two readings of the α–α forbidden-state projector

Gate 1 of [the gates note](../nuclear/decision-records/calculator-planning-gates.md). NG lines
958–961 (`d2bda8d`; recheck at `01ada1f`) state 2n_r + L < 4 exclusion but display a projector
removing only 0s and 0p. Feed normalized 1s and 0d states (oscillator number 2) through both
readings; report which operator M04/M05 actually implement. Preserve both readings; no tuning
between them.

Done when a results file states the operator each source and script uses, the numerical effect on
the α–α pair energies, and a question is posted on #106 if unresolved.

## Evidence

- Results: [alpha-projector.md](../nuclear/theory/results/alpha-projector.md); code
  [alpha_projector.py](../nuclear/theory/machines/alpha_projector.py); raw
  [pair.json](../nuclear/theory/results/alpha-projector-work/pair.json). Run on `cake`, 175 s,
  204 MB peak.
- NG L958–961 are unchanged at `01ada1f`. 1s and 0d pass the displayed Π_A (⟨χ|Π|χ⟩ = 1) and are
  annihilated by the text Π_B (< 1e-31).
- The Brink [det B]⁴ norm kernel used by M04/M05 gives μ_N = 0, 0, 0, 0, 3/4, so exact
  antisymmetrization is the text rule. No script implements either projector explicitly. The
  M04 point-α Hoyle solve has none at either pin.
- ⁸Be 0⁺ with the d2bda8d V_BO text curve: +0.249 (none), +0.378 (A), ≈ +0.60 MeV broad (B).
  The 2⁺ moves only under B (+0.24 MeV). Root indexing (#108) leaves no localized 0⁺.
- Unresolved part asked on #106:
  https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7477127379
