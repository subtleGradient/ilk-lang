# AT16 independent audit: conditioning of planar load prediction

## Analytic freeze

Review [AT16](AMT-RATE-STABILITY.md), working-tree blob
`83e717c0a6a78795687545b531cb878ffba54194` at HEAD `1eb4521`.
Use the [AT15](AMT-PLANAR-RATES.md) compatible free planar class,
fixed bath, plane and positive α. Check signs and actual traveling
initial data, nonvanishing on an enlarged cylinder, one smooth
Clebsch representation per sign on the full disk through target
time, finite mixed jets and spatial norms. Distinguish pairwise
estimates near rest from comparison with rest and exact uniqueness.
Seek a quantitative obstruction for weaker moduli or a positive
conditional estimate, keeping the disk and observation event fixed.
Exact leading coefficients only; [source scope](RELATIVITY.md) and
[admission](../../.tasks/task-shatter-relativity.md) apply. No runs.

## Verdict: pass, with a stronger pairwise obstruction

The same disk and target rule out uniform pairwise Hölder exponents

    θ > 1 / (1 + (4/π) arctan(1/2)) ≈ 0.629

even with arbitrary fixed finite derivative loss. Comparison **to
rest** itself admits a linear bound. Neither result contradicts
exact agreement or decides the optimal modulus.

### Check of the frozen pair

Write `A=exp(n(x−2))`, `s=x+1/2−t`, `δ=exp(−5n)`. Directly,

    r± = ±A(sin(ny),cos(ny)) + (0,δ f(s)),
    e = (0,−δ f′(s)),     B = b_z = δ f′(s).

The static part has zero divergence and curl. For the pulse,
`e_t=(0,δ f″)=J grad B`, `B_t=−δ f″=curl e`, and `e·b=0`.
At zero time the stream data are `±u_n+δF(x+1/2)` **and**
`−δ f(x+1/2)`. The velocity pulse has nonzero initial rate on its
flanks; using zero rate instead would split it. A constant tail of
F is immaterial. The common normal wedge is initially nonzero
somewhere, so even the order-two uniqueness case applies.

On radius `5/4`, `|r±| ≥ exp(−13n/4)−δ sup|f| > 0` for large n.
For either stream ψ, take a spatial cutoff equal to one around
the closed unit disk and supported inside that larger disk. Multiply
both `V=grad ψ/|grad ψ|²` and `g=Δψ/|grad ψ|²` by it before
extending by zero. For fixed n these smooth coefficients have
bounded spatial derivatives uniformly over `0≤t≤1/2`. Solve
`U_a+V·grad U=g` from zero data below the common range of ψ by
integrating g along the complete cutoff flow, holding t fixed.
For `L(x,y,t)=U(ψ(x,y,t),x,y,t)` the crucial chain rule is

    V·grad L = V·grad U + U_a V·grad ψ = g

on the disk, irrespective of excursions outside. Thus
`w=exp(−L)r` has curl `exp(−L)(Δψ−grad L·grad ψ)=0`.
An explicit single potential is
`β(X,t)=∫₀¹ w(λX,t)·X dλ`. It is smooth in physical time,
`grad β=w≠0`, and `l=exp L` gives `r=l grad β` and
`grad l × grad β=b`. This is a full spatial representation, not
an invertible coordinate pair (the wedge vanishes on open sets).
No bound on chart norms, orthogonality, or spacetime gauge law
enters.

Only `4δ A cos(ny) f(s)` survives in `α³[D]`. At time zero every
mixed derivative through order m costs at most `C_m(1+n)^m` on
top of `δ exp(−39n/16)` by support. At the target the scaled
contrast is `4δ exp(−2n)`. On the stated square the exponential
ratio is at least `exp(−1/2)`, the cosine at least `cos(1/2)`,
and f eventually exceeds `1/2`. This verifies both gains, including
the single factor `1/n` in spatial L². Higher integer derivatives
control any fixed finite Sobolev orders on the disk.

### A transverse constant removes the small-probe restriction

Use the same traveling stream, now `δ=1/n`, with a fixed smooth
bump of width `ε<1/16` (support `|s|<ε`, `f(0)=1`). Replace
`u_n` by the real part of a holomorphic primitive with derivative

    p_n(z) = i/n + exp(−n q(z)),     z=x+iy,
    q(z) = 1 − (4/π) arctan(ρz),     0<ρ<1.

Use the branch through zero. On any closed enlarged disk of
radius between 1 and `1/ρ`, `Re q` has a positive minimum:

    Re arctan(ρz) = (1/2) arctan(2ρx / (1−ρ²|z|²)).

The static velocity is `(Im p_n, Re p_n)` before applying its
sign. Its first component keeps magnitude at least `1/(2n)`
for large n, untouched by the vertical pulse. Hence the preceding
full chart proof still applies. All fixed derivatives of physical
fields tend uniformly to zero. The constant offset contributes
**nothing** to the contrast, now `4 f(s) Re exp(−nq)/n` in
scaled units.

On the initial strip `x≤−1/2+ε`, the arctangent formula gives
its largest real part at `y=0, x=−1/2+ε`. Thus

    Re q ≥ κ = 1 + (4/π) arctan(ρ(1/2−ε)).

Every finite initial mixed jet contrast is bounded by a polynomial
in n times `exp(−κn)`, whereas the scaled target contrast is
`4 exp(−n)/n`. Given θ above the stated threshold, first fix ρ
near one and ε small so `θκ>1`, then let n grow. No constant
multiplying the θ power of the initial norm can cover the target.
The L² version follows on a square of side `c/n` for small fixed
c: `n|q(z)−1|` stays below `1/4` there by bounded first derivative,
so the real exponential part retains a fixed fraction. This
argument uses only compatible local solutions, not global decay
or a common preparation.

### Control against rest

At the center through `T=1/2`, e solves the wave equation with
initial rate `J grad B₀`. Extend independently of the third
coordinate and use the three-dimensional spherical mean formula
`e(t)=∂t(t Avg e₀(tω))+t Avg e_t(0,tω)` at the
center (the derivative acts only on the first term). Hence
`|e|≤E=‖e₀‖∞+T(‖grad e₀‖∞+‖grad B₀‖∞)` using only the disk.
Integrating `r_t=e` and using the nonnegative velocity ledger gives

    D(T,0) ≤ 2‖D₀‖∞ + (1+2T²) E²/α³.

For bounded E this is linear in the initial reduced norm against
zero. It cannot be applied to differences as if `[D]` were the
positive ledger of `[r],[e]`. The counterexamples exploit precisely
that distinction. All statements use the leading Minkowski cone
with the bath and data surface transformed together; no nonlinear
or finite-amplitude stability claim follows.
