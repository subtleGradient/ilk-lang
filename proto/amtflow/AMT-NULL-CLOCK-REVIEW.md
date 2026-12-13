# AT175 independent check: recoil and the two speed bounds

## Analytic freeze

Target: [AT175](AMT-NULL-CLOCK.md), working blob
`d1699d4d0843663dc6a2fa7282d43b0c53e267e9`, using
[AT174 conventions](AMT-NULL-OVERLAP.md#1-what-is-changed).
Test the stated open domain without shrinking it. Exact inequalities
only; decimals are rational bounds. No physical run or
[admission](../../.tasks/task-shatter-relativity.md).

* Reconstruct the moving observer variation through second order.
  Check each rounded bound, the partial inverse, signed principal
  blocks and propagation of all constraints.
* Derive both translation balances and the signed clock acceleration
  on constrained data. Reverse the axis contribution as a defect
  control. Distinguish local flux from integrated momentum transfer.
* Require an all-normal, both-sign estimate for the proposed cone,
  including zero load. Reject the old cone only with a constrained
  characteristic, not just negative work. Suppress clock variations
  as a control.
* Check compact access, null overlap and the converse cold start;
  identify extra state and remaining [source gaps](RELATIVITY.md).

## Decision

The estimates and recoil sign pass. **Keep `q²=1−R` as an upper
bound; reject the AT174 cone for the coupled law.** The failure is
an actual constrained mode at arbitrarily small nonzero load. Neither
cone test identifies a physical metric.

### Moving axis and convexity

Write `a=φ_time`, `k=∇φ`. In a fixed inertial frame the observer
energy is

    (a² W_lab − 2a P·k + T[k])/(a²−|k|²),
    P=E×b,   T=W_lab 1−EEᵀ−bbᵀ.

The plus sign of the lowered Maxwell time-space slot P follows from
the free energy flux `−P`. Insert `(a,k)=(s+ερ,εg)` and vary the
fields by `ε(e,h)`. At rest, dropping the lab subscript, `z=−g/s`,

    W′=E·e+b·h+2P·z,
    W″=|e|²+|h|²+4(e×b+E×h)·z−4ρ P·z/s+2(W 1+T)[z].

In particular varying the normalization contributes even at zero
initial spatial gradient. The clock term gives `Y(3ρ²−|g|²)`.
Differentiating `I+X·X/t` twice leaves `A I″+B J″+C W″` plus
`2|X′+X W′/t|²/t`, with `I″=|e|²−|h|²`, `J″=2e·h`.
This includes the time-space clock cross term and both field-axis
cross terms. At `g=h=0` the lower bound is `(A+C)|e|²+3Yρ²`.

At `e=ρ=0`, the square's inner norm is bounded by
`(√(2W)|h|+2W²|z|)/t` since `t+W=1`. Doubling the sum of squares
and using `|z|²≤2|g|²` gives coefficients at most `2048/3375`
and `2/3375`, below 0.61 and 0.001 respectively. The eigenvalues
of `EEᵀ+bbᵀ` lie in `[0,2W]` by trace. Thus `4|E||h||z|≤2|h||g|`
and `2(W 1+T)[z]≤8W|g|²≤|g|²/2`. Absorbing the product, the
spatial Hessian is bounded above by

    (−13/15+0.61+2/225)|h|² + (−1/2+0.001+1.5/225)|g|² < 0

for nonzero data. For time variables `x=(E,a)`, space variables
`y=(b,k)`, momenta `p=L_x`, the transformed Hessian evaluates to
`|δp−L_xy δy|²_(L_xx)⁻¹−L_yy[δy]`. This proves local strict
convexity, with no assumption of a global inverse.

### Exchange and constraints

Let `U=D·E+j⁰a−L`. Then

    dU=E·dD+H·db+a dj⁰−j_sp·dk.

Apply `∂time(D,b,j⁰,k)=(−curl H,curl E,−div j_sp,∇a)`.
On the efforts `(E,H,a,−j_sp)` the scalar blocks are positive
divergence and gradient; the curl blocks have opposite signs.
Each spatial coefficient is symmetric, so multiplication by the
energy Hessian symmetrizes the system. Both divergences and `curl k`
are constant in time. Exact initial k remains exact by integration.

The energy derivative is `−div(−E×H+a j_sp)`. For momentum use
`Tg_ij=(L+b·H)δij−D_i E_j−b_i H_j` with **total** L.
The curl equations and Gauss give

    ∂time(−D×b)_j + ∂i Tg_ij = j⁰ ∂j a + j_i ∂j k_i.

The derivative of `−j⁰ k_j` plus divergence of `−j_i k_j` cancels
this by clock conservation and `curl k=0`. At rest the B dyads
cancel, the scalar contributes isotropic pressure `Y²/4` and energy
`3Y²/4`, and `j_sp=−2CP/s` changes flux from `−(A−C)P` to
`−(A+C)P`, the total momentum there. Reversing this term leaves
flux minus momentum `4CP`. Symmetry extends by covariance of the
improved tensor, not by differentiating rest-only formulas in a
varying tetrad.

On the uniform unit-clock slice `k_t=0`, so `∂time j⁰=3φ_tt`.
Hence `3φ_tt=+2 div(CP)`. For constant `b_z=b₀>0` and `E_y=f>b₀`
in a weak planar patch, `C f b₀=b₀ f(f²−b₀²)²/(4t²)` increases
strictly with f. Both D and b are transverse. Reversing b reverses
the acceleration. This is local compression: initially even
`∂time(−j⁰k)=0`; the compact divergence integrates to zero.
Subsequent spatial variation in a drives k. The conserved shift
current need not be parallel to the clock axis.

### Cone and counterexample

For signed `v≠0` substitute `h=−n×e/v`, `g=−nρ/v`. The polarized
Hessian paired against arbitrary test amplitudes `(d,σ)` becomes

    d·(δD−n×δH/v) + σ(δj⁰−n·δj_sp/v).

Thus a kernel solves both evolution rows, including longitudinal
testing; `n·δD=n·h=0` and `n×g=0`. A characteristic must in
particular have zero quadratic value.

For `|v|>q`, `q²=1−R≥255/256`, the diagonal field contribution
is at least `C[1+(1−At²)/q²]|e|²`, strictly greater for nonzero e
since `A>C`. Here `At²≤t(t+2W)=1−W²`. The two potentially negative
axis terms, after extracting C, have coefficients at most

    4√(2W)√(1+q⁻²)/(sq) ≤ 2√(1+q⁻²)/q < 3     on |e||ρ|,
    4W/(Yq) ≤ 1/(2q) < 0.51                     on ρ².

The remaining axis quadratic and quotient square are nonnegative.
The bare clock gives at least `(3−256/255)/2>0.99` on `ρ²`.
After Young's inequality the margins are `C/2` and
`0.99−5.01/225`; strict field positivity survives at C zero by
`|v|>q`. Zero speeds already fit. For symmetric matrices the two
directional bounds give `−q A⁰ ≤ A(n) ≤ q A⁰` in every direction,
so the dual signal cone fits the ball, including at multiple roots.
Future baseline timelike conormals are strictly positive. This is
a local smooth-domain result with the clock boosted jointly.

For the old speed `v₀`, use the [crossed family](AMT-NULL-CLOCK.md#4-a-mixed-characteristic-outside-the-original-cone).
The ratio equation has residual derivative one in r at `x=0`,
where `t−I=1−z₀²>0`. Choose any sufficiently small nonzero `z₀`,
then small positive x. For the unit x electric probe the square's
first component is `x[(t+I)−(t−I)r/v₀]/t=0`; the second vanishes
by orthogonality. The diagonal field term also vanishes. On this
probe and a unit clock probe the two-by-two determinant is

    −[2Cx(r+1/v₀)/v₀]² < 0.

Indeed the only cross term left is `4C δP·z`. With clock variations
suppressed the entire gauge restriction at `v₀` is nonnegative
and strictly positive above it. With them restored the minimum
eigenvalue must cross zero in `(v₀,q]` by continuity and the upper
bound. The polarized identity proves this is a constrained mode.

### Reach and limits

Small constant or planar patches extend by cutting off potentials
for D and b before taking curls, keeping `a=1,k=0` and inverting
locally. This gives compact perturbations, not a mechanism preparing
them. In a null detector diamond `A=1,B=C=0` throughout; the clock
decouples and free uniqueness forces the [opposed pulse overlap](AMT-NULL-OVERLAP.md#4-overlap-is-reached-not-merely-assigned)
with `I=2fg≠0`, contradicting persistent nullity. This does not
require recoil at every overlap. Conversely zero field solves the
gauge equations for every smooth clock history; uniqueness excludes
spontaneous emission from clock data alone. The extra scalar has
cold speed `1/√3` and a hypersurface-orthogonal axis. It supplies
neither general rotating material motion nor the PP charge, shear
and relaxation laws, physical rods or continuation past domain exit.
