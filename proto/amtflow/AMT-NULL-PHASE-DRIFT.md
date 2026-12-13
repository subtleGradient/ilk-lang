# How close to sound must a weak rigid phase texture travel?

## Freeze AT206

Combine [AT205](AMT-NULL-PHASE-STATIC.md) with the
moving coordinates of [AT186](AMT-NULL-DRIFT.md).
Test subsonic and supersonic translation using only
legitimate variations of the periodic action. Seek
a quantitative exclusion away from the sonic region
for small pointwise fields at arbitrary spatial extent.
Compare any unresolved gap with the linear sonic band;
do not infer existence from a lost sign. Analytic only.

## Result · separate restrictions below and above sound

Let `V=|v|<1`, `d=1−3V²`, `D=1−V²` in the exterior
bath. For fixed `0<a≤1/4` there is a weak pointwise
neighborhood excluding every finite-work rigid texture
at each of the following speeds:

    below sound:    d>2a²,
    above sound:    d<0 and D>2a².

In the second range the neighborhood can shrink on
approaching sound. The remaining possibilities include
a band below sound, sound itself and a near-light range.
These are gaps in the exclusion, not solutions.

### 1. Identities and uniform control

Use the [AT186 moving chart](AMT-NULL-DRIFT.md#1-moving-chart-and-exact-identities):
the clock rates are `1−v·g_i`, the pulled electric
entry is `e=E−v×b`, and the reduced L includes the
clock linear subtractions. Use `u,Y,X,z` from
[AT205](AMT-NULL-PHASE-STATIC.md#1-vary-the-unbroken-difference-and-both-gauge-potentials)
for the moving scalar profiles. The interaction remains
`−f(X) F∧(dt+du)∧dY`. Write its parts as `T_b,T_e`.
With `P=e·L_e`, `B=b·L_b`, `Z=z·L_z` the exact
zero-integral expressions are

    P−B−Z−2T_b,         P−B+T_e−T_b,         F_w,

where `F_w` is the diagonal dilation of AT186. The
last identity follows by spatial pullback of the full
four-form including the scalar X; it does not scale
the value of X. All cutoff justifications carry over
since f is bounded and the stationary representative
has time-independent coefficients. Square integrability
follows from the [positive work](AMT-NULL-PHASE.md#2-bound-the-metric-dependent-work-even-with-large-common-boosts)
in the exterior bath. This is actual drift, not a
reset of the clock frame.

Put `H²=|e|²+|b|²`, `G²=Σ|g_i|²`, `h=sup √(G²+H²)`.
On `h≤1/4096` the regular chart bounds of AT186 hold
uniformly by `|g_i|≤h`, `|E|≤2h`, regardless of D.
The metric-dependent quadratic density is

    L₂=−Σ(|g_i⊥|²+d |g_i∥|²)/2
       + (|e|²−|b∥|²−D |b⊥|²)/2 + e·(v×b).

Directions refer to v. Write `H_D²=|e|²+|b∥|²+D|b⊥|²`.
The mixed term vanishes in P−B and in F_w for equal
transverse weights. The interaction bounds are

    |T_b|≤a |b| |z|,        |T_e|≤a |e| h |z|.

No small-phase expansion has been made.

### 2. Below sound use the difference equation

The first expression has quadratic metric part

    H_D² + (|z⊥|²+d |z∥|²)/2.

The error here is bounded by `C h (H²+|z|²)`, **not**
just a bound involving all of G. To see this, set
`C₃=1+sup ‖∂³ L‖` on the stated ball over `|v|≤1`.
The pure clock difference derivative at z zero vanishes
by exchange symmetry of the two kinetic terms. Integrate
its Hessian on the segment from z zero to z, changing
the quadratic contraction by at most `C₃ h |z|²`.
The wave part vanishes to second order in e,b at
every axis. Its field-gradient remainder costs at most
`C₃ h H²` after contraction; its z derivative costs
at most `C₃ H²` before multiplication by `|z|≤√2 h`.
Thus one can take `C=4C₃`.

Since `D≥d`, Cauchy–Schwarz bounds `2|T_b|` by
`√(2/d) a` times the displayed quadratic form. With

    4C₃ h < (1−√(2/d) a) d/2

the integral forces H and z to vanish. The three pure
clocks now each satisfy their own reduced gradient
equation. Testing each by its profile gives zero
gradient since the negative clock Hessian is at least
`d−C₃ h>0` along the segment to zero. Linear subtractions
avoid an exterior constant effort in the cutoff limit.

### 3. Above sound change the dilation

Use `F_w+2(P−B+T_e−T_b)` with weights `w∥=−2`,
`w⊥=b₀=1/|d|−1` in both transverse directions. The
quadratic metric part is

    G² + |e⊥|² + D |b⊥|²
       + (b₀+3)(|e∥|²+|b∥|²).

Indeed the parallel scalar coefficient is
`−(1+b₀)d=1`, the transverse one is one, and magnetic
entries scale as complementary areas. This avoids
testing X by its own amplitude. With `W=2+|b₀|`
the metric remainder costs at most
`10 W C₃ h (G²+H²)` by the scalar Taylor error
`C₃ h(G²+H²)/6` and derivative error `C₃(G²+H²)/2`
contracted with the weighted entries. The term
`2|T_e|≤√2 a h (G²+H²)` fits an additional `C₃ h`
allowance. Finally

    2|T_b| ≤ √(2/D) a (G²+H_D²).

Since `b₀+3≥1`, a sufficient strict bound is

    (10 W+1) C₃ h < D (1−√(2/D) a).

This proves the second exclusion including arbitrarily
large support. The weights diverge at sound and the
magnetic estimate loses its margin close to light.

The [linear subsonic instability](AMT-NULL-PHASE-SONIC.md)
at `0<d<a²` is entirely inside the unresolved subsonic
interval, but it describes a varying perturbation on
an affine background. It supplies no finite-energy
rigid profile there. All intervals refer to speeds
relative to the jointly boosted exterior apparatus.
Analytic deduction after `f877702`.
