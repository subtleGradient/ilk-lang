# Can relative motion and light share a loaded sublight cone from cold saturation?

## Freeze AT287

Keep the [AT286](AMT-FILLED-CONE.md) filled axis
and let a second gradient measure relative motion.
Unlike [AT228](AMT-NULL-TWO-CLOCK.md) allow optical
stiffness to change at nonzero mechanical load.
Test a Lorentz scalar quartic action with a common
cold light speed for both mechanical modes and
Maxwell, positive reciprocal work, Gauss constraints
and a reciprocal cone narrowed at quadratic order
even on relative drift or null fields. Include a
nonconstant electric cross term and check flat
activation, transverse source and state costs.
Reject a proof using only separate uncoupled cone
tests. OURS, analytic comparison only.

## Result · a causal common cold cone with a mechanically generated magnetic field

There is an explicit open chart on which both
scalars and the Maxwell field have positive local
work and a common reciprocal speed bound **below**
baseline light at every nonzero load. All three
sectors reach baseline light at rest. One compact
relative rate on flat potentials generates nonzero
magnetic field. The price is a filled clock and
an independent relative gradient, a new load law,
and optical stiffness that changes under mechanical
load. This is not the printed PP stress or a
demonstration of trapping.

### 1. A common scalar load and a reciprocal action

Use dimensionless bath units, `p=dφ`, `r=dχ`,
`s=√(−p²)`, `u=−p^♯/s` future and `F=dA`.
The second active clock can be written `φ+χ`;
χ is the difference, cold r zero. In the
instantaneous u frame define

    x=(s−1,r₀,r_sp,E,b),      ε=|x|,      κ=1/4,
    Q=|x|²+2κ E·r_sp,         q=1−2Q,
    L=−p²/2−r²/2+I(F)+2Q²,    I=(|E|²−|b|²)/2.

Use `F₀ᵢ=−E_i`, `F_ij=−ε_ijk b_k`. All terms
are Lorentz scalars: `r₀=r(u)`, `E_μ=F_μν u^ν`,
and twice the measured Maxwell energy gives the
field norm. This quartic prescription in the
rest entries is **OURS**; numerical coefficients
are fixed comparison choices, not fitted to data.
For `ε<1/256`, `3ε²/4≤Q≤5ε²/4`.
The relative speed of the second clock satisfies
`|w|²=|r_sp|²/(s+r₀)²≤ε²/(1−2ε)²≤1−q`.
The proposed reciprocal metric is
`η/q+(1/q−q)u♭⊗u♭`. Unlike the earlier invariant
overlap, even a pure null field contributes to Q.
No identification with the PP split, α-normalized
slip or Clebsch rotation is implied.

Write the full differential

    δL=j_φ·δp+j_χ·δr+½ P^{μν} δF_μν,
    j_φ=−p^♯+4Q Q_p,    j_χ=−r^♯+4Q Q_r,
    P=−F^raised+4Q Q_F,

where Q_F uses the same half pairing. All three
first-index divergences vanish. For example in
the instantaneous inertial frame

    D=E+8Q(E+κ r_sp),     H=b−8Q b,
    j_χ⁰=(1+8Q)r₀,        j_χ,sp=−r_sp+8Q(r_sp+κ E).

The p derivative acts on the entire moving frame,
not just s. As in [AT229](AMT-NULL-TWO-CONE.md#1-action-and-accounting),
Gauss `div D=div b=0` propagates by `D_t=−curl H`,
`b_t=curl E`, and each gradient propagates by
compatibility. The translation tensor with one
index lowered is

    T^μ_ν=L δ^μ_ν−j_φ^μ p_ν−j_χ^μ r_ν−P^{μλ} F_{νλ}.

Its divergence vanishes by the product rule,
gradient compatibility and Bianchi. Lorentz
invariance makes the raised tensor symmetric
(vary all slots under an infinitesimal boost
or rotation), conserving orbital angular momentum.
The energy is the partial Legendre transform
in `(p₀,r₀,E)`; relative work subtracts its
cold tangent, including the φ shift charge.

### 2. A joint Hessian estimate including every axis derivative

Vary linearly in an inertial frame coinciding with
u at the event. Put `δp=(ρ,g)`, `δr=(σ,l)`,
`δF=(e,h)` in electric and magnetic slots, and
`N²=ρ²+|g|²+σ²+|l|²+|e|²+|h|²`. Denote
`y=(ρ,σ,l,e,h)`. The boost to the varying rest
frame may be rotation-free. At the base point

    |δx−y|≤2 ε N,       |δ²x|≤20 N².

Indeed `s′=ρ`, `s″=−|g|²/s`. The frame velocity
has derivatives `z=−g/s` and `−2ρ z/s`. A boost
generator of velocity z has Euclidean operator
norm at most `|z|` on covectors and on the paired
electric/magnetic slots (the latter exchanges
cross products). The second derivative of the
boost representation at zero is the square of
that generator plus the generator of the second
velocity derivative, by the rapidity expansion.
Thus the remaining second derivative costs at
most `2|z|N+(|z|²+2|ρ z|/s)ε`. These bounds
include changing the rest projection of r.

Writing `Q=xᵀ M x`, M has spectrum in `[3/4,5/4]`.
The preceding inequalities give

    |Q′|≤3 ε N,      |Q″|≤3 N²,
    Q″≥(3/2)|y|²−60 ε N².

For the lower estimate expand `2δxᵀ M δx`
around y (cross loss at most `10ε N²`) and
bound `2xᵀ M δ²x` by `50ε N²`. Consequently
`|(2Q²)″|≤51 ε² N²`. The unperturbed time and
negative spatial blocks are identity. Both retain
strict positivity, so the time inverse exists
locally and the Hamiltonian Hessian is positive
by the Legendre block square. The constant
curl and gradient-divergence matrices acting
on the Hamiltonian derivatives are symmetric,
giving a symmetric hyperbolic reduction with
constraints as above. This is local convexity,
not a global work floor.

### 3. All directions, including the mixed sector

For a characteristic of signed speed v with
`|v|>q` and unit normal n, compatibility forces

    g=−nρ/v,     l=−nσ/v,      h=−n×e/v.

The principal equations imply `L″=0` on the
variation by pairing each current variation
with the corresponding gradient or closed
field variation as in [AT229 §3](AMT-NULL-TWO-CONE.md#3-uniform-estimate-at-the-loaded-light-boundary).
Put `Z²=ρ²+σ²+|e|²`. Then `N²≤(1+q⁻²) Z²≤2.01 Z²`,
`|y|²≥Z²`. The free form is at least
`−(q⁻²−1)Z²≥−4.01 Q Z²` since `q=1−2Q`.
But the added form is

    4(Q′)²+4Q Q″ ≥ 4Q(1.5−60·2.01/256) Z² > 4.01 Q Z²

for Q positive. At Q zero the free form itself
is strictly positive for `|v|>1`. Thus no such
characteristic exists, including longitudinal
electric variations. Zero-speed compatibility
modes do not threaten this bound. Symmetric
hyperbolicity gives the corresponding local signal
bound, with the whole experiment jointly boosted.
The [AT228 constant-coupling obstruction](AMT-NULL-TWO-CLOCK.md)
does not apply: the electric and magnetic
stiffnesses at F zero have changed when r or
the filled rate is loaded.

### 4. A flat mechanical release produces transverse response

Take `p=dt`, `r=δ f(x) dt`, `F=0` initially
with spatially flat potentials and f smooth compact.
Then D and b vanish, so both Gauss constraints
hold. At release `u_t=0` by compatibility and

    E_t=−8κ δ³ f² ∇f/(1+8δ² f²).

This first derivative is a gradient, insufficient
to show magnetic onset. For that test fix a short
common time interval and use the linear relative
wave ψ with initial value zero and rate f. Put
`W=ψ_t²+|∇ψ|²`. The cubic coefficient satisfies

    D₃=E₃+8κ W ∇ψ,      H₃=b₃,
    (∂tt−Δ)b₃=−8κ ∂t curl(W ∇ψ),
    b₃(0)=∂t b₃(0)=0.

Here coefficients multiply powers of δ, with
no extra factorial. The action has no cubic
piece about rest; the first correction to scalar
gradients is order three. The cubic D term uses
only the linear fields, and there is no magnetic
source in H at that order. The exact local error
is `sup |b−δ³ b₃|≤C_f |δ|⁴` on a fixed sufficiently
short interval: insert the linear solution and
all cubic forced solutions into the smooth canonical
system. Their residual and initial mismatch in
H⁴ are at most `C_f |δ|⁴` by Taylor on the
fixed chart (expand the initial Legendre data too).
Smooth compact data give uniform H⁶ control there
by symmetric energy estimates; the difference
estimate in H⁴, Gronwall and Sobolev embedding
give the stated bound. No long-time limit is taken.

Taylor expansion of the linear wave gives

    curl(W ∇ψ)=t³ B+O_f(t⁵),
    B=[(2/3) f ∇Δf+∇|∇f|²]×∇f,
    b₃=−2κ t⁴ B+O_f(t⁶).

Indeed `∇ψ=t∇f+t³∇Δf/6+O_f(t⁵)` and
`W=f²+t²(f Δf+|∇f|²)+O_f(t⁴)`. All time
remainders are bounded on the fixed interval
by the corresponding smooth derivative suprema.
For f equal to `x₁+x₁ x₂` near zero with a compact
cutoff, `B(0)=−2 e₃`. Choosing a fixed sufficiently
small positive t first and then sufficiently small
nonzero δ yields actual magnetic response. This
is a constructed instrument for activation. It
proves neither permanent outgoing work nor binding.

The filled axis and relative gradient are independent
state costs unless an inverse is supplied; neither
is being inferred from the seven PP rest entries.
This chart is a comparison, not physical admission.
Analytic deduction after `065bde0`.
