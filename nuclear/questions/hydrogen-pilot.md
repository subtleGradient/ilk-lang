# Freeze a fair first hydrogen line replay before the lane runs the comparison

Decide **only** the ¹H atomic pilot, not H→D transfer. The target is already
public and seen in `nuclear/data/refs.toml` and [`nuclear/refs/codata22-hydrogen-theory.md`](../refs/codata22-hydrogen-theory.md).
This is replay/development. Do not compute or tune on new residuals in the debate.
Prior: use the 1S–2S electronic hyperfine centroid in Hz in the rest frame,
reporting implementation fidelity to a Coulomb model separately from its
error against spectroscopy. A reduced-mass conventional calculation, a
radial finite-difference calculation under the same model, and the *actual*
infinite-mass formula in the d2bda8d cheat sheet are distinct methods. Missing
corrections are not numerical integration error. Do not silently add a
reduced mass to the upstream model. CODATA-adjusted R∞ makes this an exposed
input path, not independent prediction; a portable conventional higher-order
calculation is useful if justified, never a requirement to match 10 Hz.

Give exact reference row and source, conventions, allowed constant rows and
their dependencies, sign and unit conversion, equations and file lines at
upstream revision d2bda8d83b861568d0b79c8ab5d3c7d25769c766. Specify numerical
and use tolerances with different purposes, grid boundary and convergence
checks for both eigenvalues (not just 1s), uncertainty/omission rule, time
and gas caps on cake and tosh with treatment of opaque calls. Name conditions
for abstention, noncomparability and miss. Keep a no-route record for cb149d3,
do not treat that snapshot and the later formula as the same baseline.
Deliver a compact contract an implementer can freeze without making scientific
choices after comparison. Cite verified values only; explicit gaps are fine.
