# What changes if the Clebsch pair itself is varied?

## Freeze AT110

Use the weaker [slip–vorticity reading](AMT-LIFT-RATE-REVIEW.md#what-the-sources-constrain).
Take `R=λ dβ` and `F=dR` directly in an action, not as a
post hoc lift. Compare pure area, spatial rotation energy and
a Lorentz-completed rotation cost at quadratic field order.
Derive work, the constrained principal determinant, timelike
and spacelike failures, gauge and zero-amplitude limitations
and the PP loaded target. Distinguish this proposed comparison
from both [AT65](AMT-ROTATION-RECOIL.md) and a general no-go.
No simulation.

## Result · enforcing the wedge trades a lift failure for a propagation failure

Varying the two scalar potentials directly does preserve a
simple spacetime form. But a spatial rotation cost produces
a superluminal characteristic even on an exact static solution.
Completing the cost with its temporal partner removes that
particular speed excess. It leaves a light branch outside the
loaded target and allows loss of hyperbolicity arbitrarily
near zero measured field. These are tests of **OURS**.

### 1. What is varied and what does work

Use dimensionless [AT49 units](AMT-ROTATION-INERTIA.md) on
the flat baseline with `η=(−+++)` and a constant unit bath.
Absorb the fixed normalization into λ. Set

    R=λ dβ=(w,r),   F=dλ∧dβ,   E_i=F_0i,   B=curl r,
    L=(|E|²−|B|²)/2 − μ² (|r|²−χ w²)/2.

Here μ zero is pure area; μ positive compares a spatial
rotation cost (`χ=0`) with its scalar completion (`χ=1`).
The unit mass choice corresponds to the quadratic order of
[AT65](AMT-ROTATION-RECOIL.md), but the configuration space
and equations differ. The comparison takes E for the electric
slot and `q=1−α⁻³(|E|²+|r|²)` for the two-load target.
The wedge enforces `E·B=0`, not `E·r=0` or `div E=0`.

For the unrestricted one-form Euler residual
`J^ν=∂_μ F^{μν}−μ²(R^ν+(1−χ)w u^ν)` the actual equations are

    J^ν ∂ν β=0,         ∂ν(λ J^ν)=0.

These follow from `δR=δλ dβ+λ dδβ`. In particular one
cannot additionally set the temporal component of J to zero
when counting characteristic modes. The two scalar Noether
energy density and flux in this frame are

    H=(|E|²+|B|²+μ²(|r|²+χ w²))/2,
    S=−E×B−μ² w r.

Indeed the canonical flux is the sum of the spatial gradient
derivatives of L multiplied by the respective time derivatives.
The electric term cancels there by antisymmetry; the spatial
rotation cost supplies its flux even at χ zero. Thus
`∂t H+div S=0` on the scalar equations. At χ one the metric
stress is the symmetric Maxwell plus mass stress, since the
scalars give metric-independent covariant R,F. At χ zero
the supplied axis would also require a reaction before
interpreting this as a moving coupled material.

### 2. The two physical tests of the principal pencil

For phase covector k and amplitudes a,b of λ,β respectively
put `p=dβ`, `s=−dλ`, `v=a p+b s`. The principal two-form
increment is `k∧v`. The second variation of F on this
rank-one jet vanishes by `k∧k=0`. The quadratic pencil is

    (k·v)²−k² v²−μ² λ² b² [k²+(1−χ)(u·k)²].

Dots here are Minkowski contractions. For χ one define
`G=Gram_η(p,s)+diag(0,μ²λ²)` and `z=(k·p,k·s)ᵀ`. The
determinant, without dividing by possibly singular G, is

    k² [k² det G−zᵀ adj(G) z].

The kinetic matrix in the bath is the spatial Gram matrix
of p,s plus `diag(0,χ μ²λ²)`. For independent spatial
gradients it is positive. On the positive G patch the
second characteristic equation `k²=zᵀG⁻¹z` forbids a
timelike characteristic covector. For real spatial frequency
the quadratic has real time roots there: at zero time
frequency the right side can exceed the spatial square
in the bath, but one can instead project in the extended
space of signature `(−++++)` with vectors `(p,0),(s,μλ)`.
Their span is spacelike and `k²−zᵀG⁻¹z` is the square of
the orthogonal complement projection of `(k,0)`. The time
covector projects to a timelike vector, so the discriminant
is nonnegative by the Lorentzian reverse Cauchy inequality.
This only tests roots, not strong hyperbolicity at degeneracy.

**Spatial cost.** For either χ take `β=P y`, `λ=f(t,x)`
with `P≠0`. The exact scalar equations reduce to
`f_tt−f_xx+μ² f=0`; the β equation is a y derivative of
y-independent coefficients. At a static solution
`f=f₀ exp(μ x)` for positive μ and nonzero f₀, take k
along the z direction with time component `−ω`. Then z
in the matrix notation is zero and the β branch obeys

    ω²/|k_space|²=(f_x²+μ² f²)/(f_x²+χ μ² f²).

This is two for χ zero, one for χ one. The β increment
changes F through `dλ∧k`, so the excess is not a chart
variation. The λ branch has speed one in either case and
changes both curl and electric response. It exceeds q at
every point with `P f≠0`. The static example is a local
symbol witness, not a finite-energy object.

**Temporal gradient.** Still with β linear, allow f_t
nonzero on an exact solution and take the same normal.
For χ one the β branch now has

    ω²/|k_space|²=(f_x²+μ² f²−f_t²)/(f_x²+μ² f²).

Choose nonzero f_x and `f_t²>f_x²+μ² f²` at the event by
smooth Klein–Gordon Cauchy data. The frequency is imaginary
at arbitrarily high wave number, with positive time kinetic
matrix. This includes μ zero, where the dividing line is
`|E|²=|B|²`. Scaling f and its data down together preserves
the ratio and makes every measured amplitude arbitrarily
small. One may also scale P down. The witness has spatial
gradient orthogonality and solenoidal E, although the proposed
system does not require these of general perturbations.

### 3. Cold state and decision

At the homogeneous zero chart `λ=0`, `dλ=dβ=0` the entire
principal form is zero. Isolating a nonzero background
gradient to restore some kinetic coefficients is a choice
of additional structure, not a consequence of the zero
tensor. Pure area admits local area-preserving chart changes;
the massive action still admits `β↦h(β), λ↦λ/h′(β)`
where regular. Neither changes F and neither explains the
visible branches above. The examples are in the rest frame
with apparatus and cone boosted together. This excludes the
stated direct actions as full laws on an open cold range,
not more general couplings, a regular theory in other
variables, or the strictly spatial Clebsch representation.
Analytic deduction after `aa915d4`.
