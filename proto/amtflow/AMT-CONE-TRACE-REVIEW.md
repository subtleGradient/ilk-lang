# Independent review of the flat PP cone bound

**Analytic freeze.** Audit [AT2](AMT-CONE-TRACE.md), working blob
`60b044f3c7f39622335de1462f8582a4ea101e0a`. Try to break the slot
signs, finite-time doubling, infinite endpoint and physical inference
with arbitrary skew, trace spikes and unbounded boosts. Require exact
inequalities for the stated weak currents; no simulation or physical
admission. Keep AT2 notation, `P_c>0`, future unit timelike `u` and
`E>0`.

**Verdict: passes.** The finite-horizon estimate can dispense with
`q_min`. In fact a positive violation of the instantaneous budget
forces breakdown within an explicit time even if the frame is unbounded.

## Independent proof and finite horizon

With [first-index transport](AMT-CHANNELS.md#force-energy-and-moving-faces),
write `J⁰ⁱ=m_i+a_i`, `Jⁱ⁰=m_i−a_i`. Thus `M'=∫tr₃J=E+Θ`,
`I'=2∫x·(m−a)` and `I'+2M=4∫x·m`. At rest a pure skew
contribution gives opposite moments, a sign check against `I'=2M`.
The exact slack `ρ(ρ+τ/3)−|m|²=2ρe/3+pe` is nonnegative.
Cauchy–Schwarz therefore bounds the sum by `4√[I(E+Θ/3)]`,
including vacuum by continuity of the inequality. Compact support on
each finite slab permits smooth spatial cutoffs; the moment equations
give locally absolutely continuous representatives. Slice statements
use these traces or hold almost everywhere.

Use logarithmic time `ℓ=log(s/R)` and dots for its derivative. Set

    z = I/(Es²) ∈ [0,1],     θ = Θ/E ≥ 0,
    h = M/(Es) − (1+z)/2 = [F−C+X/(2s)]/(Es).

The slot sum and `M'=E+Θ` give

    ż ≤ 1−z − 2h − 2D,       ḣ ≥ θ + D,
    D = 1+z−2√[z(1+θ/3)]
      = (√z−√(1+θ/3))² − θ/3.

In particular `ḣ≥2θ/3`. Suppose `h>0` at some slice; it stays
positive. Put `w=h/(1+z)`. Since `√(1+y²)≤1+y` for `y=√(θ/3)`,
we also have `D≥−2√z y`. The square in `ḣ` is at least
`(1−√z)²`. Using the second bound for `ż` gives

    (1+z)ẇ = ḣ − wż
            ≥ 2y² + (1−√z)² + 2w²(1+z) − 4w√z y − w(1−z)
            ≥ 2(y−w√z)² + (1−√z−w)² + w².

Hence `ẇ≥w²/2`. Integrating `d(1/w)/dℓ≤−1/2` excludes a regular closed
slab ending at `S_T ≥ s exp(2/w(t))`. This needs no future bound
on θ. A global solution must have `h≤0` everywhere. Integrating
`ḣ≥2θ/3` to any later slice and using that sign immediately yields

    F(t) + X(t)/(2s) + (2s/3)∫ₜ^∞ Θ(r)/(R+r) dr ≤ C.

No endpoint interchange is needed. In fact `h→0` since `F≤C`
and `X≥0`. The retained square in `ḣ` can also be integrated
in the budget.

For `γ≤G`, `τ−(e+p)=2(p−e)≥0` gives `θ≥1/G²`.
More generally if at least a fraction `f>0` of the energy has
`γ≤G` throughout the slab, put `k=2f/(3G²)`. Then `ḣ≥k`.
For any `d>0`, by `ℓ=max(0,(d−h(0))/k)` either the slab has
ended or `h≥d`, hence `w≥d/2`. Necessarily

    log(S_T/R) < max(0,(d−h(0))/k) + 4/d.

For example take `d=2√k`. This excludes long finite slabs with
that share even as `q` approaches zero. Breakdown means failure of
at least one hypothesis, not a prediction of a singularity type.

## Checks against the original route

* **Doubling.** `M=Es+F−C` gives `2M≥B` on the proposed interval.
  Without doubling the trace increment is at most B, not `2B`.
  `EL/B≤128/1024²` gives `EL+B/3≤B/2`, so the proposed upper
  bound is `37 Es²` against `128 Es²`. At first doubling the ratio
  of lengths is at most `81/128`; both thresholds persist. A closed
  slab extending another `128L/47` would contain infinitely many
  doublings, impossible for integrable trace. A spike just before a
  finite endpoint need not double if the slab ends first.
* **Endpoint.** The kernel is negative for `R+r>2S_T/3`; dropping
  that part would be invalid. Doubling bounds `F(T)/S_T` globally,
  so the integrated inequality bounds the nonnegative weighted
  trace integral. For fixed `a<T`, `F(T)/S_T≤F(a)/S_T+
  ∫ₐᵀ Θ(r)/(R+r) dr`; take T large first. The negative part of
  `(X/s²)'` is bounded by `2|C|/s²+2Θ/(3s)`, integrable, so bounded
  `X/s²` converges. The retained square in AT2 has finite integral
  by the same bound and excludes any positive limit. The stated
  cutoff-dependent logarithmic estimate also follows directly from
  `F(T)≤3ET/q_min`.
* **Scope.** At rest `τ/ρ=3/q−1` diverges as `q↓0`; at fixed
  `q<1` it tends to zero as `γ→∞`. Thus neither a uniform upper
  trace bound nor a strictly positive trace fraction is automatic.
  The radial bound follows from `X≥(1−b²)s²∫_{|x|≤bs}ρ`.
  The bounded-γ energy is time integrable, which alone permits
  arbitrarily late narrow peaks. Neither estimate constructs a null
  solution or identifies metric-frame velocity with transport.
  The cone constrains support of the whole conserved deviation;
  it does not prove local causal flux, hyperbolicity or the physical
  light geometry. Connection exchange, additional storage or surface
  measures require a fresh argument. This conditional flat-current
  test leaves [relativistic admission](../../.tasks/task-shatter-relativity.md)
  open.
