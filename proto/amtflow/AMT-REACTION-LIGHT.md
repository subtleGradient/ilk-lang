# Must an infrared light-speed mode decouple from rotation?

## Freeze AT162

After [AT161](AMT-REACTION-HYBRID.md) allow any finite
constant-coefficient symmetric hyperbolic completion at
rest with positive energy, causal flux and passive linear
sources. Test exact propagation and limiting phase slopes
of gapless eigenbranches, including degeneracy, constraints,
nonzero damping and both signs. Quantify the speed cost of
primitive participation. Distinguish characteristic fronts,
phase and group speeds, and state precisely which primitive
identification is needed. Analytic only.

## Result · exact light slope forces an invariant transport block

In the class below even a limiting long-wave phase speed
of one forces exact undamped light transport in that
direction. If a local rotational primitive has a purely
algebraic rate in the full first-order equations, such a
branch cannot carry its transverse induction signal.
This last condition matters: imposing the same rate only
on constrained solutions gives a counterexample.

### 1. Linear class and saturation

Normalize the constant positive energy matrix to identity
by a fixed change of state variables. For a unit spatial
direction n the plane-wave matrix, in the convention
`exp(i k n·x−iωt)` with k positive, is

    H(k)=H₀+k A,       H₀=K−iL,    K=K*,    L=L*≥0,
    A=A(n)=A*,         −I≤A≤I.

Here * is Hermitian adjoint. K includes lossless source
couplings and L passive loss. The principal inequalities
are the causal energy flux bound on the **whole extension**,
not just a measured dispersion relation. Compatibility
constraints may further restrict the plane waves. No
frequency dependence of the matrices is allowed.

Let P be orthogonal projection onto `ker H₀`. For any
vector in that kernel the imaginary part of its expectation
forces L to annihilate it, hence K does too. The kernel
therefore reduces H₀ and the complementary block is
invertible. Take any sequence of normalized eigenvectors
x with `k→0`, `ω→0`. The complementary equation gives
`(I−P)x=O(k)` by bounded inversion. Consequently

    (ω/k) P x=P A x.

Along any convergent subsequence of x the limiting unit
vector y is in the kernel and `ω/k→s=y*Ay` is real,
with `P A y=s y`. This includes degenerate slow spaces
and allows the eigenvalues at nonzero k to be complex.

If `s=σ=±1`, positivity of `I−σ A` forces `Ay=σ y`.
The space

    T_σ=ker H₀ ∩ ker(A−σ I)

reduces both matrices. Its block is exactly `σ k I` for
every k. No sequence in the complementary block can have
the same limiting slope: another unit limit there would
belong to T_σ. Thus for sufficiently small k along any
sequence with that slope the eigenvectors lie entirely in
T_σ, even in case of multiplicity (otherwise normalize
their nonzero complementary projections). This argument
does not assume differentiable eigenvectors or invoke a
backward solution of a dissipative equation.

### 2. How the primitive enters

Suppose the local primitive `r=R x` has a rate with
**no principal derivative** in the unconstrained extension:
`R A(n)=0` in each direction. This holds for the enlarged
[AT161 system](AMT-REACTION-HYBRID.md) with `r_t=e`.
On physical waves require `b=curl r`, `b_t=curl e`,
and transverse e. Then on T_σ one has `R x=0`, hence
b zero and e zero for k nonzero. Longitudinal gradient
freedom in the rate does not change this conclusion if
the transverse projection of R alone annihilates A(n).

More quantitatively, for any limiting unit vector y of
§1, R kills the orthogonal complement of `ker A`, so

    ‖R y‖² ≤ ‖R‖² ‖proj_(ker A) y‖² ≤ ‖R‖² (1−|s|).

The second inequality follows by bounding the expectation
on that complement by its squared norm. The same estimate
holds with the transverse projected map. This is a bound
in the candidate's actual energy normalization. It is
not a universal numerical penalty independent of the
energy assigned to the primitive.

For lossless systems on a differentiable simple branch,
differentiating the eigenvalue equation gives radial group
velocity `x*Ax`. Saturation at finite k forces `Ax=σx`
and `H₀x=(ω−σk)x`, an exactly affine mode, not necessarily
gapless. No such group formula is used for nonnormal
damped modes. Unit principal front speed alone says
nothing about membership in `ker H₀`.

### 3. A constrained control that defeats the primitive inference

In a fixed bath choose a preferred spatial unit N and
transport three vector entries r,e,b independently by
`∂t+N·∇`. Impose on initial data

    div r=0,      e=−N·∇r,       b=curl r.

The constraints propagate by commutation. Thus on every
physical solution `r_t=e`, `b_t=curl e`, with both skew
entries transverse. Smooth compact solenoidal r gives
compact data. Energy `|r|²+|e|²+|b|²` has flux N times
itself and pays the instantaneous rotation and slip
charges in the normalization of AT160. For waves parallel
to N, `A(N)=I`, so every frequency travels exactly at
light speed while e,b scale as k times r. The full
extension has `R A(N)=R`, not zero. Replacing the r
transport row by `r_t=e` using the constraint would
destroy this particular passive estimate off constraint.

This control sacrifices isotropy and arbitrary pure-slip
launches. It is not the general Maxwell pair and does not
solve the PP balance. It shows why merely observing a
primitive rate along solutions cannot justify the stronger
no-signal claim. The direction, bath, perturbation and
detector are transported together under joint boosts.
All results concern exact linear coefficients, not a
loaded cone or physical admission. Analytic deduction
after `7d0a5a3`.
