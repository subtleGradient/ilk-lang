# Can any smooth single-clock Hessian law emit from a flat rate launch?

## Freeze AT226

Remove [AT225's lower-order restriction](AMT-NULL-HESSIAN-SMOOTH.md)
by an exact derivative shift, not by deleting terms.
Check the all-cut kinetic identity on the transformed
open domain, gauge constraint on the original flat
slice, access to a zero radiative history, scalar
regularity assumptions and the distinction between
local readout and detached field. Keep the Maxwell
normalization and identify which hypotheses must change
for a new emitter. Analytic only.

## Result · no detached skew emission from a compatible rate-only release

For the smooth single-clock sector below, a compact
rate disturbance with flat clock slice and initially
zero physical F either fails Gauss or stays on an
exact derivative readout. The field left after that
readout is removed is identically zero. This conclusion
holds along **any** smooth solution in the weak chart;
it does not assume that an isolated scalar theory
can supply an independent continuation.

### 1. Hypotheses and normalization

Use a local Lorentz scalar density depending only on
`p=dφ,S=∂∂φ,F=dA`, metric and orientation. Require
smoothness on an open neighborhood of timelike p,
S zero and F zero, ordinary Maxwell quadratic field
term at S and F zero for each p, and no extra
scalar canonical pair on nearby spacelike cuts.
As in [AT223](AMT-NULL-HESSIAN-COST.md), the necessary
Schur identity is imposed on this **open** jet domain,
not just on a selected solution family. Take a small
regular neighborhood of a uniform bath for evolution.

By the [linear Hessian basis](AMT-NULL-DERIVATIVE-RESIDUAL.md#1-the-linear-source-space)
the part of the action simultaneously linear in
S and F is

    2 h(Y) I(F,K) d⁴x + j(Y) F∧K,    K=dY∧p.

Here `I(F,K)=−F_μν K^μν/4`. The second term is exact.
Remove it and substitute **everywhere**

    F=F̃−h(Y)K,       Ã=A+H(Y)p,      H′=h.

This subtracts precisely the first term at mixed
order via the Maxwell square. There is no term linear
in F independent of S by rotations at fixed p.
Arbitrary scalar counterterms and all higher mixed
terms are retained. The electric Hessian at the
origin stays Maxwell. The transformed jets near
F̃ zero correspond to an open set near `F=−hK`,
which is why degeneracy only on the original zero
section would be insufficient.

On each cut the change in electric argument is
affine in the acceleration at fixed p and other
Hessian entries. The magnetic shift is independent
of acceleration. Thus the change of the joint
velocity Hessian is a congruence by an invertible
triangular matrix, with the same electric block.
The removed boundary has zero joint velocity
Hessian since `F∧K` pairs electric and magnetic
slots and both magnetic slots are independent of
the velocities in question. This proves the same
all-cut identity for the transformed action. The
potential substitution is locally invertible on
smooth histories, with gauge variation unchanged
and scalar variation differing by a differential
operator on the gauge equation as in [AT215](AMT-NULL-DERIVATIVE.md#1-change-variables-before-counting-derivatives).

Now [AT225](AMT-NULL-HESSIAN-SMOOTH.md) applies. The
transformed density has **no term linear in F̃ at
any small S**. In particular for the transformed
electric displacement and magnetic effort

    D̃(p,S,0,0)=H̃(p,S,0,0)=0.

This statement does not make the remaining density
equal to AT179. Clock self-interactions and the
constitutive response at nonzero field remain open.

### 2. The original initial condition is not interchangeable with zero F̃

On a flat clock slice set `φ=const`, `φ_t=s(x)>0`
equal to one outside a compact set, and F zero. As
in [AT215 §2](AMT-NULL-DERIVATIVE.md#2-a-gauss-obstruction-on-the-requested-rate-launch),

    b̃=0,       Ẽ=∇U(s),       U(s)=∫₁ˢ 2r² h(r²) dr.

The exact gauge equation is the transformed one.
The removed boundary's displacement has identically
zero divergence. Thus `div D̃=0`. At fixed actual
p,S the electric derivative is uniformly positive
on a sufficiently small convex chart: take the
least eigenvalue at least `1/2` by continuity from
Maxwell. The segment from Ẽ zero at b̃ zero stays
in this chart. Hence

    0=∫ ∇U·D̃ ≥ ½ ∫ |Ẽ|².

No choice of an undetermined scalar acceleration
can cancel this integral within the chart. Consequently
both fields vanish initially. If s is nonconstant
then its continuous range is an interval containing
one, U is constant there and h must vanish throughout
the interior of the squared-rate range. In particular
`h(1)≠0` excludes such starts. Choosing zero F̃
instead generally prescribes nonzero F at release.

### 3. Homogeneous propagation along the actual history

Fix the actual smooth clock history of any putative
solution. Regard p,S as prescribed coefficients **only
for the gauge uniqueness argument**. Use the partial
electric Legendre transform `𝓗=D̃·Ẽ−L̃` at these
coefficients. Its Hessian in `U=(D̃,b̃)` equals
identity at the bath and is uniformly positive in
a smaller chart, say between `Id/2` and `2 Id`.
Its U gradient `(Ẽ,H̃)` vanishes at U zero for
every p,S. Spatial changes of the clock therefore
provide no inhomogeneous forcing at zero. In
particular with

    R(t,x)=∫₀¹ 𝓗_UU(p,S,θ U) dθ

the exact field equations along the history are

    U_t=Σ_j J_j ∂j(R U),      Id/2≤R≤2 Id,

where the constant symmetric Maxwell curl matrices
are those of [AT220 §2](AMT-NULL-DERIVATIVE-FLUX.md#2-the-physical-generator-cannot-have-a-kinetic-denominator).
Multiplying by `R U` gives

    ∂t(Uᵀ R U/2) = Σ_j ∂j[(R U)ᵀ J_j (R U)/2]
                      + Uᵀ R_t U/2.

On any compact backward region the last term is
bounded by `2 sup ‖R_t‖` times the positive density.
The absolute outward flux is at most twice that
density since `‖J_n‖≤1`. Integrate on shrinking balls
with this conservative speed bound and apply Gronwall.
Zero initial U forces zero U anywhere the required
smooth backward region exists, in particular on
full smooth slabs. Two here is only an energy-estimate
bound for uniqueness, **not** a physical speed claim;
this argument provides no positive cone admission.
No clock equation has been dropped from the actual
history or replaced by an external drive.

It follows that `F=−h(Y) dY∧dφ` throughout. It
vanishes on every affine clock patch, even if the
earlier disturbance was strong enough to leave the
initial rate range while remaining inside the chart.
Only the transformed scalar density contributes to
on-shell stress at zero F̃: the gauge-dependent terms
are at least quadratic there and substitution terms
in the metric variation multiply the gauge equation.
A local unshifted skew value need not imply independent
field work. The exact cone for such a readout is
not assumed to be the AT215 one for an arbitrary law.

This is a negative test for a particular route to
mechanical light, not a no-go for AMT. It uses the
same prepared slice and exterior observer carried
under joint boosts. Non-Maxwell rest Hessians,
derivatives of F, extra material directions, a
restricted data manifold or a singular transition
are different hypotheses. Analytic deduction after
`bce0131`.
