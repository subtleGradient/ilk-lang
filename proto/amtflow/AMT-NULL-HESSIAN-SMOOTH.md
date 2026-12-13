# Can a higher or flat smooth Hessian source evade the quadratic test?

## Freeze AT225

Use [AT224](AMT-NULL-HESSIAN-QUADRATIC.md) with smooth
open mixed field loads and no nonboundary linear S term.
Differentiate the full directional degeneracy in F.
Test the leading homogeneous source on sums of rank-one
Hessians, including cubic and quartic possibilities,
then test flat functions without assuming analyticity.
Specify the exact regularity and open-domain hypotheses.
Analytic only.

## Result · no delayed-order single-clock emitter in this chart

The first nonboundary source cannot be postponed to
cubic, quartic, higher or even flat smooth dependence
on S. The conclusion is local on an open jet domain.
In addition to [AT224](AMT-NULL-HESSIAN-QUADRATIC.md)
we need the one-pair degeneracy on **nearby nonzero
field loads**, not just at F zero. The proof uses
neither an analytic action nor an assumption that the
full gauge equation is of second order.

### 1. A differential system in the ten Hessian entries

Fix p timelike. Work with smooth L on a product
neighborhood of S zero and F zero, depending on no
additional tensors besides metric and orientation.
Assume Maxwell field Hessian at the origin (a constant
axion term does not affect electric positivity), positive
regular electric inversion on nearby cuts and the
[AT223 degeneracy](AMT-NULL-HESSIAN-COST.md#1-a-directional-price-at-every-zero-field-jet)
throughout. Subtract the allowed linear-S boundary
from the F-linear coefficient C of AT224, equivalently
from the action. This changes neither the Schur identity
nor the mixed velocity row on any cut. Then `C(0)=0`,
`D C(0)=0`; here D differentiates in S. Only the
dependence on S at fixed p is under discussion.

For each fixed unit timelike covector k write `r=kk`
for the corresponding Hessian direction. In that
cut the identity, before setting F zero, reads

    ∂r² L = bᵀ A⁻¹ b,     b=∂r L_E,    A=L_EE.

Differentiate in any of the six independent field
entries and evaluate at F zero. The derivative of
the right side is

    2(∂F b)ᵀ A⁻¹ b − bᵀ A⁻¹ (∂F A) A⁻¹ b

per entry. At least one factor is b, the electric
projection in this cut of `D C[r]`. Transforming
the fixed component basis back if needed, we obtain

    D² C[r,r] = T_k(S) D C[r].                       (1)

Here T_k is a smooth matrix built from the given
action and the fixed cut. It need not be independent
of C; along the given action it is a bounded smooth
coefficient on smaller closed neighborhoods. This
step would fail if only zero-load degeneracy were
known. Arbitrary constant field variations are
compatible with closure at an event.

### 2. Restrict the first possible nonzero Taylor term

If there is a first nonzero homogeneous term C_m
of degree `m≥2`, (1) at degree `m−2` implies

    D² C_m(S)[kk,kk]=0

for every k by polynomial continuation from nearby
timelike directions. Hence C_m is separately affine
as each coefficient varies in a sum `Σ t_i k_i k_i`.
Every symmetric four-by-four matrix is a sum of at
most four such terms with signed coefficients by
ordinary real matrix diagonalization. Thus `m≤4`.
Degree two was excluded by AT224.

Let T be the symmetric m-linear polarization of C_m.
It vanishes if two arguments are the same rank-one
square, even with the others arbitrary, by polarizing
the preceding identity in S. Consequently

    T[k₁k₁,…,k_m k_m]

is unchanged when one k_i is replaced by `k_i+t k_j`
for `i≠j`: the mixed term vanishes by differentiating
the repeated-square identity at k_j. Permuting the
covectors leaves the result fixed, and rescaling one
multiplies it by the square of the scale. These
elementary operations generate all changes of basis
in their span. Thus on any fixed m-plane the resulting
two-form is fixed up to the square of the basis
determinant. Dependent tuples give zero by the same
column operations.

### 3. The Maxwell null limit kills both remaining degrees

In the undifferentiated Schur identity at F zero,
the first possible squared mixed-row term is of
degree `2m−2` in S. Its coefficient is the Maxwell
electric norm squared of `D C_m(S)[kk]` on the unit
cut. All corrections from the electric Hessian start
at higher order. Exactly as in [AT224 §1](AMT-NULL-HESSIAN-QUADRATIC.md#1-rest-frame-basis-and-directional-cost),
clearing the unit normalization and continuing the
polynomial identity to null k gives

    |ι_(k^♯) D C_m(S)[kk]|²_η = 0.

The contracted covector is orthogonal to k by
antisymmetry. In signature `−+++` a null vector in
the orthogonal space to a nonzero null vector is
proportional to it. The proportionality condition
is linear in the two-form. Polarizing in S therefore
shows that k is a null eigendirection of
`T[kk,k₂k₂,…,k_m k_m]` for arbitrary other entries.

Fix now any m-plane of Lorentzian signature with
`m=3` or 4. For every null direction in that plane
choose it first in a basis. By §2 the **same**
two-form up to nonzero scale has all these null
eigendirections. Take three distinct future null
directions in a timelike three-plane inside it.
Their pairwise products are nonzero. Skew adjointness
requires each pair of eigenvalues to sum to zero,
so all three vanish. These three directions span
the three-plane (a Lorentzian two-plane has only
two null lines). A two-form with a kernel of dimension
at least three in four dimensions is zero. The
Lorentzian-plane tuples form an open set; polynomial
continuation gives zero for every tuple, and rank-one
squares span all symmetric matrices. This contradicts
the choice of C_m. No classification of Hessian
minors by an assumed invariant basis was needed.

### 4. A flat remainder cannot restart

All S derivatives at zero now vanish. To avoid
extrapolating a Taylor series, choose ten nearby
unit timelike covectors with `r_i=k_i k_i` a basis
of symmetric matrices. Such squares span: a linear
functional annihilating them gives a quadratic
polynomial vanishing on an open cone. Use coefficients
in this basis as coordinates. Equation (1) gives ten
identities `∂i² C=T_i ∂i C` without summation.

Collect in W all derivatives of C in which each of
the ten coordinates occurs at most once, including
C itself. Every `∂i W` is a smooth linear combination
of W: a repeated i is replaced using its identity
and the remaining **distinct** derivatives distribute
over `T_i ∂i C` without producing any further repeat.
Consequently along every segment in a small coordinate
box W solves a finite linear homogeneous ODE with
continuous coefficients. Its zero initial value forces
W zero throughout. This is a proof device on jet space,
not additional material state.

Restoring the subtracted boundary, zero field remains
an exact branch for every clock history satisfying
the remaining scalar equation. Activation from
compatible zero data would still require nonuniqueness
or departure from these hypotheses. In particular
this does not yet handle a lower nonboundary linear
Hessian shift in the same variables. A change of
potential may alter the F-zero section; that issue
must be checked before drawing a radiation conclusion.
All cut comparisons refer to the same physical jet
under joint Lorentz transformations. Analytic deduction
after `608e2cd`.
