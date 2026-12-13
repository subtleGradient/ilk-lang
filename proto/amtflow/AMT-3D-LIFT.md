# Can a three-dimensional lift hide future load?

## Analytic freeze

OURS, beyond [AT13](AMT-PLANAR-GRADIENT.md). In the same leading
[inertial bath](AMT-NONAXIAL-RATE.md) compare smooth local solutions
`r±=l± grad β±`, `grad l±·grad β±=0`, `div r±=0`, `ṙ=e`,
`curl r=b`, `ė=−curl b`. Require identical `(e,b,D,D_t)` on an open
initial ball, `α³D=|r|²+|e|²`. Seek distinct future D inside its
shrinking light cone, or exclude a geometric class with genuine 3D
dependence. Check maintained charts rather than just initial lifts,
nonzero b, signed contrast and a control. Test `e·b=0` separately.
Exact local identities only; under [admission](../../.tasks/task-shatter-relativity.md)
and [source distinctions](RELATIVITY.md) this tests state sufficiency,
not physical evolution, feedback or reachability.

## Result · a restriction on the difference alone, plus transversality

Write `r±=m±h`. On a regular patch (`b,h,m` nonzero initially):

* Suppose h is invariant under translation along a fixed axis and
  perpendicular to it, and **m has nonzero axial component** initially.
  The future loads agree locally. No symmetry of m, e or the charts is
  assumed. In particular, a candidate with genuine dependence on all
  three coordinates gets rejected even when its initial charts work.
* If h is radial about a point, no such regular initial pair exists,
  with arbitrary angular dependence allowed.

Both conclusions hold with or without `e·b=0`. The argument uses a
general 3D chart test first; the two geometric restrictions enter
only afterwards. It leaves open other harmonic differences, and
axially transverse means with out-of-plane rates.

### A moving two-coordinate test in three-space

The common free fields agree inside the local cone by wave uniqueness.
Thus h is static, curl-free and solenoidal: `h=grad u`, `Δu=0`.
Use Euclidean duality between vectors and one-forms below. Put
`H=|h|²`, `p=m·h/H`. The signed contrast is

    α³(D₊−D₋)=4Hp,        p(0)=p_t(0)=0.

Set `L±=log|l±|=L∓v`, using spatial differentials. Both lifts and
both log gradients annihilate b since `d r±=dL± ∧ r±`. At zero time
`grad L±=r±×b/|r±|²` by gradient orthogonality, so `grad v` is a
nonzero multiple of m. Hence u,v are independent and L is locally a
function of `(t,u,v)` (constant along the common b fibers). Write

    dL=A du+B dv,    m=P du+a dv,
    F=grad u·grad v/H,    R=|grad v|²/H.

Subtracting the two curl equations gives `P=B`; then the common
right hand side is proportional to `du ∧ dv`, so `da ∧ dv` has no
fiber component either. Thus a too depends only on `(t,u,v)`, and

    a_u−B_v=Aa−B²+1.

The odd and even parts of `grad L±·r±=0` give respectively

    A=aR,      2AB+(Aa+B²−1)F=0,      p=B+aF.

In particular R is a function of `(t,u,v)`. Substitution of `B=p−aF`
in the middle equation gives `2Ap=(Aa+1−B²)F`. Initially F and B
vanish, and so do their first rates. Where `Aa≠1`, F and hence p
are functions of `(t,u,v)` throughout a neighborhood. There `p_tt`
initially must be constant on each fiber: both lower jets vanish
identically on the initial chart, so moving v contributes nothing.

Through first order at zero, B vanishes also at fixed chart coordinates.
Consequently through that order

    A=A(t,u),    a=A/R,    a_u=1+Aa,
    A R_u=(A_u−A²)R−R².                                  (1)

Here and below `A≠0`. Also `v,v_t` at fixed spatial points are
constant along the h lines to this order (`F=F_t=0`). The initial
solenoidal equation is `div(a grad v)=0`. These are necessary tests;
no assumption that a freely evolved chart stays orthogonal enters.

**Separate slip test, without any symmetry.** Initially `e·b=0`
forces `v_t=f(v)`: indeed `e=a_t grad v+a grad v_t` at fixed
points, and `grad v_t` is already perpendicular to h. Thus the
fixed-chart rate of R is `K=2f′R−f R_v`. Differentiating
`A R_u/R=A_u−A²−R` at fixed chart coordinates and adding f times
its v derivative cancels all transport terms, giving

    A_t R_u/R = A_tu−2A A_t−2f′R.

In particular where R depends only on u, f must be affine. More
generally the spatial rate formula gives `e=(A_t/A−f′)m` initially.
Its curl is parallel to b because the coefficient depends only on
u,v. Maintaining perpendicularity therefore requires `b·curl b=0`
initially by differentiating `e·b`. This extra obstruction does not
come from the bare free pair.

### Translation-invariant difference

Choose axis z and a planar harmonic conjugate w of u. The spatial
metric is `S(du²+dw²)+dz²`, `S=1/H`, with `log S` harmonic in u,w.
Initially `v=v(w,z)`, `v_z≠0`, and

    R=v_w²+S(u,w)v_z².

First let `S_u≠0`. Since `R_u=S_u v_z²` is a function of u,v, fixing
one w and varying z shows `R=C(v)+G(v)T(u)` with `G>0`, `T′≠0`
(use S on that reference line as T). Divide (1) by G:

    A T′=(A′−A²)(C/G+T)−C²/G−2CT−GT².

If `q=C/G` takes two values, subtraction makes `A′−A²` a quadratic
polynomial in T. Comparing coefficients after subtraction from a
fixed v then makes `G,Gq,Gq²` all affine in q. On a nontrivial
interval this forces `G=0`, impossible. Thus q and then G are
constant. Now `v_z²=R_u/S_u` depends only on w, and so does `v_w²`.
Equality of mixed derivatives makes `v_z` constant. Since `a=A/R`
depends only on u, solenoidality gives `v_ww=0`. Therefore

    v=cw+dz+const,    d≠0,    S=S(u).

Harmonicity makes `log S` affine with nonzero slope. This chart is
log-polar up to similarities: the holomorphic inverse derivative
has modulus `√S`, so is a constant times an exponential. In particular
u is affine in log cylindrical radius and w affine in azimuth.

Check the rate, allowing it to tilt out of the initial polarization.
Write `f(w,z)=v_t` and `K=R_t=2c f_w+2Sd f_z` at fixed points.
Since initially `R=R(u)`, this is also the fixed-chart derivative.
Differentiating (1) in the equivalent form `A R_u/R=A_u−A²−R`
and subtracting between any two transverse points gives

    A (δK/R)_u=−δK.

If `c=0`, `δK/R` is constant in u so `f_z` is constant.
If `c≠0`, K being a function of u,v makes both `f_w,f_z` functions
of v (use two distinct S). Equality of mixed derivatives then gives
`f=J(v)+linear(w,z)`; again `δK/R` is constant in u and `J′` is
constant. In either case K and thus the spatial rate of a depend
only on u. Now `div e=0` gives `Δf=0`, forcing f affine also when
`c=0`. Both m and e initially have only azimuthal and axial components
depending solely on radius. The vector wave preserves this subspace:
the radial equation couples to azimuthal motion only through an
azimuthal derivative. Equivalently use local uniqueness after axial
translations and rotations, then the homogeneous radial equation.
Hence `p=0` inside the local cone.

### The other branch really tests three coordinates

If `S_u=0`, constant S gives constant h and `h·m` solves the scalar
wave with zero data. Otherwise the same inverse-map argument gives
`u=kθ+const` in cylindrical coordinates `(ρ,θ,z)`, `k≠0`.
Equation (1) gives `R=A′−A²` constant since R is independent of u.
Thus `a=a(u)`, `a′=1+Ra²`, `Δv=0`, `ρ²|grad v|²=k²R`.
Rescale v temporarily to unit right hand side and write
`(v_ρ,v_z)=(cos q,sin q)/ρ`. Harmonicity and equality of mixed
partials give

    −sin q q_ρ+cos q q_z=0,    cos q q_ρ+sin q q_z=sin q/ρ.

Thus `cot q=(z₀−z)/ρ` since `sin q≠0`. Restoring normalization,
`v=λ asinh((z−z₀)/ρ)+const`, `λ²=k²R`. The fibers are rays from
the point on the axis at height z₀. But `b=a′ h×grad v` implies

    p_tt=−div(b×h)/H=−a′ grad log H·grad v=2a′ v_ρ/ρ.

This scales as inverse distance squared on each ray and is nonzero
off the equator. It fails the moving-chart test wherever `Ra²≠1`,
which holds on a dense open set since `a′>0`. Thus this branch
cannot persist. These cases suffice locally: S is analytic; in the
nontrivial `S_u` branch the derived exponential identity extends
across any putative critical lines by analyticity.

**Signed failed start.** Set `k=λ=1`, `z₀=0`, `a=tan θ`, `e=0`
on a regular box above the equator. Then `L±=−log cos θ ∓ v`
on `0<θ<π/2` gives `dL± ∧ r±=dm` and orthogonality, so `exp(−L±)r±`
integrates locally to `dβ±`. Static first chart jets suffice.
The free contrast acceleration is
`−8H sec²θ z/(ρ²√(ρ²+z²))`, reversing on exchange. Even initial
`e·b=0` misses the defect. This failed start makes no assertion
about its later slip alignment.

### Point-radial difference and maintained control

For radial h, harmonicity gives `u=k/s+const` with s distance
from the center. Then v is angular and `R=s²|grad_S² v|²/k²`,
where the gradient is on the unit sphere. In (1) `R_u/R` depends
only on u, so R does too. Hence a depends only on u and v must be
harmonic on the sphere with constant nonzero gradient norm. Even
locally this contradicts the Bochner identity: the half Laplacian
of that squared norm equals `|Hess v|²+|grad v|²` on the unit sphere.

For a maintained control take `u=x`, `m=tan(x+t) grad z`,
working away from zeros and poles. The free wave holds directly,
`L±=−log cos(x+t) ∓ z` gives the same integrating-factor check
throughout, `b=−sec²(x+t) grad y`, `e=sec²(x+t) grad z`.
Thus perpendicular slip is compatible with nonzero wedge and equal
loads. Neither geometric exclusion needed the separate slip test.
All checks are exact deductions after `b31fff6`, with the bath and
comparison slice fixed together. No general 3D uniqueness follows.
