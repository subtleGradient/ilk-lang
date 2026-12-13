# AT26 independent review: radial phase versus radial symmetry

## Freeze

Audit [AT26](AMT-OPTICAL-LIFT.md) draft blob
`5a81e90364460eb79d905c0fa74f30e3ca1ec3ef` against the
[AT25 radial objection](AMT-OPTICAL-TRIAD-REVIEW.md#the-absent-radial-probe)
at `b8ced4d`. Analytic spatial test only.

1. Require actual local Clebsch data with the claimed constraints,
   including the slip divergence and fixed shifted scale. Check the
   order of limits and both signed amplitude freedoms.
2. Attempt to recover the frozen obstruction for a variable envelope.
   Track the fast and slow derivatives and test the axisymmetric control.
3. Independently eliminate the orthogonal chart variables in three
   dimensions. Test both asymptotic exclusions and their scope.
   No dynamical or [physical admission](RELATIVITY.md).

## Verdict · pass with a scope correction to AT25 · freeze `12bbf94`

**A radial phase need not have a radial envelope.** The frozen curl
and axisymmetric statements in AT25 stand. Extending “a longitudinal
addition cannot help” to all fixed-norm spatial lifts would be false.
AT26 realizes both pairs at one event under the velocity ledger.
Maintained gradient orthogonality rules out their regular oscillatory
magnetic entries even when the unobserved velocity is unrestricted
in size at linear order.

### Construct the data from a single potential

On a local angular chart take `β=θ+εt(ρ,θ)` (t is a spatial
variation, not time) and set

    l=m/|grad β|,    r=l grad β,    d=C grad β × ẑ.

This is a subfamily of AT26 with `U=C|grad β|`. The rotated gradient
has zero divergence, r has norm m, and both planar vectors are
perpendicular to each other and to `curl r`. With slip identified
with d, no other loads and `P=0`, Q is constant and `B=curl r`.
For each finite N take real variations on a compact subpatch with
strict background `q>0`; continuity keeps the chart regular and q
positive for sufficiently small ε. Differentiating at zero gives

    w=mρ t_ρ,    ρv=C t_θ,    δd_θ=−C t_ρ,
    δr_θ=0,      Z=−w_θ/ρ=−m t_ρθ.

Thus choose `t_ρ=w/(mρ)` by integration from `ρ₀`. The free trace
`t(ρ₀,θ)` need only have the following angular derivative:

* Angular: `ρ₀ v₀ exp(−iNθ)/C`. With `w=ρZ/(iN)`, integration
  gives `ρv=ρ₀ v₀ exp(−iNθ)−(C/m)(ρ−ρ₀)Z`.
* Radial: `−Z₀/(iNm)`. With the stated radial w, integration gives
  `ρv=−CZ/(iNm)` including its integration constant.

These recover the full linearized fields, not just their values at
the event. The trace can be chosen locally; no periodic continuation
is needed. With `k=−θ̂`, the independent slip entries are `v₀`
and `Cw₀/(mρ₀)` respectively, each freely signed relative to `Z₀`.
The unwanted slip components are uniformly `O(1/N)` in value,
not necessarily in first derivative. Linearization precedes the
frequency limit: e.g. `∂ρ(ρ cos λ)/ρ` in the exact curl can carry
an `O(N ε²)` correction for the radial family.

### Where the symbol loses information

For `δr=A exp(iN(ρ−ρ₀)) ρ̂`, the fast term is identically zero
since `ρ̂×ρ̂=0`. The entire axial curl comes from `−A_θ/ρ`
times the phase. Setting `A=w₀−ρZ₀θ` therefore works even at
`w₀=0`. The freedom is in the angular derivative, not the value
of w. Setting `A_θ=0` restores the exact AT25 zero; requiring the
whole velocity envelope to be `O(1/N)` in slow C¹ likewise loses
the order-one Z. A purely longitudinal **phase polarization** here
is not an exact gradient field. With `d·r=0`, the slip envelope
also varies with angle: independent event values do not imply an
arbitrary pair of envelope functions or an eigenvector relation on
the patch. No lifted evolution or induction matching follows.

### Independent orthogonality test

For the stronger [chart requirement](AMT-ORTHOGONAL-SOURCE.md),
allow `t=δβ` to depend on z and vary l independently. Locally the
background can be normalized to `l=mρ, β=θ`: parallelism first
gives `β=f(θ)` and orthogonality then makes `f′` constant.
Fixed norm implies `δl=−mρ t_θ`. Linearizing `grad l·grad β=0`
gives `m t_ρ+∂θ(δl)/ρ²=0`, hence

    ρ t_ρ=t_θθ,    w=m t_θθ,    ρZ=−m t_θθθ.

No z derivative enters these components. Consequently
`ρ ∂ρ(ρZ)=∂θθ(ρZ)` independently of the slip construction.
For `ρZ=a_N exp(iNφ)` with uniformly bounded slow C² amplitudes,
`φ=−θ` gives `N²|a_N|≤O(N)+O(1)` and `φ=ρ−ρ₀` gives
`Nρ|a_N|≤O(1)`. Neither permits a nonzero leading entry off axis.
In contrast an angular Fourier mode of `ρZ` can vary radially as
`(ρ/ρ₀)^(−N²)`; its radial derivative at unit amplitude violates
the bound. The exclusion is for regular probes at fixed Q and
zero shift variation, not all spatial variations or a time law.
