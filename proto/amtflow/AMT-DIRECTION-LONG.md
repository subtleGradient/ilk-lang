# Can material-axis nonlinear optics pay for the rotation of long emitted waves?

## Freeze AT62

Allow smooth local fourth and higher field powers in the material
rest action, including [AT61's axis control](AMT-DIRECTION-NULL.md).
Use compact dilations of [AT57](AMT-DIRECTION-EMISSION.md), keeping
proper relaxation time fixed. Require actual nonzero separated
magnetic signal, a constrained optical estimate and a local test of
the PP rotational load independent of gradient choice. Test the
order of limits and the precise spatial derivative convention.
No campaigns.

## Result · a local field correction cannot cover the inverse curl

Even allowing a material axis, **no fixed smooth correction of the
tested class** keeps every emitted wave inside the PP cone when its
magnetic slot must come from a rotational velocity charged to the
instantaneous budget. This uses neither the slip cost nor the
mechanical velocity sum. It tests long waves produced from cold
rest, not arbitrary assigned gauge data.

### 1. Assumptions and accessible states

Use dimensionless bath length and time as in [AT49](AMT-ROTATION-INERTIA.md).
To [AT54](AMT-DIRECTION-LOCAL.md) add a smooth local scalar action
term `G(material,K)` vanishing through third field degree at K zero
for **every** nearby material state. The dependence may include the
rest axis, density and both shapes, with fixed finite coefficients.
No derivatives beyond the original label gradients and two-form.
Vary the whole action, including the axis, for stress and gauge
equations. Use the corrected Legendre energy for the conjugate
relaxation and entropy rates, as in [AT45](AMT-ENTROPY-EXCHANGE.md).
This is a proposed class, not inferred from the source.

The pure gauge Hessian correction is `O(|K|²)` near cold rest.
Material derivatives at fixed K are fourth order or higher and
the gauge derivative is cubic or higher. The electric inversion,
positive time and corrected spatial blocks and regular temperature
persist near rest. The symmetric extension still gives the fixed
bath-time expansion for each fixed drive; no cone bound is presumed.
With zero initial K the first four drive coefficients are unchanged,
including the vanishing of all material coefficients through fourth
order outside the mechanical cone [proved in AT58](AMT-DIRECTION-GENERIC.md).
We test this class only where these local hypotheses apply.

### 2. Dilate the force, not the relaxation clock

Write `s=t/L, y=x/L`, `L≥1`. In the [AT57 protocol](AMT-DIRECTION-EMISSION.md#1-exact-linear-control-and-the-real-drive)
choose `P_L=L² P(s,y)` for the original compact profile
`P=u(s)φ(y)+β s u(s)ψ(y)`. Use `X_L=P_L+τ ∂t P_L` and the
specified gradient force with these functions and amplitude ε.
With D the trace-free Hessian in y and `a=τ/L`, the linear
coefficient histories are exactly

    h₁=−Δ_y(P+a P_s),   A₁=2D(P+a P_s),   B₁=2a D P_s.

Thus the fourth polarization coefficient is `a j_a(s,y)` where

    j_a=(4κ/5)[Δ_y(P+a P_s)]² ax[D P,D P_s].

The scaled curl equations have the same wave speed one because
both derivatives acquire the same factor `1/L`. The lab field
coefficient is consequently `a (e_a,b_a)(s,y)`, the vacuum
retarded response to `j_a`. This response is polynomial in a
on every fixed scaled interval, with smooth compact spatial
support there. The limit after dividing by a is not zero:
the β derivative at zero of the integrated z source for `j₀` is

    (8κ/5) ∫u⁴ ds ∫(y₁−y₂)ψ(y) d³y ≠ 0

by [AT57's compact Hessian test](AMT-DIRECTION-EMISSION.md#2-a-transverse-source-with-a-nonzero-spacetime-moment).
Fix β small and nonzero. The same on-shell projection and shell
support give a nonzero free response beyond `|y|=R+c_L s`, with
`c_L` the longitudinal speed, independent of the dilation L.
In particular b₀ cannot vanish throughout that separated interval:
then the free electric field would be both curl free and divergence
free on all space and have zero energy.

Choose once a bounded open spacetime patch O compactly inside
that exterior and a smooth real vector test Φ supported in O with
`∫ b₀·Φ ≠ 0`. All integrals below use `ds d³y`. On O for each
fixed L the actual solution has

    K_lab=ε⁴ a (e_a,b_a)+O_L(|ε|⁵),   material deviations=O_L(|ε|⁵),

including one scaled derivative. The coefficient pair is uniformly
bounded as L grows. No bound on the nonlinear remainder uniform
in L is asserted.

### 3. Necessary optical budget

Suppose every constrained speed is at most q in the material
tetrad with `0<q≤1`. For any transverse unit potential at speed q
with zero longitudinal electric increment and zero label variation,
the action Hessian value is at most

    q²−1 + C (|K_rest|² + |n−1|² + |log B|²).

This follows from the pure gauge Hessian order and the exact
quadratic departure of the original L matrix from identity;
C is uniform in the same fixed cold neighbourhood. Elimination
of the electric Gauss variable only lowers the value. A negative
value forces a constrained root above q by the positive leading
kinetic block and continuity, as in [AT60](AMT-DIRECTION-CONE.md).
Thus this upper bound must be nonnegative. Demand just the PP
rotational load `|r|²/α³≤1−q`, `r=αR/c`. It follows that

    limsup_{ε→0} ‖r/(ε⁴ a)‖_{L∞(O)} ≤ C₀

with C₀ independent of L. Indeed `1−q≤1−q²`; divide the
inequality by `ε⁸ a²` and take the limit at fixed positive a.
The same argument holds along any admissible sequence approaching
zero. No assumption of differentiability of the lift in ε is used.

### 4. Test the wedge before choosing any gradient

Require `curl_x r=b_PP` in bath coordinates with
`b_PP=γ ε⁴ a b_a+o_L(ε⁴ a)` on O for a fixed nonzero conversion
γ. This is the flat spatial lift of [the velocity ledger](AMT-CHANNELS.md).
Allow either sign. Pairing with Φ in scaled coordinates yields

    L |γ| |∫ b_a·Φ| ≤ C₀ ∫ |curl_y Φ|

after taking the small-amplitude limit. This is impossible for
large finite L since the left integral approaches a nonzero value.
Equivalently, first choose L giving strict separation of the two
sides, then take ε sufficiently small at that L. The argument
needs no field estimate outside the patch.

The same test works for the rest-projected exterior derivative
of a spatial rotational one-form. Write it in a smooth boosted
triad, with time component fixed by orthogonality to the material
axis. After multiplication by L its curl operator in `(s,y)`
differs from the flat one by first-order coefficients and zero-order
terms `O_L(|ε|⁵)` in this comparison, from the axis and its
first derivatives. Integrate the entire operator against Φ by
parts in **time and space**. The adjoint error tends to zero
against the bounded normalized lift even if the lift itself
oscillates arbitrarily fast. This extension requires the projected
curl relation itself. For `r=λ Dβ` with D the rest projection,
the projected exterior derivative can also contain a term from
`λ (u·∂β) du♭`. The spatial wedge alone does not bound that
missing temporal potential. Without a proved negligible term
or a specified relation this last reading remains open.

The conclusion uses a physical comparison of characteristic
cones and of the spatial wedge with the same material axis.
Joint boosts transport the experiment, test and bath together.
No optical bound for G alone was assumed. A law sensing the
rotational velocity itself, a changed induction relation or a
restricted long-wave spectrum changes the hypotheses. Merely
increasing a finite local quartic coefficient does not.
Analytic deduction after `5c02af2`.
