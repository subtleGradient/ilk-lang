# Independent audit of AT275

## Freeze

Review [the width argument](AMT-CONE-WIDTH.md), working blob
`27b91992c0eb379a43efcf91990f65aab0a46072` at HEAD `20863f7`.
Check both time directions, exceptional sections versus measure traces,
the two chord tests including cutoffs and boost dependence, and the
endpoint optimization. Try to exclude equality using integrated moments
without assuming a density on a specified slice. Separate geometric
saturation from admissible histories. Analytic only, under the stated
flat PP hypotheses; no physical run or solver admission.

## Verdict · pass, including the qualification on equality

The [AT275 deadline](AMT-CONE-WIDTH.md) follows for nonempty support.
Equality forces a point trace and, for nonzero sublight drift, a specific
null ray on the support boundary. Even the moment test below only forces
concentration **in the limit**; it does not prove strictness or existence.

### Sections

Use the [flat deviation current](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation).
The scalar equation `∫S:D²φ=0` follows by testing first-index conservation
with the gradient. Its coefficient vanishes off K even if skew persists.
For `x∈K_s`, suppose `dist(x,K_t)>|s−t|`. A closed ball about x with
intermediate radius has a cold time collar by compactness. Cutting in
that collar supplies exactly the zero-extension identity of the
[AT273 domain lemma](AMT-CONE-DETERMINANT.md), including when `K_t` is
empty. Reflection flips the mixed terms and preserves the PP form.
The strict cone then contains `(s,x)` in its open interior, impossible.
Swapping times proves both Hausdorff inequalities. This step uses the
domain lemma, not a bound on the individual energy flux.

For smooth compact spatial ψ, the derivative of `∫ψρ` is `∫∂ᵢψ Jⁱ⁰`
in local L¹. The continuous representatives preserve positivity and
linearity at every time, hence define Radon measures. Testing inside
cold collars gives `supp ρ_t ⊆ K_t`. In particular a singleton section
with nonzero trace carries a point mass. No reverse inclusion, nor
compact support of the skew current, is needed.

### Chords

On load, S is positive definite by congruence from `diag(e,p,p,p)`.
For `H=(f−η)₊³`, the test integrand is

    6(f−η)₊ S(df,df) + 3(f−η)₊² S:D²f.

C² suffices by compact mollification. Take the spatial cutoff constant
one near the bounded slab support and transition the time cutoff inside
the slab where `f<η` on K (compactness and endpoint data). Thus no
cutoff derivative contributes. For a directional chord, `df` is constant
and nonzero for nonzero direction, and the second term vanishes.
For the squared distance chord the half Hessian has blocks
`v²−α, −V, Id`, giving

    S:D²f/2 = τ + 2vρ − 2V·m ≥ (1−v/3)τ > 0

on load for `v≤1`, by the mixed-slot bound. A strict overshoot on K
would activate a positive measure of load for some η, contradicting
the zero integral. This proves both convexities without differentiating
a maximizing path or imposing uniform ellipticity.

### Endpoint and equality checks

With `λ=(t−a)/(b−a)` and endpoint bounds A,B, division gives

    (1−v)²(b−a)² ≤ A²/λ + B²/(1−λ).

The infimum is `(A+B)²`, attained at `λ=A/(A+B)` for positive
radii, approached at the appropriate end if just one vanishes.
Both zero exclude positive duration for `v<1`. For omitted slab ends,
take interior limits using Hausdorff continuity with speed one.
At `v=1` there is no time penalty; for `v>1` a pair of section points
within elapsed time gives the stated bound by triangle inequality.

For equality with positive A,B and `v<1`, the minimizing time is
an interior zero of the radius. The convex function touches its upper
chord there, hence agrees throughout (apply convexity from either
endpoint through the contact). Translate that event to `(0,0)`.
Then `R_V(t)=(1−v)|t|`. In fact **any** singleton section at the
origin gives `R_0(t)=|t|` throughout the open interval: the Hausdorff
bound gives `R_0²−t²≤0`, a convex function attaining its maximum
inside. Thus for `0<v<1` a farthest point must be `x=tV/v` by
equality in the triangle inequality. This pins one ray, not all of K.

### Stress test at a possible focus

Here is an independent check on how much energy must follow that ray.
Use `t>0` from the focus and reflect for the other side. Write
`E=∫ρ`, `I=∫|x|²ρ`, `Θ=∫τ`, `F(t)=∫₀ᵗΘ`, `D=∫x·m`.
The scalar equation with spatial weights one and `|x|²` gives
`E″=0` and `(I′−4D)′=−2(E+Θ)`; spatial cutoffs cost nothing on S.
Keep E affine since skew need not be spatially bounded. Positivity
and nonempty support give `E(0)>0`. Also `I≤t²E` and
`|D|≤√[I(E+Θ/3)]`, so `∫₀ᵗ|D|=o(t)` by Cauchy–Schwarz.
Integrating once more shows the continuous primitive `I′−4D`
has zero constant at the focus. Therefore

    I′ ≤ 4√[I(E+Θ/3)] − 2∫₀ᵗ E(s) ds − 2F.

Set `Z=E−I/t²≥0`, `Y=Z+2F/(3t)`. Completing the square and using
`2∫₀ᵗ E(s)ds=2tE(t)−t²E′` yields almost everywhere

    tY′ ≥ 2(√(E+Θ/3)−√(I/t²))² + 4F/(3t).

Thus Y has a finite nonnegative right limit at zero. The right side
is integrable against `dt/t` near zero, so along a sequence both terms
vanish in the limit. The square dominates `(√E−√(I/t²))²`, forcing
Z and hence Y to zero along that sequence and therefore `Y→0`.
In particular the rescaled energy approaches the unit sphere in mean
squared radial deficit. For drifting equality write `y=x/t`, `n=V/v`.
Expanding `|y−V|≤1−v` gives
`v|y−n|²≤(1−v)(1−|y|²)`, so the mean squared distance to n also
tends to zero. Neither limit requires zero pressure at positive time.
The geometric null-line example consequently supplies no PP sharpness
or energy-fraction residence result.
