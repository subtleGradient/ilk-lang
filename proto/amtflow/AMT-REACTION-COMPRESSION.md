# Can slow reciprocal compression reverse the work sign?

## Freeze AT169

Add finitely many strictly slower longitudinal modes to
[AT168](AMT-REACTION-BIDIRECTIONAL.md), with quadratic
conservative forcing by the outgoing field and otherwise
general smooth reciprocal response. Seek a co-moving
quadratic preparation at launch. Include the off-block
principal speed shift, scalar work and nonlinear energy
variation. Check degeneracy, restrictions on preparation
and the resonant light-speed endpoint. Analytic only.

## Result · a co-moving release includes exactly the missing speed shift

Slower compression driven by the gradient of a quadratic
wave pressure cannot repair the sign obstruction under
the assumptions below. The same test covers a resonant
longitudinal characteristic at light speed: the cone
itself forbids its quadratic pressure forcing at that
endpoint. The argument never divides by a zero speed gap.

### 1. Hypotheses and preparation

Keep [AT168](AMT-REACTION-BIDIRECTIONAL.md) with additional
real longitudinal entries z invariant under rotations
about n. In cold characteristic coordinates let

    U=(u,v,z),     U_t=F(U,U_x),     F₁=(−u_x,v_x,−Λ z_x),

where Λ is diagonal, `−1≤Λ_ii≤1`. These are gapless
linear transports, not relaxation or oscillator modes.
Take the same continuous positive symmetrizer and
rotationally invariant cold value. Keep the transverse
quadratic work, with arbitrary slow work, and no linear
integrated work. Use rotationally invariant work, or
average it over the compact rotation group. In particular
quadratic transverse–scalar cross terms vanish. The
outgoing–incoming cross terms still vanish by the
translation argument in AT168.

On a pure outgoing jet `u=s h`, `u_x=p h` with h a
fixed transverse unit, assume the longitudinal quadratic
rate at `v=z=0` and zero incoming and scalar gradients is

    F₂,z=d s p

for a real column d. This is the derivative of a quadratic
pressure on that polarization. No restriction on the
reverse quadratic coupling is needed beyond the stated
smoothness, symmetry and cone. The cone requires the
rightward speed bound `1−δ²(s²+p²)/a+o(δ²)` on the
data below. This follows from the AT168 rest ledger;
a material drift of order δ² along n changes the speed
of a cone `1−O(δ²)` only at fourth order by relativistic
velocity addition. We require this bound, not a particular
law for the excess compression load.

Use compact data, with δ a signed small amplitude,

    u=δ s h,      v=0,       z=δ² Z(s),
    Z_i(s)=−d_i s²/[2(1−Λ_ii)]   if Λ_ii<1,
    Z_i(s)=0                     if Λ_ii=1.

Arbitrary such preparations and their local histories
must be allowed. This is a reverse test, not a claim of
natural production. Each fixed strictly positive speed
gap is kept fixed when taking δ small.

### 2. Check the resonant row first

Write `P=−F_(U_x)=P₀+δP₁+O(δ²)` at release. On the
cold +1 eigenspace E, the compression of `H₀P₁` is
symmetric: restrict `H(P−I)` to E on both sides, divide
by δ and take the limit, using `H→H₀`. The upper speed
bound for both signs of δ then makes this compression
zero. Since H₀ preserves E and is positive, the E
projection of `P₁ E` vanishes. In particular its
resonant z rows applied to `(h,0,0)` are `−d_i s=0`.
Thus every resonant d entry vanishes. This uses the
principal derivative of the pressure, not an assumption
that equal-speed channels cannot interact.

### 3. Work and characteristics on the same prepared jet

Let `Yδ(s)=(δs h,0,δ² Z(s))` and define the residual
from pure right translation

    Gδ(s,p)=F(Yδ,Yδ′ p)+Yδ′ p.

Its scalar order-two term is
`[(I−Λ) Z′+d s]p=0`, including the resonant rows.
The transverse order-two term is absent by the half-turn
symmetry. Thus `Gδ=δ³ G₃(s,p)+O(δ⁴)` smoothly in the
profile jets. Write

    h·G₃,out=j s³+A s²p+B s p²+C p³.

These are **effective** coefficients including reverse
pressure coupling. There need not be an invariant graph
`z=Z(u)` at later times.

At launch subtract the common translation from the
work derivative, including translation of z. The work
variation has order-δ term only in the outgoing block,
`δ h(μ s−νs_xx)`. The scalar variation, including that
from cubic transverse–scalar energy, is `O(δ²)` and
now multiplies an `O(δ³)` residual rather than an
`O(δ²)` source. Thus the quartic identity is exactly
the [AT167 weight test](AMT-REACTION-GRADIENT-SPEED.md#2-isolate-one-term-in-the-work-derivative)
for the effective coefficients: `μ C+ν A=0`.

For the signal test take `w=Yδ′/δ=(h,0,δZ′)` for
nonzero δ. A direct chain rule gives

    (I−P)w=∂p Gδ/δ=δ² ∂p G₃+O(δ³).

The scalar component of w is essential: it incorporates
the first-order mixing that an outgoing-only Rayleigh
test would miss. Apply the actual symmetrizer bound
`wᵀH(I−P)w ≥ (1−q_bound) wᵀH w` with the prescribed
upper speed `q_bound`. Divide by δ² and pass to the
limit. H₀ is scalar on the outgoing transverse block
and has no cross terms there, by rotations and cold
symmetry. Hence

    A s²+2B s p+3C p² ≥ (s²+p²)/a.

The two axis tests again contradict conserved work.
No differentiation of H, continuation of a repeated
eigenvector or approximation of a shock is involved.

The result leaves open nonconservative quadratic
production, restricted state constraints, nonlocal work,
additional cold dynamics and other charge prescriptions.
In particular a source proportional to `p²` need not
have a local co-moving primitive `Z(s)`. The calculation
is an exact launch obstruction in a jointly transformed
bath, not an exclusion of arbitrary AMT compression.
Analytic deduction after `b1a8e7f`.
