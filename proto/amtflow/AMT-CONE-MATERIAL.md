# Can regular moving parcels see an ordinary first arrival?

## Freeze AT269

Transfer [AT267](AMT-CONE-FIBERS.md) and
[AT268](AMT-CONE-DUTY.md) to local smooth timelike
congruences, including accelerated, rotating material
lines when available. Check proper-time observations,
contact volume, launch, test curvature and any
constraint on invariant expansion or rotation if
the material axis extends smoothly. Distinguish a
chosen observer from physical drift. Analytic only.

## Result · changing observers does not remove the required swings

In the [AT146 flat current problem](AMT-CONE-HOLE.md)
assume a strict incursion and take the exposed set
of [AT266](AMT-CONE-TILTS.md). In any fixed local
C² timelike flow box through those contacts, almost
every exposed line, by three-dimensional label
volume, has both essential endpoints zero and one
for q immediately after contact. The [pressure
impulse test](AMT-CONE-DUTY.md) holds there in
proper time with a possibly different positive
constant. No common exceptional set for uncountably
many observers is asserted.

If the actual material velocity w has a C¹ sublight
extension through a contact, the earliest support
there is locally an **open C² spacelike graph**.
The material congruence is normal to it, has zero
projected vorticity there and nonpositive four-
divergence. This is conditional: the flat current
need not supply an axis at zero load.

### 1. Contact coordinates

Write the local spacetime diffeomorphism as
`X(s,Y)=(t,x)` with `∂s X` future unit timelike,
s proper time and Y three labels. Allow a chart
extension across launch, not an extension of the
solution. Shrink about each contact, using compact
subboxes with bounded derivatives, bounded inverse
derivatives and volume Jacobian bounded above and
away from zero. Use the original inertial Hessian
in all tests. Write `G_y=F_l−H(l)` at the contact
`(a(y),y)` and `g_y=G_y(x)−t`. On the entire box

    −C ≤ ∂s g_y ≤ −c < 0

uniformly, by the timelike margins. Every supported
point has `g_y≤0`. Thus the contact is first on
that local line. On E, `|a(x)−a(y)|≤(1−b)|x−y|`
by applying the two supporting graphs in opposite
directions on the convex spatial base. Projection
to Y is locally bi-Lipschitz there: at fixed Y,
`|Δx|≤|Δt|` along the future line; changing Y at
fixed s costs at most `C|ΔY|` in both coordinates.
Combining gives `b|Δx|≤2C|ΔY|`. The other direction
uses smoothness of the inverse chart. Use compact
pieces inside the box, countably many to cover,
and denote the projected set by E′, its arrival
time by α(Y). The [quadratic contact estimate](AMT-CONE-TILTS.md#2-the-tilt-maximum-is-strongly-convex)
therefore gives

    0 ≤ −g_y(X(α(Y),Y)) ≤ C |Y−Y_y|²     on E′,

where `Y_y` is the label of the exposing contact.

### 2. The lower limiting proper-time mean

Use the local cap `g_y−|Y−Y_y|²`. On a small
enough box it retains strict timelike margins.
Its top layer of thickness r on support lies
within label radius `√r`. It also lies away from
the lateral and future cutoffs for r small; at
the past edge either time is before launch or
`g_y>r` for nearby labels, so there is no support
there. More explicitly the zero of g_y on each
nearby line varies continuously from the contact,
and on support in the layer `−r≤g_y≤0`. Use
cutoffs in these empty collars as in [AT266 §1](AMT-CONE-TILTS.md#1-an-exposed-cap-cannot-have-positive-limiting-curvature);
at launch use the full gradient identity.

Write β(Y) for the earliest support time in the
closed box, infinite if absent. Loaded layer points
have `β≤s≤β+r/c`. Conversely on E′ within label
radius `c₀√r`, the interval `α≤s≤α+c₀r` lies
in the layer for sufficiently small fixed c₀,
by §1. The ramp estimate `∫layer e≤C r ∫layer μ`,
`μ=ρ+p`, follows from bounded inertial Hessian and
timelike normal as in [AT265](AMT-CONE-ARRIVAL.md).
Integrating in the exposing labels and using the
bounded Jacobians gives

    ∫_{E′} d_r(Y) r⁻¹ ∫₀^(c₀r) e(X(α+u,Y)) du dY
       ≤ C′ ∫_{β≤s≤β+r/c} μ(X(s,Y)) ds dY,

with `d_r` the fraction of the radius `c₀√r`
label ball occupied by E′. The right side vanishes
in the limit by integrability. Density and Fatou
give lower limit zero for the mean almost everywhere,
hence essential upper endpoint one for q.

### 3. Convex correction on labels, not inertial positions

For the impulse result use D,P,I of AT268 on the
proper-time interval starting at α. Suppose a
positive-volume subset A of E′ has `I≤λD` up to
a common small time, with λ to be fixed. At a
density label use a ball of radius R and

    f=g_y−|Y−Y_y|²+R²/4+ψ(Y),

where ψ is the [AT267 convex correction](AMT-CONE-FIBERS.md#2-pay-curvature-only-on-the-bad-fibers)
of determinant density `L³ 1_{ball \ A}`. For
fixed L its height is `o(R²)` and interior slopes
are `o(R)`. Keep the same radial cutoffs. On
support with f positive one has `−R²/4≤g_y≤0`,
so the time cutoffs work as before.

The inertial Hessian of the correction is

    (dY)ᵀ Hess ψ dY + Σ ψ_i Hess Y_i.

The last term is uniformly small; include it in
the bounded base Hessian. The first is positive.
For `df=(−h,z)` put `v=z/h`. Uniformly on the
compact box `h>0`, `|v|<1` with strict margins.
At `q=0,w=v` the normalized S has kernel exactly
the timelike covector line df by [AT264](AMT-CONE-SHEETS.md).
Every nonzero combination of the three label
differentials annihilates a timelike vector and
is spacelike. Hence `dY (S/μ) (dY)ᵀ ≥ c₁ Id`
near the degeneracy by compactness. Elsewhere
`N=S(df,df)≥c₂ μ`. Consequently a fixed large
L pays for all negative base curvature on bad
labels near degeneracy, and a large fixed power
k pays elsewhere. Constants can be taken before
shrinking R, by requiring the slope error below
a fixed small tolerance. The Fatou passage of
AT267 applies unchanged: the pulled-back Hessian
measure is used only via smooth label mollifications
and their almost-everywhere limits.

On A we still have `N≥d e`, `μ≤C₁ N+C₂ p` for
uniform positive constants by [AT268 §1](AMT-CONE-DUTY.md#1-separate-the-boost-cost-before-averaging).
Let K bound the normalized negative base curvature.
After absorption the lower bound on the density
apart from k is

    (k−1) f₊^(k−2) N/2 − K C₂ f₊^(k−1) p.

Along the label, f decreases to zero at some
proper-time distance H after α if initially
positive; otherwise it contributes nothing.
Here `H≤R²/(4c)` and `c(H−u)≤f≤C(H−u)`.
With volume Jacobian between j and J, the negative
integral is thus bounded by

    K C₂ J C^(k−1) λ (k−1) ∫₀ᴴ (H−u)^(k−2) e du

by AT268's two integrations. Choose λ positive
so the prefactor without `k−1` is below
`j d c^(k−2)/4`. The positive term then wins
wherever loaded. All choices precede selection
of A. The same support contradiction proves the
impulse bound and hence essential lower endpoint
zero. For material observations the flow box must
itself have the stated C² regularity.

### 4. When the material axis extends, the front must be normal

At any exposed contact the [AT265 mismatch estimate](AMT-CONE-ARRIVAL.md#1-expose-a-typical-contact-not-a-chosen-exceptional-point)
and continuity imply `w(a(y),y)=∇G_y(y)`: the
normalized layer mean squared mismatch tends to
zero on shrinking nonempty layers. This also holds
for any local supporting spacelike graph by the
same penalization and empty-collar argument.

To show openness, fix one contact y and replace
its graph G by `U=G−B|x−y|²/2` for large B.
On a small closed ball it remains spacelike and
has unique contact at y. Maximize `U(x)+l·x−t`
on local support for all sufficiently small new
tilts l. All maxima are interior spatially and
near the original contact by compactness and the
strict gap. At each maximizing x,

    l=w(a(x),x)−∇U(x).

Between any two such points a is 1-Lipschitz
by their supporting graphs. Thus if w is Lipschitz
with constant L₀ in the sum distance, take
`B>2L₀+sup‖Hess G‖`. The right side is strictly
monotone on these positions by taking differences
and dotting with the displacement. Each tilt has
one maximizer, continuous in l by compactness;
different tilts have different maximizers by the
displayed equation. Invariance of domain gives an
open image about y. The two supporting inequalities
there give `a(x′)−a(x)=w(a(x),x)·(x′−x)+O(|x′−x|²)`
by Lipschitz continuity. Thus a is C¹ and, for
C¹ w, C².

On this graph `u=γ(1,∇a)` is its future normal.
The pullback of its metric dual vanishes, hence
so does the pullback of its exterior derivative:
the projected vorticity is zero. Unit normalization
removes the normal derivative from the divergence,
so the extension constant in coordinate time gives
the same value there:

    ∂μu^μ = div_x(γ∇a)
           = γ³ [(1−|∇a|²) Id+∇a⊗∇a] : Hess a ≤ 0

by [AT266's lower-test sign](AMT-CONE-TILTS.md#1-an-exposed-cap-cannot-have-positive-limiting-curvature).
This does not impose zero rotation after arrival,
identify the PP rotational wedge with vorticity,
or require any observer field to be the material
axis. It is an exact flat-current restriction,
not a construction of a singular history or an
admission of the connected law. Analytic deduction
after `0f17542`.
