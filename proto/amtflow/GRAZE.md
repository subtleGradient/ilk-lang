# GRAZE — frozen before launch, 2026-12-12

PROPOSED instrument. [G35RIM](G35RIM.md) found only 2–5% peak support
and weaker angular motion than the straight background. Can finite
incoming streams transfer more of their orbital angular momentum to
the opening? Keep the reversible [COHERE2](COHERE2.md) Hamiltonian,
32² torus, N=96 at dt=1/64 and N=128 at dt=1/96. No imposed orbit,
hole, drive or fitted site. Positive P=.12 (between the two O3KH
pressures), m=(32/N)² exp(P−.5). No Maxwell or species interpretation.

## One breadth pass

Centre x,y in [−16,16). Initially filled square lattice. Add two
independent velocity fields, zero outside their rectangular packets:

* R: vx=.45 sign(x) on |x|<6, |y|<5. Shorter version of the G35
  release. The jump is in velocity, not mass.
* J(b): vy=+.45 in b−2<x<b+2, −9<y<−1; opposite velocity in the
  inverted rectangle. The two approaching streams start separated
  by two units along their flight direction. b=2.5 or 4. Reflect
  through x=0 to reverse the orbital sign. No curvature or steering.
  Even where R and J overlap launch speed ≤.45√2.

At N=96 run R (0), J(2.5) alone (1), R+J(2.5) (2), its reflection
(3), J(4) alone (4), R+J(4) (5), its reflection (6). Refine cases
0,1,2,3 only at N=128: the nearer grazing encounter is selected
in advance. No speed ladder. T=16, every 1/8, hard termination on
first full-step speed ≥1, with previous state and offending ID/time.
Use only strictly earlier samples. Truncated survivors are censored.
No new search if angular support looks speed-inaccessible.

## Scores

Same whole-pixel, conservative-envelope, nonspanning [O3KH](O3KH.md)
events as G35, width and area gates (radius .25, area .25), mutual
overlap identity. Report longest track (ties by peak clearance then
earliest), qualification interval and max d even on misses. Persistence:
same identity throughout t=8…16, area ratio ≤2. Require untruncated
replication and reflection, no persistent control, |ΔE|/E₀≤.001,
final mass above shelf ≥90%. No extrapolating past a hit.

Use [G35RIM](G35RIM.md) exact exposed arcs on single-loop frames.
On the longest track at sampled maximum exact area freeze unique
rim owners. Monitor their COM-relative specific angular momentum,
force and centrifugal terms and radial velocity through +1 if safe.
Compare the same labels in J alone and R alone and compare Γ on the
actual boundary against the stream-only field (only if defined).
Reflection maps the control labels too. Also report launch angular
momentum about the box centre; there is no globally conserved orbital
momentum on the torus. For a support signal require both signs to
beat the matched background in sign-adjusted Γ and specific angular
momentum, plus centrifugal/inward ≥.5 at peak where inward; inspect
the integrated balance separately. Test instantaneous speed feasibility
with the fixed-force requirement √(−mean radial force / mean(1/r))
and a strict lab-speed bound. No inference of sufficient stability
from a single frame. Save the longest combined track's replay (ties
by clearance then run order; closest approach if none).
