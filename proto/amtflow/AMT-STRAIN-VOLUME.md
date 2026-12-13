# Which volume carries the conserved energy?

## Freeze AT297

Read the [Master Reference](https://zenodo.org/records/20368016)
§§12, 49, 219 alongside the later condensed TeX. Distinguish
mass density, energy density, wave, added and kinematic
volumes. Audit translation normalization. Test whether
the [filled comparison](AMT-FILLED-OVERLAP.md) can identify
the conserved strain volume from compliance alone: require
admissible equal-compliance controls and a quantitative
balance on actual radiating data. Separate a conversion of
units from a geometric derivation. Analytic only.

## Result · the density convention matters, and the cone deficit fails as a conserved volume

### 1. Match the volume to its density

Source: Binyamin Tsadik Bair Mosheh, [Master Reference & Formal
Derivations](https://zenodo.org/records/20368016), 2026-05-24,
`Master_Sheet.pdf`, MD5 `dca41ec6343adbb9de60287003d22525`
verified against the record. The [citation in Cavitation Mechanics](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1383)
currently leads to a [condensed record](https://zenodo.org/records/20466167).
These are distinct sources.

* Master §12, pp. 56–57, (31–32): `m=ρ_τ V_added`,
  `V_added=V_τ/2` for the spherical added-mass assignment.
* Master §49, pp. 95–96, (138–139): `E_wave=ρ_τ c² V_wave`.
  At equal wave and rest energy in the comparison frame,
  `V_wave=V_added`. Hence `E_rest=ρ_τ c² V_added=P_c V_τ`
  for `P_c=ρ_τ c²/2` and that half factor. A mass density
  alone converts volume to mass, not energy in SI units.
* The [condensed rest derivation](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2555)
  distinguishes the coordinate bounding volume. In general
  `V_added=C_m V_τ`, so the conversion for V_τ is
  `C_m ρ_τ c²`, equal to P_c only for `C_m=1/2`.
  A packet's support volume is not its displaced strain volume.

There is a normalization trap in Master §219, pp. 263–264.
Equation (575) uses `(γ−1)V_added`, but the following
sentence multiplies by `ρ_τ c²/2`. With (31) this gives
**half** the stated `(γ−1)mc²` for every γ other than one.
The [condensed translation formula](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3065)
uses `(γ−1)V_τ` and `C_m ρ_τ c²`, resolving that mismatch.
Equivalently keep `(γ−1)V_added` and use `ρ_τ c²` for
both kinetic and work-equivalent volumes. Use one convention
throughout a sum. These are exact energy equivalents in a
specified frame (`γ` the translation Lorentz factor); no
additional Lorentz contraction of these volumes is implied.
This does not derive a mass from one free wave: total
four-momentum, including recoil, must also agree.

### 2. Does the optical pressure deficit supply a volume?

In the [AT287 comparison](AMT-FILLED-OVERLAP.md), use
the same bath, unit transition speed and energy density
unit Λ. On a bath slice the conserved perturbation work W
can always be expressed as `V_E=Λ W/(ρ_τ c²)` with spatial
coordinates in length units. Its current is the same
constant times the [relative work current](AMT-BUOYANCY-LAUNCH.md).
That is a unit conversion, **not** an independent formula
for geometric displacement. Test instead the hypothesis
that the volume is fixed by `q=1−2Q` alone.

Take a smooth nonzero axisymmetric bump a supported away
from the rotation axis in a compact torus, arbitrarily
small in the reviewed chart. In both preparations `p=dt`
and E vanishes. Compare

    relative rate: r=a dt, b=0;     e= a²/2 + 6a⁴,
    magnetic:      r=0, b=a e_φ;    e= a²/2 − 2a⁴.

The azimuthal b is smooth and divergence free, hence
has a vector potential on three-space. Both have D zero,
compatible spatial gradients and `q=1−2a²` pointwise.
The second energy follows by cold tangent subtraction:
at unit filled rate and zero relative rate and E only
`−(L−L₀)` remains. The integrated difference is exactly
`8∫a⁴`. Even a nonlocal functional of this q snapshot
alone cannot give both energies. This is not a collision
of the complete tensor records, which include skew data.

### 3. Failure along a single release, without changing laws

For the [AT288 launch](AMT-FILLED-ESCAPE.md) let
`a=δ f`, `I=∫f²`, `K=∫f⁴` and test `S(t)=∫(1−q) dx`
on bath slices. The exact values are

    S(0)=2δ² I,          W=δ² I/2+6δ⁴ K.

For fixed smooth compact nonzero f and sufficiently small δ,

    |S(t)−S(0)−24δ⁴ K| ≤ C_f (|δ|⁶ + |δ|³/(1+t)).

To see this, use the [reviewed canonical estimates](AMT-FILLED-ESCAPE-REVIEW.md)
`‖U‖₂≤C_f|δ|`, `‖U‖∞≤C_f|δ|/(1+t)` and
`‖U−δU₁‖₂≤C_f |δ|³`. Taylor expansion **in bath slots**
gives

    Q = |U|² − |∇φ|² + 2κ D·∇χ + O(|U|³),
    e = |U|²/2 + O(|U|⁴).

Indeed the proper filled rate varies to first order only
with its time entry; the moving projections of the other
slots agree to first order with the bath ones. The mixed
integral vanishes exactly by Gauss and gradient compatibility.
The linear launch has no filled perturbation, hence
`∫|∇φ|²≤C_f |δ|⁶`. Integrating the remainders yields
the displayed estimate since `4W−S(0)=24δ⁴ K`.
Taking δ sufficiently small and then t sufficiently large
forces a strictly **larger** S despite exact conservation
of W. This also holds in the radial control without
transverse radiation. It is not a dissipative discrepancy.

This rejects that particular deficit integral in OURS,
not the Master's volume relation. The source-facing test
is to identify a displacement or volume current from
independent kinematics and show that its density-weighted
flux and stress exchange agree with the conserved energy
for an arbitrary disturbance, including its radiation.
No independent volume field has been added. After `a138e38`.
