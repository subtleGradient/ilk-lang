# Smooth contact release: conditional instrument

## Frozen before execution

Plant two material traction-free faces at the origin at time zero. Zero other
stresses, planar 1D, units ρ₀ = c₀ = 1. Measure the separation D by reflection
of the right solution. No inference about whether contact splits.

- Initial pressure k x² and velocity g x on |x| ≤ 1/16. Cross each of
  S (P = ρ − 1/2) and K (P = 1/2 + log ρ) with (g,k) = (1,1),
  (1/2,1), (1,1/4), (2,1). Sound speed at P = 0 is respectively
  a_b = 1 and exp(1/4).
- Uniform initial characteristic labels, N = 128, 256, 512, 1024 intervals
  on the right. March to the last label without imposing any distant boundary.
  Trapezoidal characteristic intersections and material face transport;
  cubic Hermite sampling of face position using face velocity. No acceleration
  input. Apply the prediction only to the output: R = D/(a_b g t²).
- First compare at **each fixed time** t = 2⁻⁵, …, 2⁻¹⁰. Require positive
  gaps, each successive absolute intergrid difference in R less than half
  the preceding one, and final difference < 0.0001. Zero differences
  do not establish convergence.
- Only after that gate, require on the finest grid that |R−1| falls with
  every time halving and ends below 0.01 in every case. Report failures;
  no coefficient fit or extrapolation.
- Stop unresolved on loss of finite state, positive pressure inside,
  forward characteristic or face time, ordered mesh, or time coverage.
  Preserve the last valid front with the failure context. No continuation.

## Separate signed-law control, frozen after the first strict stops

The first strict attempts at (g,k,N) = (1,1,128) stopped in both laws
at (j,i) = (1,0), before any trajectory sample. Retain the strict test
on all grids. Separately start afresh using the stated analytic S and K
functions on **all ρ > 0**, including tension, as a mathematical control
only. This changes the interior domain, not the zero-pressure face condition.
Use identical grids, times and numerical gates. Check positive finite density
and sound speed, and report minimum interior pressure. Never resume a
stopped front. Signed results cannot pass the strict test.

## Result

**The coefficient is supported for the signed equations. With nonnegative
interior pressure the two-face calculation stops unresolved, before the
first face advance.** The first protocol was frozen at `58d7ff7`; the
signed control at `d9aaeda`.

The [instrument](shatter/smooth_opening.py) transports u ± H on dx/dt = u ± a,
where H = ∫ a d log ρ from the zero-pressure state. S gives H = log(1+2P);
K gives H = 2a_b(1−exp(−P/2)). A row follows one incoming minus ray.
At each interior crossing the two transported values determine u and H;
the intersection uses the average endpoint speed on each ray. At the face,
H = 0 fixes the outgoing invariant equal to the incoming one. Intersect
the incoming ray with the moving face using the endpoint mean material
velocity. The face speed is thus measured from the solution, with no
prescribed acceleration. N controls both initial spacing and arrival times.

**Strict stops: 32/32.** At the very first crossing, the plus ray from
the origin carries zero, and the minus ray from Δx carries gΔx−H(kΔx²).
So the required H is (H(kΔx²)−gΔx)/2 < 0 for sufficiently small spacing,
independent of the intersection quadrature. In fact the same sign occurs
on the ray from the origin for *any* sufficiently small fixed incoming
label, not just the first grid point. Refinement cannot supply a missing
interior evolution. No strict gap or convergence score exists.

**Signed control.** All 48 fixed-time comparisons passed. Absolute successive
grid differences in R shrank by factors 3.94–4.18; the largest 512→1024
difference was 1.58×10⁻⁵ or less. Then, on N = 1024, every time halving
reduced |R−1|. Selected R values and minimum interior P over the entire
computed mesh (including arrivals beyond the sample window):

| Law | g | k | 1/32 | 1/128 | 1/512 | 1/1024 | min P |
|---|---:|---:|---:|---:|---:|---:|---:|
| S | 1 | 1 | .953823 | .988325 | .997072 | .998533 | −.01349 |
| S | .5 | 1 | .914737 | .978557 | .994629 | .997310 | −.00583 |
| S | 1 | .25 | .984586 | .996107 | .999024 | .999511 | −.01491 |
| S | 2 | 1 | .969582 | .992240 | .998049 | .999022 | −.02846 |
| K | 1 | 1 | .963211 | .990771 | .997690 | .998844 | −.02226 |
| K | .5 | 1 | .930166 | .982509 | .995624 | .997810 | −.01019 |
| K | 1 | .25 | .988860 | .997205 | .999301 | .999650 | −.02371 |
| K | 2 | 1 | .977825 | .994417 | .998601 | .999300 | −.04619 |

Receipts: [S on tosh](shatter/receipts/smooth-opening-S.json),
[K on cake](shatter/receipts/smooth-opening-K.json). Gap rows follow N,
columns follow t. Saved front tuples are (t,x,u,a); step j and label i
identify the proposed crossing. Replay from a fresh remote scratch directory
with `nice -n 15 python3 smooth_opening.py S > S.json` (or K). Exit 1
includes unresolved cases; the JSON distinguishes stops from failed scores.

## Face sign obstruction (follow-up, no change to frozen scores)

For smooth one-sided fluid traces at positive time, Euler at a material
face gives P_x = −ρ_b x″. The proposed initial rightward acceleration
of the right face thus requires P_x(x_R⁺) → −ρ_b a_b g. On the left,
P_x(x_L⁻) → +ρ_b a_b g. Both point **down in pressure into the fluid**:
P(x_R+δ) and P(x_L−δ) are negative for sufficiently small δ > 0 at
each sufficiently early positive time. These are post-split traces,
not the zero gradient of the initial profile.

Conversely P ≥ 0 with zero face pressure requires P_x(x_R⁺) ≥ 0 and
P_x(x_L⁻) ≤ 0, hence D″ ≤ 0. From D(0) = D′(0) = 0 this precludes
positive opening while those assumptions hold. This argument does not
differentiate the little-o remainder. A smooth nonnegative-pressure
single split with these material faces is incompatible with the proposed
opening, not merely difficult to resolve.

**Direct sign test.** On the signed control, record the last interior
intersection before each right face arrival (i = 1−j). All 15,360 such
pressures were negative. At each original sample time linearly interpolate
the adjacent positions and pressures in time, then form P/(x−x_R) using
the simultaneous Hermite face position. All 192 right secants were negative,
and left ones positive by reflection. At N = 1024 and t = 1/1024,
−P_x/(ρ_b a_b g) estimated this way ranged from 0.99193 to 0.99894.
No acceleration or Euler gradient entered this measurement.

Run `nice -n 15 python3 smooth_opening.py S sign` (or K) for
[S sign data](shatter/receipts/smooth-sign-S.json) and
[K sign data](shatter/receipts/smooth-sign-K.json). The original gap
receipts use the instrument at `9af8301`.
