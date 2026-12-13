# CS1 independent review: can a localized threshold state escape by spreading?

## Analytic freeze · 2026-12-12

Review [CS1](AST-CUBIC-SPECIES.md) at `24427d0`. Work only on the
exact isolated complex scalar branch of [C3](AST-CUBIC.md) in flat
η, bath rest slice, `c=1`, space R³, strict mass gap. No campaigns or
[physical admission](../../.tasks/task-shatter-relativity.md).

Challenge attainment with vanishing, split mass and critical
concentration. Test strict frequency ordering at corners without
uniqueness. Check finite-distance curvature using actual half-space
charge, including overlap, reflection and velocity projection.
Predict that free spreading defeats global compactness but **not**
orbital stability of the threshold minimizing set. Reject that proof
if near-minimizers can occupy arbitrarily small fixed positive
distances from the set in the limit, or if the trapped tube has no
uniform local restart. Allow nearby charges of either side of onset.

## Verdict after `6012491` · pass, with a local stability theorem

The threshold has two ways to approach the same infimum. Only one
is accessible from sufficiently close to the localized minimizing
set under conservative scalar evolution. The distinction is visible
in the gradient norm alone.

### 1. A barrier and the complete threshold alternative

Write `h=u_t`, `Q=Im∫ūh`, `A=‖∇u‖₂²`, `N=‖u‖₂²`, `b=q_*`,
`X=H¹×L²`. Let G contain **all** minimizing data at b, including
translations and phases. The [Q3 estimate](AST-CHARGE-COST.md#1-a-charge-gap-from-the-free-radiation-comparison)
can be used on **both** sides of the free line. Indeed

    E−MQ = ‖h−iMu‖₂²/2 + A/2 − g‖u‖₄⁴/4 + λ‖u‖₆⁶/6
         ≥ ‖h−iMu‖₂²/2 + (A/2)(1−g S³ √(NA)/2) + λ‖u‖₆⁶/6.

Fix any `B>Mb`. For `E≤B` put `L=2B/μ²≥N`, `a=1/(g²S⁶L)`.
At `A≤a` the gradient contribution on the right is at least `A/4`.
Hence `A=a` costs at least `a/4` above the free line, and nonzero
data on or below the line have `A>4a` by the positive sextic term.

CS1's onset exists: the infimum of the scaled trial curves is
concave, `I/q` is nonincreasing, Q3 excludes binding near zero and
the large-ball upper bound gives binding eventually. Attainment
below b would force immediate strict decrease of `I/q` by dilation.
For `q_j↓b` strictly above b the [strict binding theorem](AST-CHARGE-REVIEW.md#L76)
supplies minimizers. They have `E_j→Mb`, `Q_j→b` and ultimately
`A_j>4a`. Thus attainment follows from the following stronger statement.

**For any sequence with `E_j→Mb`, `Q_j→b`, pass to a subsequence
with convergent A.** There are just two cases:

* If `A_j→0`, the inequality forces `h_j−iMu_j→0` in L² and
  `N_j→b/M`. Sobolev gives vanishing local L² uniformly in the
  center on every fixed ball. These sequences exist: dilate a smooth
  compact f of `N(f)=b/M` to `R^(−3/2)f(x/R)` and take `h=iMu`.
  Their distance from G has liminf at least `2√a` in the usual X norm.
* If `lim A_j>0`, the identity forces a positive lower bound on
  `‖u_j‖₄⁴`. Coercivity bounds X and `Q_j²≤N_j‖h_j‖₂²` keeps N
  away from zero. Orthogonal projection in the real L² inner product
  gives `E_j=J_b(u_j)+‖h_j−iQ_j u_j/N_j‖₂²/2+o(1)`, hence the
  residual vanishes and `J_b→Mb`. Use the [cube extraction and power
  splitting](AST-CHARGE-REVIEW.md#L98) on the complex fields to get
  a translated nonzero weak limit F, `N_j→n`. For `N(F)<n` the
  splitting assigns `p=bN(F)/n` to F. Since `J_p(F)≥Mp` and the
  remainder costs at least `M(b−p)` in the limit, F must attain
  `I(p)` below onset, impossible. With all N recovered, the remainder
  costs at least half its gradient norm squared by `2V≥μ²|u|²`.
  Minimality forces this cost to zero, ruling out a critical bubble.
  Projection now gives strong convergence in X modulo translations
  to a member of G.

In particular G is nonempty and compact modulo translations. A sequence
may alternate between the cases; there is no global distance-to-G
bound tending to zero from the two invariant errors alone.

### 2. Orbital stability at b

For each `ε>0` there is `δ>0` such that `dist_X(data,G)<δ` gives
a global scalar solution with `sup_t dist_X((u,h)(t),G)<ε`.
Indeed initial distances tending to zero imply `E→Mb`, `Q→b`
uniformly by boundedness of G and continuity of the polynomial
functionals on bounded sets. Initially `A>a` for sufficiently close
data. Conservation keeps `E≤B`, `E−MQ<a/4`; continuity in X forbids
crossing `A=a` in either time direction. Any sequence of escape times
within the lifespans would therefore fall in the compact case above,
contradicting a fixed positive escape distance.

For global continuation first trap in a smaller tube where the
[critical local restart argument](AST-CHARGE-REVIEW.md#L137) applies:
compactness modulo translations gives uniformly small free wave
`L⁵_t L¹⁰_x` norm on short intervals by a finite cover; Strichartz
controls the added tube error, the quintic costs the fifth power of
that norm and the lower powers cost `O(T)` on bounded X balls.
This gives a common positive restart time, not continuation from an
energy bound alone. No fixed-charge restriction on perturbations was
used. In particular, nearby data with `Q<b` need not disperse just
because that charge has no global minimizer. This proves neither
stability of each individual orbit without isolation nor attraction,
nor stability under material exchange.

### 3. Corners and proper frequency

At an attained q, volume variation at fixed q gives
`A/6+∫V=q²/(2N)`, hence `I=qω+A/3`. Along charge-scaled volume
the trial has derivative ω and second derivative `−A/(9q²)` at q,
strictly concave everywhere. Its tangent strictly majorizes I away
from contact. Applying this at both ends gives CS1's strict secant
sandwich for **every** choice of minimizers at distinct charges.
It gives no ordering among profiles at the same charge.

More precisely `I′₊(b)=min_G ω < M=I′₋(b)`. The upper bound follows
from all touching tangents (`A>4a` gives a uniform gap). Conversely
take minimizers at `q_j↓b` as above; compactness yields a subsequential
frequency limit in G, and the secants from b dominate those frequencies.
The same argument at a binding charge gives the minimum frequency on
the right and maximum on the left, using strict-binding compactness
after charge correction. At infinity `μ≤ω<I/q→μ`. The frequency
gap at b is compatible with zero binding energy.

### 4. Finite separation: curvature in measured charge

Take a centered radial minimizer as allowed by rearrangement (or
reflect the left copy of a general profile). This makes the symmetry
exact. Write `U=F_++F_-` for CS1's real scaled translates, `N₀=N(F)`.
Then `N(U)=2N₀+2∫F_+F_-`; the projected kinetic term is
`(2q)²/(2N(U))`. It is essential to include its derivatives. The
velocity is imaginary, so spatial momentum vanishes pointwise.

For fixed F, `ω<M` gives exponential decay by exterior comparison
in the elliptic equation, and interior elliptic estimates on unit
balls give the same with a reduced exponent through three derivatives.
Thus on `|z|≤1/2`, up to two z derivatives of each field and its
gradient are bounded by `C exp(−κ r_±)` with distance to its own
center `r_±` (absorb dilation polynomials). In mixed products use
`r_++r_-≥D`, retaining half the exponential for integration. Wrong
half-space tails have `r_±≥D/2`. Consequently for some `c>0`,
with errors in C², the projected energy and right charge satisfy

    E_D(z) = 2I(q) + A(F)/2 [(1+z)^(1/3)+(1−z)^(1/3)−2] + O(e^(−cD)),
    P_D(z) = 2q ∫_{x₁>0} U² / N(U) = q(1+z) + O(e^(−cD)).

Reflection fixes `P_D(0)=q`, `E_D′(0)=0` exactly. Hence for all
sufficiently large finite D the local charge coordinate is invertible,
and at equal sharing

    d²E_D/dP_D² = E_D″(0)/P_D′(0)² = −2A(F)/(9q²) + O(e^(−cD)) < 0.

This holds even at onset where the smaller trial cannot minimize.
It compares different initial states at fixed total charge, not a
trajectory transporting charge. In fact the real initial field has
zero spatial internal current. Neither the negative curvature nor the
single-core stability theorem decides the subsequent two-core motion.
