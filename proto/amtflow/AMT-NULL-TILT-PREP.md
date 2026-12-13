# Can clock motion create the unstable background from rate data?

## Freeze AT191

Replace [AT190's initial tilt](AMT-NULL-TILT-PACKET.md)
by a compact χ rate disturbance on coincident clock slices
and a later smooth localized source on σ only. No imposed
gauge field, tilted initial gradient or prescribed carrier
frequency. Derive a finite exact tilt patch, the launch
projection, work and signal budgets, global compact
lifespan through departure and scaling with drive size.
Separate staged control from autonomous one-shot onset.
Analytic only.

## Result · two compact mechanical disturbances suffice

All three clocks can start with zero spatial gradient
and zero skew. A broad initial rate disturbance of χ
creates the unstable patch **by unforced propagation**.
A later smooth pulse in the σ equation seeds it. The
gauge field is never driven directly. For a shrinking
second seed the same small load threshold is reached as
in [AT190](AMT-NULL-TILT-PACKET.md). The first disturbance
must occupy a growing volume in this construction.

### 1. A flat interior patch from two different clock rates

Begin on a unit auxiliary scale with the clocks equal
at the initial time, `φ_t=σ_t=1`, no field, and
`χ_t=s₀(x)` on a radius-20 ball. Use x for the
coordinate along n. Choose smooth positive s₀ equal
to `s_L` for `x≤−1` and `s_R` for `x≥1` with a
smooth transition. Cut off the **rate deviation** smoothly
outside the ball. With φ and σ equal, the two-form
stays zero and χ evolves by its own exceptional clock
equation. No external force acts in this stage.

Use [AT179's H and rapidity](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics).
For desired small fixed signed g set

    s_*=√(1−g²),       θ_*=−atanh g,
    H(s_L)=H(s_*)+θ_*,     H(s_R)=H(s_*)−θ_*.

The inverse is regular near one. Initially θ is zero,
so the right-moving invariant on the left is `H(s_L)`
and the left-moving invariant on the right is `−H(s_R)`.
Both rates are within `O(|g|)` of rest. On the fixed
interval `[0,9]` sufficiently small g ensures smooth
existence and strict domain margins for the compact
data by continuous dependence about rest. The interior
detector agrees with the plane solution by the unit
outer domain. Make g small enough that the two planar
speed magnitudes exceed `1/(2√3)` with opposite signs.
At time eight throughout the unit ball their backward
characteristics then reach `x<−1` and `x>1` respectively
since `8/(2√3)>2`. The two constant invariant values
give exactly

    χ_t=s_* cosh θ_*=1,      ∇χ=−s_* sinh θ_* n=g n.

There is no imposed turning rule. This is a prepared
counterstreaming clock-rate test; it does not assume
that a single generic noise realization makes a flat
patch. For the first stage functional form, extend the
compact clock solution by the dilation
`χ_L(t,x_vec)=L χ(t/L,x_vec/L)`. The scalar equation
is divergence of a function of gradients and so respects
this dilation exactly. The other clocks stay at rest.
At time `8L` a radius-L ball has the desired uniform
derivatives, and the unseeded history is smooth through
`9L`. There is no scaling of κ or of subsequent gauge
dynamics.

### 2. A regular force, not a reset of a time derivative

Use elapsed time τ from `8L`. During `0<τ<1` add
`3δ w(τ) f(x_vec)` to the right side of the σ shift
equation, with w a nonnegative smooth compact bump of
unit integral. Choose f as in [AT190 §1](AMT-NULL-TILT-PACKET.md#1-a-circle-of-fastest-frequencies)
with no carrier. The factor three is the rest slope
of the σ momentum; the linear response to a unit
time impulse would be the rate seed of AT190. No
impulse or discontinuity is used. The source does not
alter the gauge current identity, compatibility or
principal part.

On the uniform patch the linear field at τ greater
than one is the integral of the AT190 response at
`τ−s` against `w(s) ds`. The growing-circle coefficient
is multiplied by

    W_γ=∫₀¹ exp(−γs) w(s) ds,      exp(−γ)≤W_γ≤1.

Thus the magnetic margin survives with the same chosen
f. Here `γ=√(2−√3)|κ g|` is fixed. All finite-order
nonlinear estimates of [AT190 §2](AMT-NULL-TILT-PACKET.md#2-uniform-linear-and-nonlinear-bounds)
hold: only the first linear equation gains a compact
smooth inhomogeneity; convolution over the fixed time
interval preserves its Fourier norm bound. Higher Taylor
orders and the symmetric error estimate are unchanged.
At the late crossing `|δ| exp(γTδ)/(1+Tδ)=η`,
the actual measured entries satisfy

    (b,E)(Tδ,0)=sign(δ) η W_γ (b₀,E₀)(0)
                    + O(η²+η/Tδ).

Here `(b₀,E₀)` are the explicit integrals of AT190.
First choose η sufficiently small, then |δ| sufficiently
small. The fixed positive lower bound `1−q≥c η⁴`
follows for a profile-dependent c. Timing is measured
from seed onset, not from the original rate launch.

### 3. Compact continuation and supplied work

Let `R_f` contain f. Choose `L>R_f+2Tδ+1` of order
`log(1/|δ|)` at fixed g. Throughout the second stage
the unseeded solution is uniform on `|x_vec|<L−τ`;
the uniform-background seeded solution is unaltered
outside `R_f+τ`. These regions overlap, giving a
smooth global-in-space compact realization by the
[AT190 gluing argument](AMT-NULL-TILT-PACKET.md#3-departure-and-compact-exterior).
The fields agree as gradients; an irrelevant constant
clock offset is fixed on the overlap. All propagation
and drift tests are in the same bath carried under
joint boosts.

The initial relative energy of [AT183](AMT-NULL-PUMP-DECAY.md#1-statement-and-common-shift-work)
is positive and of order `g² L³`: the improvement
vanishes initially, and the plateau rate deviations
are linear in g with nonzero slopes on fixed fractions
of the rescaled ball. With `S=3δ w f`, the supplied
physical energy and momentum rates are `∫ S σ_t`
and `−∫ S ∇σ`; the supplied spatial torque is the
moment of that force. The common shift subtraction
changes the relative work rate to `∫ S(σ_t−1)`.
The σ clock is initially at rest on this stage, so
the relative work added over the fixed forcing interval
is `O(δ²)` by smooth dependence. After that interval
the improved work is conserved. This is amplification
in a prepared energy reservoir, not an energy gain
from a vanishing total disturbance.

The experiment demonstrates staged access without
initial spatial prestress. It still uses two independent
mechanical channels, timing, a broad controlled rate
contrast and extra scalar state. There is no evidence
here of saturation, a reproducible particle or a
single autonomous release from uniform cold data.
Analytic deduction after `a2eb158`.
