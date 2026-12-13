# AT233 independent audit · coincident exterior rates

## Freeze

Audit [AT233](AMT-NULL-TWO-RESONANT.md) directly from the reduced
two-clock law at fixed nonzero coupling. Require analytic divisibility
and an invertible branch selection, a genuine two-sided integral curve
with compatible rates, the load coefficient and first loss of classical
regularity with its error estimate, and a reflected solution satisfying
both potential and field constraints. Check the common control and
distinguish prepared data from flat-slice release. Reject any step
requiring a nonzero exterior speed gap, a singularity repair or a
post-crossing prescription. Analytic only.

## Verdict · passes up to first loss of regularity

Reviewed AT233 blob `2b696a8`. One wording correction: “through the
first crossing” must mean **for `0 ≤ t < T_break`**. The first zero
of the label Jacobian need not even give two distinct labels at the
same point yet. It already rules out a classical gradient there.

### The divided rows

In the [zero-displacement action](AMT-NULL-TWO-STEEP.md#1-exact-zero-flux-mechanics),
stationarity gives `E_J=h/(1+n″)` and hence
`V″=h(h−E_J)=3h⁴J²+O(J⁴)`. The plane variation has
`δJ=−(a₂+λg₂)v+(a₁+λg₁)` and `δ²J=0` because both clock
increments are parallel as spacetime covectors. Thus the interaction
adds a positive leading rank-one term. For either pressure row,

    B/m³ = (3+2g²)λ² + 4agλ + 2a² − 3
         = 3(λ²−1) + 2(a+λg)².

With AT233's substitution `a+λg=1+w³z+w²μg` and
`J=w(1−b)+w⁴(z₁−b z₂)`. These identities give analytic division
entry by entry. Put `k=3h⁴(1−b)²`. At zero the two eigenvalues
after division are `6cμ` and `6cμ+2k`. At the differential root
`μ=−ck`, the columns for `(v,μ)` are `−k(1,1)` and `6c(−1,1)`;
their determinant `−12ck` is nonzero near `b=−1`. No separation
of the original exterior speeds enters.

### Integrability and a check beyond leading order

Differentiating `a_i+c g_i=1+w³z_i` requires
`3z_i+w z_i′=−μ u_i`; differentiating `wb` requires `wb′=v−b`.
With `C=12ch⁴`, the equilibrium is `(-1,−C/3,C/3)` and the
linearization in `(b,z₁,z₂)` is

    A = [ −1   0   0 ]
        [  C  −3   0 ]
        [ −C   0  −3 ].

It is diagonalizable. Write `‖t^(−A)‖≤K t` for `0<t≤1`.
On the translated ball of radius r choose r and then disk radius δ
so `K sup‖R_y‖<1/2` and `K sup‖R(w,0)‖≤r/2`. The stated integral
maps the ball into itself and contracts. Its degree-n multiplier is
`(n Id−A)⁻¹`, verifying the ODE including the sign. Real coefficients
and uniqueness give one real analytic germ across zero.

Exact opposition would actually miss this germ. Write `D_i=B_i/w²`.
Since `m_i³=1−6c g_i+O(w²)`, the pressure identity yields

    D_i = 6cμ − 8μ g_i + 4w z_i + O(w²).

The interaction drops out of the row sum through linear order
because `l₁+l₂=O(w³)`. Thus `D₁(v+1)=D₁−D₂+O(w³)`.
The right side starts with `−(16+8/3)Cw`, while `D₁(0)=−6cC`.
Integrating gives `g₁+g₂=14w²/(9c)+O(w³)`. In contrast the equal
gradient control has `J=E=0` and both pressure rows vanish at c
exactly.

### Observable and stopping time

`J=2w+O(w²)` gives `E=2hw+O(w²)` and
`1−q=E⁴/[4(1+q)]=2h⁴w⁴+O(w⁵)` on the positive sheet. For fixed
small positive ε set `H=−ε λ′(εf) f′`. The map has Jacobian
`1−tH`, so `1/T=max H`. Analyticity gives

    ‖H−2C ε² f f′‖∞ ≤ M ε³ ‖f² f′‖∞ =: d,
    f f′ at any maximizing label ≥ A_f − d/(C ε²).

The first bound passes to maxima, giving the claimed `24ch⁴`
coefficient. The second keeps both factors positive there. Along
such a label `w_x=εf′/(1−t/T)` diverges, as do the electric and
load derivatives since their multipliers are `2h+O(w)` and
`8h⁴w³+O(w⁴)`. State values stay in the initial range. The
[loaded cone bounds](AMT-NULL-TWO-CONE.md) apply within their own
weak-coupling and state hypotheses.

### Reflection and reconstruction

Under `x↦−x`, rates are even and gradients, J and E odd in the
paired solution. The inverse is odd, so displacement remains zero;
the longitudinal electric two-form stays closed. The reduced time
currents are even and spatial currents odd, preserving each divergence.
Positive right speed and negative reflected speed preserve a rest gap
where all derivatives match. For each clock independently set

    φ_i(t,x)=t+constant_i+∫_{−∞}^x g_i(t,s) ds.

Compatibility `∂t g_i=∂x a_i` recovers `∂t φ_i=a_i` since the
exterior rate is one. Oddness cancels both full integrals without
requiring pointwise opposition between clocks. This removes exterior
offsets but leaves prepared planar gradients and a constrained field.
It does not test the [flat-slice release](AMT-NULL-TWO-EMISSION.md).
