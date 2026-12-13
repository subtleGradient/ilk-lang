# Can intrinsic two-form nonlinearity narrow every ray?

## Freeze AT61

Challenge [AT60](AMT-DIRECTION-CONE.md) with a smooth local action
correction depending on both Lorentz invariants of K, including
parity-breaking terms. Test every field type, both transverse
polarizations, Gauss elimination and coupling to material modes on
the actual emitted histories. Contrast explicit material-axis
dependence. Require the unaltered cold Maxwell normalization and
no new derivatives. Analytic only.

## Result · at least one direction escapes every such correction

The obstruction is exact for the pure invariant block. Its nonlinear
susceptibility is invisible to both transverse light probes in a
common direction. Even when matter mixes with those probes, the
loaded speed bound still fails on the separated drives.

### 1. Class and controlled access

In [AT54](AMT-DIRECTION-LOCAL.md) add to the scalar action

    G(I,J),     I=(|E|²−|b|²)/2,     J=E·b,

using η contractions and fixed orientation. Subtract the irrelevant
constant and constant multiple of J (a boundary term for closed K);
require `G_I(0,0)=0`. The smooth correction starts at fourth field
degree. This includes arbitrary mixed derivatives, not just separate
functions of the invariants. This is **OURS**, not a source law.
Vary the action for the gauge equation and the metric for the
stress; the correction has no label or relaxation derivatives at
fixed K. Thus the time projection still closes by the same rates.

The corrected U,H blocks of the [local proof](AMT-DIRECTION-LOCAL.md#3-absorb-stationary-gradients-and-bound-the-cone)
remain positive near cold rest by continuity. That suffices for
the finite-time small-drive expansion on a bath slice, without
assuming the corrected system respects even η. The extra gauge
effort is cubic in K, and the extra stress quartic. Consequently
the entire recursion through fourth drive order in [AT58](AMT-DIRECTION-GENERIC.md)
is unchanged. At the same fixed separated event the proper field
size is `O(ε⁴)`, the material deviations `O(|ε|⁵)` and the tested
slip cost `1−q≥c₁|ε|⁸`. Here and below the material axis is the
metric axis and the electric identification is that of [AT60](AMT-DIRECTION-CONE.md).

### 2. The direction can be found without a special field frame

Use plane increments `δE=λ p+z l`, `δb=−l×p` for unit normal l,
unit transverse p and positive phase speed λ, consistent with
`b_t=curl E`. For `λ=1,z=0`, the first variations are

    δI=p·(E+b×l),         δJ=p·(b−E×l).

On the unit sphere of l the projection of `E+b×l` onto the
tangent plane is a smooth tangent vector field. By the hairy ball
theorem it has a zero. At that normal `E_perp=l×b`, hence also
`b_perp=E×l`. Both variations vanish for **every** transverse p.
This handles parallel fields, null radiation and either vanishing
slot, without a singular boost. At zero field every l works.
The direction can depend on the actual state, not its leading jet.

On this probe the Hessian term involving `D²G` is zero. Also
`δ²I=λ²−1` at z zero and `δ²J=0` for any λ,z. At λ one
the mixed Hessian between the probe and a longitudinal electric
increment vanishes too: the invariant first variations vanish on
the probe and both second variations have zero cross term.
Thus even exact Gauss elimination for vacuum plus G leaves this
null probe unchanged. No assertion about the opposite ray is needed.

### 3. Test inside η but outside S

At this same l set `λ=1−c₁|ε|⁸/2`, z zero. The invariant
first variations are now `O(|ε|⁴ |1−λ|)`. The pure gauge
quadratic form with mechanical variation zero is therefore

    (1+G_I)(λ²−1) + O(|ε|¹⁰) + O(|ε|⁸ |1−λ|²) < 0.

Here `G_I=O(|ε|⁸)` and the order-ten term is the original
material optical block. The electric longitudinal Hessian is
positive near rest, so eliminating z by Gauss **minimizes**
this form and cannot reverse the sign. As in AT60 the full
reduced symmetric pencil is positive at large speed. It has
a constrained root above λ, hence outside S. Neither a cancellation
in the reciprocal stress nor mixing with mechanical modes can
raise the minimum Rayleigh value past this test vector.

### 4. Discriminating control

An explicit dependence on the rest axis changes the answer to
the null-probe test. For `Z=(|E_rest|²+|b_rest|²)/2`, adding
`a Z²` to the action gives on either transverse unit light probe

    2a (δZ)² + 4a Z.

This is strictly positive at every nonzero field when a is positive,
including along the direction above. It is not a function of I,J:
Z need not vanish even when both invariants do. Such a response
must also change the momentum and work of the material through
variation of its axis. This control does not select a, pay the
rotational load or establish an all-mode cone. The result excludes
only the proposed intrinsic repair, not relativistically covariant
material dependence. Analytic deduction after `1930932`.
