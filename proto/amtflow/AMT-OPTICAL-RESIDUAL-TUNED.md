# Does matching the entire pure-slip axis supply the missing carrier?

## Freeze AT129

Keep the momentum and spatial split of [AT126](AMT-OPTICAL-RESIDUAL-SPLIT.md)
but allow `H=F(φ,Y)+M(φ)(B+U)`. Require cancellation of
the [AT128](AMT-OPTICAL-RESIDUAL-CARRIER.md) quadratic-in-time
excess at every weak pure slip. Check a reciprocal example,
its loaded speed and the fourth time coefficient for compact
azimuthal slip with the canonical rotation. Control signs
uniformly up to flat support boundaries. No physical runs.

## Result · a fourth-order surplus survives exact matching

Even if the initial acceleration matches at **all** weak
pure-slip amplitudes, the first spatial response can produce
a surplus with no smooth longitudinal carrier. This holds
for the canonical rotation in the family below with
`M′(0)≤0`, including an explicit reciprocal example satisfying
the loaded front bound. No lower bound on the amplitude of
the pulse near its edge is needed.

### 1. The exact constitutive condition

Keep [AT126 notation](AMT-OPTICAL-RESIDUAL-SPLIT.md),
`Y=D+P`, `H=F(φ,Y)+M(φ)(B+U)`, `A=F_Y`. Require smooth
coefficients, `M(0)=A(0,0)=1` and `F_φ(0,0)=0`. Thus
`C=A,G=M` and the same canonical exchange holds. Initially
only d is nonzero. With `W=φ−a|r|²`, the exact initial
acceleration is

    W_tt=A T(0,D),     T(φ,Y)=−F_φ(φ,Y)/κ−4a A(φ,Y)Y.

Matching at every weak pure slip is `T(0,Y)=0` on an
interval, in particular `A_φ(0,0)=−4aκ`. A negative mismatch
fails coverage with the canonical lift; a strictly positive
mismatch throughout a punctured interval has the
[AT128 extremum problem](AMT-OPTICAL-RESIDUAL-CARRIER.md#2-a-global-requirement-on-the-longitudinal-rate).
This is a deliberate test of exact matching, not an assumption
that every smooth function has a fixed sign near zero.

For a control take `κ=1/(4a)` and

    y=exp(−φ)Y,    F=y−c y²,    M=(1−φ)² exp(φ),    c>2a.

Here c is a dimensionless coefficient, not light speed.
Then `T=0` identically and `M′(0)=−1`. The momentum
Hessian has eigenvalues A and `exp(−φ)(1−6c y)`, so
the same symmetric argument as AT126 applies on a small
regular neighbourhood. All front speeds are bounded by

    √(AM)=(1−φ)√(1−2c y)
          ≤ 1−φ−c(1−φ)exp(−φ)Y ≤ 1−φ−2aD=q

there by strict `c>2a` and continuity. This bounds support
relative to q, with `q≤1` still a separate requirement.
Neither this control nor the following obstruction uses a
postulated dissipative term.

### 2. Compute the next time coefficient without second spatial jets

Take smooth compact axisymmetric azimuthal slip off the axis.
The canonical `r_t=A d` stays azimuthal by the same symmetry
as [AT127](AMT-OPTICAL-RESIDUAL-RING.md), so `div r=0`.
For `L=∂t(A⁻¹∂t)−div(M∇)` the exact equation is

    LW=T(φ,Y)+4a A P−M′(φ)(B+U)/κ
       +2aM|∇r|²+2a ((r·∇)r)·∇M.

Set `R=A(0,D₀)d₀` and `A₀=A(0,D₀)`. Time reversal
negates r,b,π and preserves d,φ. Thus W is even and
`W(0)=W_tt(0)=0` as spatial functions. In particular its
spatial derivatives do not contribute at order t² in LW.
Writing `W=t⁴ W₄+o(t⁴)`, we have

    r=tR+O(t³),       φ=t² a|R|²+O(t⁴),
    π=2aκ t R·d₀+O(t³),
    12 W₄/A₀ = a T_φ(0,D₀)|R|² + 8a³κ A₀(R·d₀)²
               − M′(0)|curl R|²/(2κ) + 2a|∇R|².

The potentially large variation of Y drops out since
`T(0,Y)` vanishes identically. The last term of LW and U
are fourth order or higher. These are exact Taylor
coefficients at release on a smooth local solution; no
uniform relative Taylor estimate at the support edge is used.

### 3. A single connected exterior defeats the remaining carrier

Let `M′(0)≤0` and bound `|T_φ(0,D)|≤K` on a small closed
slip interval. Choose a solid torus of revolution entirely
in `0<ρ<ρ_max` with `2/ρ_max²>K`. The explicit control
has K zero and needs no such size restriction. Take a small
smooth azimuthal bump positive throughout the interior and
zero outside. The ordinary Euclidean derivative includes
the angular term, so `|∇R|²≥|R|²/ρ²`. Hence everywhere
in the interior

    12 W₄/A₀ ≥ a(2/ρ_max²−K)|R|² > 0.

Outside, including the flat boundary, W₄ vanishes. This
argument does not exchange a small-time limit with an
infimum over the open torus.

A spatially constant background is zero by the cold exterior.
If `W=|L_long|²` for a smooth curl-free longitudinal velocity
in units of light speed, its value and first time derivative
vanish initially. Its second derivative divided by two would
be a global gradient of squared norm W₄. As in AT128 its
potential is constant on the connected exterior, and must
have an interior extremum. This contradicts the strict sign.
Thus fitting the full pure-slip response, even with the
loaded speed bound, does not solve the velocity equality.

The fourth-order test fixes the canonical primitive; first-rate
rigidity alone does not fix its higher rates. The argument
compares exact rest-frame data and times carried with the
apparatus under joint boosts. It does not admit a dynamical
material axis or infer mechanical preparation of the pulse.
Analytic deduction after `0a4e009`.
