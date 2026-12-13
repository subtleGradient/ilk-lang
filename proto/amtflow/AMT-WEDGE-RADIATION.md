# Is single-pair failure inevitable for compact free radiation?

## Freeze AT69

Remove the special moment and force profiles from [AT68](AMT-DIRECTION-HELICITY.md).
Test any smooth compact Cauchy data for a nonzero free Maxwell
leading coefficient, including vanishing low moments. Use separated
copies outside all slower material cones through observation.
Determine the needed symmetry, differentiability and superposition
hypotheses, including a control with just proper rotations.
No campaigns.

## Result · any nonzero compact Maxwell wave supplies the obstruction

Either the wave already has nonzero magnetic helicity on a late
slice, or two properly rotated copies can produce it before
any slower material fronts meet. No parity symmetry, low-order
source moment or particular mechanism of emission is needed.
The cost of enforcing a regular single pair in this setting is
therefore a restriction on admissible leading waves or on how
independent preparations combine.

### 1. Statement on the free coefficient problem

Take smooth compact solenoidal data E,b on a bath slice at t zero,
not both zero, with `b_t=curl E`, `E_t=−curl b`. Use both signs
reversed instead by negating E. Fix any `0≤v<1` and any finite
R containing the initial support. For all sufficiently large t,
there exist a proper rotation Q and translation z with

    |z|>2(R+vt)

such that the magnetic helicity cross term of this wave and
the transformed copy at time t is nonzero. Either sign of the
cross term can be obtained. If the one-copy helicity is zero,
the two-copy helicity has that sign. Otherwise at least one
choice gives nonzero total helicity as well. The copies here
are simultaneous, not independently retimed inside the collision.

### 2. A nonzero outgoing exponential moment always exists

Write `B(t,k)=∫ exp(k·x) b(t,x) dx` for real k. For `k=σ n`,
unit n and positive σ, `B_tt=σ²B`, `n·B=0`. There must be a
choice with growing coefficient `P=(B(0,k)+B_t(0,k)/σ)/2`
nonzero. Indeed if all vanished then on any line `k=s n`

    B_t(0,s n)=−|s| B(0,s n).

Both moments are entire in s by compact support. The positive
half-line identity continues with multiplier `−s` onto the
negative half-line, contradicting the stated equality there
unless both moments vanish identically. Applying this on all
lines and restricting to imaginary s gives zero b and zero
curl E by Fourier uniqueness. With zero divergence this forces
E zero too. This argument includes data with arbitrarily many
low moments zero.

### 3. Translate a proper rotation

Take a smooth compact vector potential A for the initial b.
It exists since a closed compact two-form on three-space is
compactly exact: equivalently, take an ordinary smooth potential,
write it as a gradient outside a ball by simple connectivity
there, and subtract the gradient of a cutoff of that scalar.
Set `A(t)=A(0)+∫₀ᵗ E(s) ds`. Then `curl A=b`, with compact
support for every finite t and `‖A(t)‖₂=O(1+t)` by conserved
Maxwell energy. No transverse gauge choice for A is needed.

Let `W(t)=∫ exp(σ n·x) A(t,x) dx`. Since `B=−σ n×W`,
`W_perp=n×B/σ`. Fix n,σ from §2. For a proper Q sending n
to −n define

    C_t(z)=∫ A(t,x)·Q b(t,Qᵀ(x−z)) dx.

The second magnetic field has potential `Q A(t,Qᵀ(x−z))`.
Curl self-adjointness makes the total helicity twice the
one-copy value plus `2 C_t(z)`. The weighted translation
identity now gives

    ∫ exp(σ n·z) C_t(z) dz = (n×B)·Q B / σ.

Choose Q a half-turn around the unit bisector of P and
`±n×P`. It sends P to `±n×P` and n to −n. The right side
is then `±exp(2σt)|P|²/σ+O(1)` as t grows. The integral on
`|z|≤2(R+vt)` has absolute value at most
`C(1+t)⁴ exp(2σ(R+vt))` by Cauchy–Schwarz and the ball volume.
For each fixed v below one this is strictly lower order. The
positive weight proves the claimed signs outside the ball.
This tests a finite shell of translations since compact field
support also makes the correlation zero at sufficiently large
separation. At v one the argument fails as it must: magnetic
supports can then be entirely disjoint with separated supporting
balls and no cross helicity.

### 4. What transfers to a nonlinear medium

Sufficient hypotheses are:

* A realizable preparation gives a nonzero compact free Maxwell
  coefficient at first nonvanishing magnetic/electric order j
  on a common inertial slice, free thereafter in that order.
* Translations and proper rotations of that preparation are
  permitted. For two disjoint starts the leading field is the
  sum through the chosen time. For instance, the coefficient
  source can be local in lower-order material histories with
  speed ≤v and vanish after each separate preparation. Enlarge
  R to cover the preparation interval. Disjoint slower cones
  then remove all mixed source terms. At leading order the
  fields themselves must not already interact nonlinearly.
* At fixed chosen time the actual magnetic field and a potential
  have L² expansions with leading power `εʲ` and remainder
  `o(|ε|ʲ)`. Sufficient alternatives for the potential bound
  include induction from zero with an integrable-in-time electric
  remainder, or compact support in a common fixed ball and a
  bounded inverse curl there. For the latter the Coulomb kernel
  has magnitude at most `const/|x|²`, integrable over the ball
  of pairwise differences; Young's inequality bounds its local
  L² norm. The helicity integral uses only that ball.

Fix the finite time and translation first. The resulting helicity
is the nonzero coefficient times `ε^(2j)+o(|ε|^(2j))` in the
sense of a leading term plus smaller error. A constant nonzero
conversion of the magnetic slot preserves the obstruction. On a
simultaneous rest slice, or for a stipulated bath curl, the
[single-pair identity](AMT-TOPOLOGY.md#two-global-constraints-the-tensor-does-not-have)
forbids it. More generally the same leading test applies if the
actual **curl of the physical velocity** has that expansion.
Projection onto a rotating material frame does not by itself
imply this last condition.

The [AT68 preparations](AMT-DIRECTION-HELICITY.md) meet the
coefficient assumptions with j four and the supported version
provides the stationary slice. Thus even requiring the mechanical
signals to remain separated up to observation cannot fix that
example. The theorem is about a spatial helicity on the specified
slice, not its invariance under changing the physical observer.
It allows a genuinely constrained theory with restricted starts,
different leading interaction, no free compact emission, or
different potential structure. It does not say a helicity-bearing
wave is a persistent particle. Analytic deduction after `4f67f06`.
