# G35 half-speed refinement

**Spatial resolution matters more than another step halving here.**
All 24 measurements give one bounded track, entirely before the first
speed hit. All six trajectories exceed c by t=10. The opening and
subsequent loss of qualification are robust; the lifetime, timing of
peak clearance and speed limit crossing are not spatially settled.

## Freeze before launch

New convergence block, separate from [G35](G35.md) and its
[speed amendment](G35-SPEED.md). Case 5 only: U=.45, S=.20, P=.16,
L=32; unchanged finite-range law, Verlet, no clamps. Cross N=96,128,160
with dt=1/96,1/192 through t=10. All three grids have cell faces at
x=−8,0,8 and y=±6 relative to centre; check 3/16 of mass released,
total mass 1024 exp(−.34). Unit kernel support is 3,4,5 spacings;
at the cutoff both weight and gradient vanish.

Record first |v|≥1 and peak over full steps; after first hit interpret
only as Newtonian diagnostics. Compare sampled energy drift (gate .001),
longest G35 track endpoints, duration, peak radius and mean spin. Cross
output intervals 1/32 and 1/8 on the same states with detector pitches
1/8 and 1/16, rescaling pixel padding and area, same physical gates.
Report differences at fixed other settings; no extrapolation from a
single step halving. End of qualification does not imply closure.

## Measured differences

Fine readout (pitch 1/16, every 1/32). Radius = sampled empty radius,
spin = track mean, speed = maximum through 10. Last column is maximum
sampled relative energy error in ppm.

| N | 1/dt | first–last qualified | duration | radius @ t | spin | first ≥c | speed | ppm |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|96|96|4.59375–9.50000|4.90625|.82082 @ 7.53125|.09255|9.77083|1.03992|4.22|
|96|192|4.59375–9.50000|4.90625|.82081 @ 7.53125|.09254|9.76563|1.03989|1.06|
|128|96|4.09375–9.40625|5.31250|.81771 @ 6.43750|.09753|9.64583|1.15375|4.53|
|128|192|4.09375–9.40625|5.31250|.81774 @ 6.43750|.09753|9.64583|1.15398|1.13|
|160|96|3.78125–9.37500|5.59375|.80590 @ 6.81250|.09793|9.52083|1.10858|4.65|
|160|192|3.78125–9.37500|5.59375|.80594 @ 6.81250|.09793|9.51563|1.10852|1.16|

* **Step:** All paired endpoints agree at the sampled times. Across
  readouts peak radii differ by <.00005, mean spins by <.00002.
  First speed hits agree within one fine step, energy drift falls
  about fourfold. This supports temporal stability at this precision.
* **Grid:** At dt=1/192 fine-readout duration grows by .40625 then
  .28125, mainly earlier onset. First speed hit advances by .120 then
  .130. Peak radius stays within .015 across grids but its time reverses
  direction. Mean spin remains positive and below the original .10
  magnitude gate, close enough that a continuum miss is uncertain.
  This single sign cannot test shear benefit. All launches verified
  the same released fraction. Mean initial kernel density still shifts
  .71543 → .71263 → .71205 (target exp(−.34) ≈ .71177), changing E₀
  from 41.627 to 40.841. Equal mass does not fix quadrature error.

Duration by readout (identical at both steps):

| N | pitch 1/8, every 1/8 | 1/8, every 1/32 | 1/16, every 1/8 | 1/16, every 1/32 |
|---:|---:|---:|---:|---:|
|96|4.75000|4.75000|4.87500|4.90625|
|128|5.00000|5.15625|5.25000|5.31250|
|160|5.12500|5.28125|5.50000|5.59375|

Denser output adds 0–.15625; finer pixels add .125–.375. At N=160
and every 1/32, changing pitch alone moves first detection from
4.0625 to 3.78125. Smaller pixels reduce the clearance needed to
certify a whole pixel and change where distances are sampled. These
are measurement shifts, comparable to the last grid increment.
The common full-step subluminal window through 9.5 contains every
last qualified frame, not necessarily the next negative sample.

## Replay

Freeze `94df022`. Copy `g35ref*.py`, `g35_build.py`, `g35.py`,
`cohere2.c`, `cohere2.py` and `o3kh.py` from `shatter` to an empty
cake directory. Under `nice -n 15 bash` (Apple clang, system Python,
NumPy 2.0.2, SciPy 1.13.1):

```bash
set -e
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
python3 g35ref_build.py > r.c
clang -std=c99 -O3 -ffp-contract=off -Wall -Wextra r.c -lm -o r
for rate in 96 192; do
  for n in 96 128 160; do
    mkdir "$n-$rate"
    (cd "$n-$rate" && ../r "$n" "$rate" > frames 2> speed)
    python3 g35ref.py "$n" "$rate" > "$n-$rate.json"
  done
done
```

Executed with two single-thread lanes (one per rate), then streamed
analysis with the same concurrency. [Receipt](shatter/g35ref.json)
collects the six JSON objects sorted by N then rate. SHA-256 covers all
321 native frames; `first_sonic` is [t, parcel, speed], detector `peak`
is [t, certified area, spin, radius, x, y]. Detector skips a half-unit
tile only if centre distance plus half-diagonal rules out every
possible-vacuum pixel. Compared against exhaustive torus queries at
t=5,7,9.5 for both pitches. `final_d_upper` includes pixel padding.
