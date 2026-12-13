# AT258 · independent audit of the broad basin test

## Freeze

Audit [AT258](AMT-NULL-TWO-LOCK-BASIN.md), draft blob
`27e4f552992a423b6ea4ba0480e9510658500ced`, against
[AT250](AMT-NULL-TWO-LOCK.md) and [AT257](AMT-NULL-TWO-LOCK-LIMIT.md)
at `27cce1c`. Analytic falsifier only. Require exact identities except
for explicitly bounded remainders. Reject the corresponding step if:

1. Compactness loses either constraint, variation gives a different
   frequency, or the barrier requires uniqueness or global minimality.
2. Direct differentiation changes the virial deadline, or the argument
   also predicts collapse for the stationary control or an expansion.
3. The constraints, diagonal charge or exact tangent-subtracted work
   obstruct matching. Compute the first correction beyond leading work.
4. Transfer needs stronger tracking than AT257 provides, constants
   uniform up to envelope breakdown, or an exchange of small parameters.

Distinguish exit from a fixed scaled bound from any claim about a
fixed parent amplitude, singularity, or physical formation.

## Verdict · pass for uniform broad exit, with a radial qualification

The matched slice works. The contradiction uses only a finite band
at one regular slow time. It identifies no parent singularity or
instability at fixed ε. The draft's possible electromagnetic exit
needs qualification for the actual radial preparation (below).

### 1. Optimizer and barrier

For `u↦c u(dX)` the factors on `(M,K,Q)` are
`(c²/d³,c²/d,c⁴/d³)`. Thus fixing both positive quadratic norms
after rearrangement is legitimate. Outside radius R the decreasing
sequence has fourth-power integral at most `3M²/(4πR³)`. Local
compactness therefore preserves the entire positive limiting Q.
Either quadratic norm dropping in the weak limit would strictly
increase the quotient beyond its supremum. Rearrangement and taking
moduli bound complex competitors too.

The log variation multiplied by K gives
`ΔW−(K/M)W+5K W³/(3Q)=0`. At `K/Q=3/4` this gives precisely
`λ=K/(6M)` and the standing solution `exp(iλS) W`.
Since `W³∈L²`, elliptic inversion gives H², then all higher orders
by the algebra property. Positivity follows from the positive kernel
of `−Δ+6λ` inverted on `5W³/4`. The [exterior comparison](AMT-NULL-TWO-LOCK-MODULATION.md#2-a-real-growing-mode-not-just-an-energy-comparison)
then gives finite variance. At fixed `M₀,K₀` the quotient implies
`Q≤Q₀`, hence `E≥K₀/6`; at fixed mass alone E is unbounded below.

### 2. Sign, deadline and controls

With `α=1/6, β=5/24`, the slow equation is `i a_S=δE/δā`;
pairing with `a_S` and `ia` gives energy and mass conservation.
For a smooth truncated weight w, integration by parts gives

    I_w′ = 2α Im ∫ ā ∇w·∇a,
    I_w″ = 4α² ∫ Hess w(∇ā,∇a) − α² ∫ Δ²w |a|²
           − αβ ∫ Δw |a|⁴.

Take `w=R² f(X/R)` with f equal to radius squared near zero,
smoothly flattened to a positive constant outside, `|∇f|²≤C f`.
The first row bounds growth of `√I_w` uniformly on each compact
regular interval. Fatou gives finite variance; bounded Hessians and
`Δ²w=O(R⁻²)` justify the second row limit in integrated form.
It yields `I″=2∫|∇a|²/9−5∫|a|⁴/24`.

The gap is `D=K₀(s−1)²(2s+1)/6`. Below barrier energy the sign
of `K−K₀` cannot change. Compression therefore gives
`I″=2E_s−K/3≤−2D`, with zero initial slope and `I(0)=I_W/s²`.
Nonzero L² mass precludes zero variance. The H⁴ Duhamel contraction
has lifespan bounded below on bounded balls, so arbitrarily large
norms occur before `√(I(0)/D)`. At unity D vanishes; for expansion
K stays below threshold and initial curvature is
`2K₀ s²(1−s)/3>0`. Neither control gives this deadline.

### 3. Exact work and constraints

Set `y=ε W_s`, `δ±=y²/2±by`. Flat **clock** gradients make the
wedge zero even with spatially varying rates. With zero field and
z, the constrained fluxes vanish, and `δ+ + δ−=y²` integrates to
`M₀/ε` in mass units. Only the sum cancels the lock sources.

From [AT250 §3](AMT-NULL-TWO-LOCK.md#3-exact-uniform-dynamics-and-first-frequency-shift),
`H(1+δ)−H(1)−δ=δ²/6−δ³/9+7δ⁴/108+O(δ⁵)`. The pair is even in y.
Writing `P=∫W⁴`, the scaled work is

    ε𝓔 = b² M₀/3 + ε² s³ P (1/12−b²/3+7b⁴/54) + O(ε⁴).

The pair remainder and its b derivative are bounded by `C|y|⁶`
by smoothness and parity; integration after scaling costs `ε⁻²`.
Changing variables to `sX` also gives smooth dependence on s.
At b near one the derivative tends to `2b M₀/3`, bounded away
from zero. Thus the exact implicit root has

    b = 1 + 13 ε² (s³−1) P/(72 M₀) + O(ε⁴).

In particular setting b identically one would miss the match.
The initial AT257 entries are `J=bW_s`, mean `W_s²/2`, all others
zero. Dilation continuity and the H⁶ algebra give scaled closeness.

### 4. Transfer and scope

Fix s above one and a finite ceiling B. Choose a regular `S₁`
before the deadline with envelope H⁴ norm above `3B+1`. Smoothness
persists there: higher Sobolev norms obey the cubic product estimate
with coefficient `C_k ‖a‖∞²`, integrable on this compact interval.
AT257 gives L² error at most `C ε` including initial error
`|b−1|√M₀`. Choose L retaining H⁴ norm above `3B+1/2` before
choosing ε. For `ε<1/[2C(1+L²)²]` within the tracking regime,
the projected parent amplitude exceeds `3B` in H⁴, whereas its
full H⁶ norm is at most `3B/2` by the sum bound. No control at
envelope breakdown is needed. The bath deadline `S_c/(mε²)`
diverges as ε decreases; even `S_c` diverges as s approaches one.

For this rearranged W, rotational invariance and smooth uniqueness
preserve spherical symmetry. By the [gauge constraints](AMT-NULL-TWO-CONE.md),
both D and `b_G` are divergence-free radial vectors, hence each is
`c(S) X/|X|³` away from zero and vanishes by regularity there.
Independent electromagnetic radiation cannot break that part of
the ceiling for these data. A reconstructed longitudinal electric
field need not vanish. This qualification does not affect the
contradiction or select how the remaining bounds fail.
