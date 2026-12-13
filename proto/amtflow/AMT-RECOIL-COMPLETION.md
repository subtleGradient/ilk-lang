# Can regular causal evolution supply the required edge retreat?

## Freeze AT156

After [AT155](AMT-RECOIL-CAUSAL.md), test local causal
first-order systems with a positive energy estimate near
vacuum only. Allow nonzero smooth loss, independent rates,
compatible gradients, and a nontrivial interior. Relate
full-state support to the spacetime support of D,A. Check
whether a bounded-rate dissipative model needs mathematical
time reversibility for the support argument. Give an explicit
escape control if hidden support is required. Analytic only.

## Result · the two necessary boundary normals are disjoint

No local completion meeting the edge estimates below can
join an open cold patch to a nonzero patch in the same
connected source-free region. This holds for **every**
finite nonnegative cold coefficient. No compactness of
the full solution, regularity of its support surface or
backward solution operator is required. The conclusion
concerns a single existing history, including one with
smooth irreversible loss.

### 1. Precisely what is required of a completion

Use the [AT153 tensor and connection bounds](AMT-RECOIL-FRAMELESS.md#1-what-regularity-is-measured)
with any finite `h₀≥0` as in [AT155](AMT-RECOIL-CAUSAL.md).
Let K be the relative spacetime support of D,A. Near
each boundary point suppose an additional estimate, not
an additional physical stress, is available:

    E≥0,    |F|≤E,     |∂t E+div F|≤C E,
    supp E = K locally.

These are locally integrable quantities and the divergence
bound is distributional in both signs. It is enough that
the local flux ratio can be bounded by `1+ε` on a small
enough neighbourhood for each ε positive. No lower bound
on E in terms of D or A, or vice versa, is assumed.
Equality of **closed supports** is the relevant test.

For example take a smooth perturbation state X about an
actual cold solution, with a symmetric first-order system
along this history

    A⁰ ∂t X + Aⁱ ∂i X = B X.

Require locally positive definite `A⁰`, Lipschitz symmetric
principal matrices and bounded B. A smooth source vanishing
at rest has this form by integration along state segments;
differences from a nonconstant cold solution can include
its bounded gradients in B. If all unit-normal speeds are
bounded by one, then `−A⁰≤n_i Aⁱ≤A⁰` by symmetric
conjugation. Use `E=XᵀA⁰X`, `F_i=XᵀAⁱX`. Differentiation
gives the error `Xᵀ(∂μ A^μ+B+Bᵀ)X`, bounded by C E.
Finite linear damping and smooth nonlinear exchange are
permitted. If the speed bound is known only on constrained
modes, one must establish the flux estimate on the actual
fields; it does not follow just from a dispersion plot.

If X consists of independent tensor entries and their
compatible derivatives or rates, then on any open set
where the tensor deviation vanishes, so do those rates
and derivatives. Conversely the state must determine
the tensor relative to cold rest. These implications
give support equality even at nodes with nonzero rates.
They do not require differentiable inversion of a squared
speed at zero. An independent excited memory or unresolved
material label on an open cold patch can break equality.
Only a proof estimate is being introduced; no redundant
energy or derivative samples are required.

### 2. One exterior ball gives a contradiction

If K has a boundary in the region, choose a point in
its open complement sufficiently near that boundary.
Its distance to K is attained at an interior contact X₀
with an exterior ball. As in the [AT154 normal test](AMT-RECOIL-REST-PLANES.md#1-every-exterior-ball-normal-is-temporal-in-the-material-frame)
replace it by a smaller internally tangent ball touching
only there. For center Y and radius R let

    f=R²−|X−Y|²,         ξ=df(X₀).

The norm is the coordinate test norm. The nonzero
conormal ξ is classified by the physical Minkowski cone.
For sufficiently small δ the occupied part of `f+δ>0`
is arbitrarily near X₀. Take `ψ=(f+δ)₊^k`, integer k
at least three, supported inside the chosen chart.

**Timelike ξ.** By continuity and the flux margin,
`E f_t+F·∇f` has a fixed sign and absolute value at
least `c E` in the occupied cap for some positive c.
The first-order identity requires

    k c ∫ (f+δ)₊^(k−1) E ≤ C ∫ (f+δ)₊^k E.

On the support `f≤0`, so small δ contradicts contact.
Both temporal orientations work because the divergence
error has an absolute bound. This is not a construction
of backward dynamics or a reversal of entropy production.

**Spacelike or null ξ.** Its spatial part is nonzero.
The [AT155 normal estimate](AMT-RECOIL-CAUSAL.md#1-a-common-interval-of-normal-directions)
gives `Q_ε[df]≥c′w²` locally after shrinking the cap:
the admissible slope bound is strictly greater than one
on this neighbourhood for finite h₀ and bounded boosts.
For `h₀<1` use [AT153](AMT-RECOIL-FRAMELESS.md) directly.
The tensor test gives

    k(k−1)c′ ∫ (f+δ)₊^(k−2) w²
        ≤ C′ k ∫ (f+δ)₊^(k−1) w²

by the Hessian and divergence remainder bounds. Again
small δ is impossible. A neighbourhood of X₀ inside
the enlarged ball has positive integral in each argument
by the support hypotheses. No nontrivial relative boundary
is left in a connected region.

### 3. Why a hidden exterior cannot simply be ignored

As a mathematical control, take two independent scalar
transports `u_t+u_x=0`, `v_t+v_y=0` in a fixed inertial
chart. Their energy `u²+v²` has flux `(u²,v²,0)` of
norm at most the energy and zero divergence. On a local
patch take `u=U(x−t)`, `v=V(y−t)` where both profiles
are smooth and positive for positive argument and vanish
otherwise. The product observable uv is cold on an open
set although the full state is not. Its support corner
`x=y=t` has timelike exterior conormal proportional to
`(−2,1,1)` up to sign: the two simultaneous moving faces
meet there. The field support has no such exterior ball
at that point. The profiles can be cut off on the initial
slice away from the finite detector footprint. This is
only a control on support inference; it does not satisfy
the AMT balances and supplies no physical escape by itself.

An unbounded fractional loss rate, a singular unresolved
transition, an independently excited exterior, or a change
to the weak-edge stress, torsion or closure may therefore
matter. A complicated strong core alone does not. The
normal split uses the baseline light cone, hence also
tests any stricter loaded speed bound. The detector,
material frame and complete equations transform together
under a joint boost. Analytic deduction after `51ea8d2`.
