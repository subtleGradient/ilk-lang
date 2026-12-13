# Does a nonlinear acceleration remainder survive a change of slice?

## Freeze AT221

For the [AT220 local action](AMT-NULL-DERIVATIVE-FLUX.md)
test nonlinear dependence on K at nonzero clock Hessian.
Require the same physical state count on arbitrary nearby
spacelike cuts and an open weak jet domain. Analyze
the temporal Hessian including Maxwell velocities, gauge
constraints and independent scalar data. If degeneracy
forces an affine partial transform, reconstruct the full
covariant law and identify any missing assumptions.
Distinguish extra branches, nonlocal selection and
explicitly restricted histories. Analytic only.

## Result · an all-slice state count fixes the full local action

Assume a smooth Lorentz scalar `L(p,F,K)` with
`p=dφ` future clock covector, `Y=−p²`, `K=dY∧p`,
`F=dA`, no other derivatives or fields, and the
[AT179 law](AMT-NULL-EXCEPTIONAL.md) at K zero.
Require a regular electric inverse, the [AT220](AMT-NULL-DERIVATIVE-FLUX.md)
causal homogeneous-data tests and **no extra scalar
canonical pair** on an open weak jet neighborhood
on every nearby spacelike cut. Then locally the only
possibility on physical K is

    L=L₀(p,F+h(Y) K) + boundary.

The result holds for smooth functions, not just Taylor
series in K. Nonlinear corrections flat to all orders
at zero are included. The all-slice requirement is
essential to this proof. We require the count for the
unrestricted local variational theory, not after an
external rule selects a subset of its solutions.

### 1. Which degeneracy is necessary?

Fix an inertial chart and set `q=φ_t`, `g=∇φ`. Here
q is a temporary rate variable, not the optical factor.
Then

    Y=q²−|g|²,   Y_t=2q q_t−2g·∇q,
    E_K=q∇Y−Y_t g,      ∂E_K/∂q_t=−2q g.

The spatial K entries contain no q_t. Introduce q as
an independent field using the multiplier `π(φ_t−q)`,
substituting `∇q` for mixed derivatives. Eliminating
the multiplier recovers the original variational
problem. The only other velocities are the three
potential velocities in E, related by a nonsingular
sign change at fixed A₀. There is no spatial derivative
of these velocities or of q_t in this first-order
description.

If the Hessian in `(E,q_t)` is invertible on an open
set, the momentum map solves there algebraically for
all four velocities. The canonical pairs are `(φ,π)`,
`(q,π_q)` and the three spatial gauge pairs. A₀
imposes `div D=0` with `D=L_E`; the Hamiltonian
depends on spatial A only through its curl, apart
from the Gauss multiplier. Thus Gauss is preserved
and generates the usual one gauge freedom, removing
one pair. There is no primary scalar constraint to
generate another condition: π is the independent
momentum enforcing φ_t=q and π_q is free. This leaves
four pairs instead of three, and the Hamiltonian
contains π q linearly. The divergence constraint
on momenta is not a relation eliminating π or π_q.
Spatial derivative terms in q and φ do not alter
this pointwise velocity inversion. An inadmissible
Cauchy problem on such a slice would also fail the
requirement, not rescue the count.

Write `ℓ=L−D·E` after solving for E at fixed D.
Since the electric block is invertible, the one
remaining Schur complement is exactly

    L_qtqt−L_qtE L_EE⁻¹ L_Eqt
       = 4 q² gᵀ ℓ_(E_K E_K) g

at fixed D,b,p and spatial K. A nonzero value persists
on an open set. Hence it must vanish throughout the
tested neighborhood. If using an extension off
`K∧p=0`, the direction g at fixed spatial K is
tangent to physical K: a change of q_t changes K
by a multiple of `dt∧p`. The contraction does not
depend on the extension.

### 2. The rest slice alone would miss the constraint

At any **fixed** physical jet, first go to its clock
rest frame, so `p=s dt`. Allow arbitrary small rest
electric K vector k there; the mixed Hessian entries
of a scalar realize it freely. The other Hessian
entries can be chosen smooth and small at this point.
Now describe that same jet in frames boosted by
rapidity ε in any spatial direction n. Then
`g=±s sinh(ε)n` and `q=s cosh(ε)`. Divide the
zero Schur complement by `4q² |g|²` before taking
the limit. The result is

    nᵀ ℓ_kk(s,D,b,k) n=0

in the original clock frame. Indeed all transformed
arguments, including the electric displacement
computed by differentiating L in the new chart,
vary continuously and return to their original
values. The partial transform need not itself be
Lorentz invariant. The directional K variation
converges to a purely electric variation along n.
Taking a single rest slice without the neighboring
cuts would instead give a vacuous zero.

As n is arbitrary, the symmetric Hessian vanishes.
Local electric inversion lets D range freely at each
small k; shrink to a product neighborhood to keep
the segment to k zero inside it. Hence

    ℓ(s,D,b,k)=ℓ₀(s,D,b)+V(s,D,b)·k

exactly. This inference needs the open jet hypothesis
at nonzero K; homogeneous tests alone give only the
Hessian at zero.

### 3. Reconstruct before assigning a physical field

The [two-flux classification](AMT-NULL-DERIVATIVE-FLUX.md#4-integrate-the-surviving-identities)
forces `V=h(Y)D+j(Y)b`. Restoring `D·E` and
eliminating D therefore gives the unmodified L₀
with electric argument `E+h k`, plus `j b·k`.
At rest K has zero magnetic entry, so these are
precisely the covariant shift of F and a multiple
of `j(Y) F∧K` (with the lower-entry convention the
volume coefficient of `F∧K` is `b·k`). The latter
is exact by closure. Equality in the clock frame at
every physical jet proves equality of the covariant
densities on the domain. The shift is generated by
`A↦A+H(Y)dφ`, `H′=h`.

Thus this entire class cannot add an independent
mechanical emitter while retaining the indicated
data count and causal tests. Reading the optical
charge from the unshifted field still has the
[AT215 cone failure](AMT-NULL-DERIVATIVE.md#3-a-compatible-both-zero-start-and-an-observable-failure)
when the shift is active. This is not a classification
of general Hessians, nonlocal laws, preferred-slice
prescriptions, independent connection dynamics, or
AMT itself. It does not grant physical admission to
the unchanged one-clock comparison. Analytic deduction
after `0b1fd79`.
