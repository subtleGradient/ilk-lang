# Independent audit of the AT148 hyperelastic threshold

## Freeze

Reconstruct the [AT148 test](AMT-RECOIL-CRITICAL.md) from the
[AT5 entries](AMT-HYPER-PULSE.md) and [AT4 conventions](AMT-RECOIL-PULSE.md).
At zero temporal load coefficient, try to saturate the mixed term
with unbounded magnetic-to-load ratio. Check the trace expenditure,
both endpoint joins and simultaneous choice of curvature and time
power. Above threshold verify the radial continuation, positivity,
both signed divergence rows, conserved integral and actual support
against baseline light. Reject a control requiring extra source
constraints to be dropped unless identified as reduced only.
Exact analytic review; no physical admission or simulation.

## Verdict · pass for the reduced balances

Reviewed blob `eba777a` against freeze `abbb7d5`. The immediate
exclusion includes `h=1`. For `h>1` the example passes the two
balance rows and fails causal support. It does not classify all
solutions above threshold.

### Critical estimate

Normalize by `1+h`, then add the [free Maxwell identity](AMT-RECOIL-SLAB-REVIEW.md).
Since `W−Z=|e|²` and `W+Z=|b|²`, only the time slot changes
from AT147: `H=βD+|e|²`, `β=(1−h)/(1+h)`. For `0≤β≤1`,
`0≤H≤(1+a)D`, `a=α³<1`. Take `e,b,n` mutually orthogonal
and nonzero at `β=0`: `m_n²=H B` exactly, with `B=|b_⊥|²`.
Even `m_n²/(H P_n)=B/(D+B)` approaches one. A fixed fractional
reserve from directional pressure alone would fail.

Write `q=kr²`, `λ_q=q/(1+q)`. After stripping the exponential,
the magnetic part of the spatial contraction is exactly
`kf(q B+2|b|²)`. Reserve `kf|b|²`; the remainder covers
`kf(1+q)B`. In the open time interval the worst mixed sign gives

    kf(1+q)B − 2kr|f′|√(HB) + λ_q H f′²/f
      = [√(kf(1+q)B) − |f′|√(λ_q H/f)]².

This also handles zero H or B. The nonmagnetic spatial part is
at least `kf[(1−a)q+3−a]D`. In particular the reserve still
detects a purely radial magnetic field even at zero load.

With `λ=λ_{kL²}`, log differentiation gives
`(f″−λ f′²/f)/f = pω²[((1−λ)p−1)cot²θ−1]`.
For `kL²≥3`, `p=ceil(1+kL²)` makes the cotangent coefficient
nonnegative and `p≤2kL²`. Thus it suffices also to take

    k > 2L²ω²(1+a) / [l²(1−a)].

Both joins have `f″, f′²/f = O(distance^(p−2))` from within;
zero extension is C² and leaves no boundary term. The cutoff is
constant near the common support. For each fixed interval one
finite k therefore forces `D=b=0` by zero double divergence,
then `e=0` by slip. No limit of the shrinking time weight or
conservation of the integral of D at criticality is needed.

### Above threshold

For zero first skew, `H₀=(1−h)D`, `P₀=(1+h)D` give the wave
speed stated in AT148. In three space dimensions `rD` solves the
line wave equation with odd initial displacement G and zero rate.
Before `c_*t=r₁` the negative argument samples only the empty
core. Both translates vanish for `r<r₁−c_*t`, so division by r
extends smoothly there; elsewhere both contributions are nonnegative.

Set `J=∫₀ᵗ P₀ ds`. The raised skew has `A₂ⁱ⁰=∂i J`, so its
spatial balance is `−∇J_t+∇P₀=0`. The temporal residual
`H₀,t+ΔJ` starts at zero and has zero derivative by the wave
equation. Compactness of J on shorter slabs then conserves
`∫H₀`, which is negative. Although the electric gradient has
zero curl, `ΔJ=(1+h)t ΔF+O(t³)` cannot vanish identically for
a nonzero compact bump. Separate electric transversality at this
order would reject the example.

At any positive tested time choose
`0<ε<min((c_*−1)t,r₂−r₁)`. At `r=r₂+c_*t−ε` the outgoing
term samples the positive interior while `r>r₂+t`. This event
is spacelike separated from every point of the actual initial
support, including under joint boosts of bath and launch slice.
Enlarging the nominal ball cannot repair that violation. This
is a negative control for the [signal requirement](../../.tasks/task-shatter-relativity.md),
not a PP realization or evidence of physical propagation.
