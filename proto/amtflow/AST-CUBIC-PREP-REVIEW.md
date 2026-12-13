# Does the CP1 release survive the exact finite actuator?

## Analytic freeze

Review [CP1](AST-CUBIC-PREP.md), draft blob `7dc2711ccb59d77c5b0d35d5373ee6c913d45d6f`.
Use its bounded sine law, both masses, fixed positive finite proper
relaxation time, flat lab slice, `M=g=1, λ=8`. OURS under the
[source distinctions](RELATIVITY.md); no run or physical admission.
Reject if label advection or energy balance requires a second actuator,
if smooth cutoff loses the material domain, or if a periodic mode,
nonlinear remainder or box edge can swamp the **signed** gap for every
finite scale choice. Check both signs, first harmonic alone and the
phase tolerance against the exact scalar functional. Require strict
inequalities, no numerical tolerances. Stop at smooth release; no
large-time or large-relaxation-time inference.

## Verdict after `2593d8e`

**Pass for the scalar inequality on the release slice.** The sign
survives, but reversal need not preserve charge magnitude. There is
a counterexample to strengthening the averaged one-harmonic control
to *zero actual charge*. It does not cross the threshold in CP1's
scale regime.

### Mechanical audit

Write `P=∂x labels`, `a=∂t labels`. The two transverse cutoff
derivatives enter the first row of P but not its determinant or
`P⁻¹a`. Thus `h=P(I−vvᵀ)Pᵀ`, `v=−P⁻¹a`, `s²=n²−ζ²p_t²/k²`.
The density excess in the lab is an exact spatial derivative.
Uniformly `P−I=O(ε)`, `v=O(ε/k)`. In [R1](SC1-RELAX.md#2-state-and-algebraic-rates)
this gives `C−I=O(ε)`, then `γ−I=O(ε)` by integration in proper
time and `χ=O(ε²)≥0` by the square production law. The elastic
trace approaches three and `s→1`, inside the [C3 margins](AST-CUBIC.md#all-directions-including-anisotropic-material)
for both masses. No bound on strain gradients was used.

Including H in the material energy, the [stress product rule](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter)
gives `u·div T_m = production − s Dχ − H_U·DU`. Hence the plus
sign in CP1's force is necessary and sufficient; wave stress restores
`div T_total=f`. Outside the enlarged box the stationary trajectories
retain their initial memory and heat, and `H=H_s=H_U=0` even under
outgoing waves. The force is spatially compact. At identity during
the dwell `f_sp=−α div(dev γ⁻¹)+α grad Φ`, generally nonzero despite
zero power. Abrupt truncation alone fails smoothness.

For a smooth cutoff, continue that explicit dwell formula using
held R1, then taper **the prescribed spatial force**, letting the
body move. In the [first-order reduction](AST-CUBIC-REGULARITY.md#L105)
the new term is a smooth state multiplier times this force. For
fixed scales its spatial `H^r` norm as input is uniformly bounded
for `r≥6` integer, regardless of taper slope. On a bounded `H^r`
neighborhood of the terminal perturbation the equations bound the
state derivative in `H^(r−1)`, hence the time derivative of principal
coefficients in sup norm. The local energy bootstrap therefore has
a common lifespan and state displacement `O(duration)` in `H^(r−1)`.
This controls the integrated scalar functional and material margins;
heat stays nonnegative by production. Requiring exact identity
throughout a smooth taper would overprescribe this construction.

### Signed gap and explicit sufficient powers

For orientation `σ=±1`, `J(x,y)=(−y,x)`, the exact density is

    e − σq = (|U_t−σJU|²+|∇U|²)/2 − |U|⁴/4 + 4|U|⁶/3.

Thus the circular uniform test needs `0<|u|²<3/16`; the allowable
squared rate mismatch is strictly below `|u|⁴(1/2−8|u|²/3)`.
Also `min 2V(r)/r²=125/128`, so `|q|≤e/√(125/128)`.
These are distinct from the free threshold one.

At leading order the target first-component pair is
`(σ z₂′,−σ z₂)`. The two bump columns have determinant proportional
in the narrow normalized limit to `b₁² b₂² sin(t₂−t₁)≠0`;
the second pair is nonzero by the open semicircle condition.
The scaled nonlinear endpoint map is smooth and invertible in
the two controls locally. Freezing just the limiting coefficients
would give a scaled error bound `O(ε²)` but that alone
is **too large** for the required `O(ε⁴)` scaled rate tolerance.
Use CP1's implicit solve instead. Reflection of component one
intertwines the two averaged targets because shifting y by π
and negating d realizes `c→−c`. This is not an exact symmetry
of `√(n²−p_t²/k²)−1`.

For clarity, one sufficient joint choice is `k=ε⁻⁶`, `L≍ε⁻¹¹`
rounded so `k(L−T)/π` is integral. Here are error bounds with
constants independent of ε for the bounded smooth control family:

* The zero-data retarded formula bounds the field sup norm by
  `C∫₀ᵗ(t−r)(ε³+‖U(r)‖∞)dr` until exit from the unit ball.
  Iteration gives `O_T(ε³)` and closes continuation. At the
  averaged u the nonconstant polynomial forcing modes through
  harmonic eight have time `C¹` size `O(ε³)`. Integrating their
  oscillatory propagators once, including endpoint terms, costs
  `O(ε³/k)` in root mean KG energy. The square-root density
  correction contributes `O(ε⁴/k²)` there by ordinary Duhamel.
  The remaining nonlinear difference has period RMS bounded by
  a constant times the RMS field error, since only field values
  enter. Gronwall gives root energy error `O(ε⁹)` with this k.
* The two positive squares therefore cost `O(ε¹⁸)` in mean.
  The nonquadratic potential error is at most `O(ε⁹)` times
  the mean absolute field error, also `O(ε¹⁸)`. This leaves
  the negative `Θ(ε¹⁶)` bulk gap for either sign. The bounded
  thickness skin costs `O(ε⁶ L²)` by shrinking-ball wave energy
  (source `O(ε³)`, nonnegative lateral flux), hence `O(ε¹⁷)`
  per bulk volume. Strict signed negativity forces the claimed
  charge sign as well as binding relative to free scalar waves.
* With `c=0` the averaged first field vanishes and the second
  endpoint pair still has size `Θ(ε⁴)`. Both signed differences
  are now **positive** of order `ε⁸` per volume, robust under
  the same errors and sufficiently short taper.

### Finite-wavelength countercheck

Even with `c=0`, the periodic mean of the actual cubic source
is `−ε⁴ b²(b′)²/(16k²)+O(ε⁵)` by expanding s and using
`mean cos² y sin² y=1/8`. In fact the actual integrated charge
can be nonzero. First fix k and expand the periodic solution
at ε zero through fifth order (smooth dependence on a fixed
slab). Field self-interaction starts at ninth order. At order
three φ has only odd modes; at order four ψ has only even modes.
Thus mean charge has no seventh-order term. At eighth order
its zero-mode pair contribution is the determinant of the
endpoint `(value,rate)` rows driven respectively by

    b²(b′)²/(16k²),      −3b⁴/32.

All other eighth-order contributions decay faster than any
power of k: each nonzero mode of orders three through five
at T integrates a smooth compact time coefficient against a
frequency at least k, with uniformly bounded time derivatives
of every fixed order. This includes the third-by-fifth products.

Take b to be two disjoint even copies of one nonnegative smooth
bump centered at distinct times less than π apart, widths h and
2h, both inside the allowed interval. Each row is a combination
of the two independent phase vectors `(sin(T−t_i),cos(T−t_i))`
by evenness. Apart from row constants the weights at width w
are `w⁻¹(∫B²B′²+O(w²))` and `w(∫B⁴+O(w²))` for template B.
Their ratios differ for small fixed h. Hence the determinant
is a nonzero constant times `k⁻²`. Choose k sufficiently large
but fixed, then ε small, then enough whole periods to dominate
the skin, then a sufficiently short taper. The sign persists.
This order of limits tests exact zero, not the sufficient powers
above. CP1 correctly restricts its cancellation to the averaged
problem. No total-work or survival conclusion follows.
