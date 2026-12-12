# COHERE2 — PROPOSED, frozen before running, 2026-12-12

Independent exploratory lane, outside [shatter scoring](SHATTER-PREREG.md).
Hypothesis: free shear roll-up can evacuate a compact region against ambient
pressure without a seeded core. Use the ideal stress-free branch throughout.
From [the ledger](SHATTER-LEDGER.md) and [wall balance](SHATTER-CLOSURE.md)
take ρ₀=c=K₀=1, P_c=½, a genuinely empty interior and free exterior traction.
No Maxwell memory or De trigger; no imposed sonic wall or speed bound.
Instead **propose** a reversible finite-range particle fluid, including tension.

Unit range, W(r)=7/π (1−r)^4(1+4r) inside, zero otherwise. Mass density
is the sum of translated mW, ρᵢ its value at each centre including its own
parcel. Specific energy e=exp(½)−(1.5+ln ρ)/ρ gives exactly the AMT constant
K bulk law ρ²e′=½+ln ρ for uniform continuum material, b=exp(−½)
at zero pressure. E=Σm(eᵢ+|vᵢ|²/2). Differentiate this discrete E, no pressure
cut. Even an isolated parcel has density mW(0) at its centre; separation
work to isolation is finite at each resolution, cross forces identically
zero outside range, neighbours can rejoin. This is a **new microscopic law**,
not Euler continuation at ρ=0: finite self energy depends on parcel size,
not uniform in refinement. The reconstructed density obeys mass transport
with flux ΣmWv; overlapping parcels can interpenetrate. Surface stresses
are emergent, not an exact local P=0 boundary condition.

## Fixed experiment

* Periodic square L=32, N² cell-centred square lattice, m=(L/N)²,
  N=96 and 128 at fixed physical range. Velocity Verlet, dt=1/64
  and 1/96 respectively through t=32 (one ambient sound crossing).
  Cases at both N: rest, straight shear, disturbed shear and fast disturbed
  shear. Shear vx=U tanh(6 sin(2πy/L)), U=1 except fast 1.6.
  Only disturbed cases have vy=0.12U[sin(3X)+0.6 sin(5X+1)+0.4 cos(7X−0.3)]
  with X=2πx/L. No holes, imposed circulation centres or subsequent drive.
* Every ¼ time including start: count connected vacuum with nearest-centre
  distance d. Pixel pitch p=1/8. A witness pixel needs d>1+p/√2
  (entirely empty). Enclose via **all** possible empty pixels d≥1−p/√2,
  8-connected on torus; reject any winding or unwrapped extent ≥L/2
  on either axis. Within each such enclosure use separate 4-connected
  witness components. Require peak d−1≥1 (open disk radius one),
  at least π area in witness pixels. Track by unique mutual positive
  pixel overlap between consecutive qualified components; reset on splits,
  merges or misses. Measure mean signed tangential particle speed about
  peak clearance in d through d+2 (d here the peak nearest distance).
* Candidate stable spinning cavity: same track through end for ≥12 time
  units, largest/smallest witness area ≤2 over final 12, same sign
  and |mean tangential speed|≥0.25 throughout those samples. Require
  same recipe at both resolutions, no such rest/straight control,
  |ΔE|/initial E ≤0.001 at all samples and ≥90% parcel mass at
  ρ≥b at end. Report initial and final bulk density statistics, momentum,
  worst energy residual, maximum clearance, counts and longest tracks.
  Sample persistence only; non-detection does not exclude smaller or
  short-lived holes. No species or asymptotic claims.
