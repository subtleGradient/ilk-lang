# AT46 independent review: can mechanics start a skew field?

## Analytic freeze

Target: [AT46](AMT-ENTROPY-ONSET.md), draft blob `a87074b`, using
[AT45](AMT-ENTROPY-EXCHANGE.md) conventions. Exact algebra and smooth
right Taylor coefficients only. Reject the obstruction if either
two-form slot admits an equivariant source on any one-shape orbit.
Check the constrained transverse determinant for a healthy nonzero
mixing without a superlight root. Reconstruct the signed magnetic
coefficient via a wave equation, testing a potential with constant
Laplacian to isolate the boost contribution, a planar null and sign
reversal. Check the extra bath variation and force work against
[relativistic admission](../../.tasks/task-shatter-relativity.md).
No campaign or admission decision from a local jet.

## Verdict

All three scoped claims survive. The magnetic signal is local induction,
not proof of outgoing radiation. There is a further limit on the proposed
escape: **no nonzero κ works uniformly over unrestricted relative bath
boosts**, even arbitrarily close to reference density at zero field.

### One shape and the cold pencil

In a proper eigenframe of B, all diagonal sign matrices with product
of signs +1 stabilize the state. A coefficient of `K_i0` transforms
by sign i, one of `K_ij` by the remaining sign. Each can be flipped
within this subgroup, even at eigenvalue collisions. Thus the whole
first derivative in K vanishes identically along the zero section;
varying the eigenframe in space cannot differentiate it into a source.
This uses rotational covariance, no extra label axes and dependence on
the potential only through K. Persistence requires uniqueness for the
homogeneous field problem along the given smooth material history.

At common rest only relative velocity carries spin one at first order.
With `Jp=l×p` on the transverse plane the mixed matrix is
`R=−A λ² I+B₀ λ J`. Gauss sets the longitudinal electric perturbation
to zero for transverse displacement. Since `RᵀR` is scalar, the full
transverse determinant is the square of

    [(m+1)λ²−α](λ²−1) − A²λ⁴ − B₀²λ².

Here the shear diagonal follows from [AT36](AMT-ENTROPY-CURRENT.md#4-front-and-release-controls);
relaxation is lower order. At either null sign this factor is
`−A²−B₀²`; its leading coefficient `m+1−A²` must be positive for
positive transverse kinetic energy. Hence a nonzero pair forces a
root above one under that requirement. Both zero recover vacuum and
shear. This tests the specified vacuum diagonal only.

### Independent induction check

Use bath time, with `f⁰=v·f` from orthogonality. The drive supplies
power `(m+1)t|a|²+O(t²)` even though proper power vanishes. Cold
mixing is zero, so `v_t(0)=a`. The projected velocity gradient starts
at zero, giving `B−I=O(t²)` and quadratic production `O(t⁴)`.
For `N=nΓ`, conservation with this production gives
`N′(0)=0`, `N″(0)=−div a`; `Γ″(0)=|a|²`. Thus
`n″(0)=−H=−div a−|a|²`. In particular
`P=t⁵ F+O(t⁶)`, `F=κ H² a/4`.

Write `d=E+P+R`, `H_lab=b+S` in lab components. The corrections
R,S are linear in K with coefficients `O(t⁴)` by AT45. With its
signs the two curls imply

    (∂t²−Δ)b = −curl ∂t(P+R) − curl curl S.

The first-order curls with zero data give `K=O(t⁵)` by coefficient
matching, so R,S start no earlier than ninth order. With zero b and
zero first derivative, `6·5 [t⁶]b=−5 curl F`. Then `d=O(t⁷)` and
`E=−t⁵ F+O(t⁶)`; the leading boost cross product vanishes. This
requires spatially smooth right jets. The magnetic coefficient is a
curl and the displacement stays divergence-free, unlike E in general.

* AT46's polynomial gives `H=2`, `∇H=ŷ`, `a=x̂` at zero, hence
  `[t⁶]b=κ ẑ/6`.
* Instead take `φ=x+xy+y²/2` near zero with a compact smooth cutoff.
  Here `Δφ=1` locally, yet `∇H=2ŷ` and `H=2` at zero. This gives
  `κ ẑ/3`; dropping the proper-density correction predicts zero.
* A locally planar potential gives zero there. Reversing κ reverses
  both nonzero coefficients.

### Bath drift: an additional analytic stress test

Freeze a homogeneous material rest state with `B=I`, `K=0`,
`n=1+h`, and write the external unit bath as `U=(√(1+s²),s p)`
for unit p perpendicular to l. This is relative drift, not a joint
boost. Test the null Hessian on longitudinal displacement l and
transverse potential p, with independent scalar amplitudes. At
`λ=1`, `δn=−n`, `δK(u,U)=−s` per respective unit amplitude.
Thus the mixed entry from `κ h² K(u,U)` is `2κ h n s+O(h²)`
at fixed s; varying u costs only order h². The longitudinal electric
slot couples at most at order h² because its contraction with the
spatial bath vanishes. Eliminating it by Gauss changes the mechanical
entry by `O(h⁴)` and leaves the transverse entry unchanged.

The mechanical null entry tends to `m−4α/3` by AT36. The field
entry is `(1−h²)⁻¹−(1−h²)` by AT45. The reduced two-dimensional
minor therefore has determinant

    h² [2(m−4α/3) − 4κ²s²] + O(h³).

For `2κ²s²>m−4α/3` and sufficiently small nonzero h this is negative.
At fixed such finite s the reduced kinetic matrix stays positive by
continuity from h zero, so the full pencil crosses zero above light
speed. This obstructs unrestricted drift for this action; it does
not show that the cold drive reaches that regime or that smaller
drifts pass. The [unpolarized estimate](AMT-ENTROPY-MARGIN.md)
lacks this field-independent mixed term.

Finally, for external U the action derivative `J_ν=κ h² K_μν u^μ`
has a generally nonzero component tangent to the unit hyperboloid.
Even constant U has Lie variation `−U·∂ξ` under a local generator ξ,
giving a term `∂_μ(U^μ J_ν)` after integration by parts for the
contravariant background convention. Constancy allows translation
symmetry but does not recover AT45's symmetric closed exchange.
Bath dynamics, recoil and the PP interpretation remain open.
