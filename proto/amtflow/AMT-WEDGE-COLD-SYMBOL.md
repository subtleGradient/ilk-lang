# Is the singularity just a poor choice of Clebsch coordinates?

## Freeze AT116

Keep only regular magnetic backgrounds of [AT110](AMT-WEDGE-ACTION.md)
for pure area and the Lorentz-completed mass. Allow a new
finite local evolution in physical tensor entries, rates or
auxiliaries with a single continuous cold state. For one
fixed wave normal test the set of limiting visible speeds
along exact weak solutions against the characteristic capacity
of that evolution. Check constrained modes, local equivalence,
direction dependence, and possible singular or hidden-state
escapes. Analytic only.

## Result · infinitely many visible speeds meet the same vacuum

Even restricted to strictly magnetic patches with regular
scalar kinetic form, neither tested direct-pair action has a
finite continuous single-vacuum evolution preserving all its
visible characteristic modes. This uses no electric-dominated
event, birth argument or singular chart. The obstruction is
to equivalence with these dynamics, not to a different law
on the asymmetric tensor.

### 1. What a regular replacement would have to do

Suppose the replacement has finitely many local first-order
evolution rows, continuous principal matrices and invertible
time matrix at a common cold state. Auxiliary variables,
constraints and additional speeds are permitted. Require it
to represent the backgrounds below by states tending to that
cold state and retain their high-frequency linearized physical
responses. In particular a nonzero leading electric or
magnetic variation at a characteristic must be possible at
the same phase in the replacement. A differentiable local
finite-jet equivalence on each nonzero patch has this property
when its linearization and inverse reproduce the visible
variations: differentiation changes amplitude orders, not
the phase, and a noncharacteristic square principal matrix
would kill the highest nonzero amplitude successively. There
is no assumption of an invertible chart transformation at
vacuum itself.

For one fixed inertial wave normal n the polynomial

    det(ω A⁰(U)−n_i Aⁱ(U))

has finite degree and is not identically zero at the cold
state. Every finite limit of characteristic speeds along
converging backgrounds must be a root there by continuity.
Imposing constraints can remove roots but cannot add missing
ones. The same argument applies to a regular finite-order
polynomial pencil nonzero at that normal. We now produce
a continuum of distinct necessary roots.

### 2. Exact backgrounds and a visible linearized subsystem

Use the [AT110 scalar action](AMT-WEDGE-ACTION.md) with χ
one, including μ zero. In orthonormal spatial coordinates
x,y,z take on a small ball

    β=ε y,      λ=f(x),
    f=ε(1+x)  if μ=0,       f=ε exp(μ x)  if μ>0.

These are exact static solutions by `f″=μ² f`. At positive
ε the spatial gradients are independent, E zero, B nonzero,
and all field entries, potential gradients and their derivatives
through any fixed order tend uniformly to zero as ε tends
to zero on the patch. In particular even the rotation
`r=ε f dy` and its load tend to zero. The local chart has
positive time kinetic form. These are local controls; no
finite total energy on all space is claimed.

Perturb β by `ψ(t,x,z)` and keep λ fixed at linear order.
This is a consistent linearized subsystem. The λ equation
has no linear residual from ψ: `dβ` in the background
points along y, while the perturbation has no y derivative,
and every mixed divergence with the background y leg is
independent of y. Explicitly the area action is
`−[(dλ)²(dβ)²−(dλ·dβ)²]/2`; its λ-gradient variation
from ψ is proportional to `f′ ψ_x dy` with zero divergence,
and the mass source variation vanishes. The β equation is

    (f′²+μ² f²)(ψ_tt−ψ_zz)−∂x(μ² f² ψ_x)=0.

The field variation `δF=f′ dx∧dψ` has electric amplitude
`−f′ ψ_t dx`. Thus oscillations at nonzero frequency are
visible, not pure pair relabelings. Closure, the spatial
wedge and spacetime simplicity hold by construction. These
are modes of the two scalar equations, not necessarily of
a stricter system additionally imposing a separate Gauss
law or orthogonality of the two perturbed gradients.

### 3. Keep the detector fixed while turning the background

Fix n in the original inertial bath. Choose the y axis
perpendicular to n and rotate the x,z axes about y, writing
`n=n_x dx+n_z dz`. For μ zero the exact linearized wave
has `ω²=n_z²` at unit spatial frequency. For μ positive,
division by the regular coefficient gives

    ψ_tt−ψ_zz−ψ_xx/2−μ ψ_x=0.

For example `ψ=exp(−μ x) φ` reduces it to a constant
coefficient wave with squared mass `μ²/2`. Plane waves
for φ at spatial frequency `k n` have temporal frequency
squared `k²(n_z²+n_x²/2)+μ²/2`. Thus as k increases the
positive front speeds are

    |n_z|                      (pure area),
    √(n_z²+n_x²/2)             (completed mass).

Take `0<|n_z|<1`. Both families give a continuum strictly
inside baseline light, independent of ε. At each fixed
orientation they can also be made below the weak loaded
target by taking ε sufficiently small. This is not a cone
pass for the other branches. The normal in the polynomial
of §1 has **not** changed; the physical backgrounds have.
Letting ε tend to zero at each orientation now contradicts
the finite cold polynomial. The argument concerns waves
linearized at nonzero ε before taking the cold limit; it
does not require a nonzero response amplitude at ε zero.

### 4. What the singularity costs

A direction or ratio retained at zero amplitude so that
the limiting states depend on orientation escapes the proof
by changing the cold state space. It must be physically
specified or reconstructed; assigning it arbitrarily is
not a tensor-only prediction. A singular time operator,
discontinuous coefficients, a nonlocal or infinite hierarchy,
or a restricted class of preparations can also invalidate
the finite-polynomial argument. None is supplied by this
calculation. A change of variables preserving only the
kinematic wedge but not its scalar dynamics is another law.
All speeds refer to one common apparatus and its rest clock,
transformed together under a joint boost. Analytic deduction
after `8b7d80c`.
