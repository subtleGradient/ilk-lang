# Can a reciprocal clock carry the missing overlap momentum?

## Freeze AT175

Replace the prescribed axis of [AT174](AMT-NULL-OVERLAP.md)
by a unit normalized timelike scalar gradient, with
positive compressive work and sublight characteristics.
Keep the overlap action. Test the complete mixed Hessian,
hyperbolicity, symmetric translation current and actual
recoil. Check the original q cone separately from the
weaker invariant proposal `q²=1−R`; reject a cone if
unsupported. Identify the state cost and cold access.
Analytic comparison only.

## Result · recoil restores symmetric momentum but breaks the old cone

The dynamical clock pays the missing momentum exactly.
The tighter [AT174](AMT-NULL-OVERLAP.md) speed bound
**fails** for arbitrarily weak crossed backgrounds. The
separately frozen `q²=1−R` still contains the complete
signal cone on the domain below. The clock is independent
material information and does not by itself generate a
skew wave from zero.

### 1. A scalar medium with explicit energy and reaction

**OURS:** use a shift-symmetric scalar φ with future
axis `u=−∂^♯φ/√Y`, `Y=−η⁻¹[dφ,dφ]`, `φ_time>0`.
Write `s=√Y`. Use the same closed two-form as AT174,
with I,J and `R=I²+J²` invariant. Define W to be its
ordinary Maxwell energy in the u rest tetrad, that is
`M_μν u^μ u^ν` with M the Maxwell stress. Take

    L=Y²/4 + I + R/t,    t=1−W,    1/2<Y<2,   W<1/16.

The clock equation is `∂μ L_(∂μ φ)=0`. The gauge
equations and efforts in an instantaneous inertial rest
frame are those of AT174; when differentiating them
the changes of u must also be included. There is no
external axis in the action. This is a selected acoustic
comparison with cold speed `1/√3`, not the printed bulk
modulus. The cone prescription uses the reciprocal
metric of AT174 in the local u tetrad.

For example write `P=E×b` here, and use A,B,C from
AT174. At an event in that tetrad the clock current is

    j⁰=s³,         j_sp=−2C P/s.

Indeed the differential of W with respect to axis
three-velocity at rest is `2P`. The spatial clock
gradient changes that velocity by `−δ∇φ/s`.
The canonical energy flux of the clock is `s j_sp`,
so the total flux becomes `−(A+C)P`, exactly the gauge
momentum `−D×b` there. The clock has zero canonical
spatial momentum there. More fully the symmetric
translation tensor at that event has slots

    energy = 3Y²/4 + U_wave,
    flux = momentum = −(A+C)P,
    stress = (Y²/4) I₃ + T_wave,

with `U_wave,T_wave` as in [AT174 §3](AMT-NULL-OVERLAP.md#3-work-momentum-and-the-missing-reaction).
These are the translation current after gauge improvement:
in any inertial chart the scalar adds `j⁰ φ_time` to
the Legendre term, `φ_time j_sp` to energy flux,
`−j⁰ ∇φ` to momentum and `−j_i ∂jφ` to spatial stress,
with the **total** L used once in energy and pressure.
The field equations give ordinary conservation by the
product rule. Equivalently vary the covariant scalar
action with respect to η. Symmetry in every local rest
tetrad gives symmetry as a tensor, hence orbital angular
momentum conservation. This is not conservation of the
original PP deviation with its torsion connection.

Recoil is active. On a slice with `φ_time=1, ∇φ=0`
everywhere the clock equation initially gives
`3 φ_tt=2 div(C P)`: the axis has zero initial time
derivative because `∇φ_time=0`. In a planar patch take
`E_y=f(x)`, constant nonzero `b_z=b₀`, other entries
zero. Both Gauss constraints hold and `C f b₀` varies
for suitable arbitrarily small nonconstant f away from
`f²=b₀²`. This source survives on compact data by
cutting off potentials for initial D,b as in AT174.

### 2. Keep the moving-axis Hessian

Work at an event in the inertial rest chart, varying
the fields along a straight line. Write `e,h` for the
two-form variations and `ρ,g` for the time and spatial
gradient variations of φ. Set `z=−g/s`. The axis
three-velocity has first and second variations z and
`−2ρ z/s`. With T the ordinary spatial Maxwell stress,
`‖T‖≤W`, one obtains

    δW=E·e+b·h+2P·z,
    W″=|e|²+|h|²+4δP·z−4(ρ/s)P·z+2(W|z|²+T[z]),
    δP=e×b+E×h.

This follows from `W_moving=γ²(W+2P·v+T[v])`.
The full Hessian is therefore

    L″=Y(3ρ²−|g|²)+A(|e|²−|h|²)+2B e·h
         + C W″ + (2/t)|δX+X δW/t|².

Here `X=(I,J)` as before. The time block `(e,ρ)` at
`h=g=0` is positive. For the spatial block `e=ρ=0`
the last square is at most

    (4/t³)(2W|h|²+4W⁴|z|²)
       ≤ 0.61 |h|² + 0.001 |g|².

Use `|δX|≤√(2W)|h|`, `|P|≤W`. The remaining positive
cost in `C W″` is bounded by
`C(|h|²+2|h||g|+|g|²/2)` since `|z|≤√2 |g|`.
With `A≥13/15`, `C≤1/225`, the spatial block is
strictly negative. Partial Legendre transformation in
E and `φ_time` thus gives a positive definite Hessian
in `D,j⁰,b,∇φ` by the same block square as AT174.
The clock pair is divergence/gradient with matching
off-diagonal signs in these variables; the two curl
blocks remain transposes. This supplies a local symmetric
hyperbolic system with Gauss and curl-free gradient
constraints propagated. The rest-chart argument yields
local charts near each state, not a global inverse.

### 3. The surviving speed bound

For a principal plane of signed nonzero speed v and unit
normal n, set `h=−n×e/v`, `g=−nρ/v`. The principal
equations force L″ zero on that variation: the gauge
terms cancel by AT174 and the clock terms cancel by
`v δj⁰=n·δj_sp`. Take `q²=1−R`, `|v|>q`. Then
`q²≥255/256`, `e·h=0`. The electromagnetic part
excluding the mixed axis terms and final square is at
least

    [(A+C)−(A−C)/q²]|e|²
      = C[1+(1−A t²)/q²]|e|² ≥ C |e|²,

because `A t²=t²+2It≤1−W²`. The actual bound is
strictly larger for e nonzero and `|v|>q`. For the
clock and mixed terms use `|g|≤|ρ|/q`,
`|δP|≤√(2W)√(|e|²+|h|²)` and `W I₃+T≥0`.
The bare clock coefficient is `Y(3−1/q²)>0.99`.
The two indefinite terms cost at most

    C (3 |e||ρ| + 0.51 ρ²).

Since `3|e||ρ|≤|e|²/2+4.5ρ²` and `C≤1/225`,
L″ is positive on every nonzero such plane variation,
also when C vanishes by the strict speed inequality.
This excludes both speed signs outside q. The symmetric
principal estimate gives the full ray cone as in AT174;
all baseline timelike time conormals of the same orientation
remain positive for the local symmetric system. Joint
boosts transport the dynamic gradient and detector.

### 4. A mixed characteristic outside the original cone

Set `Y=1`, `n=ẑ`, `E=(x,0,z₀)`, `b=(0,−r x,0)`
with fixed small nonzero `z₀` and sufficiently small
positive x. Here r is just a ratio. Let
`v₀=√((A−C)/(A+C))`. Choose r solving

    r=v₀ (t+I)/(t−I).

At x zero the right side is independent of r and
positive; smooth local solvability follows by the
implicit function theorem. Then `J=0`, `I>0`, `C>0`.
At speed v₀ take `e=x̂`, `h=−ŷ/v₀`, `ρ=0`.
One has `δI=x(1−r/v₀)`, `δW=x(1+r/v₀)`, `δJ=0`.
The chosen ratio makes the final Hessian square vanish.
The entire pure gauge quadratic form on this probe is
zero, but `δP·n=−x(r+1/v₀)≠0`. The mixed `4C δP·z`
therefore gives a nonzero off-diagonal with the clock
probe. The restricted plane Hessian has a negative
direction at v₀.

For fixed n the plane Hessian on independent `(e,ρ)`
is continuous in positive v and positive at sufficiently
large v. Hence it has a null **eigenvector** at some
`v>v₀`. Stationarity in all four amplitudes is precisely
the principal gauge and clock equations (the plane
substitution is the potential variation, including the
longitudinal electric component). In particular this
root respects Gauss, not just a negative trial value.
These constant rest backgrounds solve the local equations,
and can also be installed in a compact perturbation by
the initial cutoff construction. Thus the old cone fails
inside the regular domain, not just near a singularity.

### 5. What the change buys and costs

At null field the clock forcing is zero and the exact
free null pulses with uniform clock persist. If a collision
remained null in its whole detector diamond, the clock
would remain uniform there by uniqueness, and the
[AT174 free-overlap contradiction](AMT-NULL-OVERLAP.md#4-overlap-is-reached-not-merely-assigned)
still applies. Conversely zero two-form stays zero for
arbitrary smooth clock motion by uniqueness. The clock
fixes a hypersurface-orthogonal axis and introduces an
independent compression variable even at zero skew.
The weaker q is a stipulated invariant function of the
same R entering the action, not a derived equation of
state or a claim that every characteristic saturates it.
The original PP velocity charge, general rotation,
mechanical emission and material identification remain
unresolved. Analytic deduction after `f64d845`.
