# G35 — shear and release

[Freeze](G35.md) `c87fbf8`, [speed amendment](G35-SPEED.md) `1de3423`,
[receipt](shatter/g35.json). PROPOSED finite-range material, P=.16.

**Shear changed the sense of rotation but did not extend the qualified
hole.** At half speed the release opened a bounded vacuum while every
parcel was still below c. The same single track met the area and radius
tests from t=4.75 to 9.5 with either sign of shear or none. The measured
annular motion kept the sign of S throughout, but its mean magnitude
.089 missed the .10 spin gate. No track persisted from 8 through 16.

| U | N | shear magnitude | longest duration | peak empty radius | mean signed tangential speed |
|---|---:|---:|---:|---:|---:|
| .45 | 96 | 0 | 4.75 | .792 | +.00007 |
| .45 | 96 | .20 | 4.75 | .794 | ±.08893 |
| .90 | 96 | 0 | 11.375 | 3.103 | +.00007 |
| .90 | 96 | .40 | 8.875 | 2.826 | ±.14504 |
| .90 | 128 | 0 | 12.125 | 3.324 | −.00004 |
| .90 | 128 | .40 | 8.25 | 2.799 | ±.16532 |

**Speed limitation.** No release stayed subluminal for the whole run.
At U=.45 the speed bound held at every full step through t=9.75.
The first ≥c step was t=9.765625 with shear and 10.65625 without.
At 9.625 the largest sampled empty radii had fallen to .203 with shear
and .222 without, below the .25 cut. At 9.75 both still had true vacuum
(.150 and .170). Thus we observed contraction below the detector cut,
**not** full closure in the common subluminal window. The complete
trajectories fail the amended speed test; equality of these sampled
durations does not establish equality of physical lifetimes. No refinement
of this amended block. `post_track` gives [time,max d,total witness area].

**U=.90 is mechanism only.** First speed hits for no shear / shear
were 14.719 / .453 at N=96 and .792 / .313 at N=128. The sheared
tracks were 2.5 and 3.875 shorter than at rest. Both signs passed the
spin criterion. These are longest connected tracks, not last vacuum:
there were 3–6 tracks per release, with smaller empty regions still
present at t=16 in the runs without shear. The sheared cases had full
coverage then. Shear adds kinetic energy and can deform the opening;
annular velocity includes the shear itself. This does not isolate
rotation as a cause of shorter duration.

Both shear-only controls stayed filled. No spanning exclusion in
witness frames. Maximum sampled relative energy error 23.46 ppm;
≥93.16% of mass finished at or above the shelf in each run.
All 9 releases were replayed with first-hit telemetry; all output
frames matched byte for byte. No additional high-speed launch.

## Replay

`python3 g35_view.py g35-128-0.npz` in `shatter` plays a terminal
view of all 129 certified whole-pixel vacuum masks for the longest
event, including competing holes, with the selected track's measurements.
Each NPZ also stores `track` and `peak` in receipt format
`[time,area,mean tangential speed,empty radius,x,y]` (coordinates
0…32), and `frameK` = native `[x,y,u,v,ρ]` with parcel indices `idK`
at time K/8. Cutouts within ±6 of the peak centre, stride .5 over
±2 time units, give full support context for the inner 10×10.
The packed masks use y,x order, little y at bottom, unpack axis 2.
Also saved: `g35-96-2.npz` (longest sheared track) and `g35-96-5.npz`
(positive half-speed shear; only through frame 78 is subluminal).

For full replay copy `shatter/g35*.py`, `cohere2.c`, `cohere2.py`
and `o3kh.py` into an isolated cake directory. Same toolchain as
[O3KH](O3KH-RESULTS.md). Under `nice -n 15 bash`:

```bash
set -e
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
python3 g35_build.py > g.c
clang -std=c99 -O3 -ffp-contract=off -Wall -Wextra g.c -lm -o g
for n in 96 128; do
  for i in 0 1 2 3 4 5 6 7; do
    if (( n == 128 && i >= 3 )); then continue; fi
    ./g "$n" "$i" > "$n-$i.bin" 2> "$n-$i.speed"
    python3 g35.py "$n" "$i" > "$n-$i.json"
  done
done
python3 g35_collect.py > replay.json
```

Cases 0–3 are release alone, positive and negative shear with release,
shear alone; 4–7 halve those velocities. SHA-256 covers the native
trajectory. `first_sonic` is the first full-step hit [time, parcel ID,
speed] or null. No limiting operation changes the state.
