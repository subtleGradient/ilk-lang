# Independent check of the fixed-frame first turn

## Freeze ATR1 · 2026-12-12

Target: [AT1](AMT-FIRST-TURN.md) at `9344ead`, against
[PP §13](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1838)
at upstream `02617fb`. Analytic only under the
[relativity gate](../../.tasks/task-shatter-relativity.md). Use flat η,
`c=1`, constant future unit u, proper derivative along u and Euclidean
derivatives D in its orthogonal slice. Transform u and slice with the
data. Require O(3), polar slip V, axial B and printed induction.

Reject the exclusion for any smooth first-jet source nonzero on
zero-skew data with divergence identically zero on free scalar jets.
Test whether the load precludes the needed variations. Independently
enumerate lower-degree polar transverse bilinears; reject a minimum
for a cheaper example or a failed witness. Count total spatial
derivatives, distinguishing identical and independent inputs. Check
real-mode signs, shell cancellation, onset in B and whether the claims
survive changes of polynomial degree or PP closure. No evolution runs.

## Verdict · freeze `1c9ba87`

**Pass within AT1.** No first-gradient counterexample. The sharp
quadratic minima are five spatial derivatives for one scalar and
three for two independent scalars. The one-shell veto is quadratic;
it fails even for a local cubic in the same scalar. Neither minimum
is a cost for generating skew under the unmodified PP momentum law.

### First gradients and the load

Hold the scalar values fixed and write `p=Da`, `r=Db`. In `div J`,
the independent symmetric Hessians force both gradient Jacobians
`∂J/∂p` and `∂J/∂r` to be antisymmetric. Thus J is affine separately
in p and r: differentiating the antisymmetry once makes the second
derivative antisymmetric in the output and first derivative indices
but symmetric in the derivative pair; cycling indices gives its own
negative. Inversion removes the constant and bilinear parts of this
polar vector. Each remaining linear map commutes with every rotation,
so is a multiple of the identity, hence zero by antisymmetry. Dropping
r gives the single-field proof. Dropping reflections instead admits
`p×r` for two fields, a useful check on the parity assumption.

For an independent jet check of the [PP load](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149),
set all other loads to zero and choose `Dh=s e₁`, `s=√a` at the point,
`0<a<1`. Then

    a_i  = 2s h_1i
    a_ij = 2s h_1ij + 2 Σ_m h_mi h_mj.

Choose the indicated second derivatives, complete the Hessian, then
choose the indicated third derivatives. Symmetry causes no conflict.
Even `b=dot a=2 Dh·D(dot h)` allows arbitrary value, gradient and
Hessian by the same triangular construction with successive derivatives
of `dot h` if that rate is free. Local Taylor polynomials realize these
jets with the strict bound by continuity. This tests the ledger alone.
At `a=0` the construction fails, but smooth nonnegative a has `Da=0`
there. No inference of dynamical reachability follows.

### Independent low-degree count

At a uniform isotropic background, strip Fourier factors of i and set
`x=k²`, `y=l²`, `z=k·l`. Inversion leaves odd total degrees. At degree
one the symbol `A k+B l` with constant coefficients cannot be transverse
to `k+l` for every pair (set either input momentum to zero). At degree
three, isotropic index contractions give the same form with A,B linear
homogeneous in x,y,z. Transversality reads

    (x+z) A + (y+z) B = 0.

This polynomial identity extends from the open noncollinear region.
Setting `x=−z` forces `B` proportional to `x+z`, leaving only a
constant multiple of `T=(y+z)k−(x+z)l`. It is exchange-odd. Thus mixed
inputs can use T; identical ones first admit `(x−y)T` at degree five.
At higher degree the same division leaves a polynomial multiplier,
necessarily exchange-odd for identical inputs, hence zero on `x=y`.
No singular division at opposite or parallel momenta is required.

For the two real examples in [AT1](AMT-FIRST-TURN.md#first-local-quadratic-escape),
write the inner cross product as `S e_z`. Direct differentiation gives

    single: S = −6 δ² sin x sin 2y
    mixed:  S = −ω δ² sin(x−y)
    J = (S_y,−S_x,0),    ddot B = (0,0,ΔS).

Here x,y revert to coordinates. The Laplacian multipliers are −5 and
−2 respectively. Both witnesses therefore turn on B at second order
in elapsed rest time where S is nonzero, conditional on the proposed
`dot V=J` and a smooth solution. The mixed example uses opposite
frequency signs in the surviving product. Its cost excludes the time
derivative in `b=dot a`. Five counts derivatives **summed** over factors;
the single-field witness uses at most four on one factor.

### Counterexample to a broader reading

Take `a=a₀+δ(cos x+cos y)` strictly interior. The cubic polar source

    curl(Da × D|Da|²)

is identically solenoidal. Its inner z component is
`2δ³ sin x sin y (cos x−cos y)`, with nonzero curl despite all
nonconstant input modes lying on one shell. It uses five derivatives
in total and at most three on one factor. Thus “first allowed” should
refer to the quadratic expansion, not every term of the same total
derivative count. This is a symbol counterexample only.

[PP §13.1](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1852)
already sets `dot V` by spatial derivatives of Ω in the weak defect-free
pair. On a zero-skew open set that gives zero at **any** scalar derivative
order. [Lean theorem 86](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4709)
assumes the wave relation. The witnesses test possible additions to
momentum retaining induction; they supply neither reciprocal exchange
nor a causal cone. Zero initial rates alone do not prove persistence:
that requires the compatible scalar evolution and uniqueness specified
in AT1. No conclusion about a moving congruence or material rotation.
