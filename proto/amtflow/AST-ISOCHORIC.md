# Does skew stress force the continuous velocity to preserve volume?

## Freeze · 2026-12-12

Independent source challenge to the [retrospective](COMPRESSIBILITY-RETRO.md).
Pin [02617fb](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378),
subtree `7b8736a85ba4f2066972d6a08726605353ce18c8`. Apply
[relativistic admission](../../.tasks/task-shatter-relativity.md) as a falsifier
only. No solver, inference of stability, or campaign. OURS: test implications
in smooth patches, units c=1. [Exact checker](shatter/ast_isochoric_check.py),
SymPy 1.14.0 on cake; no tolerance. Require every identity and signed
counterexample below, otherwise stop and record the discrepancy.

1. On a cylindrical annulus, constant axial slip and `h=±a sqrt(x²+y²)`
   give identical constant loaded tensor (including nonzero skew), opposite
   nonzero total divergences. Test both tensor divergences and skew closure.
2. In flat spacetime on `r²>|C|`, steady `v=C/r²` has zero spatial
   divergence but expansion `−2γ³v³/r`. Constant lab label density works,
   constant proper density and PP's steady dynamic-density flux fail for
   nonzero C. Reverse control: `u^r=C/r²` preserves proper volume but
   `div v=2v³/r`. Test both signs. Also test the same coordinate profile
   against physical spatial and spacetime measures if the symmetric metric
   is physical, `q=1−v²>|v|` at `r=1,C=±1/2`.
3. Flat compressible perfect fluid control `e=3p=3n^(4/3)`: rigid rotation
   inside the light cylinder with `n=γ³` has zero expansion and balanced
   pressure, while a longitudinal sound wave about rest in the same law
   has nonzero divergence. Require linear number, energy and momentum balance.
