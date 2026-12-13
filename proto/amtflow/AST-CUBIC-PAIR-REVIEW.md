# Independent audit of pair transfer and energy-center motion

## Freeze · inputs at `b8b986c`

Review [CI1](AST-CUBIC-PAIR.md) and [CI2](AST-CUBIC-PAIR-CORE.md)
as analytic statements about the constructed scalar Cauchy data on
the invariant rest branch. No campaign or physical admission.

* Reconstruct right-half signs from the outward normal. Test both
  quadratures, reflection, isolated pressure, and the first pressure
  surviving cancellation. Recover the tail constant independently
  from the volume source and check the plane factors of two.
* Require a uniform finite-time remainder for fixed H, including the
  time derivative. Test whether it resolves the quadrature sign.
* Recompute the localized numerator, denominator and charge. Reject
  a frozen-sum evolution, uncontrolled interchange of D and R, or an
  interior error of leading order passed off as negligible. Check
  drift separately from acceleration, including reflection of the
  left window. Test the reversed limits and causal interpretation.

Accept each coefficient only if the scaled absolute error vanishes
in its stated limits. Record weaker conclusions where a remainder
can mask the signal.

## Verdict after `585ee73`

**CI1 and CI2 pass as stated.** The matching coefficients concern two
different observables. In particular the small positive plane pressure
at quadrature does **not** establish positive core acceleration. The
following checks use the [unit-density decoupling](AST-CUBIC.md#L44)
and [smooth scalar continuation](AST-CUBIC-RELEASE.md#L61); the latter
is local on backward cones, with small smooth exterior data for the
noncompact tails. Hold the profile, frequency and H fixed throughout.

### CI1: orientation, range and normalization

The outward normal on the right domain is `−e₁`, so integrating
`ρ_t=−div J` gives **plus** the plane integral of `J₁`. At the plane
`u*∂₁u=2i fd sin θ`; positive θ near zero sends charge left.
`−Re(u_t*∇u)=ωj` initially, fixing the energy sign independently.
For one rotating wave `p=0` identically, so the integrated normal
stress vanishes on every plane, even though local pressure need not.
With `c=cos θ`, normal gradient energy has multiplier `2(1−c)`
versus `m=2(1+c)` for all other quadratic terms. Subtracting m
single pressures leaves `−2c d²` plus quartic and sextic terms with
multipliers `m²−m` and `m³−m` on `g f⁴/4` and `−λ f⁶/6`.
Thus π gives exactly `2∫d²`; both quadratures give
`∫f⁴(g/2−λf²)`, strictly positive once `sup f²<g/(2λ)`.

For a separate normalization check invert `−Δ+κ²` in three dimensions:

    F(x) = ∫ exp(−κ|x−z|) N(F(z)) / (4π|x−z|) dz.

The [profile bounds](AST-CHARGE.md#L78) give `N>0` and exponential
rate at least `3κ/√2>κ` for the source. Multiply by `r exp(κr)`
at `x=−r e₁`. On `|z|≤r/2` the scaled kernel is dominated by
`2 exp(κ|z|)/(4π)`; outside, the excess source decay beats r even
on the integrable unit neighborhood of the kernel pole. Hence
`4π A=∫exp(−κz₁)N(F(z)) dz`. The differentiated kernel has only
an integrable inverse-square singularity, giving `−F′~κF`.

With `a=D/2`, put `r=a+s`. The plane measure is `2π(a+s)ds`,
and `f/F(a)→exp(−κs)`, `d/F(a)→κ exp(−κs)` with exponential
domination. Thus `∫d²~πκa F(a)²`, `∫f⁴~πa F(a)⁴/(2κ)`;
`∫fd=−2πa∫ₐ^∞ FF′ dr=πa F(a)²` exactly. Since
`a F(a)²~2A l_D`, the ordered pair of rates divided by `l_D`
tends to `−4πA(κ cos θ, sin θ)`. Initial quadrature pressure is
asymptotic to `2πg A⁴ exp(−2κD)/(κD³)`.

### Finite time: what survives the comparison error?

Write h for the true solution minus the rotating sum. If the sum's
residual and spatial gradient cost ε on a backward cone, the wave
source G for h satisfies `|G|+|∇G|≤C(ε+|h|+|∇h|)` while h stays
bounded, by the polynomial law and bounded comparison gradients.
The zero-data formula integrates `(t−s)` times the spherical mean of
G at radius `t−s`. Spatial differentiation commutes; time differentiation
gives the mean of G plus `(t−s)` times the mean of its radial derivative.
Consequently the slice supremum of `|h|+|∇h|` is bounded by the
Volterra iterate of `C∫₀ᵗ(t−s)(ε+sup(|h|+|∇h|))ds`, hence
`O_H(t²ε)` by summing the cosh series, closing the small-ε bootstrap.
Then `h_t=O_H(tε)`. No growing-time uniformity follows.

At the plane `ε=C_H f³` by the bounded cone height. The integrated
rate error versus time zero is `O_H(t∫f⁴)=o(l_D)` uniformly, so the
leading impulse and charge change follow by integration. For quadrature
take H initially one, then D large enough that initial pressure is at
least `(g/4)∫f⁴`. Restricting to `Ct<g/4` preserves its sign; the
fixed-H leading limit alone gives no such sign at later times.

### CI2: why drift and acceleration separate

Set `b=exp(−κy₁)`. Rotate the data by `exp(−iθ)` so the right field
is real. The incoming perturbation divided by `l_D` tends locally to
`b(cos θ−i sin θ)`. The real differential of N at F multiplies its
real component by `N′(F)` and its imaginary component by `N(F)/F`.
The incoming self-source is cubic and negligible. In `p_t` the
frequency terms cancel, leaving minus the real residual times `∇F`
to first order; in `q_t` only F times the imaginary residual survives.
This yields `−b cos θ ∇N(F)` and `−b sin θ N(F)` respectively after
scaling. Both admit polynomial weights. In particular
`∫b ∂₁N=κ∫bN`, with zero boundary term.

Let `Y=∫y₁w e`, `B=∫w e`. At fixed R, the cone estimate with
`ε=O_{R,H}(l_D)` bounds deviations from the isolated wave through
first derivatives. Conservation expresses the first two derivatives
of either moment through p and stress against derivatives of the
weight. Hence `Y,Y′,Y″,B′,B″=O_{R,H}(l_D)` and B approaches the
positive isolated window energy. In `X″=Y″/B−2Y′B′/B²−YB″/B²+
2Y(B′)²/B³` only the first term survives scaling. At zero,
`Y″=∫∇(y₁w)·p_t`; the bounded gradient tends to `e₁` as R grows.
The isolated denominator tends to E. This recovers the CI1 vector
for `(E X″,Q_R′)/l_D` initially.

The interior comparison error itself is **too large** to prove this
at later times. Instead `Y″=∫∂ij(y₁w)Tⁱʲ` and `Q_R′=∫∇w·j`
sample only the annulus. For `R≫H`, choose D so large that
`l_D exp(4κR)≤1` and `D>4R+2H`. On each annular cone the fields
and gradients cost `C_H exp(−κr)` and `C_H l_D exp(κr)` respectively.
The mixed cubic residual thus costs `C_H l_D exp(−κr)` including
its gradient. Multiplying the comparison error by another field
factor in stress or current, then by `O(R³/R)` for volume and
weight derivatives, bounds the scaled change since zero by
`C_H R² exp(−2κR)`. This vanishes for every fixed admissible cutoff
shape. Reversing limits fails: at fixed D the full-space energy
centroid moves affinely by total momentum conservation and total
charge is constant. Both tested derivatives then vanish.

Finally `e_t=ωq_t` initially, so `E X′(0)/l_D→K sin θ` with
`K=−ω∫y₁ b N(F)>0` by pairing opposite y₁. In the same ordered limits,

    E [X(H)−X(0)] / l_D → K H sin θ − 2πκ A H² cos θ.

Reflection exchanges the cores and replaces θ by −θ up to global
phase. The left drift therefore has the **same** sign, the leading
acceleration the opposite sign. At `+π/2` the right window loses
charge preferentially on its left side and drifts right; `−π/2`
reverses both signs. At 0 and π drift vanishes exactly. Neither
the drift nor a plane flux tracks a material parcel. For large D
the two observation regions have disjoint backward cones over H:
the shared coefficient comes from prepared tails, not a signal from
the plane, a demonstrated preparation mechanism or a scattering law.
