# Can incoming motion or a change of nonlinear pressure preserve a cold exterior?

## Freeze AT285

Use both radial transports of [AT283](AMT-INVERSE-EDGE.md)
to remove initial flatness. Test local irrotational
collars, mixed signs, and initially vortical interiors.
Classify the extension to smooth barotropes with
light speed at cold rest, including the conditions
to propagate initial closure near the edge only.
Assess what a nonzero first canonical curl or
forcing would have to overcome. Analytic only.

## Result · even incoming irrotational data fail immediately

For a smooth compact scalar-gradient launch the
[AT283 conclusion](AMT-INVERSE-EDGE.md) does not
require initially flat potential. Incoming data
do not save the branch. More generally, a regular
isotropic symmetric stress with `P(0)=0,P′(0)=1`
as a function of rest energy E cannot have a
nonempty compact launch whose **outer collar**
has zero initial canonical spatial curl. Vorticity
farther inside is immaterial. Here are the precise
regularity and domain conditions.

### 1. Two transport inequalities give a local test

Write `b=(B,c)` for a continuous one-form in a
full spherical collar of `r=R>0` from launch to
some positive time, with `B≥|c|`. Assume local
W¹,¹ through launch and, in the collar,

    B_t−div c=F,       c_t−∇B=D,
    |F|+|D| ≤ B/r.                                          (1)

Suppose b initially vanishes for `r≥R` there.
Then b must also vanish initially on a smaller
collar **inside** R. No potential is presumed.

Indeed set `H=⟨B+c_r⟩`, `G=⟨B−c_r⟩`, with
`c_r=c·x/r` and brackets normalized angular
averages. Both are nonnegative. Angular integration
of the tangential divergence gives

    (∂t−∂r)H=(H−G)/r+⟨F+D_r⟩ ≤ (3H−G)/(2r),
    (∂t+∂r)G=(H−G)/r+⟨F−D_r⟩ ≥ (H−3G)/(2r).

As in AT283 the incoming inequality forces both
quantities to vanish in the small wedge `r+t>R`
reached from exterior initial radii. Now follow
**outgoing** segments from `r=R−δ` to `r=R+δ`
at time `2δ`. For small δ their endpoints are
in the zero wedge. The outgoing inequality makes
`r^(3/2) G` nondecreasing there with derivative at
least `√r H/2`. Zero final value forces both
quantities zero along the entire segment. The
inequalities hold on almost every characteristic
by Fubini; continuity supplies the initial values
for all sufficiently small δ. Thus B and c vanish
on the inner launch collar by positivity.

In particular any escape must violate (1) in
every sufficiently short full collar. More sharply
one gets the same contradiction for
`|F|+|D|≤κ B/r` for any fixed `κ<2`, replacing
`3/2,1/2` by `1+κ/2,1−κ/2`. This is a necessary
source-size test, not a sufficient creation law.

### 2. Scalar gradients of either sign

For a smooth scalar with `X=φ_t²−|∇φ|²≥0` put
`b=sign(φ_t)dφ`. The [folding argument](AMT-INVERSE-EDGE.md#1-fold-the-signs-without-introducing-a-source)
is local: both closure and the folded divergence
hold regardless of the initial spatial gradient.
For the equation `∂μ(a(X)∂^μ φ)=0` with a smooth
and positive near zero, `D=0` and

    F=−B ∂t log a+c·∇log a.

At the initial outer sphere of the compact full
gradient, `dX=0`. Hence (1) holds after shrinking
the collar. This contradicts a nonzero launch
reaching R. The same reasoning works if the
scalar exists only near that sphere. No control
of angular oscillations or inner topology is used.

### 3. A general light-at-rest barotrope

Take `T=(E+P)u⊗u+Pη⁻¹`, divergence free, with
`E≥0`, timelike u on load, T zero at vacuum,
and `E+P>0` on load. Assume T locally C¹,¹
up to launch and P smooth near E zero with
`P(0)=0`, `P′(0)=1`. Work near the outer sphere
of compact initial T. There E is small since
`0≤E≤T⁰⁰`. It is C¹,¹ by local inversion of
the invariant trace `3P−E` with derivative two
at zero. Define h on load by

    h=√E exp ∫₀ᴱ [P′(s)/(s+P(s))−1/(2s)] ds,
    b=−h u♭,        a=(E+P)/h²,         j=−a b^♯.

The subtracted integrand extends smoothly by Taylor;
`h²/E` and a are smooth positive up to zero.
This is the choice `d log h=dP/(E+P)`. The
timelike and spatial projections of conservation
give `div j=0` and `i_u db=0` exactly as in
[AT284](AMT-INVERSE-KELVIN.md#2-kelvin-transport-with-a-disappearing-vacuum-cutoff).
In particular a is regular even if the direction
of u has no limit.

Here the launch is not at rest, so justify the
boundary regularity separately. The tensor
`M=(T−Pη⁻¹)/a=h² u⊗u` is C¹,¹. As in AT284
`B=√M⁰⁰`, `c_i=−M⁰ⁱ/B`, with zero extensions.
For every nonnegative C¹,¹ entry combination
`m=M⁰⁰` or `M⁰⁰±M⁰ⁱ`, spatial derivatives obey
`|∇m|≤C√m` on a smaller box. At positive time
near launch,

    |m_t| ≤ C √m (1+t^(−1/2)).

Indeed if `m≥t` in fixed units use boundedness of
the derivative. If `0<m<t`, Taylor toward decreasing
m over distance `min(√m,t)` gives the bound
`m/min(√m,t)+C min(√m,t)`; when the distance is
t use `m/t≤√m/√t`. At interior zeros the derivative
vanishes. These estimates and `m≤2B²` give bounded
spatial derivatives of b on load and temporal
derivatives bounded by `C(1+t^(−1/2))`. Continuity
at zeros and integration on the complementary
intervals on each coordinate line extend these
bounds weakly through vacuum and launch. Thus b,j
are continuous W¹,¹ locally and Lipschitz away
from the initial slice.

Assume the initial spatial pullback of db vanishes
on load in a collar only. The contraction fixes
the remaining components there. Apply AT284's
indicator proof locally: the cutoff error is
dominated by the now integrable derivative of
`j⁰`. Backward balls inside the collar have zero
initial indicator content, so db vanishes on
load for sufficiently short time in a smaller
collar. It vanishes weakly across the zeros too.
Consequently `D=0` and F is given by §2 with
the present a(E). At the outer sphere `∇E=0`
and `E_t=0`: spatial derivatives of initial T
vanish by exterior matching, giving `T⁰⁰_t=0`
by conservation, and `0≤E≤T⁰⁰` gives the time
claim. Hence (1) holds on a smaller collar.
Its conclusion contradicts the initial outer
radius. This covers the inverse stress as well
as any smooth higher-order change retaining the
same cold derivative.

The result concerns the jointly specified bath
and launch; no angular symmetry or small-amplitude
propagation approximation enters. It leaves open
nonzero canonical curl arbitrarily near the edge,
or a skew exchange large enough to violate the
transport test. A different cold derivative need
not give regular a and is outside this proof.
Analytic deduction after `5b764b9`.
