# Can a scale potential repair the homogeneous slip budget?

## Freeze AT19

Broaden [AT18](AMT-OPTICAL-SCALE.md) to variable impedance, scale
inertia and a stored potential. Test whether homogeneous pure slip
can keep the instantaneous PP load, PP deviation energy, leading
face-work normalization and common skew cone. Check the static
susceptibility if the normalization is released. Distinguish
energy at a snapshot from energy along a branch of stationary
states, and a homogeneous diagnostic from a source requirement.
No campaigns.

## Result · the equilibrium energy slope is already wrong

No smooth scale potential supplies the missing quadratic slip
energy on a stationary homogeneous branch in this class. The
contradiction uses only the first slope of the slip response at
rest, independent of how the optical cone is tuned. There is
also a useful control: giving up the printed energy admits a
restoring potential fixed by the slip ledger, but it still
cannot enforce that ledger during general propagation.

### 1. What is assumed

Keep the inertial rest bath, units and canonical curl orientation
of [AT18](AMT-OPTICAL-SCALE.md). Write the physical deviation
energy as `N H`, N a pressure. The [work comparison](AMT-WAVE-CURRENT.md)
yields `N=P_c/α` **if** the linear skew traction acting on slip
supplies the leading face work. Retaining that normalization is
a test, not a deduction from symmetric Maxwell conservation.

Take the [PP velocity ledger and deviation energy](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L250)
on a pure slip state with `b=r=L=v₀=0`, using the original
velocity form at vanishing rotational gradient. Set `e=αV/c`,
so `1−q=|e|²/α³`. A spatially constant slip is a specified
harmonic velocity on this test patch. The curl equations preserve
uniform displacement d and zero b; a zero rotational velocity
throughout is a branch assumption, not `ṙ=e` from AT10. Indeed
`curl e=0` here. A completion that necessarily loads another
channel under uniform slip need not have this branch. No assertion
of a localized static solution or mechanical preparation is made.

Use smooth homogeneous energy with `H_d=e`, `e=d` at linear
order at cold rest, and no drive. On a stationary branch the
canonical scale equations require `H_π=H_q=0`; all gradient
terms vanish on spatially constant fields. The q derivative
condition is imposed for `q<1` and extends to rest by continuity.
This is ordinary unconstrained canonical variation before
testing compatibility with the ledger. A constrained variation
with independent reaction requires a new work calculation.

### 2. Necessity without choosing a potential

Fix a unit vector n, `e=x n`, `d=y(x)n` with `y(0)=0`,
`y′(0)=1`, as on an isotropic pure slip branch in these units.
Chain differentiation along the branch gives

    d(N H_eq)/dx = N x y′(x).

There is no omitted q or π work: both derivatives of H vanish
on the branch. By contrast `P_c(1−q)=P_c x²/α³` requires

    y′(x)=2P_c/(Nα³)     (x≠0).

With the face-work coefficient this ratio is `2/α²=37538`
at `α=1/137`, not one. Equivalently the sourced work fraction
is `α²/2`. This is the [old wave normalization conflict](AMT-WAVE-CURRENT.md)
extended to a scale carrying its **own** stored energy. A potential
linear in `1−q` could add a quadratic contribution at a prescribed
snapshot, but would exert a nonvanishing force at cold rest.
The equilibrium identity rules out that repair, even with smooth
nonlinear skew terms away from the branch.

### 3. Give up the work coefficient instead

Take the separated common-cone family

    H = [a(q)|d|² + q²|b|²/a(q)]/2
        + [A(q)π² + q²|grad q|²/A(q)]/2 + V(q),

with positive smooth a,A, `a(1)=1`, `V(1)=0`. Both principal
speed products are `q²`, using the gradient as a first-order
variable. The q dependence supplies lower-order terms, not an
instantaneous projection. The bath transforms with the experiment.
For the skew block these coefficients are the parity-even choice
from [AT17](AMT-OPTICAL-HESSIAN.md) at fixed q on an open set.

Matching the energy requires `N=2P_c/α³`, which makes `y′=1`
on the whole branch and hence `d=e`. Consequently `a(q)=1`
throughout the interval swept out by the nonzero slips.
Stationarity then requires `V′=0`, hence V vanishes there.
The surviving energy has zero scale stiffness on homogeneous
electric backgrounds; it does not choose the ledger q among
the neighbouring values. It also lacks the stipulated work
normalization. This flat-direction conclusion uses the separated
family, unlike the slope contradiction.

### 4. Give up the printed energy instead

Use `a=q`, `A=q/κ` as in AT18. At fixed d the pure-slip stationarity
condition and ledger now determine

    V′(q)=−α³(1−q)/(2q²),
    V(q)=α³(1/q+log q−1)/2.

For `0<q≤1` this has `V″=α³(2−q)/(2q³)>0`. At every fixed
nonzero uniform d the restoring equilibrium is the unique root
of `1−q=q²|d|²/α³`. A homogeneous perturbation at fixed d
has squared frequency `q V″/κ` there. The diverging potential
prevents the homogeneous finite-energy exhaustion seen in AT18;
this is not a bound on pointwise concentrations in 3D. The
equilibrium energy in units of N is

    H_eq=α³[2(1/q−1)+log q]/2.

Its leading slope in `1−q` is `α³/2`, as required by the work
identity, not the PP value α in face-work units. A uniform kick
in π at fixed d leaves the algebraic equilibrium relation, and
at cold zero d a positive kick immediately crosses the upper
endpoint. These are off-constraint controls, not admissible
ledger launches. Even a small inward kick from rest at zero d
returns to one with nonzero outward speed by energy conservation
and the strictly restoring potential; a reflecting boundary is
not included.

Finally on stationary pure d the spatial stress from the wave
term is `a(|d|² I/2−d⊗d)` and the potential contributes `−V I`.
The difference between parallel and perpendicular rest momentum
fluxes is `−N a |d|²`, incompatible with the ordinary isotropic
PP spatial deviation even if one reassigns the scalar pressure.
The common cone alone does not fix this. These tests do not rule
out a different translation current, motion of the bath, constrained
transfer to another tensor channel or a departure from the
instantaneous load premise. Analytic deduction after `b3e5768`.
