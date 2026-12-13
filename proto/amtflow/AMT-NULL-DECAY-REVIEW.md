# Independent proof audit of AT180

## Analytic freeze

Audit [AT180](AMT-NULL-DECAY.md), draft blob
`0ee8111cf0595c509978406a921f7521e46500ef`, against the exact
[exceptional law](AMT-NULL-EXCEPTIONAL.md) in the
[canonical formulation](AMT-NULL-CLOCK.md). Recompute the quadratic
symbol and both projections. Require propagation and localized control
of the constraints, a derivative count for each Sobolev and product
estimate, exact multiplicities and sign in the correction, and closure
of continuation, scattering rate and moving-ball bound. Flag any
unproved step or extra hypothesis. Analytic only.

## Verdict: pass for the stated fixed-radius, small H²⁰ data

I find no gap in the frozen proof. The incoming quadratic vector is
nonzero. The correction removes it without requiring a constraint
estimate on the corrected field. Two details worth making explicit:
the high-order exterior estimate needs the weighted derivative bound
through **17**, and the constants in the bootstrap can be fixed before
choosing K.

### Direct symbol check

Put `h=c(j⁰−1)`, `g=∇φ`, `a=φ_time−1`, `c=1/√3`. The cold
relative energy is `(|h|²+|g|²+|D|²+|b|²)/2` to second order.
In the action `R/(1−W)` starts at field degree four, with clock
dependence only from degree six. Thus `D=E+O₃`; the smooth joint
inverse cannot introduce a quadratic field or mixed effort. From
`2P′=(3−2Y)^(−1/2)` the clock current and inverse give

    j⁰ = 1+3a+9a²−|g|²+O₃,       j_sp = −g−2ag+O₃,
    a = ch−h²+|g|²/3+O₃.

Here O₃ is smooth of total order at least three. Shift conservation
and compatibility give the two rows through quadratic order:

    h_t−c div g = (2/3) div(hg),
    g_t−c ∇h    = ∇(−h²+|g|²/3).

Hence `A_ω(h,g)=−c(ω·g,hω)`. For `l±=(1,∓ω)/√2`,
`P=l+ l+ᵀ`, the outgoing input gives

    b₀ = B_ω(l+,l+) = −(2/3)(1,ω) = −(2√2/3) l−.

Its outgoing, transverse and Maxwell projections vanish. With two
incoming inputs the result is `(2/3)(1,−ω)`, also orthogonal to its
own family. This verifies the sign convention independently of the
simple-wave argument. The reduced inverse on b₀ is division by `−2c`;
the remaining complementary eigenvalues after shifting are `−c`
and `±1−c`, uniformly separated from zero.

### Constraints, commutators and counts

The exact gradient row and the two curl rows preserve curl g and both
divergences. Joint rotations preserve the constraint kernel, as do
translations and scaling. For unit ξ the squared cold symbol norm is

    c²(|h|²+|ξ·g|²)+|ξ×D|²+|ξ×b|².

Adding `c²` times the squared missing rows `ξ×g, ξ·D, ξ·b`
controls every component. On χV those rows cost only cutoff derivatives.
In the scaling identity the term to absorb is at most
`3η t ‖χ∇V‖₂` before the elliptic constant; the cutoff commutators
after multiplication by t cost `O_η(E_m)`. Outside, the nonoutgoing
acoustic radial multipliers have magnitudes `ct+r` and r. There is
no such lower bound for outgoing light, which never enters B.

For `m=15,20` and word length `d≤m−1`, the source has total order
at most `d+1`, so every factor except the largest has order at most
ten. Smooth remainders can be written as smooth coefficients times
two U factors and one ∇U before commuting; the chain rule preserves
at least this many factors. Thus `t‖F‖₂≤C Kε E_m` under the
bootstrap, and `SV` fits in `E_m`. Both weighted derivative bounds
hold through `m−1`, including through 17 for `m=20`.

* Interior pointwise order d uses weighted gradients at d and d+1
  (one translation), hence `d+2≤m`. The Fourier Cauchy–Schwarz
  weight `1/(|ξ|²+|ξ|⁴)` is integrable in dimension three. Derivatives
  of the smaller cutoff cost at most `C/t` for `t≥1`.
* Exterior pointwise order d needs two angular derivatives and one
  radial derivative, hence `d+3≤m`. Joint rotations commute with P
  by equivariance; ordinary angular derivatives differ by constant
  component matrices. The radial derivative commutes with P. The
  squared sphere bound therefore gains `1/t` on the complementary
  acoustic part, giving `1/(r√t)` after taking roots. The largest
  uses are `10+3≤15` and `15+3≤20`.
* At top order the only order-21 factor is in the exact principal
  operator. The Hessian times that operator is symmetric; coefficient
  derivatives cost `C‖∇U‖∞` since the equation controls U_t.
  Remaining products split at orders 20 and 10 by total order 21.
  Summing squared symmetrized energies before Gronwall avoids any
  repeated equivalence loss. At time zero scaling reduces to spatial
  scaling on restricted smooth fields, so fixed support suffices.

### Correction and closure

For each ordered word, choose the positions acting on V; the complement
acts on W in inherited order. Complementation pairs the terms even for
noncommuting words. The extra source from `L₀ S=(S+1)L₀` cancels
the scaling derivative commutator; joint rotations differentiate the
equivariant contraction. Writing `v=l+ᵀV`, `w=l+ᵀW`, the ordered sum
of `b₀ v ∂r w` is the sum of `b₀ ∂r(vw)/2`, including the empty word.
Set `q=−b₀/(4c)`. In `L₀(χ_ext q vw)` the radial term after extracting
the two outgoing transports is exactly `χ_ext b₀ ∂r(vw)/2`.
Thus **subtract** this correction. The leftover cutoff complement
lies in the interior derivative region; P is constant along rays.

For `t≥1`, put `H=E₂₀`. Any factor through 15 costs `CH/t` pointwise.
Interior, tangential and exterior complementary acoustic derivatives
cost `CH/t` in L², giving `CH²/t²` in products. A complementary
acoustic first factor costs `CH/t^(3/2)` pointwise against an ordinary
L² derivative. Cutoff and angular coefficient errors cost `CH²/t²`;
the cutoff time derivative is supported at bounded r/t. Each outgoing
transport costs `C(H+H²)/t` in L² by the angular estimate and the
commuted equation (one pointwise factor, extra factors bounded by M).
All higher products cost `CH³/t²` by two pointwise factors and M
for any extras. These bounds require small M, not uniformly small H.

With `Kε` sufficiently small the top estimate gives
`H≤C_L ε(1+t)^(1/16)` with prefactor independent of K. The three
forcing powers are then `−11/8, −15/8, −29/16`; the correction itself
is `O_L(ε² t^(−7/8))` in L². Unitarity on the **full** space gives
uniform `E₁₅≤C_L(ε+ε²)` and tail `O_L(ε² t^(−3/8))`. Local smooth
existence through one for small data covers the initial interval.
Fix K above twice the resulting decay constant, then shrink ε to meet
all smallness and exponent conditions. The chart margin and spatial
Lipschitz bound permit continuation on every finite interval.

The free pullbacks of the original fields have the same limit and
belong to the closed constraint kernel. Bounded Hessian on the small
chart gives the moving-ball estimate by volume times `C‖U‖∞²`,
independently of center. The argument gives no uniform threshold as
support grows and makes no large-data prediction.
