# How soon does a compact flat scalar release leave the PP sector?

## Freeze AT283

For [AT282](AMT-INVERSE-STRESS.md) test arbitrarily
short intervals at the outer radius of a smooth
nonzero compact rate with initially flat potential.
Allow either sign, no spherical symmetry, no
finite-order expansion at the support edge. Check
the signed conservation law, angular integration,
and the distinction between failure of the PP
domain and failure of scalar evolution. Analytic only.

## Result · immediate exit, even for infinitely flat edges and changing signs

Let φ be a smooth solution of the [inverse-stress
scalar equation](AMT-INVERSE-STRESS.md#2-a-scalar-realization-and-its-exact-continuation-boundary)
with initially constant potential and nonzero smooth
compact initial rate, `|φ_t(0)|<1`. Let R be the
outer radius of that rate about any fixed bath
origin. In **every** positive-duration neighborhood
of the initial sphere `r=R` there are events with

    X=φ_t²−|∇φ|² < 0,      q=√(1−X)>1.

More precisely one may take a full annular collar
of arbitrarily small width and arbitrarily short
forward time. The scalar action remains regular
at X zero. What fails immediately is the timelike
or null gradient restriction needed for the PP
load, not the existence of a real scalar equation.

### 1. Fold the signs without introducing a source

Argue by contradiction inside such a collar with
`X≥0`. Denote `a=1/q` and
`Ψ(t,x)=∫₀ᵗ |φ_t(s,x)| ds`. By [AT282 §3](AMT-INVERSE-STRESS.md#3-a-monotone-observable-for-releases-of-either-sign)
`Ψ_t=|φ_t|≥|∇Ψ|` and `dΨ=sign(φ_t) dφ`.
In fact these first derivatives are locally
Lipschitz: on any coordinate segment the signed
spatial derivative is zero at sign changes and
has uniformly bounded derivative between them.

The folded potential satisfies

    ∂t(a Ψ_t)−div(a ∇Ψ)=0.

On each open sign region this is the original
equation times that sign. On the zero set all
flux components vanish, hence their weak derivatives
vanish almost everywhere there by Lipschitz
regularity. There is no singular divergence. After
division by a the equation is

    Ψ_tt−ΔΨ=F,     F=−(∂t log a) Ψ_t+∇log a·∇Ψ.

At every point of the initial outer sphere the
entire first derivative of φ vanishes by flatness
and continuity. Therefore `d log a=dX/[2(1−X)]`
vanishes there too. Shrink the collar and time
interval, retaining positive width and duration,
so `r>0` and

    |∂t log a|+|∇log a| ≤ 1/r,     |F|≤Ψ_t/r.

This is an inequality on the exact smooth solution,
not a small-wave truncation.

### 2. Incoming rays cannot supply the required positive response

Let brackets be the normalized angular integral
at fixed t and r and put

    H=⟨Ψ_t+Ψ_r⟩,       G=⟨Ψ_t−Ψ_r⟩.

Both are nonnegative. The sphere integral of
the angular Laplacian vanishes, giving

    (∂t−∂r)H = (H−G)/r + ⟨F⟩
              ≤ 3H/(2r) − G/(2r).

Here the strict negative coefficient of G comes
from three-dimensional spherical spreading. No
assumption of radial initial data entered. On
each incoming segment `r+t=constant>R` starting
at launch and staying in the collar, the initial
H is zero. The scalar integrating factor and
nonnegativity force H and G both zero. For weak
derivatives this holds first on almost every
segment by Fubini in characteristic coordinates,
then throughout the open wedge by continuity.
Consequently `Ψ_t=0` everywhere in that wedge,
since it is nonnegative with zero angular mean.
At fixed `r>R` sufficiently close to R and small
t the full vertical segment lies in the wedge,
so Ψ itself is zero there.

But choose a point just inside R with nonzero
initial rate; such points exist arbitrarily near
R by definition. At a sufficiently short positive
time there Ψ is strictly positive. Follow the
outgoing radial line at baseline speed one to
just outside R. The point and time can be chosen
so this line stays in the collar and ends within
the preceding exterior wedge: for initial depth
δ, start before δ and travel `2δ`, taking δ
smaller than a quarter of both available margins.
Along this path `Ψ_t+Ψ_r≥0`, contradicting the
zero exterior value.

### 3. Scope

The argument is local and independent of total
work, any minimum rate amplitude or a regular
outer support surface. The sphere need only touch
the compact support. It compares the same launch
apparatus under joint boosts. The same test applies
to a smooth positive scalar coefficient `a(X)`
regular at zero, since only the vanishing logarithmic
derivative at the cold sphere was used. It does
not assert that arbitrary additional fields,
singular constitutive laws or an initially nonflat
potential satisfy the folded balance. No state
is continued by projecting it back onto the PP
sector. Analytic deduction after `07a7c37`.
