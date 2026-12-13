# Can a threshold harmonic carry a multipole tail?

## Freeze AT95

At the remaining endpoint of [AT94](AMT-ROTATION-YUKAWA.md),
test a differentiated leading decaying harmonic multipole of
the spatial mode. Keep the scalar constraint, axis reaction
and possible zeros. Check varying complex null polarization
globally, including parity. Distinguish the algebraic obstruction
from proof that the leading multipole must exist. Analytic only.

## Result · the threshold cannot carry a nonzero leading multipole

In the [AT89](AMT-ROTATION-LONGITUDINAL.md) rest comparison
let the top frequency be one. Suppose for some integer `l≥0`,
`m=l+1`, `R=|x|`, `n=x/R`,

    Z=H+o(R⁻ᵐ),        H=R⁻ᵐ A(n),        Δ_S A=−l(l+1) A,
    ∇Z=∇H+o(R⁻ᵐ⁻¹),   ∇W=o(R⁻ᵐ),        ∇g=o(R⁻¹).

Use uniform angular errors and `g→1`. These are conditional
far-field requirements, not assumptions on core symmetry.
We show `A=0`. The monopole would already violate L².

### 1. A null vector and a divergence equation

The scalar constraint gives `W=−i div H+o(R⁻ᵐ⁻¹)`. The
electric amplitude is `iH+o(R⁻ᵐ)` and the curl is
`curl H+o(R⁻ᵐ⁻¹)`. Extracting the leading order from
`e×curl Z+W Z=0` gives an exact homogeneous equation:

    H×curl H=(div H)H.

Also `A·A=0` in the complex bilinear product. Otherwise
in a small open angular patch `|Z·Z|≥c R⁻²ᵐ` for all
sufficiently large radii. On `W≠0` this contradicts
`i Z·Z=Z·∇W`. Thus W vanishes throughout the exterior patch.
As in [AT94 §2](AMT-ROTATION-YUKAWA.md#2-the-top-angular-amplitude-and-the-needed-orders),
the two weighted divergences and parallel curl then force g
constant there, hence one, impossible. This argument needs
no quantitative derivative of the asymptotic radial amplitude.

### 2. Why a varying complex direction is impossible

In stereographic coordinates z all components of A are
rational in `z,z̄`: each is the restriction of a homogeneous
harmonic polynomial of degree l. In particular they all have
the **same** parity under `n↦−n`. If A is nonzero, rotate
the real spatial axes so `f=A₁−i A₂` is not identically zero.
On `f≠0`, nullity writes A as

    A=f v(h),    h=A₃/f,    v(h)=((1−h²)/2, i(1+h²)/2, h).

Here `v·v=v·v′=0` and `v′·v′=1`. Applying the spherical
Laplacian to `A·A=0` gives `∇_S A:∇_S A=0` by the common
eigenvalue. This is `f² ∇_S h·∇_S h=0`, so in conformal
coordinates `∂z h ∂bar h=0`. It is an identity of rational
functions in two independent variables (a polynomial vanishing
on an open real chart vanishes identically). Hence one factor
vanishes identically. The ratio h depends only on z or only
on z̄. But equal parity makes h invariant under the antipodal
map `z↦−1/z̄`. Thus it is constant, since the map interchanges
those two variables. This works across all nodes and poles
without choosing a continuous frame through any zero.

### 3. A fixed null direction cannot decay in all directions

Write `H=v F` with v constant nonzero null and F a scalar
decaying exterior harmonic. The vector identity
`H×curl H=∇(H·H)/2−(H·∇)H` and §1 give
`2 F (v·∇F)v=0`. Hence `v·∇F=0` throughout by analyticity.
Real and imaginary parts of v are orthogonal and of equal
nonzero length. Along each plane spanned by these directions
at nonzero normal offset, F therefore satisfies the planar
Cauchy–Riemann equation everywhere: the homogeneous multipole
is defined off the origin. It tends to zero at planar infinity.
Liouville's theorem forces it to vanish on each such plane
and continuity covers the rest. Thus A vanishes.

This excludes a leading harmonic multipole of any finite
order, not yet all possible threshold decay. The test uses
the same bath slice for angular parity and the unit temporal
frequency; the unit phase frequency is not a signal speed.
Analytic deduction after `5db3060`.
