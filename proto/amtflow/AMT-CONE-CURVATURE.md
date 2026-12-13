# Can a thin singular set defeat the cold light domain?

## Freeze AT263

Start from [AT261](AMT-CONE-CONCENTRATION.md) but
impose no pressure-tail or ratio bound beyond local
integrability. Test compact caps `f=F(x)−t` with
strictly spacelike graph and freely chosen curvature.
Derive the exact Hessian sign needed when the normal
estimate degenerates, and try to impose it near
pressure singularities of zero projected volume by
solving only for a test function. Check gauge/skew
cancellation, launch, open cone coverage, geometric
regularity and the distinction from a physical
elliptic evolution. Analytic only.

## Result · arbitrary pressure tails on spatially thin singular sets

Under the [flat PP launch hypotheses](AMT-CONE-HOLE.md),
assume only local integrability of the current and
the following geometric condition in the launch
chart. On every compact subcylinder of the initial
ball through launch and before the slab end, the
set where p has **no local essential upper bound**
projects to a set of zero three-dimensional spatial
volume. Then the full open inner light cone stays
cold. Neither a bound on `p/ρ` nor the
[AT262 tail criterion](AMT-CONE-QUANTILE.md) is
needed. The singular set is defined relative to the
closed launch half-slab; a sequence unbounded up to
launch is included. There is no singular surface
measure in the current itself.

### 1. The only missing sign is a graph curvature

Use `S=(e+p)u⊗u+pη`, `e=P_c(1−q)`, `p=e/q`,
`0<q≤1`, `w=u_sp/u⁰`. Put `μ=ρ+p`, so

    S_sp/μ=w⊗w+[(1−|w|²)/(1+q)] Id

where loaded. For `f=F(x)−t`, `v=∇F`, choose
`|v|≤1−b` with b positive. From [AT261](AMT-CONE-CONCENTRATION.md)

    S(df,df)/μ ≥ (1−|v|²)[q(1−|w|²)/(1+q)+|w−v|²].

This extends as a bound to the compact parameter
closure `|w|≤1`, `0≤q≤1`. Its only zero possibility
is `q=0,w=v`. There, the limiting ratio of the
curvature term to μ is

    𝓒(F)=[(1−|∇F|²) Id+∇F⊗∇F] : Hess F.

Thus a **strictly positive** 𝓒 on a neighborhood
of the projected singularities is enough. It is
not necessary to make the entire cap convex. At
ordinary points q is locally bounded below and
the first inequality controls any finite negative
curvature. Spatially the coefficient matrix of 𝓒
has eigenvalue one along v and `1−|v|²` transversely.
This uniform ellipticity is a property of the
auxiliary spacelike graph, not the material.

### 2. Construct the graph for a specified strict event

Let the launch ball have center zero and radius R,
the slab end T. Fix `(t_*,x_*)` with `0<t_*<T`
and `|x_*|+t_*<R`. Choose a smaller concentric
ball Ω of radius R₁ still containing the event
with strict slack. Start with

    F₀=H−a √(|x−x_*|²+δ²),

where `0<a<1`, `t_*<H<min(T,a(R₁−|x_*|))`
and δ is sufficiently small. Then F₀ is negative
on the boundary, greater than t_* at x_*, strictly
below some `T₁<T` throughout, and uniformly
spacelike. All these strict conditions persist in
a sufficiently small C¹ neighborhood. Let K be
the compact projected singular set of the cylinder
`[0,T₁]×closure Ω`, using an enclosing compact
cylinder if needed. It has measure zero.

Here is the perturbation argument in detail. For
any fixed `p_*>3` use the Banach space of `W^{2,p_*}`
functions on Ω with zero Dirichlet trace (no
normal derivative condition). The map

    u ↦ 𝓒(F₀+u)−𝓒(F₀)   into Lᵖ*

is C¹ by Sobolev embedding into C¹ with Hölder
gradient and the polynomial formula above. Its
linearization has smooth uniformly elliptic leading
coefficients, a smooth drift from differentiating
the matrix, and no zero-order term. It is an
isomorphism: the smooth Dirichlet elliptic W²,ᵖ*
estimate with an Lᵖ* remainder and compact embedding
remove the remainder by uniqueness (maximum
principle); the same argument along the convex
interpolation with Δ gives a uniform bound and
surjectivity by continuity from the Dirichlet
Laplacian. The ball has smooth boundary. Hence
the inverse function theorem gives a solution
arbitrarily close in C¹ whenever the prescribed
change is sufficiently small in Lᵖ*.

Take a smooth cutoff χ equal to one on an open
neighborhood of K, between zero and one, with
support of arbitrarily small volume, possible by
compactness and the null-set hypothesis. Prescribe

    𝓒(F)=𝓒(F₀)+B χ,      B>1+sup |𝓒(F₀)|.

The change has norm at most `B |supp χ|^(1/p_*)`.
Thus we keep all graph margins and get curvature
at least one near K. Smoothness in the interior
follows by linear elliptic Schauder regularity with
the resulting Hölder leading coefficients and
smooth right side, then bootstrapping. Only the
compact interior where F is nonnegative is used.
No uniform bound on its second derivatives as the
cutoff shrinks is needed: choose **one** graph first.

### 3. Apply the exact skew cancellation

Choose a smaller closed neighborhood of K inside
`χ=1`. There the normalized curvature contraction
is positive for q sufficiently small and w close
enough to v by uniform continuity, using the fixed
graph and its compact active region. On the remainder
of that neighborhood the normalized normal term
has a positive lower bound by §1. Outside the
neighborhood, p has a finite essential bound on
the compact active set by a finite cover; again
the normalized normal term is bounded below.
The curvature contraction divided by μ is bounded
everywhere. Thus a sufficiently large fixed integer
k at least three makes

    (k−1) S(df,df)+f S:∂²f > 0

almost everywhere on `f>0` where loaded. The
factor f multiplying the positive curvature in
the degenerate region need not be bounded below.
Use the gradient of `(f₊)^k` in the [launch identity](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate),
extended by zero outside Ω and beyond T₁, by C²
approximation. The initial energy and momentum
divergence tests vanish. Antisymmetric contributions
drop out identically. The integral of the displayed
expression times `k f^(k−2)` over `f>0` must be
zero. Hence the entire open cap has zero energy.
A countable cover of the strict events and the
[AT146 trace argument](AMT-CONE-HOLE-REVIEW.md#launch-and-slices)
give the slice conclusion.

For example a closed singular set of zero spacetime
Hausdorff three-measure suffices by Lipschitz
projection, regardless of the rate of pressure
growth compatible with integrability. A static
singular spatial surface swept through time also
has null spatial projection. A moving surface may
not. The projection here is along the specified
bath lines; boosts carry those lines and the
initial apparatus together. This criterion does
not cover dense pressure spikes, general moving
interfaces or a connected PP law. No physical
equation was solved elliptically. Analytic deduction
after `68160a8`.
