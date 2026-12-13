# Independent check of the instantaneous late-pulse test

## Freeze ATR43 · 2026-12-13

Audit [AT43](AMT-ENTROPY-PULSE.md) (freeze `a0b7829`, draft blob
`bb9e3b2`) analytically on three-dimensional flat bath slices.
Reconstruct both momentum signs and the flux hypothesis. Check the
sphere prefactor, fixed-position derivative, polarization and extension
to arbitrary finite energy. Challenge the pressure cancellation with
unequal slopes and no first moment. Require an actual smooth finite-energy
control at the exceptional speed and slope. Distinguish a solution of
the limiting identities from a realizable late translate. Apply the
[source distinctions](RELATIVITY.md) and [admission gate](../../.tasks/task-shatter-relativity.md).
No campaign or moving-law admission.

## Verdict · conditional pass against freeze `edca796`

The obstruction holds for every positive speed other than one, and
at one for every nonzero speed derivative. The exceptional packet
passes the limiting identities. It need not occur as a late limit.

### Which momentum?

At `n=1` use AT43's normalized fields. Direct differentiation gives

    F = −D×H/v,
    F_t = curl H×H + curl D×D
        = div(H⊗H+D⊗D) − grad W = −div R,
    W_t = v div(D×H).

Both divergence constraints matter. The last equation permits flux
`−v D×H=v²F` but cannot exclude a divergence-free addition J. With
symmetric total stress-energy in light units, the momentum density is
that full flux. The [AT41 stress](AMT-ENTROPY-SKEW.md#1-necessary-identities-and-scope)
is `R+(1/2+G)I`, differentiating W at fixed **original** d,b. Hence

    div[(1−v²)R+G I] = −J_t.

AT43 sets J zero. Symmetry alone would leave this test open. G here
is instantaneous, not the late mean. In a distributional balance the
spatial pairing after subtraction is continuous in time by strong L²
continuity of free evolution, so the identity holds on each slice.

### Outgoing shell

For smooth compact data the velocity propagator is t times the
spherical mean of radius `vt`, giving area weight `1/(4πv²t)`.
At `x=(vt+s)l`, the near cap has height
`s+|y_⊥|²/(2vt)+O(t⁻³)` and area ratio `1+O(t⁻²)`. On the bounded
integration disk both are smooth in `1/t` down to zero, uniformly
in local angular charts. This justifies differentiating the expansion:
at fixed x the derivative is `∂t|s,l − v∂s`, not a derivative along
the outgoing ray. Let A,B be s derivatives of the plane integrals
of initial D,H. Both are transverse by the divergence theorem on a
half-space. To error `O(t⁻²)` the fields are

    4πvt D ≈ −A−l×B,     4πvt H ≈ −B+l×A

where the errors **after scaling** are `O(t⁻¹)`. Thus `H+l×D` and
both normal components are `O(t⁻²)` before scaling. Sphere support
gives shell volume `O(t²)`, so integrated squared normals are
`O(t⁻²)` and integrated absolute squared-length difference `O(t⁻¹)`.

For transverse smooth annular Fourier data h the potential with
transform `i k×h/|k|²` is Schwartz. Cutting it off at radius L costs
the curl tail plus at most `C/L` times its L² norm. Annular truncation
and transverse projection thus give the claimed compact solenoidal
approximation. Unitarity bounds each quadratic integral error by a
constant times the L² data error times the sum of data norms, even
with moving indicators or absolute values. Only convergence transfers.

### Pressure and exceptional data

Take `ρ=|x|/t` and choose `f=(v/ρ)³` near v, smoothly cut off in a
compact subinterval of positive radii in ρ. Then `x f` has bounded
gradient and **exactly zero divergence throughout the inner shell**.
Outside that neighborhood all stress pairings vanish in the limit
by concentration and `|G|+|R|≤C W`. Inside, R pairs to
`f[−2W+3((l·D)²+(l·H)²)]`. This recovers `−2(1−v²)ℰ=0` without
a moment bound or slope restriction. At one, integrability kills the
spatial constant G. With `α=a′/a, β=c′/c`,

    G = (α+β)W/2 + (α−β)(|D|²−|H|²)/4.

The second term tends to zero in L¹, leaving `(v′/v)ℰ=0`.

For `v=1, α=−β`, take `D₀=χ(x²+y²,z)(−y,x,0)` with smooth nonzero
bump supported away from the axis, `H₀=0`. This is divergence free.
The cosine propagator preserves the azimuthal form by rotations and
odd reflection parity across meridian planes; curling its sine
propagation gives meridional H. Smoothness handles the axis. Hence
`D·H=0` for all times, and the stated orthogonal rotation commutes
with the curl system and gives equal lengths. G vanishes even for
nonzero opposite slopes. Scaling down permits a strict weak load.

### Quantifiers

Use [AT42 compactness](AMT-ENTROPY-AVERAGE-REVIEW.md#two-distinct-limits)
including uniform regularity and passage of both rest balances. A
fixed amplitude lower bound at arbitrary escaping late events survives
local uniform convergence at the translated origin. Only **then** take
the shell limit in that entire solution. Outside the exception this
contradicts positive energy, yielding uniform amplitude decay without
a track restriction, not global energy decay. The compact control
itself disperses; it supplies no recurrent arrivals. All speeds refer
to the η bath and the slope to proper entropy density. No PP load
identification, moving completion or physical signal cone follows.
