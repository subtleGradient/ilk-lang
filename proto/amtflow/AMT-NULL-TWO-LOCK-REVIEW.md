# Independent review of the relative clock lock

## Freeze · AT250

Review [AT250](AMT-NULL-TWO-LOCK.md), worktree blob
`610330df9bcb436c819ef5f55b2c92818d3ec93b`, against the
[AT229 action and regular domain](AMT-NULL-TWO-CONE.md).
Exact analytic OURS comparison under the [source distinctions](RELATIVITY.md)
and [admission rules](../../.tasks/task-shatter-relativity.md).
No solver, PP identification, relaxation, spin or physical admission.

Require independent checks of:

1. Both current charts, signed energy and momentum cancellation,
   surviving charge and scale. Reject an uncancelled local source.
2. Propagated constraints, principal reduction and support, rest
   dispersion and original-field launch. Reject an extra physical
   characteristic, Gauss defect or wrong electric polarity.
3. Local versus whole-slice recovery. Test opposite compact offsets
   and the common branch; distinguish axis from full clock gradient.
4. Canonical normalization, gap and first detuning at fixed diagonal
   density by an independent expansion with controlled remainder.
   Reject extrapolation to spatially redistributed charge.

Report each mismatch or missing premise separately; use zero coupling
to the lock as a limit control. No numerical tolerance or repair.

## Result · all four checks pass within scope

Reviewed `ea4ccae` (same blob). No correction to the signed response
or uniform detuning. The recording test depends on which rates are
observed; the support test requires the full local state.

### 1. Exchange and signs

For `V=κz²/2`, varying the undifferentiated clocks in `−V` gives
`S=(κz,−κz)` in `div j=S`. At fixed G instead of fixed F the
current differences (original minus transformed) are
`h P_gauge^{μν} r_ν` and `−h P_gauge^{μν} p_ν` by the chain rule.
Their divergences vanish by gauge evolution including Gauss and
symmetry of the clock Hessians. Thus the source statements agree
on shell; the two charts need not give identical local densities.

With lower time gradients positive at rest, the old stress has
divergence `−S_φ p^ν−S_χ r^ν=∂^ν V`. This gives `−V_t` for energy
and `+∇V` for momentum. The added `−η^{μν}V` cancels both and has
zero antisymmetric part. Subtracting equal unit chemical potentials
costs no source since `ΣS=0`; subtracting just one fails. Under
length dilation at fixed gradients `z` scales as length, so `κ`
must scale as inverse length squared. At `κ=0` both shifts and
the original dilation return.

### 2. Local reduction and launch

Append z to the original Legendre variables. The symmetrizer extends
by a positive scalar (κ for positive lock), every directional flux
by a zero block. The pair of sources `S` and `z_t=r_t−p_t`
uses only local variables after time inversion. In particular
`∂t(∇z−r_sp+p_sp)=0`; curl evolution still preserves both flux
divergences. The old boundary flux estimate therefore applies with
the same loaded speed in the first clock frame. Smooth source
differences cost a bounded multiple of the difference energy on
compact regular ranges, so zero initial difference stays zero in
the dependence cone. This compares data including z, not gradients
alone. Joint boosts carry the physical cone; the auxiliary stationary
row is a reduction choice. No assertion past regularity loss.

In the G chart write `α=φ−t, β=χ−t`. The quadratic clock Lagrangian
is `Σ(3δ_t²−|∇δ|²)/2−V` for `δ=α,β` by the
[pressure derivatives](AMT-NULL-EXCEPTIONAL.md). Hence the sum is
acoustic and the difference has squared gap `2κ/3=m²`. The group
speed is `|k|/(3ω)`; only the principal part sets the acoustic front.
At flat launch K and both fluxes vanish even for unequal rates.
Free linear G remains zero, and `K₀ᵢ=∂ᵢz` to first order. Since
[F₀ᵢ is minus Eᵢ](AMT-NULL-PUMP.md), the χ-only electric signal
starts with `∂t E_F=h∇f`, with Fourier time factor `sin(ωt)/ω`
for the field itself. Equal rates give no such signal. Removing
the lock restores differential sound, not a change in Maxwell speed.

### 3. What must be recorded

Small smooth cutoff gradients permit pointwise inversion at `D=0`
by the positive electric block. The annulus need not have F zero.
Inside the plateau the curl rows give zero flux rates, and K and
its rate vanish since both spatial rate gradients vanish. Thus F
and its rate vanish. The time Hessian there gives
`φ_tt=κz/3, χ_tt=−κz/3` exactly at release. Normalization removes
that purely temporal change from the first axis. Opposite offsets
also have equal V and zero work rate, but **the rate of the full
first gradient would distinguish them**. At zero lock the offset
has no such dynamical effect.

Two compatible reconstructions from the same whole-slice spatial
gradients differ by a constant on a connected slice. An exterior
reference fixes it, as does square integrability on infinite space
for positive κ. Store only the missing constant if neither fixes it.
This readout argument supplies no instantaneous evolution rule.
The [common packet](AMT-NULL-TWO-INVISIBLE.md) has `z=0`, equal
gradients and `F=0`, hence zero lock and wedge reactions. Separation
still hides its location from F and the optical metric before contact;
neither post-contact coefficients nor global inverse bounds follow.

### 4. Independent frequency check by phase area

Let `s=(χ+φ)/2`. The canonical one-form is `Π ds+j dz` with
`Π=π_χ+π_φ`, `j=(π_χ−π_φ)/2`. Inverting the pressure momentum gives
`a(π)=√3 π/√(1+2π²)`. At `Π=2`, integrate
`a(1+j)−a(1−j)=2j/3+14j³/27+O(j⁵)` to obtain excess energy

    E = j²/3 + κz²/2 + 7j⁴/54 + O(j⁶).

Put `j=ρ cos θ`, `z=2ρ sin θ/(3m)`. The area element is
`2ρ dρ dθ/(3m)` and the energy contour satisfies

    ρ² = 3E − (7/2) E² cos⁴ θ + O(E³).

The energy is analytic in `ρ²` with derivative `1/3` at zero
uniformly in θ. Compactness gives a common analytic inverse near
zero, so the remainder differentiates to `O(E²)` uniformly.
Using `mean cos⁴ θ=3/8`, enclosed area divided by `2π` is

    I(E) = [E − 7E²/16 + O(E³)]/m.

The area derivative is the period (orbit speed equals the energy
gradient norm). Thus `ω=1/I′=m[1+7E/8+O(E²)]`. At peak `|j|=A`,
`z=0`, giving **`ω/m=1+7A²/24+O(A⁴)`**. This expansion assumes
positive m; at zero lock j is constant. Spatial current divergence
can change Π locally even at conserved total charge, so this sign
does not decide detuning of a localized packet.
