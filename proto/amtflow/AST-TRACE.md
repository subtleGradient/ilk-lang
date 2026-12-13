# Can a zero-sum trace accelerate internal circulation?

**Source discriminator · analytic, before executable checks.** The
[acoustic-covariance paragraph](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2292)
proposes that longitudinal contraction accelerates internal Clebsch
circulation via a zero-sum tensor trace. Test several precise meanings,
including zero change rather than zero absolute value. Do not attribute
any proposed conservation law below to the author. A reading that fails
is not an exclusion of other dynamical couplings.

## Freeze T1

Use pinned upstream `02617fb`, a specified local η-orthonormal material
frame, arbitrary skew orientations and `0<α<1`. Require agreement with
the aligned determinant in [Lean 58–59](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3169).
Check the general four-by-four determinant by independent expansion,
the linear traces and the η contraction against direct entries. Predict
that no regular loaded state with the positive [PP ledger](AMT-CHANNELS.md)
can keep either the unloaded η contraction or the unloaded determinant.
For a nonzero initial wedge at unit q and increasing load, predict that
conserving the contraction requires **decreasing** wedge magnitude even
with the most favorable slip. Check a proportional increase explicitly.
Include a countercontrol removing the ledger, a parallel skew case,
nonzero initial vorticity and both rotation signs. Use exact arithmetic;
no simulation or change to historical marks.

## 1. Which trace could couple the channels?

Write `q=α_s²`, `D=1−q`, `S=diag(−q,1/q,1/q,1/q)` and `U=S+A`.
Let `e_i=A_0i`, `b=(A_23,A_31,A_12)` with magnitudes E and B. These
are dimensionless tensor slots, **not** independent Maxwell fields.
From the [positive loads](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
and [skew normalization](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701),

    0<q≤1,    E²=α² |V|²/c² ≤ α³ D,    B²=α² t_p² |Ω|².

In particular `q=1` requires vanishing slip and rotational **velocity**,
not necessarily zero Ω at a point where its Clebsch prefactor vanishes.
No estimate assumes a radius or substitutes ordinary curl for Ω.

* Any linear contraction with a symmetric inverse kills A identically.
  In the chosen frame the ordinary diagonal sum is `−q+3/q`; the
  η contraction is `q+3/q`; the S contraction is identically four.
  The first is not a Lorentz scalar. None fixes a wedge or its sign.
  The trace of a deviatoric tensor vanishes by definition.
* The [quadratic invariant](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235)
  is distinct. Using the [stated η raising](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669),

      I₂ = q² + 3/q² + 2(B²−E²).

  The [existing scale bound](AMT-SCALE.md#L202) follows because
  `d(q²+3/q²)/dD=6/q³−2q≥4`. Hence

      I₂−4 ≥ (4−2α³)D + 2B².

  In particular holding I₂ at its unloaded value prevents any load.
  More strongly, starting at `q=1` with wedge magnitude B₀, fixed
  `I₂=4+2B₀²` forces `B²≤B₀²−(2−α³)D`. **It costs wedge amplitude
  to add load**, the opposite of proportional growth from that state.
  This compares endpoints, not monotonicity along arbitrary paths.
  The preprint uses `I₂−4` in stress; it does not thereby conserve I₂.

## 2. What if the intended constraint is a determinant?

In the same η-orthonormal frame put `J=det U/det η=−det U`.
The spatial block is `K=q⁻¹ I+A_sp`. Its determinant is
`q⁻¹(q⁻²+B²)` and the symmetric part of its adjugate is `q⁻² I+bbᵀ`.
Expanding by the time row gives

    J = (1−E²)/q² + B² − (e·b)²
      ≥ (1−α³D)(q⁻²+B²).

For `D>0`, `1−α³D−q²=D(1+q−α³)>0`. Thus **J strictly exceeds one**
under any positive load. At `D=0` it is `1+B²`. The full determinant
cannot stay at its unloaded zero-wedge value under the exact ledger.
This is a tensor determinant, not the Jacobian of the material map.

[PP §9.4](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1255)
and Lean theorem 59 test `q=1` with perpendicular e and b supplied as
slots. The resulting equivalence `J=1 ⇔ E²=B²` is correct there. The
nonzero equal-strength case is not an exact state of the positive ledger
at `q=1`. In a weak-load expansion the missing term `q⁻²−1=2D+O(D²)`
is at least of the same order as E², not higher order. Setting q to one
before comparing skew squares discards precisely the bulk response at
issue. Parallel slots also require the quartic dot-product term.

Preserving `det U=det S` **at each current q** is a different equation:
`E²=q²[B²−(e·b)²]`. It permits nonzero strengths away from rest,
but for perpendicular slots gives only `B=E/q`. Neither a slip source
nor an angular acceleration follows. A boost of the complete state
preserves J and I₂ without doing work; changing relative loading is
a different experiment.

## 3. A way to obtain a factor Γ without increasing circulation

As a separate kinematic hypothesis conserve `∮R=∫Ω` for a material
loop, with `Ω=dR` and a consistent spatial slice. For a planar affine
compression `diag(1/Γ,1,1)` preserving each material flux, a uniform
normal wedge component scales inversely with its area. Thus the axial
component is unchanged while each transverse component is multiplied
by Γ. Equivalently the pseudovector transforms by `F/det F` for this
deformation gradient F. The **integrated circulation stays constant**.
This is a genuine imposed deformation comparison, not the change of
simultaneity in a passive boost. [Lean 132](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L6158)
supplies the volume multiplication given fixed area, not material
flux transport. [Material circulation](AST-KELVIN.md) need not even be
conserved in the proposed shear law, and is distinct from the PP split.

Measure signed loop circulation, physical area and the proper rate of
internal cycles separately, with axes parallel and perpendicular to
loading. A local wedge increase at fixed integral is distinguishable
from actual angular momentum injection. Neither the diagonal sum nor
the two scalar invariants provide the missing torque and work balance.

## Evidence

[Exact arithmetic checks](shatter/ast_trace_check.py), freeze `98d46f2`.
On tosh 72 loaded rows passed direct permutation expansion and contraction
checks, plus pure-wedge, orthogonal equal-strength, parallel and signed
gain controls. The equal-strength controls deliberately omit the ledger.
These are algebra tests, not prepared solutions or a new Lean proof.

```sh
tools/ilk-remote --lane amt-trace --no-merge tosh -- nice -n 15 python3 proto/amtflow/shatter/ast_trace_check.py
```
