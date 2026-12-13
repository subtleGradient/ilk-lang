# Independent check of AT58: separated fields and the velocity sum

## Analytic freeze

Review [AT58](AMT-DIRECTION-GENERIC.md), working blob
`bfa1c27c730400478c365f855a814ae589715ad0` over `c35bd83`.
Use the intact η comparison, cold data, fixed finite observation,
nonzero coupling and the [checked AT57 witness](AMT-DIRECTION-EMISSION-REVIEW.md).
No runs or admission decision.

* Look for an earlier field or a fourth-order material precursor in
  the actual equations. Require uniform fifth-order error including
  curl on each fixed probe segment, not formal differentiation alone.
* Derive the flat velocity obstruction independently for both signs.
  Try a pure electric witness and check frame and normalization terms.
* Demand a common detector on the stated topology, test translations
  of the witness line including a multiple zero, and distinguish
  coefficient, field and nonlinear residual thresholds. Check the
  quantifiers for mass, conversion factor and amplitude.

## Verdict · pass at fixed finite time

The same open dense set gives a separated field of exact leading
order four and violates both direct velocity identifications for
all sufficiently small nonzero amplitudes **per profile**. The
bound in AT58 measures a curl residual. Below is also a detector
for field amplitude alone. Neither test admits a physical law under
[relativistic admission](../../.tasks/task-shatter-relativity.md).

### Order and support in the coupled problem

Take the initial plane as `t=0`, before the common drive interval.
In [the angular law](AMT-REFERENCE-DIRECTION.md) the two rest
matrices are scalar, so the first commutator is `[M₁,B₁]` at
second order. Thus `J₄=κ h₁² ax[M₁,B₁]` depends only on the
linear mechanical solution. With no incoming data, homogeneous
field terms cannot start a lower coefficient. A material derivative
of the coupling in the action can remove one of four material
factors but still multiplies a field. The relaxation reaction also
has no term linear in field alone. The free field stress is quadratic.
In particular the fourth-order field is not a fourth-order body force.

In the [AT54 system](AMT-DIRECTION-LOCAL.md) each coefficient
therefore solves, through degree four, a reference mechanical
problem driven only by the prescribed force and lower mechanical
coefficients. For a unit normal the corrected gradient stiffness
on `w⊗l` is `α|w|²+(1+α/3)(w·l)²`. Dividing by inertia `m+1`
gives maximum speed `c_L`; stationary parameters add no faster
front. Outside `R+c_L t` the backward mechanical cone misses
the force and, inductively, every local source. This includes
the velocity reconstructed algebraically from label gradients.
No curl condition on nonlinear motion was used.

On a fixed probe segment every finite profile seminorm is bounded.
On the finite slab through `sup_O t`, bootstrap about rest in a
compact symmetric domain: the high Sobolev energy norm satisfies
`Y′≤C(Y+|ε|)` there for small Y. The polynomial through degree
four has bounded smooth coefficients by successive linear energy
estimates. Its defect is bounded by `C|ε|⁵` in spatial `H^k`,
`k≥4`, using one extra derivative. The difference estimate adds
only `C` times the error norm to this forcing, with zero initial
error. Inverting the time matrix bounds the time derivative error
in `H^(k−1)` as well. Embedding gives the claimed first-jet error
uniformly on the segment. Thus material velocity is **at most**
order `|ε|⁵` on O; no exact nonlinear support boundary follows.

### An independent obstruction

The [flat spatial split](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L103)
loses `dh` under exterior differentiation. With [AT48 units](AMT-ENTROPY-VELOCITY.md),
identifying its total with bath material velocity requires
`α curl v=curl E+c b` for the selected relative conversion.
The coefficient residual is `b₄,t+c b₄` by induction. A
rotation-free rest boost on O changes field components and their
first derivatives by `O(|ε|⁹)` since both velocity and its first
jet are `O(|ε|⁵)`. This tests the same flat derivative, with the
bath and observation transported together under coordinate changes.

For the witness, suppose the residual coefficient vanishes on O.
The full shells are included, so on an open time interval this
holds on all space. Write `b=b₄`. Then `b_t=−c b`, and

    ½ ∂tt ‖b‖₂² = 2c² ‖b‖₂²
                  = ‖b_t‖₂² − ‖∇b‖₂²

by the free wave equation and compact support. Hence
`c²‖b‖₂²+‖∇b‖₂²=0`. A purely electric interval also fails:
`curl e₄=b_t=0` and `div e₄=0` imply zero spatial gradient in
L², contradicting [AT57 energy](AMT-DIRECTION-EMISSION.md).
Only the witness needs global free shells; general profiles can
retain mechanical memory and continue sourcing the field.

### Genericity and detection

Use the **force potential** in AT57 equation for the drive as
`P_*`, not its auxiliary returning scalar P. Linear solves,
products and one final derivative give a continuous fourth-degree
homogeneous map in the fixed-support smooth topology. For either
residual or field pair, denote that map by F. Project onto
`F(P_*)/m`, `m=‖F(P_*)‖₂>0`. Along `P₀+sP_*` this yields
`m ∏(s−z_j)` with four complex roots counted with multiplicity.
Thus at most four real exceptions occur, proving density; continuity
gives openness. Finite intersections handle both signs and masses
(use each mass's own witness and common larger speed). A bound
along one line for both masses needs a direction passing both,
which this intersection supplies. Fixed-c genericity alone does
not justify an uncountable intersection.

For `s` uniform on `[-a,a]`, a coefficient norm at most δ requires
one distance at most `(δ/m)^(1/4)`. Four intervals of twice this
length divided by `2a` give the stated `4/a` prefactor. At `P₀=0`
the exact probability is `min(1,(δ/m)^(1/4)/a)`, so the exponent
cannot improve uniformly. For a true signal norm at most `|ε|⁴δ`
use `δ+C|ε|` by the reverse triangle inequality, for small nonzero
ε on that segment. Sum bounds for a union of misses. For field
detection use its own m and error constant: a curl norm alone
does not bound an L² field from below uniformly over frequencies.
Absolute continuity in a finite span gives zero probability of
coefficient zeros by slicing along the witness, not an exact-zero
theorem at fixed nonlinear amplitude.
