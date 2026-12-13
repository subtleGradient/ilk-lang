# Independent audit of the AT263 spacelike cap

## Freeze

Review [AT263](AMT-CONE-CURVATURE.md), working blob
`e12d0dda42ed81549d03a1ad228427d95b654a50` over `68160a8`.
Recompute the normalized contractions on the entire parameter closure.
Check the sign at degeneracy, the Dirichlet inverse and the order of
smallness, regularity and compactness choices. Try to break the argument
at the cylinder edge, launch or cap rim. Require a single admissible
test per strict event and justify the slice inference. Analytic only.

## Verdict · passes under the stated projection and launch hypotheses

The null spatial projection buys a small forcing for a test graph.
The proof needs neither a pressure decay rate nor a uniform Hessian
bound across graphs. It excludes deviation energy in the open cone.

### Exact degeneracy

Set `v=∇F`, `D=1−|v|²`, `d=w−v`, `M=Hess F`. On loaded states
`μ=(e+p)/(1−|w|²)` and `p/μ=(1−|w|²)/(1+q)`. Expanding
`(1−w·v)²−D p/μ` gives the exact identity

    N = S(df,df)/μ = (v·d)² + D |d|² + D q(1−|w|²)/(1+q).
    L = S:∂²f/μ    = wᵀ M w + (1−|w|²) tr M/(1+q).

With `D` uniformly positive, `N=0` forces `d=0`, hence `|w|<1`
and `q=0` on the parameter closure. Even the infinite boost edge
cannot add another zero. At `q=0, w=v`, L is precisely
`𝓒(F)`. A negative value at fixed positive f defeats every fixed k
along `w=v, q↓0`; strict positivity suffices by continuity. This
does not claim strict positivity is necessary for a given history.
At zero load S vanishes; no division there is required.

### Dirichlet inverse and graph regularity

Fix the event, ball and smooth base cap first. The strict inequalities
are feasible by taking `a` close to one, then choosing H, `T₁>H`
below T and finally `aδ<H−t_*`. For finite `r>3` take
`X=W^{2,r}(Ω) ∩ W₀^{1,r}(Ω)`. With `A(v)=D Id+v⊗v`, the derivative
at the base graph, using its v and M, is

    P h = A(v):Hess h + 2(Mv−(tr M)v)·∇h.

The nonlinear map is polynomial into `Lʳ` since the gradient factors
are bounded by the X norm for perturbations. Along `(1−s)Δ+sP`
the ellipticity lower bound is at least `1−a²`, and coefficient
smoothness bounds are uniform. The global Dirichlet estimate thus
bounds the X norm by a constant times the sum of the image and
function `Lʳ` norms. If the function term could not be dropped, take
unit X vectors with images tending to zero, pass to convergent s,
weak X and strong `Lʳ` subsequences. The limit solves the homogeneous
zero-trace problem and vanishes by the maximum principle (interior
smoothness and continuity to the boundary suffice). The estimate
then contradicts unit norm. Continuity from Δ gives invertibility.

The inverse function theorem and `X ↪ C¹` now fix an allowed `Lʳ`
radius **before** choosing χ. Fix B, then surround compact K by an
ambient open set of volume below `(radius/B)^r` and take a smooth
cutoff inside it equal to one near K. Restrict to Ω even if K meets
its boundary: only the perturbation has zero trace. The resulting
strong solution has Hölder gradient. Freezing `A(∇F)` gives a linear
uniformly elliptic equation with Hölder coefficients and smooth data;
interior Schauder regularity applies (equivalently solve on interior
balls with continuous boundary values F and use strong uniqueness).
Bootstrapping gives smoothness. Boundary negativity keeps `{F≥0}`
compactly inside Ω.

### One test and the launch

Take open U around K with closure in the plateau. On the compact
active spatial set intersected with that closure, `L≥1` at every
zero of N. Thus on the closed parameter subset `L≤0` there, N has
a positive minimum if nonempty. Outside **open** U the remaining
active cylinder is compact, so a finite cover bounds p essentially,
including up to launch. Then `q=P_c/(P_c+p)` has a positive margin
and N again has a positive minimum on the allowed closure. With c
the common lower bound where needed, choose `k≥3` with
`(k−1)c>T₁ sup|L|` for this graph. Where `L>0`, `f>0` alone suffices.

For `Φ=(f₊)^k` the rim contributes no distributional term. The side
and top have zero collars; extend briefly below launch and cut off
there to approximate in C². In the [launch identity](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
the Hessian annihilates skew, and the boundary pairing is
`−⟨ρ₀,Φ_t⟩+⟨div j₀,Φ⟩=0` at launch, with `j₀` from `J⁰ⁱ`.
The bulk integrand on loaded cap points is strictly positive:
`k f^(k−2) μ [(k−1)N+fL]`. Local integrability therefore excludes
load almost everywhere there.

A countable subcover suffices. For a spatial test g supported in a
small interior cylinder, `d⟨ρ,g⟩/dt=∫Jⁱ⁰∂ᵢg dx` is locally integrable,
so the continuous pairing vanishes throughout that interval, as in
[AT146](AMT-CONE-HOLE-REVIEW.md#launch-and-slices). This gives every
interior measure slice, with no front assertion, skew exclusion or
elliptic evolution law.
