# AT271 independent audit: rotating pressure flux

## Freeze

Audit the [AT271 draft](AMT-CONE-ROTATING.md) analytically. Reconstruct
the two mixed fluxes, justify testing before and after spatial smoothing,
and check the small-length closure without assuming a pressure time
derivative or a uniform bound at zero. Reject if any error loses a power
of the averaging length, needs commuting rest fields or presupposes the
claimed regularity. Check exactly which launch and material-line
conclusions follow. No physical run or admission.

## Verdict · passes under the stated local hypotheses

Reviewed [AT271](AMT-CONE-ROTATING.md) at `63cdf1f`. The outer
commutator must be estimated against the **rest** gradient at shorter
lengths. Bounding its two coordinate pieces separately by the crude
estimate would leave an uncontrolled `1/h` in the energy inequality.

### Frame and preliminary test

With signature `−+++`, `η(∂i+b_i u,u)=b_i−b_i=0`. Independence follows
by projection onto the label coordinates. In the order `(Y,s)` the
pressure projector and its quadratic form are

    P = [ A    A b  ]        ξᵀPξ = (ξ_Y+b ξ_s)ᵀ A (ξ_Y+b ξ_s).
        [ bᵀA  bᵀAb ]

Thus the pressure block alone is singular, but its label block is
uniformly positive on a compact box. The adjoint Hessian gives
`∂a∂b(J Sᵃᵇ)+∂a(J Γᵃ_bc Sᵇᶜ)=0`. Dividing by J and subtracting
`e_ss+div(P dp)` leaves at most first derivatives with smooth
coefficients. Replacing `∂i` by `X_i−b_i∂s` in these terms gives
the claimed lower flux and scalar terms without interchanging fields.

For `X=‖χ∇p_{h,δ}‖₂` put `K=h⁻¹+h⁻¹∫₀ʰ r X_δ(r) dr`, `h≤1`.
Apply the [AT270 kernel estimate](AMT-CONE-STEKLOV-REVIEW.md#closing-the-estimate-without-assuming-a-gradient)
to **both** A and `bᵀA`. Average the entire terms multiplying `p_s`
before smoothing: `(L p_s)_h=[Lp]ₛ^{s+h}/h−(L_s p)_h`. Thus the
χ-weighted spatial flux error is at most `CK`, and the temporal
flux at most `C(X+K)`. The temporal test derivative after factoring
out χ costs `C/h`; the spatial one costs `C(1+X)`. All pairings
are legitimate by H¹ approximation at fixed h and δ. Consequently

    λX² ≤ C (X+h⁻¹) K,    X ≤ C′ K.

The supremum of `hX` over `(0,H]` is finite by fixed δ and bounded
by `C′+C′H sup hX`. Absorb before removing δ. This proves the
interior `C/h` bound without using a nonlinear sign on smoothed data.

### The second commutator and a separate closure check

Write `L⁺=L(s+h,Y)` and `D_h f=∂s f_h`. For any distribution f,
integrating the translated distribution against `L(s+r)−L⁺` gives

    (Lf)_h−L⁺ f_h = −h⁻¹∫₀ʰ L_s(s+r) r f_r dr.

Against a compact smooth test the primitive `r f_r` vanishes at zero
by continuity of translations. For `f=∇p,p_s` its local L² norm is
bounded by the preliminary estimate and endpoint differences. Using
`L=A,Ab` therefore gives `U_h=A⁺ X⁺p_h+O_L²(1)` including W.
For `f=U` use the identity again, now with `L=bᵀ`. The weighted
primitive costs `Cr(1+Z(r))` with the **same** χ, since the inner
estimate holds unweighted on a larger box. No cutoff is translated
onto an uncontrolled gradient. This proves the sign and bound for R.

At fixed h all averaged fluxes are now L² and `p_h` is H¹. Pairing
the combined flux with the test gradient gives `U_h·X⁺(χ²p_h)`
plus `R_h ∂s(χ²p_h)`. Only the latter costs `C‖χR_h‖₂/h`.
The lower `c p_s` term reduces to `c⁺ D_h p+O_L²(1)` and integration
of `D_h p` times `p_h` differentiates only the cutoff and coefficient.
Since `D_h e=q(s+h)q(s)D_h p`, the time product dominates `|D_h e|²`.
Absorbing linear terms gives AT271 (2).

An independent iteration checks the zero endpoint. Enlarge C so
`Z(h)²≤C(1+h⁻²∫₀ʰ r Z(r) dr)`. Choose M above the crude constant
with `M²≥C(1+M)`. If `Z(r)≤M r^(−a)` for all small r, `0≤a≤1`,
then

    Z(h)² ≤ C(1+M h^(−a)/(2−a)) ≤ M² h^(−a).

Start at `a=1` and halve indefinitely on the same interval. At each
fixed h this gives `Z(h)≤M`, hence the uniform time estimate too.
No unweighted supremum at zero was assumed.

### Scope and a linewise strengthening

Passing against smooth tests gives `Xp` and `∂s e` in L²; straightening
each field separately yields `X_i e=q² X_i p`. This proves spacetime
H¹ for e, not an L² estimate for `∂s p`. In fact on almost every
material line the continuous representative of q stays **strictly
positive** on compact interior intervals. Otherwise at a zero `s₀`,

    q(s)² ≤ |s−s₀| ∫interval |∂s q|².

But `q⁻²=(1+p)²` is integrable there by Fubini, contradicting the
logarithmic divergence (a zero derivative norm is impossible too).
Thus p even has an H¹ representative on each such interval by the
chain rule, with a bound depending on that line. This argument gives
no common q margin or integrable bound on the linewise H¹ norms.

At launch use the [cold double-divergence extension](AMT-CONE-STEKLOV-REVIEW.md#launch-and-the-adjoint)
before changing charts. It needs zero initial deviation energy and
divergence-free initial momentum on the patch. The regularity proof
is local; the open-cone conclusion additionally uses the
[AT269 exposed-line obstruction](AMT-CONE-MATERIAL.md) for the flat
PP problem, with hypotheses covering the possible contacts. A positive
label volume of lines with both essential endpoints contradicts
continuity there. Neither a smooth axis across unloaded regions nor
the second pressure moment follows from this audit.
