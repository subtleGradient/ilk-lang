# O3KH: long shear sheets at lower positive pressure — freeze

2026-12-12, before O3KH runs. [Earlier evidence](COHERE2-RESULTS.md)
excludes vacuum at sampled times for its ambient-pressure shears, but
did not measure roll-up. Keep the [PROPOSED finite-range K law](COHERE2.md),
unit range, periodic square L=32, lattice, Verlet rates and support
definition. Change the initial *mass*, not the law: m=(32/N)² exp(P−½)
at P=.04 and .16. Both are above the zero-pressure shelf, including
at parcel centres; tension can develop dynamically. These are not
the nominal AMT ambient state, nor Maxwell/De dynamics. Lower unloading
work may allow rotating cores to empty. Grain interpenetration and
strong attraction at low parcel density may still prevent this.

## Matrix

At N=96 cross both P with cases 0–3 below. Replicate 0–3 at N=128
for P=.04. No further search. Run to t=96, sampling every .5 (three
reference sound crossings, 9 nominal wavelength advections). No drive.
Use X=2πx/32, Y=2πy/32. Two straight periodic sheets separated by
16, length about 58 shear thickness parameters, four main wavelengths
per sheet. U=.75, vx=U tanh[32 sin(Y)/(2π·.55)].

0. Unperturbed, vy=0.
1. Delayed pairing hypothesis: vy=.06 U [sin(4X)+q sin(2X+.7)
   +.11 cos(3X+.2)+.09 sin(7X−1)], q=.04.
2. Earlier pairing hypothesis: same with q=.65. Stronger subharmonic,
   same fundamental and speed, slightly more transverse kinetic energy.
3. Case 2 reflected through x=0: reverse vx, evaluate vy at −X.
   Reflection is a handedness check, not an independent seed.

Only parallel streams and transverse waves. No vortex, missing mass,
core geometry or privileged target scales. This is a mode-growth test,
not an unbiased sample of initial conditions.

## Independent observables and decisions

* **Angular flow without requiring vacuum.** Bin mean velocity on .5
  squares. At every bin centre take tangential velocity differences
  divided by two across opposite bins at offsets (3,0),(2,2),(0,3),
  (−2,2) in bin units. Require all eight bins populated. Signed score
  is the weakest same-sense pair (zero if signs disagree); a straight
  shear fails the vertical velocity test. Track the strongest absolute
  score and its sign near y=0 (periodic distance <8), also near y=16.
  Roll-up proxy onset: either sheet ≥.25 for three consecutive frames
  accompanied by a mode-4 transverse amplitude ≥.12 on that sheet at
  the first frame. Report late occupancy separately; this is not
  Lagrangian identity. Compare signs at case 2 onset with 3.
* **Pairing proxy.** On each sheet take twice the magnitude of the
  parcel mean of vy exp(i k X) within distance 3 of its initial line,
  k=2,4. On the first rolling sheet, first three consecutive observations
  after onset with A₂>A₄ and A₂≥.12 define spectral takeover. Compare
  onset-to-takeover ages in 1 vs 2, and late (t≥72) mean amplitudes.
  Missing onsets or takeovers are censored, not infinite times.
  Spectral takeover alone does not prove a merger.
* **Empty bounded holes.** Use [the conservative torus detector](COHERE2.md)
  including its distance bounds, spanning exclusion and overlap identity.
  Motivated by subunit impact openings, now record every bounded
  witness component of area ≥.25 and peak disk radius ≥.25; no angular
  requirement. Persistence = same track over all t=72…96, area ratio
  ≤2. Separately count those persistent tracks whose peak-centred
  annular mean tangential speed keeps one sign and magnitude ≥.25
  throughout that interval. Report peak distance even on misses.
* Require |ΔE|/initial E≤.001 throughout and final ≥90% mass at
  ρ≥b to promote a persistent example; report actual above-shelf
  fractions even if this fails at low P. Require replication at both
  resolutions, absent unperturbed control, and sign reversal for a
  spinning case 2 claim. No continuum or infinite-time inference.
