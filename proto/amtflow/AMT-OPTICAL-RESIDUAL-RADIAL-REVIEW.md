# Independent check of the common radial clock (AT125)

## Analytic freeze

Check [AT125](AMT-OPTICAL-RESIDUAL-RADIAL.md) directly from the
canonical equations of [AT123](AMT-OPTICAL-RESIDUAL.md) generalized
to smooth `h(φ,Z)`. Recompute the acceleration of the circulation
budget on a fixed disk without the residual operator. Test both
curvature signs with compact data and uniform pointwise smallness.
Check that the slip speed is carried by realizable constrained
perturbations even at equality of the velocity budget. Compare the
two cold limits and identify which domain and constitutive assumptions
are essential. Mathematical falsifier only, no physical runs or admission.

## Verdict · both necessary conditions hold and conflict

Reviewed AT125 blob `5ca5dca61649`. Take `a,κ>0`, `g=h_Z`,
`g(0,0)=1`, `h_φ(0,0)=0`. The work signs follow from
`h_t=div[(gd)×(gb)+g²π∇φ]`: the two explicit `h_φ` terms cancel.
Near rest the normalized principal Hessian has eigenvalues `g`
and `g+2Z h_ZZ`, both positive. With `∇φ` as a compatible variable
this gives the local symmetric evolution used below, without a
uniform lifespan claim.

### Fixed disk, direct acceleration

Let `C` be upward b flux through the unit disk divided by `2π`.
Every smooth lift on the disk has mean tangential component C.
Thus `B=mean_circle φ−a C²` must be nonnegative by Cauchy–Schwarz,
even for a nonsymmetric lift. On the prepared circle `B=B_t=0`,
`C=F`, `C_t=0`. Induction gives `C_t=mean_circle (gd)_θ`.
At release `b_z=f_ρ+f/ρ=F`, `∂ρ b_z=K−F` and `∇φ=0`, so
`g_ρ=h_ZZ F(K−F)`. In particular the mixed φ derivative contributes
nothing. Since `−curl(gb)` points azimuthally with component
`+∂ρ(g b_z)` in the collar,

    C_tt/g = g_ρ F + g(K−F),
    φ_tt/g = −h_φ/κ + 2a g F K,
    B_tt/g = −h_φ/κ + 2a g F² − 2a F³ h_ZZ (K−F).

The two terms proportional to `g K` cancel. Positive `h_ZZ` fails
for sufficiently positive K; negative `h_ZZ` fails for sufficiently
negative K. For example `h=(1−φ)Z−aZ²` gives the negative-K failure
of [AT124](AMT-OPTICAL-RESIDUAL-SIGN.md).

On a compact plateau away from the axis add `K s² χ(s/w)/2`,
`s=ρ−1`, with a fixed axial cutoff, both cutoffs one near zero.
For `w≤min(w₀,F/|K|)` inside the plateau the perturbation and first
derivative are `O(Fw)` and `O(F)`; omit it for zero K. Thus b stays
`O(F)` and `∇φ=O(F²)` independently of K. Each strict negative
acceleration violates the budget for short positive time. At fixed
F all constitutive values are fixed, including any potential force.
Universal coverage therefore requires `h_ZZ(aF²,F²/2)=0` before
taking `F→0`, hence `h_ZZ(0,0)=0`.

### Slip modes at the budget boundary

On the constant patch `d=D n` with unit n, take transverse `u⊥n`.
For phase `n·x−v t` the curl symbol gives
`v u=g n×δb`, `v δb=−g n×u`. Thus `δb=∓n×u` for `v=±g`.
Both divergences vanish, `δZ=0`, and scalar increments can vanish.
These directions change measured d and b even though `δq=0`.

For an explicit initial tangent, let `A′=U` in `s=n·x`, and set
locally

    d=D n+ε u U(s),       r=∓ε u A(s),       b=curl r,
    φ=a|r|²,               π=2aκ r·d.

The last two choices enforce equality and its rate for `r_t=gd`;
both are quadratic in ε on the patch. To localize, take curls of
cut-off potentials `D n×x/2` and `−ε(n×u) A` for d; r too can be
localized as a curl using a further antiderivative of A. Set φ
and π after localization. This realizes both principal directions
without assuming a finite-amplitude traveling wave. A law failing
to continue such data within budget already fails universal coverage.

Consequently the rest-frame support test with `e=d` requires
`g(0,Z)≤1−2aZ` for all small positive `Z=D²/2`. Subtract the
common cold value one and divide by Z: `h_ZZ(0,0)≤−2a`, impossible
with the disk result.

This excludes a common radial Hamiltonian under both tests, not
all reciprocal laws. The contradiction uses the same cold derivative
for magnetic curvature and electric slowing. A different principal
coupling needs its own work and speed checks. The argument assumes
prepared releases, unrestricted higher derivatives, smooth lifts
across the disk and the fixed bath comparison (transform bath and
slice together). It proves neither cold-drive reachability nor a
failure on a derivative-restricted domain.
