# Does the nonlinear residual keep paying for rotation?

## Freeze AT124

For [AT123](AMT-OPTICAL-RESIDUAL.md) derive the exact
divergence-form equation for the deficit after subtracting
the chosen velocity load. Check planar propagation including
variable clocks, and challenge three-dimensional release
with smooth divergence-free data having a uniform amplitude
margin but arbitrary spatial derivatives. Separate weak
fixed-profile limits, primitive dependence and the observable
scale condition. Analytic only.

## Result · exact planar coverage, but a circular release defeats every lift

The [AT123](AMT-OPTICAL-RESIDUAL.md) inequality is exact for
transverse planar data in the regular range. In three space
dimensions it can fail immediately for arbitrarily small
field amplitudes. The counterexample defeats **every** smooth
rotational velocity having the required curl, not just the
chosen rate. It uses large spatial derivatives and does not
contradict the fixed-profile quadratic estimate.

### 1. Exact residual operator

Use `r_t=g d`, `b=curl r` and the notation of AT123. Write
`D=φ−a|r|²` and `L f=∂t(g⁻¹ ∂t f)−div(g ∇f)`.
Direct substitution gives

    Lφ=Z/κ,         (Lr)_i=−∂j(g ∂i r_j),
    LD= Z/κ−2a g |d|²+2a g |∇r|²+2a r_i ∂j(g ∂i r_j).

The last term includes both divergence and gradients of
the local clock. Even if `div r=0` initially its remainder
`2a (r·∇)r·∇g` need not have either sign. This is the
part lost by replacing the vector curl system with three
scalar wave equations.

### 2. Planar success

Let r,d be transverse to x with dependence on x,t only,
and impose `D=D_t=0` initially as in AT123. The curl
equations preserve that polarization and the last term is
zero. For `κ≤1/(4a)` and `0<g≤1` the source `S=LD`
is nonnegative. Set `P=g⁻¹ D_t`, `Y=D_x`. Then

    ∂t(P±Y)=±∂x[g(P±Y)]+S.

Along the two families `x′=∓g` each scalar solves a
linear ODE with coefficient `±g_x` and source S. From
zero initial data both remain nonnegative, hence `D_t≥0`.
This is an exact variable-coefficient argument. To avoid
assuming the desired sign of φ to obtain `g≤1`, on any
bounded regular time interval replace the lower bound by

    S ≥ −2a |d|² D₋,       D₋=max(−D,0),

since `g−1=−D−a|r|²−2aZ`. This negative part is an
estimate on the unmodified solution. With bounded g, g_x
and d the characteristic formula bounds the negative parts
of `P±Y` by a constant times `∫₀ᵗ ‖D₋‖∞ ds`. Integrating
`D_t=gP` and applying Gronwall gives `D₋=0`. Thus φ is
nonnegative, `g≤q≤1`, and the comparison stays inside the
two-load cone as long as it stays regular. This works on
the full line with bounded data or on a periodic line;
no boundary forcing is included. Infinite transverse area
prevents a three-dimensional localization inference.

### 3. A closed circle where the clock gradient has the wrong sign

Use cylindrical coordinates `ρ,θ,z` in the same inertial
bath. Initially take smooth compact azimuthal velocity
`r=f(ρ,z) e_θ` supported away from the axis, `d=π=0`,
`φ=a f²`, `b=curl r`. In a collar of the circle `ρ=1,z=0`
make f independent of z, with radial jets

    f=F>0,        f′=0,        f″=K.

Here `b=(f′+f/ρ)e_z`, `div r=0`, and the local angular
lift has `λ=ρ f, β=θ`, with orthogonal gradients and
`∂ρ λ=F` at the circle. There is no physical axis defect.
This is a constructed release, not a spontaneous vortex.

At the circle `∇φ=0`, `Z=F²/2`, `g=1−2a F²`,
`∂ρ g=−2a F(K−F)`, `|∇r|²=F²`, and
`(r·∇)r=−F² e_ρ`. Since D and its first time derivative
vanish on the entire initial slice, the exact equation yields

    D_tt/g = F² [1/(2κ)+2a g+4a² F(K−F)].

For any fixed sufficiently small F choose

    K < F−[1/(2κ)+2a g]/(4a² F).

The residual becomes strictly negative on the circle for
all sufficiently small positive times. This is compatible
with arbitrary smallness of the entries: add to a compact
plateau of height F a local radial quadratic
`K(ρ−1)²/2` with a smooth cutoff of width at most `F/|K|`,
and a fixed z cutoff equal to one near zero. The perturbation
of f is `O(F²/|K|)` and of its first derivatives `O(F)`.
Thus r,b are uniformly `O(F)`, `∇φ=O(F²)`, and the
regularity margin `1−φ−6aZ` approaches one. The time
interval of smooth existence need not be uniform in K.
For each datum the strict second derivative gives a sign
on an actual local solution by AT123. The profile changes
with F, unlike the small-amplitude expansion there.

### 4. Why a gradient cannot pay this deficit

The exact solution preserves axisymmetry by uniqueness.
In fact r,d stay azimuthal and b meridional by the curl
equations, so the speed `|r_θ|` is constant on each such
circle at a given time. The reconstructed φ is also constant
there. Any alternative smooth lift `r′` with the same curl
on a spanning disk has

    mean_circle (r′·e_θ)=r_θ

by Stokes. Consequently `mean_circle |r′|²≥|r_θ|²`.
The residual inequality would require the mean to be at
most `φ/a`, strictly smaller at these times. No temporal
rate, exact-gradient choice or extra nonnegative load can
help. The disk hypothesis matters if singular cores or
independent periods are permitted. Here the data fill all
space.

The failure concerns the **velocity budget** rather than
the observable bound `g≤q`, which remains algebraic. At
the offending circle the measured deficit still covers
slip alone for short time by continuity of the positive
initial φ. Nothing here supplies a physical reason to
discard sharp profiles or an admissible derivative cutoff.
The tests use proper rest measurements and carry the slice
and circle together under boosts. Analytic deduction after
`ab200ea`.
