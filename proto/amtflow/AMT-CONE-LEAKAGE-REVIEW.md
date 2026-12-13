# Independent audit of the moving detector leakage bound

## Freeze · AT276

Audit [AT276](AMT-CONE-LEAKAGE.md) at Git blob
`0e80ecdae2a77b8b2a094dc10603192c7fd737d0`. Reconstruct the full
duration threshold and endpoint control, check the pressure and mixed
terms without a flux cap, justify both cutoff limits, and recompute
the constants and normalization. Test which conclusions require
constant slice energy. Analytic only; no evolution or physical admission.

## Verdict · passes; the fraction needs only nonzero window energy

The deadline, cutoff and both constants in (1) pass. There is a
strengthening: the scalar equation already makes the total slice
energy **affine** almost everywhere. The centered intervals cancel
its slope. Constancy itself would need a separate argument.

### Duration and cutoff geometry

In bath coordinates translate the midpoint to the origin and divide
space and time by H. The detector lies in `r≤R/H+v`. This is strictly
below one exactly when the **full duration** `2H>2R/(1−v)`.
For the converse geometric control take `x=nt` in original centered
units with n a unit vector along V (any direction at rest). Its
distance to the moving center is `(1−v)|t|`. Thus at equality the
line fits, but it supplies no admissible PP field or sharpness proof.

Use the notation of [the test](AMT-CONE-LEAKAGE.md#2-the-time-cutoff-costs-only-energy-outside).
For `0<g≤1`, `d≤1/√8<7/8≤1−2l`. On the transition the detector has

    f ≤ 1−3g/4 − (1−g/4)(1−g/8)² ≤ −g/4

since the product is at least `1−g/2`. On `|t|≤d`, `f≥g/4−d²=g/8`.
These margins work even arbitrarily close to the deadline, without
using any endpoint trace.

### Stress and cost

In the [flat PP convention](AMT-CONE-RESIDENCE.md#1-statement-and-scope),
in an orthonormal comoving frame S is `diag(e,p,p,p)`; congruence
preserves positivity on real covectors in the bath. Also
`tr K=ρ−e` and `|m|²=(ρ+p)(ρ−e)`, so every component is bounded
in magnitude by `ρ+p`. No such estimate on the skew is used.

At unit radius Φ and its slope match at 1 and 2 respectively.
Outside, `Φ′=2r^(−3/2)` gives `ΔΦ=r^(−5/2)` and minimum Hessian
eigenvalue `−3r^(−5/2)`. Hence the contraction with the Hessian of f
is at least `−2aρ−3 tr K≥−5ρ`, even when pressure dominates.
Inside it is `2[(1−a)ρ+3p−e]≥gρ/2`. The central detector therefore
earns `2(g/8)(g/2)ρ=g²ρ/8`.

For positive χ and f, the gradient and cross terms combine into

    2χ S(w,w) − 2 f² χ′² ρ/χ,     w=df+(χ′/χ)f dt.

Writing `χ=cos² θ`, the transition has `|θ′|=π/(2l)`, so
`χ′²/χ=4θ′² sin² θ` and `χ″=−2θ′² cos(2θ)`. The worst combined
loss per unit exterior energy is bounded by

    2·6·5 + 6²(2+1/2)π²/l² = 60+90π²/l² = B,

using `f₊≤5+1/4<6`. The time losses vanish on the detector since
the transition is inactive there in the positive part.

### Weak tests and normalization

The joined profiles and squared positive part yield a bounded
`C¹,¹` test on the slab, zero in endpoint collars. Multiply by
`ζ(x/N)` with smooth compact ζ equal to one near zero. At fixed N
mollify within the open slab; bounded Hessians converge almost
everywhere at Lebesgue points. There is no surface term at the
joins. After this limit the cutoff derivative errors are bounded
in integral by `C(N⁻¹+N⁻²)∫(ρ+p)`; the undifferentiated cutoff
passes by domination. The scalar equation now gives (1), since
rescaling contributes a common Hessian factor on both sides.

Repeat with `ψ(t)ζ(x/N)` for arbitrary smooth compact temporal ψ
in original units. The same errors vanish, leaving `∫E(t)ψ″(t)dt=0`
for `E(t)=∫ρ dx`. Thus `E(t)=A+Ct` almost everywhere. If W is the
full window integral, its centered subwindow contains exactly `dW`.
With O the full outside integral, central inside energy is at least
`dW−O`. Consequently

    (8B+g²) O ≥ d g² W.

For `W>0` this proves the quoted fraction even for affine E. It
measures integrated occupancy, not outward flux, irreversible loss,
or a minimum exterior share at every instant.
