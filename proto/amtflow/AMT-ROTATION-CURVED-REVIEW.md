# Independent check of curved circular polarization

## Freeze · AT83

Audit [AT83](AMT-ROTATION-CURVED.md), Git blob
`d1dcb5cbac221d64e3e191d8da08a95d470ba3b4`, against
[AT65](AMT-ROTATION-RECOIL.md) and [AT82](AMT-ROTATION-SLAB.md).
Reconstruct the signs and coefficients, test frame integrability
independently, and check finite total energy without assuming decay.
Look for loopholes at nodes, critical values, zero curl and reversed
rotation. Use the plane sheet and a curved level as controls. Exact
analysis only; no campaign or physical admission.

## Verdict · passes within the stated family

Every nonconstant amplitude depends on just one Cartesian coordinate.
This is enough to exclude finite total field energy, even if the
polarization frame is undefined on an extensive zero set. The argument
needs only necessary equations, not sufficiency of the frame conditions.

### Loads, phases and signs

In [AT64](AMT-ROTATION-MASS.md) units let `S=|d|²+|b|²+|r|²+p²`.
Then `H=S/2−aS²/4`, `g=1−aS`, and the radial Hessian eigenvalue
is `g−2aS=3g−2`. Thus `2/3<g≤1` and

    H=(1+g)S/4 ≥ (5/12)R².

Here `R=|A|=|B|` and `A·B=0`. With `p=0`, `w=−gp=0` and
`E=g d=r_t=ωs`, where `s=B cos ωt−A sin ωt`. Varying the
axis at stationary g gives the coefficient of virtual velocity
in AT65's field action per positive energy conversion:
`(1/g−g)(E×b+w r)`. Indeed the electric and magnetic terms
give `b·δb/g−g b·δb` with `δb=v×E`. On `R>0` the prefactor
is strictly positive for any `a>0`. Hence `b` is collinear with
s. Comparing phases `0,π/2,π/4` gives

    curl A=h B,    curl B=−h A,    h=B·curl A/R².

This works for either sign of nonzero ω and includes `h=0`.
It gives `b_t=−ωh r=curl(g d)` and zero energy flux. The unused
vector equation would further require `curl(g h s)=(ω²/g−g)r`
from `d_t=−curl(g b)−g r`; dropping it only enlarges the test set.

For `U=A,B`, `p=0` and `p_t=−div(g r)=0` give respectively
`g div U−U·∇g=0` and `g div U+U·∇g=0`. Hence `div U=0`
and `U·∇g=0`. Divergence of the two curls gives `U·∇h=0`.
Differentiating `1−g=aR²(1+ω²/g²+h²)` along U now gives
`U·∇R=0`, without requiring a simple root for g.

### Independent integrability test

At a regular positive level take `e₁=A/R`, `e₂=B/R`,
`N=e₁×e₂`. For any spatially constant phase θ the field
`U=A cos θ+B sin θ` has curl `h N×U`. The Euclidean identity
for its directional derivative gives

    ∇_U U = ∇(R²/2)−U×curl U = R²(∂_N log R−h)N.

Since U is tangent, every unit tangent direction `e=U/R` thus
satisfies `∇_e e=κN` for that constant-phase extension, with
`κ=∂_N log R−h`. This fixes the normal curvature in every
direction. In particular both diagonal tangential derivatives
vanish; metric compatibility then kills the mixed tangential
derivatives as well. The normal mixed terms vanish by polarization
and symmetry (`[e₁,e₂]` is tangent). Hence `[e₁,e₂]=0` and
`∇_{e_i}N=−κe_i`. Commuting ambient derivatives on e₁ gives

    0 = ∇_{e₂}∇_{e₁}e₁ − ∇_{e₁}∇_{e₂}e₁
      = (e₂ κ)N − κ²e₂.

So κ vanishes. This recovers both curvature conditions directly.
A cylinder fails the equal-normal-curvature test; a sphere fails
the commuting-derivative test even locally. For the plane control
`A=R(z)x̂`, `B=R(z)ŷ`, one gets `h=R′/R` on both slopes and
zero at a smooth peak. Reversing B reverses both N and h.

### Why critical levels cannot hide a finite volume

R is continuous everywhere and smooth wherever positive. For a
globally regular positive value, each connected level component
has constant normal, hence lies in a plane and is open in it by
equal dimension. It is closed there too: a component is closed
in the level and the level is closed in space. It fills the plane.
Decay alone therefore forbids any such nonempty level.

If R varies, Sard's theorem on the positive open set supplies an
attained regular value strictly between two amplitudes. Fix one
resulting plane P. All regular positive level planes are parallel
to P, since intersecting components would coincide. If R differed
at two points of any translate of P, the joining segment would
attain a globally regular positive intermediate value by Sard and
continuity. Its plane would fill that translate, a contradiction.
This includes translates meeting nodes or plateaus. A single positive
point now gives a slab of positive thickness with R bounded below,
so the displayed energy bound forces infinite energy. The same holds
for a positive constant. If R vanishes identically, so do `b,d,p,w`,
and `g=1`.

This tests smooth whole-space fields in a constant inertial bath.
Pointwise axis stationarity is essential to the curl step; a
divergence-free reaction alone does not impose it. No exclusion
follows here for longitudinal, elliptic, multiple-frequency or
moving-medium solutions. The proof neither selects a nor certifies
the [coupled signal bound](AMT-ROTATION-SLAB-REVIEW.md).
