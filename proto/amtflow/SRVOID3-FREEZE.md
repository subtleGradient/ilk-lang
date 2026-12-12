# SRVOID3 — full volume challenge, frozen before dynamics

2026-12-12. Carry [SRVOID](SRVOID.md) into a periodic 12³ cube.
All three coordinates, momenta and force components evolve. Replace
both kernels by W_h=21/(2πh³)(1−r/h)⁴(1+4r/h) for r<h, zero outside.
Keep h=.8 and 1, A,B,τ and canonical kinetics unchanged. ρ̄=.46,
equal masses on a uniform FCC crystal, four sites per conventional
cell, translate all sites by a/4 on each axis (a=12/n). Initially
equilibrated memory. Same radial physical velocity as the .30 winner,
radius 4 about (6,6,6), compact in z too. No density seed or spin.
Compare rest. This is a proposed 3D analogue, not a 3D AMT law.

Static lattice sums before this freeze: n=16 gives short density
.4960, wide .4737, virial −.1835; n=20 gives .4737, .4628, −.2387.
Both tensile but different from the continuum .46, −.2765. Avoid
n=12 (short self term already exceeds b). No dynamics used to select.

* Screen n=16 (16,384 parcels), dt=1/32 launch, rest and dt=1/64
  launch to t=24. Challenge n=20 (32,000), dt=1/32 launch and rest
  through 24. Require every endpoint and drift speed <1, negative
  initial virial, full-step |Δ(E+loss)|/E₀≤.002 and canonical momentum
  residual ≤1e−8. Any nonfinite or resource failure unresolved, save
  prior state. Reject attribution if rest has certified vacuum or
  converts >1% E₀ to kinetic plus loss. Record density spread, kinetic
  fraction and loss. Compare early peaks and event times; not identical
  trajectories after nonlinear growth.
* Every .5, use nearest center d on the entire periodic cube. Cubic
  voxels pitch p=1/8, pad=√3 p/2. d>1+pad certifies completely empty,
  d≥1−pad covers every possibly empty voxel. Exclude 26-connected
  possible components that wind or have lifted extent ≥6 on any axis.
  Require 6-connected witnesses of volume ≥4π/3 and peak d≥2 (a
  genuinely empty open ball of radius ≥1). Unique mutual positive
  overlap only; misses, splits, merges reset. No slices. Also report
  smaller enclosed witnesses, spanning regions, max d and d+pad bound.
* If neither grid ever witnesses vacuum in the screen, stop there.
  Otherwise extend both standard launches and corresponding quiet
  controls through t=48 unless the rest falsifier has already fired.
  If either standard launch has a qualified track reaching 48, extend
  both and quiet controls to 96. Independent dt check stays at 24.
  Require same qualified track through last 16 units, max/min volume
  ≤1.5 and |first-to-last four-unit mean drift|≤15% at each grid,
  mean volumes within 20%; kinetic peak ≤10% E₀ separate. Anything
  shorter than 96 is a screen, not a persistence pass. No claims
  of self-binding, circulation or continuous unsampled survival.
