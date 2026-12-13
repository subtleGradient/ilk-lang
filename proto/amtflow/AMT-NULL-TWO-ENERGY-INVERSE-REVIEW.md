# AT241 independent audit: energy and tensor rates

## Freeze

Target: [AT241](AMT-NULL-TWO-ENERGY-INVERSE.md), working blob
`89876a7c8a801e680d42b9b9ca2e54ba5e19d46b`. Analytic only, original
[emitting comparison](AMT-NULL-TWO-CONE.md). Recompute the bath response
and constrained rank; reject if any unobserved compatible gradient survives
or the nonlinear absorption needs stronger data than stated. Test homogeneous
negative norms at arbitrarily small frequency, including temporal products
and finiteness. Require exact compatible pairs for both missing-information
claims and check the large-support scaling. Trace what actually transmits,
what the observer supplies and where the slice argument breaks. No physical
admission or numerical evidence.

## Verdict · passes on the compatible weak slice

The signed energy rate supplies the missing common divergence. Gauss
supplies the differential divergence. The finite-work estimate pays
exactly one inverse spatial derivative on rates. Neither inversion is
local. The extra observation is a density field and its rate, not a
single integrated energy or an optical measurement.

### What reaches the record

Use lower clock components `(s,a),(w,c)` and original field `(E,b)`.
For one pressure put `m=(3−2s²+2|a|²)^(−1/2)`. Its energy is
`s(ms)−P`, so `dρ_clock=s d(ms)+m a·da` and at rest this is `3 ds`.
Its energy flux is `−ms a`. The Maxwell stress is quadratic in G,
zero at the bath to first order; the overlap stress starts at fourth
field order. In particular the linear flux is `−(a+c)`, consistent
with the density variation `3(δs+δw)` and the sign of its rate.

For the scalar divergences, antisymmetry kills derivatives of the
partner gradient contracted into M. Gauge conservation replaces
`div M` by `−div N_F`, leaving no linear wedge reaction; this step
uses the full equations before freezing. Each pressure current then
has variation `(3δs,−δa)` or its partner. Gauge efforts vary as
`δD=δE−hδ(c−a), δH=δb`. Thus, writing bath linearizations without δ,
let `A=a+c, B=c−a, S=s+w, V=w−s` (rates relative to rest). Then

    3S = ρ,                  div A = ρ_t,
    h div B = div E,         h ∇V = E_t + curl b,
    A_t = ∇S,                B_t = ∇V,
    3V_t = div B,            3S_t = div A.

This checks the transmission of common sound (`3S_tt=ΔS`) through
stress even when no field is emitted. The difference reaches the
longitudinal electric channel through the wedge. At h zero the latter
test fails. Without Gauss the frozen evolution rows alone allow a
free initial differential divergence. Magnetic rate is redundant by
closure. A flux-divergence readout substitutes for the density rate
only with the **total** conserved flux, not just electromagnetic flux.

For actual differences use the differentiated density rows and add
freezing errors to the system. For curl-free A and B, spatial gradient
matrices are `k⊗k/|k|²` times their divergences off zero. Their L²
entries cannot carry a distribution at zero; the L⁶ exterior fixes
the undifferentiated constants. Thus the row inverse costs at most
`C(1+1/|h|)`. On the [AT239 slice](AMT-NULL-TWO-INVERSE.md#1-an-overdetermined-estimate-on-compatible-histories)
each smooth coefficient difference times a second-history derivative
costs `L_h ‖δZ‖₆ ‖∂Z₂‖₃`; the other error costs
`L_h d ‖∂δZ‖₂`. Spatial Sobolev and sufficiently small d absorb
their sum, including the density coefficients. No bounded support
or L² state is needed here.

### Homogeneous estimate

Now require both perturbations in L². Work in the dual of the gradient
completion of compact tests on ℝ³. Plancherel gives
`Σ_j ‖∂j U‖²_Ḣ⁻¹=‖U‖²₂` for L² U. The same trace multiplier has
unit matrix norm at every nonzero frequency. No mean-zero assumption
on U or infrared cutoff enters.

To check that the temporal rows belong to this space, first advance
the spatial gradients by compatibility and b by Faraday. The two
charge equations and Ampère then solve for `(s,w,E)_t` by the time
Legendre block of [AT229](AMT-NULL-TWO-CONE.md#2-regular-first-order-variables).
At rest the block is `diag(3,3,I₃)`; its inverse stays smooth on a
small convex chart. Thus all rates, including the chain rule for ρ,
are sums `C(Z)∂j Z`. For any one coefficient the difference paired
with a compact test v equals

    −∫ C₁ δZ ∂j v − ∫ (∂j C₁) δZ v
        + ∫ (C₁−C₂) ∂j Z₂ v

with contractions understood. Against rest this is finite by L²,
L³ and `‖v‖₆≤C_S‖∇v‖₂`, even for nonzero bath coefficients.
This proves membership **before** applying the inverse. Also δρ is
L² by smoothness. For errors only, subtract the bath matrix first,
then eliminate temporal derivatives in that remainder. The resulting
C vanishes at rest, so the display costs at most
`sup|C′| d (1+2C_S) ‖δZ‖₂ ‖∇v‖₂`. Summing and choosing d to put
the inverse-weighted cost below half absorbs against the spatial
rows, adding the observed δF to both sides as needed. This threshold
may be smaller than for the first estimate. Raw L² membership of a
rate alone would not justify the homogeneous step.

### Exact controls and limits

On the common branch both clocks solve the same scalar equation,
`F=G=D=0` throughout smooth existence. This satisfies both gauge
constraints even across compact cutoffs. At unit rates and opposite
common slopes ±g the densities agree while the rate difference is
`4 div(mg)`. Pairing with the potential of g gives `−4∫m|g|²<0`.
An affine interior plateau hides the slopes even from the local
rate; the transition must convey the distinction elsewhere. For
`g=ε(∇f)(x/L)` the rate difference is exactly a fixed nonzero
profile divided by L. Its L² norm grows as `L^½`, its homogeneous
negative norm as `L^(3/2)`, matching the latter to the state.
All first derivatives scale as `1/L` by the evolution equations,
so their L³ norms stay small. This defeats a uniform raw-rate bound
even though each release has finite work.

Conversely, swap flat-slice rates `(1+f,1−f)` for small smooth
compact f, keeping F zero. Energy is symmetric and flux zero, so
both density jets agree. Here `D_t=0` and differentiating the
electric wedge gives `E_t=h(s∇w−w∇s)=−2h∇f` before the swap,
opposite after it. Thus dropping the electric rate also matters.

For the charge-subtracted alternative, along flat common data
`e′(s)=2(s−1)(ms)′`, hence `e″(1)=6`. The signed square root
`(s−1)√b(s)` has derivative `√3` there. Inverting it on ± a small
compact bump produces smooth, distinct rates returning to one
outside. Both charge fluxes and energy flux vanish identically on
that cut, giving equal zero work rates exactly.

These tests use smooth local histories in the original weak domain
(`0<|h|≤1/128` suffices), the same known bath and jointly transformed
spacelike cut. The estimates compare points in the observation image;
they do not construct histories for noisy arrays, impose interface
transmission conditions, or propagate signals by elliptic inversion.
No PP dictionary or physical admission follows.
