# Does the pair impulse move a localized energy center?

## Freeze CI2

Keep the constructed [CI1](AST-CUBIC-PAIR.md) data and exact law.
Test the center of scalar energy weighted by a smooth ball cutoff
of radius R around the right initial core. Predict acceleration times
isolated energy equal to the leading half-space force, uniformly
over each fixed time interval in the ordered limits D large then R
large. Check dependence on cutoff, normalization, initial drift,
nonlinear field distortion, phase and finite propagation. Also test
local charge change. No inference on a collision time growing with D.

## Result · the leading impulse appears at the core

Take `y=x−(D/2)e₁`, `w=w₀(y/R)` with any fixed smooth radial
`0≤w₀≤1`, one inside the unit ball and zero outside radius two.
Use the canonical field energy density e, momentum density p, and
internal charge density q in the [CI1 bath frame](AST-CUBIC-PAIR.md).
Define on each lab slice

    B_R=∫w e,      X_R=∫y₁w e / B_R,       Q_R=∫w q,
    l_D=A exp(−κD)/D,       N(F)=gF³−λF⁵.

The fixed window excludes the other center for `D>2R`. Let E be
the isolated wave energy. Uniformly for `0≤t≤H` with H fixed,

    E X_R″(t)/l_D → −4πκ A cos θ,
       Q_R′(t)/l_D → −4π A sin θ.

Here and below convergence means the limsup of the absolute error
as `D→∞` tends to zero as `R→∞`. In particular, first choose a
large **finite** window for a desired coefficient accuracy and then
sufficiently large separation. This is not an approximation uniform
on the time scale needed to traverse the separation.

### 1. Initial acceleration and drift are different

Write `L=F(|y+D e₁|)`, `F=F(|y|)`, and `U=L+exp(iθ)F`.
On each fixed ball `L/l_D→b=exp(−κy₁)` with first derivatives.
The true wave initially has `u_tt=−ω²U+S`, where

    S=N(U)−N(L)−exp(iθ)N(F),      N(u)=(g|u|²−λ|u|⁴)u.

Direct differentiation gives `p_t=−Re(S* ∇U)` since the two
frequency terms cancel. Also `q_t=Im(U* ΔU)`. Hence locally

    p_t/l_D → −cos θ b ∇N(F),        q_t/l_D → −sin θ b N(F).

The second sign follows from `sin θ [F N(L)−L N(F)]`; it is not
obtained by identifying charge with momentum. Both limiting functions
are integrable with arbitrary polynomial weights by the cubic tail.
From `e_t=−div p`, the second derivative of the numerator is
`∫∇(y₁w)·p_t`. The cutoff gradient is bounded independently of R.
Pass to the ordered limits, integrate by parts, and use

    ∫ b ∂₁ N(F)=κ ∫ b N(F),      ∫ b N(F)=4π A.

The last identity is the angular integral of the [tail formula](AST-CUBIC-PAIR.md#2-exact-slice-and-asymptotic-coefficients).
For fixed R the isolated numerator and all its derivatives vanish
by symmetry and stationarity; `B_R` tends to the isolated window
energy and its first two derivatives are `O_R(l_D)`. The quotient
corrections to the second derivative are therefore `O_R(l_D²)`.
The isolated window energy tends to E.

In contrast `p(0)=ω j(0)` so `e_t(0)=ω q_t(0)`. This gives

    E X_R′(0)/l_D → −ω sin θ ∫ y₁ b N(F).

The integral is negative by reflection and positivity of N(F).
At quadrature the center can drift at leading order without a
leading acceleration. At equal or opposite phase the initial drift
is exactly zero, without a large-distance limit.

### 2. Why the nonlinear wave does not wash out the coefficient

Let `u_s=exp(iωt)U`, a comparison only. Its stress and charge
current are time independent. The exact solution differs from
it by `O_{R,H}(l_D)` with first derivatives on the fixed window:
the polynomial residual there and on its H-enlargement has this
bound, so use the zero-data cone estimate of [CI1](AST-CUBIC-PAIR.md#3-a-finite-impulse-not-just-the-initial-derivative).
For the second moment derivative we need an estimate independent
of R on the **annulus** `R≤|y|≤2R`, for large R compared with H.

At radius r there, after D is sufficiently large for this fixed R,
on the entire backward cone the right wave and first derivatives
are bounded by `C_H exp(−κr)`, the left ones by `C_H l_D exp(κr)`.
Choose D large enough that the latter bound is smaller than the
former throughout. Every residual term has at least one factor
from each wave and at least three factors in total. Thus S and
its first derivatives are `O_H(l_D exp(−κr))`. The retarded
estimate gives the same bound on the field difference and first
derivatives. Since stress and current are at least quadratic, their
differences from the stationary comparison are bounded there by

    C_H l_D exp(−2κr).

For the true solution, twice differentiating `∫y₁w e` gives
`∫∂ij(y₁w) Tⁱʲ` by symmetric stress conservation. Subtract its
value at zero, where the comparison is exact. The Hessian vanishes
off the annulus and costs `C/R` there. Consequently the change in
this second derivative is at most `C_H R² l_D exp(−2κR)`.
The same bound holds for the change in `Q_R′=∫∇w·j`. On the
fixed window all the quotient estimates in §1 persist by the
first-derivative comparison and the same conservation identities.
This proves the uniform limits without prescribing core motion.

For equal and opposite phase the signed displacement over H thus
has leading term `−2πκ A l_D H² cos θ/E`. The other center has
the reflected displacement by symmetry. The mechanism is the
nonlinear response to the other profile's already present tail.
No instantaneous communication across D is involved. These are
energy centers, not individual material trajectories. The result
neither determines a collision outcome nor ensures a pair can be
prepared with errors smaller than this exponentially small signal.
Analytic deduction after `5aa4dc3`.
