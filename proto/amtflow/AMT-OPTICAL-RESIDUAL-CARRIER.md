# Can a longitudinal velocity account for the surplus?

## Freeze AT128

Use [AT127](AMT-OPTICAL-RESIDUAL-RING.md) from zero rotation
and smooth compact azimuthal slip. Test exact PP equality
with a spatially uniform background and unrestricted smooth
longitudinal potential, including the threshold inertia and
nonaxisymmetric potential choices. Examine what fixes the
rotational primitive and what alternative lifts would cost.
Distinguish global integrability from local velocity fitting.
Analytic only.

## Result · the positive surplus cannot be one potential speed

For a compact pure-slip release the [split law](AMT-OPTICAL-RESIDUAL-SPLIT.md)
can leave more than enough scale for rotation, yet fail the
[PP velocity equality](AMT-CHANNELS.md#L77) immediately.
This holds for the canonical lift, and for every smooth
replacement admitting orthogonal spatial charts at nonzero
wedge on the test region. No symmetry of the replacements
or of the longitudinal potential is imposed.

### 1. Prescribe a regular family of flux levels

Take cylindrical coordinates and a solid torus
`s=(ρ−R)²+z²<δ²`, `0<δ<R`. Let w be a smooth positive
strictly decreasing bump in s with `w′<0` for `0<s<δ²`,
flat at the boundary and zero beyond it. For example use
a small multiple of `exp(−1/(δ²−s))` inside. Prescribe
initial `r=b=0`, `φ=π=0`, `d=u e_θ` with

    ρ (1−2a u²) u = w(s).

Use the smooth small inverse near zero everywhere. These
are solenoidal compact data with the strict margins of
[AT127](AMT-OPTICAL-RESIDUAL-RING.md); only the slip is
nonzero initially. In particular `A=1−2a u²` at release.
The canonical rotational rate as a one-form is `w dθ`.
Its curl determines the measured wedge rate. Directly
from `φ_t=Aπ/κ`, `π_t=D` at release,

    lim φ/t² = A u²/(4κ),
    lim (φ−a|r|²)/t² = A u² [1/(4κ)−a A] =: E.

For every `0<κ≤1/(4a)` this is strictly positive on the
entire open torus and zero elsewhere. At the threshold the
strict sign comes from `1−A=2a u²`, missed by retaining
only terms quadratic in the slip amplitude.

### 2. A global requirement on the longitudinal rate

Work on filled three-space. A spatially uniform background
speed must vanish from the exact cold exterior and
nonnegativity of every cost. Write the remaining longitudinal
velocity in units of c as `∇h`. With the canonical r the
equality would require `|∇h|²=φ−a|r|²`. The initial gradient
is zero. A smooth longitudinal velocity has a curl-free
time derivative, hence an exact gradient `∇k` on this
slice, whether or not a time gauge for h was fixed.
It must satisfy

    |∇k|²=E.

The complement of the open solid torus is connected, so k
is constant there. Subtract that constant. Any nonzero k
now has a nonzero maximum or minimum in the interior where
its gradient vanishes, contradicting strict positivity.
The zero function also fails. Local eikonal fits near a
positive point do not extend globally. No assumption about
the value of h on a circular orbit entered this argument.

### 3. Rigidity of the rotational rate under orthogonal charts

Allow any smooth alternative rotation with the measured curl
and the exact budget. Its initial value is zero. Denote its
rate one-form by v. The exterior gives v zero outside the
torus, and `dv=dw∧dθ` everywhere. Require only that at small
positive times the alternative one-form locally be `λ dβ`
with orthogonal spatial gradients wherever the wedge is
regular inside the torus. The charts themselves need not
have a limit.

Indeed write the canonical primitive at positive time as
`t w_t dθ`, where here the subscript indexes the profile,
not a derivative. Smoothness gives `w_t→w` in spatial C²
on compact patches. Both `w_t,θ` are first integrals of
the magnetic lines, with diagonal spatial Gram entries
`|∇w_t|²,ρ⁻²`. At time zero their limiting ratio

    ρ² |∇w|² = 4ρ² s w′(s)²

has nonzero derivative along the meridional level circle
where `0<s<δ²` and `z≠0`. This persists at each such
point for sufficiently small positive time. By the
[line Gram argument](AMT-WEDGE-SPATIAL.md#1-a-spatial-test-independent-of-the-velocity-primitive)
both competing gradients are combinations of `dw_t,dθ`
with coefficients constant along each local line. Their
orthogonality at two different ratios forces the two
products of matching coefficients to vanish separately.
Independence then aligns them with the two coordinate
directions, in either order. Divide the competing one-form
by t and pass to zero: v belongs to the union of the two
lines spanned by dw and dθ, including zero. Continuity
extends this conclusion over `z=0` on the regular tube.

In coordinates w,θ and meridional angle, write
`v=j dw+l dθ`. Where l is nonzero, j vanishes on a
neighbourhood and `dv=dw∧dθ` forces `∂w l=1`. In the
interior of the zero set `∂w l=0`. These open sets have
dense union, so by continuity the derivative takes only
values zero and one on the connected regular tube. It
must be one: otherwise l is identically zero, contradicting
`∮v=2πw` on an azimuthal circle by Stokes on its filled
disk. The exterior limit at w zero now gives `l=w`,
hence `j=0` throughout. Thus the alternative rate equals
the canonical one, and §2 applies without change.

Without gradient orthogonality the last argument does not
apply. For instance adding `dχ(w)` preserves the curl and
can change the speed; for positive w this is locally
`w d(θ+∫χ′(w)/w dw)` after including the original term.
This example is not an equality solution. Independent
spatially varying background costs, additional carriers,
nonsmooth continuations or different field equations
change the question. The test concerns smooth rest-frame
rates and a slice transported with the apparatus under
boosts, not a cold mechanical launch. Analytic deduction
after `3d797cf`.
