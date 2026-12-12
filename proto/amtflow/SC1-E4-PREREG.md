# E4: assumptions and rejection tests

2026-12-12 · Frozen before E4 checks. Independent test of
[SC1-DOMAIN §3](SC1-DOMAIN.md#3-is-there-a-two-sided-rest-neighbourhood)
at `ef959a6`. Paper and exact local algebra only.

## What gets tested

* Flat `−+++`, `c=ρ_τ=n₀=1`, `P_c=½`. Smooth one-current intact
  [primary material](SC1-TANGENT.md), `s>0`, `Φ=Φ_N`, unit-determinant
  natural metric, proper energy `e(s,Φ,χ)`. Carry both **reference**
  `e₀=1,3/2`, `p₀=P_c`, `w₀=e₀+p₀`. No extrapolation of a dilute mass.
  Use the stress from the energy, [R1](SC1-RELAX.md) algebraic memory,
  pressureless heat `sχ`, `χ≥0`, and total four-momentum conservation.
  No additional dynamical reservoir, external forces or derivative terms.
* Fix a physical inertial reservoir `b`, not a coordinate system. Source
  `v₀,dh,V,R` are separate inputs in that frame, as in
  [the channel audit](AMT-CHANNELS.md); no slip from material motion.
  For the steady comparison only, specify a pure longitudinal streamline
  with `|dh|` equal to its speed relative to the reservoir. No assignment
  of missing channels. Test the material sector and the known plane
  wave sector separately.
* **PP-weight test:** start with PP 155 / CM 193 exactly, charging
  `v₀²+|dh|²+(V²+R²)/α`. For two-sided stored deformation add the
  intrinsic disturbance cost `D=e−w₀s+P_c` divided by `P_c` to that
  load. No other kinetic charge. Compare with the unaugmented source.
* **Conservation test:** instead use the disturbance energy in `b`
  made from the material energy current, adding only constant multiples
  of the conserved label current and `b` to remove the rest value and
  first variation. No rescaling of physical work. Test
  `q=α_s²=1−energy/P_c`. Do not add PP kinetic loads a second time.
  Confront [AC-W2 N2, N3 and wave work](AMT-WAVE-CURRENT.md) in testing
  either interpretation as a total energy. Count a background only once.
* **Feedback:** require the *same* q in CM 1145 and the ledger. On
  isotropic states take `K=s²e_ss=2P_c q`, `μ=e_Φ=2αP_c q`; also test
  these two derivatives holding shape or volume fixed for the primary
  finite-strain extension. The latter is an extra hypothesis, not a
  requirement that the entire prestressed tangent be isotropic.
  Derive the necessary cold, comoving, channel-free law with
  `q=1−D/P_c` and both derivatives, even if the full identification
  fails. Test its extension by R1's additive heat, keeping its original
  source clock and calculating lost work from the actual potential.

## Falsifiers

1. Require `0<q≤1` in a two-sided neighbourhood, equality at 1 only
   for unexcited rest (modulo relabelling). A missing positive cost, a
   nonstationary mechanical load or a negative disturbance rejects the
   map there. Stop at domain loss. Heat is a one-sided energy coordinate.
2. Require integrable mechanical pressure and stress, positive inertia
   and acoustic stiffness with characteristic speeds ≤1 for **all**
   directions on a two-sided neighbourhood. Use analytic strict margins
   and continuity, not a scan. Include the internal characteristics.
   Two states with identical material derivatives and different required
   moduli refute the one-current identification.
3. Derive the steady depletion coefficient; report any deviation from
   1 explicitly. Check compressive rest starts through first order and
   the frozen plane shear release/kick through second order, including
   the induced density and the fixed-volume constraint. Redo the
   coupling for the derived potential. Require local small-amplitude
   inclusion, not unlimited-time invariance.
4. Require a conserved total stress-energy, consistent energy flux and
   nonnegative R1 entropy production. Distinguish a diagnostic load
   from a conserved energy. Test held-strain heat conversion and spatial
   gradients, including whether changing q does unaccounted work.
   A local flux contradiction on the free plane sector suffices against
   universal PP ledger energy. No inference about unspecified exchange.
5. A cold restriction passing a test cannot rescue a failed full map.
   Report the smallest conflicting premises and the costs of the
   restriction. No E1 decision, field closure, fracture or campaigns.

## Controls

Pin TeX and Lean. Exact rationals (`α=1/137`, both reference states),
series at rest and manufactured jets. Check the volume identities and
mixed derivatives, rest speeds, the longitudinal coefficient and
shear-induced density via the plane action and stress flux, a joint
boost versus changing the reservoir, a nonuniform relaxing state and
the two-patch and counter-wave witnesses. Require detection of omitted
label subtraction, using unmodified pressure or inertia, omitted heat,
and equating the PP and AC-W2 energies. No tolerances. Record instrument
repairs separately from physical failures.

Single-threaded `tools/ilk-remote --lane amt-sc1-e4 --no-merge cake -- nice ...`
(tosh fallback). Report in [SC1-E4](SC1-E4.md).
