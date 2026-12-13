# Can the scale cover even the measured slip at a magnetic node?

## Freeze AT122

Revisit [AT21](AMT-OPTICAL-NODE.md) with a magnetic rather
than electric spatial jet and the one-sided PP budget only
after release. Test a regular local canonical Hamiltonian of
scale, momentum, scale gradient and the two skew vectors.
Allow general isotropic cross terms and no fixed cold scale
speed. Require regular compatible data, reciprocal work,
both curl signs, nonzero cold response and an explicit escape.
No physical run.

## Result · the observable slip alone overruns the budget

At a zero of the measured tensor deviation, an ordinary
magnetic curl can start the electric slot at first order in
time while the canonical scale has **zero second derivative**.
No nonnegative hidden velocity cost can repair that shortfall.
Unlike [the electric node](AMT-OPTICAL-NODE.md), this test
needs no positive lower bound on the scale wave speed or on
the future rotation rate. It is an exclusion for the following
canonical comparison, not for a general tensor evolution.

### 1. Scope and exact work

Use [AT18 bath coordinates and units](AMT-OPTICAL-SCALE.md)
and any smooth local density `H(q,π,a,d,b)` with `a=∇q`
and no derivatives of the other entries. Set

    q_t=H_π,       π_t=div H_a−H_q,
    d_t=−σ curl H_b,      b_t=σ curl H_d,    σ=±1,
    div d=div b=0,        e=H_d.

The measured electric slot is the induction effort here.
Then `∂t H+div(−q_t H_a−σ e×H_b)=0` by the product rule.
Require isotropy under proper rotations, equilibrium
`H_π=H_q=0` at `(1,0,0,0,0)`, and `H_ππ>0` there.
Write the cold d,b Hessian as

    [ A I   C I ]
    [ C I   M I ],        A>0,     Δ=A M−C²>0.

No parity assumption removes C or the scale gradient
mixings. At the linear level on transverse fields the curl
block has speeds `±√Δ` (longitudinal gradients drop out).
The light normalization would give Δ one; even a slower
nonzero speed fails below. This does not certify the other
characteristics. The target is merely the necessary inequality

    1−q ≥ |e|²/α³

of the [PP velocity ledger](AMT-CHANNELS.md#L77). The
Hamiltonian need not equal the printed deviation energy.

### 2. Compatible initial fields

Work first on a local planar patch in coordinates x,y,z:

    r=ε x² e_y/2,       b=curl r=ε x e_z,
    d=−(C/A)b,         q=1−K ε² x⁴,       K>1/(4α³).

Here ε is a nonzero small amplitude. Both curl constraints
hold and the regular spatial pair `λ=ε x²/2, β=y` has
orthogonal gradients. At x zero use the velocity itself,
not the singular radius quotient. Choose π by `H_π=0`
pointwise, possible by the implicit function theorem.
Isotropy precludes scalar-vector linear mixing at cold rest,
so `π=O(x²)`, `π_x(0)=0`. The chosen d cancels the electric
term linear in b. More precisely `e=O(x²)` with coefficient
at x² of order `O(ε²)`: a contributes only at order x³
and π cannot give a linear vector. Thus for sufficiently
small ε and a small interval the slack

    1−q−(|e|²+|r|²)/α³

is x⁴ times a smooth strictly positive function. If equality
is required initially, it can be supplied by a longitudinal
potential with derivative x² times the square root of that
function in normalized units and zero background. Nothing
requires this extra potential to evolve independently in
the test. The inequality alone needs no such completion.
Additional velocity orthogonality or exact `div e=0` is
not asserted for arbitrary cross terms.

The planar data are local jets, not a claim of finite
energy on an infinite plane. One can test exact periodic
data in the separated subclass, with
`r=ε(1−cos x)e_y`, `b=ε sin x e_z`, `d=π=0`,
`q=1−|r|²/α³`, using [AT18](AMT-OPTICAL-SCALE.md).
Then e vanishes identically, all other loads may be zero,
and the exact ledger and its first time derivative agree
with `r_t=0` at release. The same nodal argument applies.
This supplies a control where the initial equality needs
neither extra slack nor a hidden gradient rate.

### 3. Test the cold event

At x zero all entries are cold, `∇q=∇²q=∇π=0`, and
`q_t=∇q_t=0`. In `div H_a` the only possible remaining
terms are constant multiples of `div d` and `div b`,
both zero by the constraints. Hence `π_t=0`. The
scalar-vector mixed Hessians vanish at the event, so

    q_tt=0.

By contrast `curl H_b=(M−C²/A) curl b`, `curl H_d=0`
at this point. With `a_t=0` the measured rate is

    e_t=−σ Δ curl b=σ Δ ε e_y.

All formulas here are exact derivatives at the initial
event, not high-frequency asymptotics. Consequently at the
same spatial point any smooth continuation requires

    1−q−|e|²/α³ = −Δ² ε² t²/α³ + o(t²).

The sign fails immediately for either orientation. Allowing
unknown amounts of longitudinal motion, background load
or rotation **after** release only makes the required deficit
larger. The event uses a fixed rest tetrad with complete
initial slice and gradients carried under a joint boost.

### 4. Consequence for a successor

A successful rule admitting these data must supply at least
`−q_tt≥2|e_t|²/α³` at the event. This is a condition on the
measured scale, not necessarily on a canonical variable.
For example the [AT22 variable shift](AMT-OPTICAL-TRANSFORM.md)
contains a term quadratic in `d_t` which is invisible to
the above local H, though that comparison fails its loaded
cone. Different brackets, additional derivatives, a modified
electric identification, a singular cold law or a genuine
physical reason excluding these releases require separate
tests. No mechanical preparation or positive admission is
inferred. Analytic deduction after `2db023c`.
