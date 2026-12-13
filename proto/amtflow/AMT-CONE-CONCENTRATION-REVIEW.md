# Independent audit of concentration at a cold cap

## Freeze · AT261

Audit [AT261](AMT-CONE-CONCENTRATION.md), working-tree blob
`d9e606f3c3f92124d44018694a39534d154d9fe9`. Recompute the velocity
completion and joint energy fractions, derive the level balance through
launch with its coarea weight, and test both Jensen steps, the unweighted
pressure reduction and the exclusion of arbitrarily flat onset. Check
which support and tail statements follow without a uniform boost or q
margin. Analytic only.

## Verdict · passes for the open inner cone

Local `p≤Cρ` together with a local positive exponential moment of
`P=p/P_c` through launch suffices. The moment can use ordinary
spacetime volume. The velocity conclusion concerns a fraction of the
energy in a shrinking layer, not every point at high pressure.

### Velocity and joint fraction

Resolve w into a component u along z and a perpendicular vector y
(any axis at `z=0`). Put `r=|z|`. Subtract `eD` from the lab contraction
and use `(e+p)/(ρ+p)=1−|w|²` on loaded points:

    (N−eD)/(ρ+p) = (h−ru)²−(1−u²−|y|²)D
                  = (hu−r)²+D|y|² ≥ D|w−z/h|².

This also checks the transverse coefficient in the cross-product
formula. At vacuum both sides of the undivided estimate vanish.
With AT261's b, mismatch below b gives `|w|≤1−b`, hence
`e/ρ=q(1−|w|²)/(q+|w|²)≥qb/2`. At larger mismatch the square pays
`D₀b²ρ≥D₀b²qρ`. Thus both `N≥c₀qρ` and `N≥D₀ρ|w−v|²` hold separately.

### Coarea and launch

On the [strict cap](AMT-CONE-HOLE.md#2-a-cap-wholly-inside-the-launch-patch)
write `L_s(g)=∫g(t_s(x),x) dx/h(t_s(x),x)` over x admitting a
positive-time root of `d=s`. This is exactly `dA/|∇_{t,x}d|` integration:
`∂t d=h>0` and the graph area factor is `√(1+|z|²/h²)`. In particular
there is no Lorentzian `1/√D` weight. Fubini gives `M′=L_s(ρ)`,
`W′=L_s(N)` almost everywhere. Below zero there is no load by the
choice of H, and level zero has zero volume. This gives absolute
continuity through zero even when the level meets launch.

Integrate `(s−d)₊` against a smooth test compact in `0<s<H`.
The resulting scalar Φ vanishes near the sides and future end.
The [launch pairing](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
is `−⟨ρ₀,Φ_t⟩+⟨div j₀,Φ⟩=0` at time zero. In the bulk the ramp Hessian
contributes `δ(s−d)N+1_{d<s} S:∂²f` after skew cancellation. Hence

    L_s(N) = −∫_{d<s} S:∂²f ≤ (2+3C) sup‖∂²f‖ M(s) = K M(s).

Indeed S is a congruence of the nonnegative rest diagonal and has
Euclidean trace `2ρ+3p−e`. Integrating gives `W≤KsM` by monotonicity.
Under layer energy weighting the sets `q>4Ks/c₀` and
`|w−v|²>4Ks/D₀` each cost at most one quarter. Outside their union
both stated thresholds hold since `P=1/q−1`. The target v varies
across the layer but stays uniformly sublight for this fixed cap.

### Pressure tails and onset

Use fixed units as in AT261. For any part G of a level with
`g=L_s(ρ 1_G)>0`, set `Z=L_s(ρ 1_G exp(αP))`. When Z is finite,
the `ρ`-weighted conditional mean of P is finite. Jensen first for
`1/(1+P)` and then for `exp(αP)` gives

    c₀g/(1+mean_G P) ≤ L_s(N) ≤ KM,
    mean_G P ≤ log(Z/g)/α.

Taking the whole level checks the weighted case. For the unweighted
case take `G={|w−v|<b}`, `α=a/2`. There
`ρ≤P_c(1+P)/(2b−b²)`, so `ρ exp(αP)≤const exp(aP)` by boundedness
of `(1+P)exp(−aP/2)`. Thus Z is integrable in s, while the omitted
mass satisfies `m−g≤KM/(D₀b²)` for `m=M′`. No exponential control
of the boost is implicit.

One can add the two parts directly. Near zero `0<M<1`. If `g<M`
then `g/M≤1`, including empty levels. Otherwise `Z≥g≥M` and

    m/M ≤ K/(D₀b²) + (K/c₀)[1+(log⁺ Z+log(1/M))/α].

Consequently `Y=1+log(1/M)` obeys `Y′≥−A(Y+log⁺ Z)` in both cases
for a fixed A, taking `log⁺ 0=0`. For `0<s<s₀` sufficiently small,

    exp(As)Y(s) ≤ exp(As₀)Y(s₀) + A∫_s^s₀ exp(Ar) log⁺ Z(r) dr.

The right side stays bounded as s decreases to zero, contradicting
`M(0)=0` and immediate positivity. This uses no lower rate of onset.
In particular a putative incursion requires failure of every positive
exponential moment even on G in each sufficiently thin cap layer.

A countable cover and the [energy trace argument](AMT-CONE-HOLE-REVIEW.md#launch-and-slices)
give exclusion on every interior slice for the weakly continuous
energy representative. This neither decides the bare relative bound
nor supplies an evolution for the skew sector or a boundary value on
the light cone.
