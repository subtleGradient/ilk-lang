# Does the periodic pump lose weak-gradient minimality at equality?

## Independent review freeze · AT195

Audit [AT195](AMT-NULL-PHASE-GROUND.md) against the
[periodic law](AMT-NULL-PHASE.md) on its bath slice. Recompute the
coercivity margin and equality coefficient after electric elimination.
Check both Gauss constraints through cutoff, layer and boundary errors
against the negative term, both exact charge repairs and both momenta.
Reject a sign that requires an uncontrolled remainder or a larger
admissible class. Identify exactly which smallness and dynamical
claims follow. Analytic only.

## Verdict · passes at `4fa2ec2`, including equality

Use the amplitude extension of [AT194](AMT-NULL-PHASE-BAND.md):
fixed `a>0`, `κ≠0`. The original AT193 range `a≤1/4` lies wholly
on the positive side. The norm here controls rates, spatial clock
gradients and laboratory E,b, **not clock values or potentials**.
In particular a small bound on X around zero would instead make
`|f|≤|κ X|` small even for large a.

### Work and the null direction

With [AT181's orientation](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction),
the two charge densities relative to the exterior are

    q = Σ(j_i⁰−1) + f b·∇Y,
    r = (j_χ⁰−1)/2 + j_σ⁰−1 − f b·∇φ.

Here j includes the axis reaction. The four-form contributes no
stress. Thus subtracting q from the translation energy difference
leaves the metric tangent work minus `f b·∇Y`. Write
`m=∇(φ+σ)/2`, `v=∇Y`. The spatial φ,σ and magnetic quadratic
terms including that exact improvement complete to

    |m|² + |b−f v|²/2 + (1/4−f²/2)|v|².

In normalized coordinates `(b,v/√2)` the least Hessian eigenvalue
is `1−√2 |f|`. The remaining eigenvalues in the original orthonormal
variables are 3 for rates and 1 for the other gradients and E, by
the [matched pressure](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics)
and Maxwell term. Only the metric part needs Taylor expansion. Its
uniform cubic error leaves at least `(1−√2 a)d²/4` under AT195's
smallness condition below threshold, independently of support.

For a separate endpoint check first omit the transverse return field.
On a plateau `m=∇χ=0`, `b=f v`, `f=±a`, all rates one. At E zero
the boost to the φ frame is along b, so `W=|b|²/2` and `W_E=0`:
the linear variation of the Poynting vector is perpendicular to b.
Also `R_E=0`. Thus D is exactly zero. The rate and displacement
Legendre terms cancel against the tangent subtraction or vanish.
Putting `u=|v|²`, the two clock costs, [wave cost](AMT-NULL-CLOCK.md)
and improvement sum to

    √(1+u/2)−1 + a²u/2 − a⁴u²/[4(1−a²u/2)] − a²u
      = (1/4−a²/2)u − (1/32+a⁴/4)u² + O(u³).

At equality the coefficient is `−3/32`, including `−1/32` from
the clocks. AT195's weaker upper bound suffices. Off this aligned
slice, `D(0)=R W_E/(1−W)²=O(|b|⁵)` at fixed clock gradients.
The electric Hessian is identity at rest and at least half identity
nearby. The smooth local zero has `|E|≤2|D(0)|`; minimizing the
quadratic lower support of L bounds the increase in minus L by
`|D(0)|²`. The sign of this correction matters.

### Closing the layers

Half-period antisymmetry makes `H′` mean zero. Curling the stated
potential gives `b_z=ε H′ cos(z/Z)` and
`b_x=ε(P/Z)H sin(z/Z)`. The former equals `f Y_z`; the latter is
`O(ε⁵)`. With AT181's lower-index F convention one may take the
spatial gauge one-form to be minus this vector potential. Curl after
taper ensures zero magnetic divergence. The electric source is
`f′ det(∇φ,∇χ,∇σ)=0` even in the collar because the two opposite
gradients remain opposite. The local D-zero solution therefore solves
Gauss exactly. Clock compatibility follows from actual scalar data.

Per box volume, the errors relative to the aligned plateaus are:

| Region or correction | Estimate |
| --- | --- |
| Return field | `O(ε·ε⁵)=O(ε⁶)` by smooth reduced work stationary at zero for each fixed phase |
| Transition | `1/(Pτ)=ε⁴` bounds the phase gradient up to constants; `O(τ ε²)=O(ε⁶)` |
| Collar | Cutoff derivatives add at most `O(1/Z), O(ε), O(εP/Z)` to the respective gradients and curl; `O(ε² Z/B)=O(ε⁸)` |

Both `P` and `2πZ` are `o(B)`, so integer periods fit by adjusting
the two sides separately. Averaging the endpoint quartic over z gives
`−9ε⁴/256` on the plateaus, whose fraction tends to one. Above
threshold the leading mean is already `(1/4−a²/2)ε²/2`. Neither
sign depends on taking a noncompact periodic limit as initial data.

### Global constraints

Translate first, then rotate the entire datum about the origin.
The four centers are separated by at least `20B`; supports including
collars are disjoint. Each proper rotation acts on both integrated
momentum and angular momentum as a vector rotation, including the
translated orbital contribution. The matrices sum to zero. Scalar
charge integrals and work instead quadruple.

Let Q,R₂ be the resulting integrals of q,r. Both are `O(ε²B³)`:
at unit rates the pure currents change quadratically in gradients,
the axis term is higher order and the improvements are bilinear
with bounded coefficients. For a unit-integral smooth bump w on
`M<|x|<2M`, add `(R₂−Q)w` to the φ momentum and `−R₂ w` to
the σ momentum. These cancel Q,R₂ exactly. With zero gradients
and field the momentum-rate map is `p=t/√(3−2t²)` for rate t,
so `t=√3 p/√(1+2p²)` near rest. The rate changes are `O(ε⁸)`;
there is no spatial momentum. Integrated tangent cost scales as
`O(ε¹⁶ M³)=O(ε¹⁰ B³)`. The constraints thus leave the endpoint
loss of order `ε⁴ B³=ε⁻⁵⁰` intact in actual energy.

All local deviations entering [the causal domain](AMT-NULL-PUMP.md#3-all-principal-modes)
tend to zero on the same bath slice. The sequence uses `Y` amplitudes
of order `ε⁻¹¹` and a prepared magnetic field. It proves unbounded
relative energy in this class, not access from rest. The distinct
uniform-tilt growing band `a>1` lies strictly inside the failure range.
