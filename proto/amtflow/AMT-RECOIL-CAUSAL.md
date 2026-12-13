# Can a moving exterior rescue causal propagation at any finite coefficient?

## Freeze AT155

Combine [AT153](AMT-RECOIL-FRAMELESS.md) and
[AT149](AMT-RECOIL-FRONT.md) for any finite nonnegative
cold coefficient. Permit only locally bounded material
boosts, with no frame limit at zeros. Derive a quantitative
support slope in the laboratory chart and test a single
forward cone versus forward containment from each slice.
Check the possibility of a compact pulse that shrinks to
nothing and separate hidden exterior data. Analytic only.

## Result · a uniform directional cost, and a separate test for extinction

Even without continuity of the material axis at vacuum,
every finite cold coefficient admits an interval of test
speeds **above** baseline light. If the joint support of
D,A propagates forward from every intermediate slice at
most at unit speed, it must actually retreat in every
direction and disappear in finite time for a compact launch.
For supercritical response, disappearance itself is impossible
if the material velocity remains below the inverse critical
speed near the terminal set. The latter is a separate
hypothesis, not a consequence of a finite boost bound.

### 1. A common interval of normal directions

Keep the [AT153 assumptions](AMT-RECOIL-FRAMELESS.md#1-what-regularity-is-measured)
except for allowing any finite `h₀≥0`. The two divergence
estimates are unchanged. Below one the full local exclusion
already applies. For `h₀≥1` set

    b₀=√((h₀−1)/(h₀+1)),        β=−b₀².

On a compact slab with common bounded spatial support let
`V<1` bound the magnitude of the material three-velocity
near the support boundary. Define

    c=(1+b₀ V)/(V+b₀)>1,

interpreted as infinity for `V=b₀=0`. For a bath covector
`ξ=(−s,n)` with unit spatial n and `|s|≤v<c`, write
its material components `(τ,z)`. Then
`|z|²−b₀²τ²` has a uniform strictly positive lower bound.
For spacelike or null normals this follows by Lorentz
invariance of `|z|²−τ²` and compactness. For `1<|s|≤v`
one has `V<1/|s|` and

    |τ|≥(|s|−V)/√(1−V²),
    |z|/|τ| ≥ (1−V|s|)/(|s|−V) > b₀.

Indeed the minimum time component occurs for the largest
allowed parallel boost because `( |s|−u )/√(1−u²)`
decreases for `0≤u<1/|s|`. The second inequality uses
the invariant norm. All slopes considered refer to the
same initial apparatus; c is not a proposed material speed.

With `Q₀,M` as in AT153 split e parallel and perpendicular
to z, which is nonzero in the allowed band. As the
[independent review](AMT-RECOIL-CAUSAL-REVIEW.md#worst-boost-and-corrected-contraction)
found, the original square counted the parallel electric
entry twice. The corrected completion gives

    (Q₀+M)[ξ] = D(|z|²−b₀²τ²) + D²|z|²/[q(1+h₀)]
                   +(τ²−|z|²)|e_parallel|²+|z×b ± τ e_perp|².

When the parallel term is negative, it and the first term together
are at least `D[(1−a)(|z|²−τ²)+(1−b₀²)τ²]`,
`a=α³`. Thus the only normalized zero directions have
zero D and electric entry and magnetic vector parallel to
z. The [AT153 fixed reflection](AMT-RECOIL-FRAMELESS.md#2-a-fixed-multiplier-repairs-precisely-the-null-directions)
therefore works uniformly on this restricted compact set
of covectors: `Q_ε[ξ]≥c₁ w²` with `w=√D+|A|`. No
derivative of a material boost is taken. The upper norm
and divergence errors remain `O(w²)`.

### 2. Edge inequality and direction of time

Let `R_n(t)` be the support function of the section of the
closed spacetime support K as in [AT151](AMT-RECOIL-SWITCH.md#3-curved-cap-with-a-prescribed-velocity-range).
For any smooth g with `|g′|≤v<c` strictly above both
endpoint edges, suppose `n·x−g(t)` achieves a positive
maximum H on K. All maximizers are interior in time
and border a cold open set. Set `f=n·x−g(t)−H+δ`.
For small δ positive the occupied cap lies in the region
of the local estimates. Testing with `(f₊)^k` gives after
dividing by `k f^(k−2)` a lower bound

    w² [(k−1)c₁−C f (|g″|+|df|)]

including the first-order errors. The positive integral
for large k is impossible. The upper semicontinuity of
the closed-support edges allows endpoint cutoffs. Taking
smooth majorants of the two lines as in AT149 yields

    R_n(t) ≤ max { R_n(t₀)−v(t−t₀), R_n(t₁)−v(t₁−t) }.

Now assume forward containment from every intermediate
slice for this support, `R_n(t₁)≤R_n(t)+(t₁−t)` whenever
t is occupied, with empty future allowed. The second term
is strictly below the left side when `v>1`. Consequently
each occupied slice obeys the first bound for every n.
If the initial support is in a ball of radius R, the
support at t is in the concentric ball of radius
`R−v(t−t₀)` or is empty if this is negative. On a global
history with locally bounded boosts, any finite observation
slab admits some `v>1`; no uniform margin at infinite time
is needed for disappearance by `t₀+R`.

With only a **single** forward envelope `|x|≤R+t` the
same retreat follows on an unlimited future if a common
`v>1` is available by sending t₁ to infinity. With only
local margins the latter limit is not justified. A nonzero
hidden exterior state that can later create D,A independently
may prevent forward containment from each observed slice.

### 3. A sign check at terminal vacuum

Suppose `h₀>1` and a nonempty compact history ends in an
open cold future. Near its last occupied slice suppose in
addition `|v_material|≤V_end<b₀`. For the bath temporal
covector dt its material components satisfy
`|z|≤V_end |τ|`. Instead of a positive Maxwell addition
use a **negative** one:

    (Q₀−M)[dt]
       = D(−b₀²τ²+|z|²) + D²|z|²/[q(1+h₀)]
         + (Zη−M)[dt].

In rest components `Zη−M` has temporal entry `−|b|²`,
mixed vector `−m_M`, and spatial block
`−|e|² I+e⊗e+b⊗b`. The magnetic terms alone are
at most `−|b|²(τ²−|z|²)` but a mixed electric term
can compete with the small D margin. To avoid that
loss, note the exact identity

    (Zη−M)[dt] = −|b_bath|²

in the **bath** frame, since Z is invariant and the
Maxwell 00 entry is the bath field energy. The D² error
is absorbed by the strict margin near vacuum. Bounded
boosts and `|e|²≤aD` give `w²≤C(D+|b_bath|²)`, because
the invariant also gives `|b|²≤|b_bath|²+|e|²`.
Hence `(Q₀−M)[dt]≤−c₂ w²` near this terminal set.

The actual first-index current `Q₀−M+A^♯/(1+h₀)`
has divergence `O(w²)` by §1. Its 00 entry is unchanged
by the skew. On a sufficiently short interval ending in
the cold future all occupied points are near the terminal
set by compactness. Integrate the temporal equation over
space there. The negative of the integrated 00 entry is
nonnegative with absolute derivative bounded by a constant
times itself. It cannot reach zero at a finite end from
positive values, by backward Gronwall. This contradicts
the last occupied time.

In particular a resting exterior with a continuously
extending axis satisfies the terminal margin for every
strictly supercritical h₀. At criticality or without
that margin, retreat alone is not an extinction exclusion.
The estimates use a fixed inertial clock and the stated
source readings; they do not certify a baseline evolution
or exclude all possible nonsmooth completions. Analytic
deduction after `509856a`.
