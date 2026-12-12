# The first MEET opening fails the fixed-kick mesh test

**Reject this instrument for evidence.** The nominal .2 field for
12102 already reaches **1.015423c at (½, ½, ⅜)**, a vertex on the
8³ grid, before a single step. The original 4³ discretization missed
that speed violation. Resolving the time of release more precisely
on the coarse grid cannot repair the launch.

[Frozen comparisons](MEET-MESH.md) (`02164c3`) · [original result](MEET-RESULTS.md)
· [driver](shatter/meet_mesh.py) · [49 runs on cake](shatter/receipts/meet-mesh.jsonl)
· [scorecard reader](shatter/meet_mesh_report.py).

## Launch from zero strain

All four original .2 recipes have explicit counterexamples. The
three peak columns are maxima on nested point grids, not bounds
from the moving solver. The two independent midpoint rms estimates
agree within 6×10⁻¹⁷.

| Seed | Field rms | Peak /16 | /32 | /64 |
|---|---:|---:|---:|---:|
|12101|.201746|1.19416|1.23336|1.24395|
|12102|.190553|1.01542|1.04628|1.05537|
|12103|.200160|1.13985|1.17563|1.17563|
|12104|.215071|1.20364|1.20364|1.22079|

For 12102 the multiplier is `.2 / 6.648242392303169`. At nominal .2
the coarse aligned K₀=.020 exceeds the field integral .018155249 by
10.16%. The .15 comparison multiplies the same field by ¾; the
integral becomes .010212328 and the /64 sampled peak .791525.
No amplitude was changed after a speed failure.

## The body diagonal matters

A cyclic permutation preserves the tetrahedral subdivision. At n=4,
.2 it reproduces the .0625 release, the .070 volume within 3×10⁻¹⁶
and the same relative work. A quarter turn of the same cube around
z changes the body diagonal. With the same field and walls the
rotated mesh remains intact at .070. This is a *discrete* comparison;
neither run can establish speed admissibility of the .2 field.

The same reversal occurs at **.15** with both orientations below
the parcel-speed gate. Refining 4→6 at fixed orientation advances
release by .036 (72 time steps) and gives **40.2×** the volume and
**6.19×** the work at .090. At n=6 the signed gap is growing from
.085 to .090 while relative kinetic energy falls: cumulative net
work can decline without a closure. The comparison deliberately
includes the different time spent open.

**The last spacing pair fails all three quantitative gates.**
For n=6 versus 8 at .15 the onset differs by .0165, V by +66.3%
and W by +26.0% relative to n=8 (limits .001, 10%, 10%).
The aligned opening persists in sign but the volumes are not
monotone, so there is no defensible extrapolated volume here.

The most discriminating rotation is **n=8, .15**. Both diagonals
sample the same launch energy to roundoff and the same peak .76157c.
A quarter turn delays release by .0055 and reduces V by 17.6% and
W by 42.6%. Matching total energy therefore does not remove the bias.
At n=4 the aligned and turned quadratures overstate K₀ by 10.16%
and 12.11%; n=6 aligned overstates it by 3.27%.

Adding an aligned layer of resting material leaves both n=4 onset
times unchanged and moves V and W by <.008%. A half-cell translation
of that padded lattice removes both openings in these windows.
The shifted quadrature overstates K₀ by 7.09% and the walls also
move; the rotation comparison holds the walls fixed.

### Matched clocks, not first drifts

All V and W entries below are ×10⁻⁶. The early/target clocks are
.065/.070 for .2 and .1, .085/.090 for .15. Zero denotes intact to
roundoff. A stopped trajectory has **no** later measurement.
Default dt=.0005; onset is the first all-six decision, resolved
to a step. All rows use seed 12102.

| Nominal | n | Layout | Onset | Early V | Early W | Target V | Target W |
|---|---:|---|---:|---:|---:|---:|---:|
|.2|4|aligned|.0625|1.70004|.335697|16.7480|3.66526|
|.2|4|cycle|.0625|1.70004|.335697|16.7480|3.66526|
|.2|4|90°|none|0|0|0|0|
|.2|4|padded|.0625|1.70007|.335704|16.7482|3.66535|
|.2|4|padded + h/2|none|0|0|0|0|
|.2|6|aligned|.0350|—|—|—|—|
|.2|8|both diagonals|speed at 0|—|—|—|—|
|.15|4|aligned|.0830|.805934|.122500|10.4909|1.71481|
|.15|4|cycle|.0830|.805934|.122500|10.4909|1.71481|
|.15|4|90°|none|0|0|0|0|
|.15|4|padded|.0830|.805967|.122509|10.4913|1.71495|
|.15|4|padded + h/2|none|0|0|0|0|
|.15|6|aligned|.0470|361.097|16.8988|422.131|10.6106|
|.15|8|aligned|.0305|238.877|7.20019|253.901|8.42424|
|.15|8|90°|.0360|195.718|4.45699|209.225|4.83706|
|.1|4, 6|aligned|none|0|0|0|0|
|.1|8|aligned|.0495|10.8002|.843806|20.4186|1.52914|

The weak control itself changes classification: .1 opens only at
n=8 by .070. Minimum pressure for n=4/6/8 is +.00665/−.08652/−.14335;
negative pressure alone did not imply opening.

### Time and detector errors

Aligned grids; target values again ×10⁻⁶. At n=8, .15 halving dt
changes V by .0063% and W by less than .0004%. The large differences
across lattices cannot be attributed to this time-step difference.

| Nominal | n | dt | Onset | V | W |
|---|---:|---:|---:|---:|---:|
|.2|4|.0005|.0625|16.7480|3.66526|
|.2|4|.00025|.06225|17.7545|3.87038|
|.2|4|.000125|.06225|17.7559|3.87081|
|.15|4|.0005|.083|10.4909|1.71481|
|.15|4|.00025|.083|10.4934|1.71540|
|.15|8|.0005|.0305|253.901|8.42424|
|.15|8|.00025|.0305|253.917|8.42421|

Detector-only variation at fixed dt=.0005. Raster V ×10⁻⁶;
the last two columns give the first positive sample for each
output interval. Both cadences include both comparison clocks,
so the matched readings are identical at a given pitch.

| Nominal | n | 1/64 | 1/128 | 1/256 | .001 | .005 |
|---|---:|---:|---:|---:|---:|---:|
|.2|4|16.7760|16.7545|16.7500|.063|.065|
|.15|4|10.5109|10.4949|10.4923|.084|.085|
|.15|6|422.956|422.358|422.187|.048|.050|
|.15|8|255.623|254.274|254.011|.031|.035|
|.1|8|20.4778|20.4579|20.4300|.050|.050|

### Controls and limits

* 34 primary runs: 14 completed openings, ten intact, ten speed
  stops. Seeds 12101/3/4 at .2 again fail at launch on both grids.
  For 12102 at .2, n=8 also fails at launch with dt/2. At n=6
  the first split passes the sign check but reaches 1.000370c at
  .061, step 122, near (.5450,.4018,.4361); its tie stays below c.
  Last valid frame: `cake:~/ilk-lanes/amt-mesh/proto/amtflow/shatter/receipts/meet-mesh-12102-0.2-6-base-0.0005-True.npz`,
  step 121. The other speed stops have only pre-kick rest.
* All 15 tied controls matched the trigger, with zero relative work,
  zero jump and matched |V| ≤8.89×10⁻¹⁶. Four rest controls stayed
  intact (peak ≤4.88×10⁻¹⁵). Pin drift/speed were zero and mass
  error ≤8.89×10⁻¹⁶. Worst driven energy error was 14.52 ppm or less.
* All completed splits visited negative pressure, triggered with
  weakest normal tension ≥.0003339 and maintained positive normal
  jumps. At .15 the aligned minimum jump at .090 is .000233, .01245,
  .01384 for n=4,6,8. All target works were positive, within .060%
  of relative kinetic energy. The rim and bulk volumes agree within
  1.14×10⁻¹⁵; worst target raster errors at the three pitches are
  .679%, .193%, .056% or less. These small readout errors do not
  rescue spatial convergence.

Keep downstream evidence blocked. A new freeze needs an independent
field-wide speed check and separation physics with a physical area
or length scale independent of the first mesh patch. This test
isolates a numerical failure, not a falsification of AMT.

## Reading the measurements

The nominal rms labels refer to the original 4³ lumped-mass rule, not
to a per-run target. Multiplying the same gradient by the same constant
fixes the physical impulse field. **K₀** is the kinetic energy actually
sampled; the integrator's relative error uses that denominator. For an
independent norm, the product envelope and each cosine give at most
frequency 3 per coordinate after differentiation. The squared gradient
has frequencies ≤6. Both midpoint grids integrate it exactly up to
roundoff (no nonzero mode is a multiple of 32 or 64). This argument
does not make the sampled *peak* exact.

**V** is missing volume in unit-cube volumes, including in the larger
box. **W** is integrated internal work in the relative coordinate,
not fracture work. At a simple split the center has three child
elements on each side. Sum their forces separately at the full-step
endpoints, including the intact endpoint just before release. For tip
masses m₀,m₁ and separation d=x₁−x₀, the kinetic check is
`½ m₀m₁/(m₀+m₁) |ḋ|²` since relative velocity starts at zero.
Geometry uses the common rim area times the normal tip separation
divided by three. The raster instead subtracts the two linear tip
tents on a rim-plane grid and integrates absolute thickness. This
tests readout sensitivity, not global non-overlap.

## Reproduce

From the repository root:

```sh
tools/ilk-remote --lane amt-mesh --no-merge --fetch proto/amtflow/shatter/receipts/meet-mesh.jsonl cake -- nice -n 14 ilk-python proto/amtflow/shatter/meet_mesh.py
python3 proto/amtflow/shatter/meet_mesh_report.py
```

The driver uses one numerical thread and a 2 GiB RSS watchdog on
cake (address-space limit on Linux). MEET has no mesh or observation
API: the adapter binds mesh, pin mask, fixed launch scale, energy
denominator and end step in a private copy of the imported `run`
function, with checked source anchors for two observation sites.
The unmodified function is run separately for the baseline; the
driver requires identical peak, trigger, entire gap/jump trace and
heat. That check passed; peak RSS was 273,858,560 bytes. The receipt
records source hashes, environment, launch
quadratures and per-case scores, not a state history. Raw signs at a
failed gate are not continuations.

## For Binyamin — draft, unsent

We tested whether a fast disturbance from rest can open space under
our zero-cost, tensile release rule. We expected an opening attributed
to the medium to survive a rotation of the discretization. The coarse
mesh missed an excessive launch speed, and even for the weaker drive
the gap depended on the lattice diagonal. Our first suspect is the
sampling and the restriction to pre-existing triangular paths. What
continuum quantity should control separation and its physical area
independently of those paths?
