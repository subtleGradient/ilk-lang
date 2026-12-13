# Can the planar load ambiguity hide in a zero-wedge region?

## Freeze AT14

Starting from [the reviewed regular-patch theorem](AMT-PLANAR-GRADIENT-REVIEW.md),
test equal planar snapshots and first rates on a whole open ball,
without assumptions of nonzero wedge, nonzero lift or regular
harmonic coordinates everywhere. Predict that maintained gradient
orthogonality excludes a first-rate ambiguity even across zeros.
Track the time order needed at an initially vanishing wedge, and
distinguish agreement on a ball from prediction along its full
domain of dependence. Analytic only.

## Result · agreement throughout the common cone

For the planar free class of [AT13](AMT-PLANAR-GRADIENT.md),
two smooth lifts on an open initial disk giving identical
`e,b,D,D_t` predict the same load in the disk's forward domain
of dependence if each maintains orthogonal Clebsch gradients.
It suffices that the necessary local compatibility identities hold
through fourth time order wherever the two initial lifts differ.
There is no claim that arbitrary data have a compatible lift.

### 1. Two possibilities on the disk

Use the same fixed inertial tetrad, planar solenoidal velocities,
`ṙ=e`, no other load and `ψ±=M±u` after the stream gauges of
[AT13 §1](AMT-PLANAR-GRADIENT.md#1-normalize-the-two-streams).
The difference u is harmonic with zero rate. If it is constant,
ordinary wave uniqueness already gives the claim. Otherwise
its gradient is nonzero off isolated points. On each regular
patch use harmonic conjugate coordinates `(u,v)`, conformal factor
`s=|grad u|²` and `P=∂uu+∂vv`. The wave equation is `M_tt=s PM`.
Initially `M=F(v)` and `M_t=G(v)` by equal load and rate. In
particular both lifts are nonzero on these patches since
`∂u ψ±=±1`. No choice of chart through a zero of r is needed.

If the common initial wedge is nonzero **anywhere** on the disk,
it is nonzero on some regular patch. The [AT13 review](AMT-PLANAR-GRADIENT-REVIEW.md#the-remaining-equation-fixes-the-wave)
then makes u affine on that patch. Harmonic analyticity makes it
affine throughout the disk. The common initial data for M and
its rate therefore have zero derivative along one fixed direction
`grad u` everywhere, including any zero-wedge subregion. That
derivative commutes with the physical wave operator. Finite
propagation makes it zero throughout the shrinking disk, so
`α³(D₊−D₋)=4 grad u·grad M=0`. This does **not** require a
single traveling formula to extend across a zero of the wedge.

### 2. Initially zero wedge everywhere

Now `F″=0`, so `F=a v` up to a constant. The gradient condition
requires the two ratios

    Rσ=PM / [(σ+M_u)²+M_v²],    σ=±1,

to depend spatially on the respective stream `ψσ` alone at each
time. In particular `d_space Rσ ∧ d_space ψσ=0`. This follows
from the harmonic conjugate criterion in AT13 and needs only a
regular patch. At zero time `Rσ=0`, `M_tt=0`. The first derivative
`G″/(1+a²)` must be spatially constant since it depends only on
v but ψ has nonzero u derivative. Call it k. If `k=0`, G is
affine and both initial M and its rate are harmonic in physical
space. Otherwise the second derivative `−4kaG′/(1+a²)` must
also be constant, forcing `a=0`.

Assume the remaining case `k≠0`. Translate v and change the common
affine time gauge so `G=k v²/2`, `F=0`. The physical wave fixes
`M_ttt=k s`, `M_tttt=0`. Hence, writing `B=Ps/6−k²v²`,

    M=tG+t³ k s/6+O(t⁵),
    Rσ=k t + k t³ B − σ k² t⁴ s_u/3 + O(t⁵).

In particular the term with `s_u` occurs at **fourth** order:
the cubic correction to the denominator multiplies a numerator
starting at first order. Spatial derivatives of the remainders
are controlled on a smaller patch by smoothness.

The third-order condition gives `B_v=0`. At fourth order
`(Rσ)_v (ψσ)_u−(Rσ)_u (ψσ)_v=0` yields

    s_uv=−3v B′(u).

Consequently `s=A(u)+C(v)−(3/2)v² B(u)`. Substituting into
`Ps=6B+6k²v²` gives

    A″−9B+C″=(6k²+3B″/2)v².

Mixed differentiation on the patch forces `B″=b` constant.
Thus s is a polynomial of degree at most four with homogeneous
quartic part

    (3b/8)u⁴ − (3b/4)u²v² + (k²/2+b/8)v⁴.

It is nonzero for `k≠0`. But conformality implies the polynomial
identity `s Ps−s_u²−s_v²=0`. Its highest-degree part requires
the same identity for the quartic. In polar coordinates of the
**chart** a homogeneous quartic is `r⁴h(θ)`; the identity reduces
to `h h″−h′²=0`. On any nonzero interval this makes h an
exponential, and analyticity and periodicity make it constant.
The quartic must therefore be a multiple of `(u²+v²)²`. Its
mixed coefficient above has the opposite sign to twice the u⁴
coefficient unless b vanishes, and b zero leaves only the v⁴
term. Contradiction.

### 3. Propagation and scope

Thus `k=0` on every regular patch of the initially zero-wedge
disk. The physical Laplacian of the initial M rate vanishes
there and extends by continuity to the isolated critical points.
Both initial M data are harmonic throughout the disk. Their
affine-in-time interpolation solves the physical wave equation,
so it equals M on the full domain of dependence. Its gradient
stays perpendicular to `grad u` by the two original equalities.
This proves agreement in the second case too. As a check, with
Cartesian u,v take `M=(a+ct)v`. Both streams are spatially
harmonic, admit constant multipliers and have identical loads
for all times. The first obstruction at `k≠0` is not a general
ban on induction for one lift: the proof uses equal data for
**two distinct** lifts.

The disks and cones are in the bath frame with light speed one;
joint boosts transform the plane, time axis and data together.
The conclusion is local observable uniqueness for this constrained
leading wave, not a well-posed nonlinear law, a stable algorithm
for finding compatible data, or a demonstration of mechanical
feedback. Analytic deduction after `f2d46c5`.
