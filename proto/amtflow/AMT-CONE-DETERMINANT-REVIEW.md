# Independent attack on the AT273 cold cone

## Freeze

Review [AT273](AMT-CONE-DETERMINANT.md), working blob
`93d2a3e170c96deeb54e8b8e578656d44e89e45e` over `b22d096`.
Analytic only. Reject if [AT266](AMT-CONE-TILTS.md) can select only
exceptional fibers, if launch leaves a distribution, or if an integrable
pressure spike or unbounded boost defeats the affine cost, slope or sign.
Reconstruct the convex Dirichlet input, weak approximation and all collars.
Try to violate the conclusion by exceptional times, edge contacts and
degenerate states. Require exact estimates with no assumed rates or
pointwise traces. Scope: flat PP current, no physical admission.

## Verdict · passes for the open cone

Checked the committed [AT273](AMT-CONE-DETERMINANT.md) at `3b0216c`
after the freeze. I found no missing pressure or boost hypothesis. The
critical budget is little-o of **spatial** volume, not bounded average
pressure in spacetime. Below is an independent derivation, including a
version of that budget uniform over the choice of time window.

### Launch and the only dangerous normal

Use the [two distinct mixed slots](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation).
Test first-index conservation against the entire gradient of a compact
smooth scalar Φ. With zero extension into the past the result is

    ∫ S:D²Φ = −⟨ρ₀,Φ_t(0)⟩ + ⟨div j₀,Φ(0)⟩,   j₀ⁱ = trace J⁰ⁱ.

Skew cancels in the bulk, not in j₀. The right side vanishes locally
before any approximation; the zero identity extends by C² density since
S is L¹. No separate trace of S or of a nonsmooth test is needed.
As a sign control, take a short slab with `u=(1,0)`, `e=λt<1`,
`p=e/(1−e)`, `J⁰ⁱ=λxᵢ/3=−Jⁱ⁰`, zero spatial skew. Both conservation
equations hold, yet `div j₀=λ` exactly pays for immediate loading.
This tests the arbitrary-skew identity, not admissibility of PP slip.

In stress units `P_c=1`, `μ=ρ+p` is L¹ by the diagonal slots.
Since `ρ≥e` and `q=1` gives S zero, μ and ρ have the same measure
support, even if skew persists elsewhere. For `df=(−h,hV)`, `h>0`,
direct contraction on loaded points gives

    S(df,df)/(μh²) = (1−w·V)² − (1−|V|²)(1−|w|²)/(1+q)
                   ≥ (1−|V|²)(|w−V|² + q(1−|w|²)/(1+q)).

The difference is `[(w−V)·V]²`. Thus for V uniformly inside the
unit ball, only `q→0, w→V` can lose coercivity. In particular the
bound uses μ, even if the weaker ρ estimate alone is quoted.

### Can every contact be exceptional?

Rechecking [AT266 §§1–2](AMT-CONE-TILTS.md): for a strict interior
support event `(t*,x*)`, center the launch ball at zero. Choose
`R₁<R`, `s<1` with `s(R₁−|x*|)>t*`, then a height strictly between
t* and both that bound and the slab end. Subtract
`s√(|x−x*|²+δ²)` for small δ to get F. Small tilts `F_l=F+l·x`
retain a positive event margin, negative side values, a common top
above all graphs inside the slab and `|∇F_l|≤1−b₀<1`. Maximize
`F_l−t` on the closed spacetime support restricted to this cylinder.
The maximum H(l) avoids sides and top; projection of compact time
sublevels gives lower semicontinuity of the first time a.

At any maximizing position y a smooth lower test G touching a with
strictly sublight gradient cannot have positive
`A(∇G):D²G`, `A(V)=(1−|V|²)I+V⊗V`. Otherwise subtract a small
quadratic centered at y, retain strict positivity on a small closed
ball and raise by less than the quadratic gap on its outer annulus.
For the resulting graph minus t, the normalized curvature term uses

    S_sp/μ = w⊗w + (1−|w|²)I/(1+q).

It is uniformly positive **after contraction with the graph Hessian**
near the sole dangerous parameters by continuity. On the compact
complement the normal pays for bounded negative curvature with a
sufficiently large positive-part power. Cut off on the annulus where
that power is inactive on support, above the graph and in the zero
past. The launch identity contradicts support even at `a(y)=0`.
This local argument needs none of the singular-set assumptions of
[AT263's global graph construction](AMT-CONE-CURVATURE.md).

At a second expansion point of convex H, all maximizers project to
`y=∇H`. If a unit n has `H″[n,n]<1/B`, compare the upper expansion
along n with the competitor x at tilt `l+B(n·(x−y))n`. This puts
`F_l−H(l)+B(n·(x−y))²/2` below a locally, with equality at y.
Its curvature is at least `B[1−(1−b₀)²]−3 sup‖D²F‖`, positive for
one fixed large B. Thus `D²H≥I/B` a.e. and distributionally by
Alexandrov differentiability and positivity of the singular Hessian.
Strong convexity gives `|l−l′|≤B|y−y′|` for **all** maximizing pairs.
The compact contact projection over a smaller closed tilt ball maps
Lipschitzly onto that ball, hence has positive volume. No forward
Lipschitz selection or differentiability of a was assumed.

### Spike attack and affine scaling

On the compact cylinder set `g_N(x)=∫ μ 1_{μ>N} dt`. At almost every
contact position these L¹ functions have a common Lebesgue point for
all positive integers N and `g_N(y)↓0` by Fubini and integrability.
For any measurable windows of length at most `Cr²` over `B(y,Cr)`,
the μ integral divided by r³ is at most

    |B(0,C)| [NCr² + average_{B(y,Cr)} g_N].

Take limsup first, then N to infinity. This even allows moving spikes
unrelated to a. At the chosen contact the affine shear has time extent
O(r) overall but exactly this short window on each fiber. Its Jacobian
is r⁵. Small r avoids the sides and future end; the past costs zero.

Use AT273's M, L and Ω. The graph lower bound implies `T≥−M|X|²`
on support. Thus `f₀≥0` there implies `|X|²≤1/16`,
`|T|/L≤1/64`, well inside the half ellipsoid. Physically
`D²f₀` has only the spatial block `−2(M+1)I`; indeed
`tr S_sp/μ≤|w|²+3(1−|w|²)≤3`. Hence `K=6(M+1)` suffices.

### Convex correction and the weak limit

Lorentz congruence of `diag(e,p,p,p)` gives positive definiteness
and `det S=q p⁴` on load. For `|w|≤1−b`, `b=(1−|v|)/4`,
`μ⁴/det S=γ⁸(1+q)⁴(1+p)` stays bounded near vacuum and costs
only linear pressure near q zero. Exclude vacuum from division.
With affine matrix D from scaled to physical coordinates, the
correction Hessian is `r² D⁻ᵀ D²ψ D⁻¹` (here `D²ψ` denotes the
scaled Hessian). Its determinant factor is `r⁸/r¹⁰=r⁻²`.
Consequently the prescribed scaled density
`r²[(K+1)/4]⁴ μ⁴/det S` on moderate load, zero elsewhere, has mass
`O(r⁻³)[O(r⁵)+o(r³)]=o(1)`.

The classical Aleksandrov Dirichlet theorem applies on the bounded
strictly convex ellipsoid with continuous zero boundary values and
finite nonnegative measure, including zero mass. For convex ψ the
absolutely continuous Monge–Ampère density is the determinant of
its a.e. second differential. This does **not** require that its
distributional Hessian lack a singular part. Tilting the minimum by
slopes below `‖ψ‖∞/diam Ω` keeps it interior, so the fourth power
of the height is controlled by mass. The fixed interior distance on
`(3/4)Ω` then bounds all subgradients by o(1). Consequently f is
positive at the center and

    h=1−ψ_T,    z=hv+r[∇_Xψ−2(M+1)X].

No inverse thickness survives in h. For small r, `h≥1/2`,
`|z/h|≤1−2b`. On fast load the normal therefore pays at least
`μ b²[1−(1−2b)²]/4`. On moderate load matrix AM–GM gives at
least `(K+1)μ` from the correction alone. Equality at the boost
split belongs to the moderate case. Taking k as in AT273 gives
strict positivity a.e. on active load.

Fix r before mollifying inside Ω. The nonpositive convex mollifications
cannot activate the cutoff collar on support. At zero argument the
positive-part power and both derivatives vanish for `k≥3`. Thus the
only possible negative contribution is bounded below by
`−k K (sup f₀₊)^(k−1) μ`. Each compact C² test integrates to zero.
At a.e. point convolution recovers the Hessian density since the
singular measure has zero volume density there. Fatou after adding
the integrable bound gives limiting integral **at most** zero, with
no product of S and a singular measure. Continuity and positivity of
f at the contact force an open neighborhood of zero energy, impossible
for a support point.

### Endpoints

For compact spatial g, `⟨ρ,g⟩′=∫Jⁱ⁰∂ᵢg dx` is locally L¹. Its
continuous representative vanishes on every time interval where the
test stays strictly inside the cone, by spacetime exclusion. This
settles every interior weak slice, not arbitrary representatives on
null times. Launch uses the supplied trace. There is no assertion
on the null boundary, at an unspecified terminal trace, at `q=0`,
or for sheet currents. The argument concerns cold support under joint
transformation of the launch apparatus; it gives no characteristic
bound on loaded backgrounds.
