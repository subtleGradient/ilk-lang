# Independent audit of the tilt argument

## Freeze · AT266

Audit [AT266](AMT-CONE-TILTS.md) analytically under the
[launch assumptions](AMT-CONE-HOLE.md). Check:

1. Localize the scalar test at arbitrary lower contacts, including
   launch, without bounding the skew current or assuming a smooth front.
2. Try to break convexification at ties, exceptional Hessians and
   multiple tilts; check spatial volume and the two-sided contact error.
3. Recompute layer multiplicities and the quantifiers of the vertical
   average conclusion, allowing sparse bursts and null-set changes.
4. Check the logarithmic refinement at the graph and at launch,
   including passage from dyadic to arbitrary scales.

Require each inference to follow from its stated hypotheses. Distinguish
a failure of a proof step from a counterexample to propagation.

## Verdict · pass at the stated quantifiers

An incursion forces a compact contact set E of positive spatial volume.
Every contact is pressure-singular; **almost every** fiber in E has
zero lower limiting forward average of rest energy. The logarithmic
moment gives a full zero limit there. Local integrability in both
statements includes the launch boundary. This is a necessary condition
on a hypothetical incursion, not evidence that one exists.

### Local test

Write `A(v)=(1−|v|²)I+v⊗v`. Suppose a lower touching G has
`A(∇G):D²G>0`. Replace it by `G−ε|x−y|²`, preserving the strict
sign and spacelike margin on a closed ball of radius r, then add
`0<h<εr²/4`, keeping the graph below the cylinder top. Call the
result minus t, f. On the support, `f≤h−ε|x−y|²`; thus a cutoff
χ equal to one on the half ball can transition entirely in a collar
with no loaded positive part. At the contact `f=h`, even at launch.

Use the gradient of `χ(f₊)^k`, integer `k≥3`, in the
[weak identity](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate).
Smooth scalar approximation suffices: the two initial pairings
vanish before taking limits, and the symmetric Hessian kills skew
even on the collar. Zero ρ implies zero S there wherever `f>0`.
Inside, divide the Hessian contraction by `k f^(k−2) μ` on loaded
positive points. The result is

    (k−1) N/μ + f S_sp:D²f/μ,     N=S(df,df),   μ=ρ+p.

For `v=∇ₓf`, `N/μ=(1−w·v)²−(1−|w|²)(1−|v|²)/(1+q)`.
At q zero this is `|w−v|²−|w×v|² ≥ (1−|v|²)|w−v|²`;
positive q removes the remaining zero. At the sole limiting zero
`w=v,q=0`, `S_sp/μ=A(v)`. Compactness therefore gives positive
curvature contraction near degeneracy and a uniform normal bound
away from it. Large k forces strict positivity, contradicting
positive mass in the relative neighborhood `f>0` of the contact.
For bounded p the same contradiction uses `q=P_c/(P_c+p)` bounded
below: shrink r and h so loaded positive points lie in the bounded
neighborhood (`G−ε|x−y|²≤t≤G+h` there). Take the original tilted
lower graph in this case. No bound along the entire past fiber is needed.

### A chord proof independent of almost-everywhere Hessians

Use AT266's B, M and `d₀`. Restrict `H(l)−|l|²/(2B)` to any closed
segment inside the tilt ball. If it exceeds its chord, its difference
from the chord has a positive interior maximum. There, with unit
segment direction n, the chord shifted up by this maximum gives

    H(l+tn) ≤ H(l)+ct+t²/(2B)

for both signs of small t. Every maximizing y gives the lower bound
`H(l)+t n·y`, so `c=n·y` even at a tie. Comparing with the affine
competitor from x and taking `t=B n·(x−y)` gives the touching graph

    F_l(x)−H(l)+(B/2)[n·(x−y)]².

Its curvature is at least `−3M+B d₀>0`. This contradicts the local
test, proving convexity on every segment. Thus no exceptional set
of second derivatives can spoil AT266's convexification.

Strong convexity gives the supporting inequality with quadratic
remainder `|l′−l|²/(2B)` for **each** maximizing y. Adding the
reverse inequality yields `|l′−l|≤B|y′−y|`. Over a closed interior
tilt ball the contact relation is compact by continuity of H on
that ball and compactness of the spacetime support in the cylinder.
Its spatial projection E maps onto the ball by this B-Lipschitz
inverse, giving the claimed volume bound by Hausdorff measure.
Ties do not require a measurable choice of y. In fact, writing
`m=l(x)−l(y)` for x,y in E gives the sharper error

    0 ≤ a(x)−F_{l(y)}(x)+H(l(y))
      ≤ m·(x−y)−|m|²/(2B) ≤ (B/2)|x−y|².

### Sparse fibers

For the penalized cap g centered at y, test with the gradient of
`(g−H+s)₊²/2`. Smooth the ramp first; its kink level is a graph
of spacetime measure zero, and second derivatives stay bounded.
Uniform margins exclude sides and top. On support `g≤H`; hence
`N≥(1−|∇ₓg|²)e` and `|S_sp:D²ₓg|≤Cμ` give the layer estimate
with constants independent of y. The exact deficit is

    H−g = t−a(x) + [a(x)−F_{l(y)}(x)+H] + δ|x−y|².

All terms are nonnegative on support. For `0≤t−a(x)≤s/2`, x in E,
every center in `E∩Ball(x,b₁√s)` contributes if `(B/2+δ)b₁²<1/2`.
On the right at most a ball of radius `√(s/δ)` contributes, and
only for `0≤t−a(x)≤s`. Empty fibers contribute nothing. The first
time is Borel by compact projection of its sublevels; use Borel
representatives and integrate in the original cylinder. Tonelli
then cancels `s^(3/2)` on both sides, leaving

    ∫_E d_s A_{s/2} dx ≤ C ∫_{0≤t−a(x)≤s} μ dx dt,
    A_r(x)=r⁻¹ ∫₀ʳ e(a(x)+u,x) du,

with `d_s` the inner ball fraction in E. The right side vanishes
since the graph is null. Since `0≤A_r≤P_c` and `d_s→1` a.e. on E,
the unweighted averages converge in L¹(E) too. Fatou along dyadic
scales suffices for liminf zero. Fubini removes any representative
dependence simultaneously for all intervals on almost every fiber.
Spatial differentiation of the individual estimate cannot simply
freeze a varying `A_r`. For example indicators of successive dyadic
subintervals of `[0,1)` listed level by level vanish in L¹ but hit
each point infinitely often. This illustrates only the L¹ inference,
not a current satisfying the layer bounds.

### Logarithmic refinement

In fixed units choose small `s₀≤1` and `s_j=s₀2^(−j)`. A point at
distance `0<u=t−a(x)≤s₀` occurs exactly `1+⌊log₂(s₀/u)⌋` times
on the right. Ignore the null graph. With `z=μ/P_c`, Young gives

    z log(s₀/u) ≤ 2z log(1+z) + 2√(s₀/u).

The last square root integrates to at most `2s₀` on every fiber,
including those starting at zero. Thus local L log L suffices for
summability, as does the time moment alone. Tonelli and eventual
`d_{s_j}≥1/2` a.e. on E give `∑ A_{s_j/2}<∞` there. Between
successive radii positivity bounds the average by twice the larger
radius's average. This proves the full limit without assuming a trace
or claiming the logarithmic condition necessary.
