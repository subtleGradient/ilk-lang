# Grazing streams reduced the release opening

PROPOSED instrument, 2026-12-12. [Freeze](GRAZE.md) `4a44f98` ·
[11-arm receipt](shatter/graze.json) · [rim method](G35RIM.md).

**No combined arm produced a qualifying track.** Both offsets and
their reflections produced genuine but small bounded vacuum before
the first speed hit. Release alone produced a larger, qualified hole;
streams alone stayed filled. The streams did not supply a reproducible
rotating sheath. Stop here, without increasing launch speed.

## Frozen comparison

All angles and forces below are from samples strictly before the first
full-step speed ≥1. Both signs gave the same scalar outcomes to shown
precision. Radius is max sampled nearest-centre distance minus one; a
negative value with magnitude above .08839 rules out **all** empty
space at those times by the grid distance bound.

| N | arm | launch L | radius | qualified interval | speed hit |
|---|---|---:|---:|---|---:|
| 96 | release | 0 | .610 | 3.75–7.75 | 9.844 |
| 96 | streams b=2.5 | 45.14 | −.602 | none | none |
| 96 | both b=2.5 | ±45.14 | .193 | none | 8.719 |
| 96 | streams b=4 | 78.78 | −.590 | none | none |
| 96 | both b=4 | ±78.78 | .24952 | none | 8.625 |
| 128 | release | 0 | .584 | 3.875–7.25 | 10.667 |
| 128 | streams b=2.5 | 49.24 | −.629 | none | none |
| 128 | both b=2.5 | ±49.24 | .129 | none | 8.188 |

The b=4 miss is very close to the sampled radius cut of .25. A
larger between-pixel radius is possible. Near-offset launch L changed
because the strict packet inequality excludes on-edge columns at
N=96. No convergence claim. Launch L is the box-centred sum mΣ(xv−yu);
periodic boundaries do not conserve that observable. Maximum sampled
relative energy error 19.33 ppm or less, last sampled mass at or above
the shelf ≥95.6%. Streams-only runs finished at t=16. Every release
stopped early: no admissible persistence through 16, and no inference
about subsequent evolution.

## Post hoc: where did the angular motion go?

The frozen qualified-peak diagnostic has no combined track to work
on. Separately inspect **every** exact boundary loop at the fallback
replay time (maximum sampled clearance), retaining the original
classification. The near offset had two inversion-related pockets;
values below are per pocket. The wider offset had one elongated gap.
No possible-vacuum envelope spanned the domain. Across sampled times
exact nonempty vacuum areas occurred at 3–5.875 (near coarse),
2.625–5.875 (near fine), 2.875–6.25 (wide), well before the hits.
These are frame ranges, not identities.

| positive streams | t | area | Γ / background Γ | rim ℓ / background ℓ | support / inward |
|---|---:|---:|---:|---:|---:|
| near 96 | 4.125 | .271 | .129 / .012 | .013 / .045 | 10.7% |
| near 128 | 4.375 | .154 | −.105 / .013 | −.030 / .032 | 46.4% |
| wide 96 | 4 | 2.641 | .140 / .002 | −.130 / −.001 | 1.5% |

Reflection reverses Γ and ℓ. Γ is the integral around exposed support
arcs, compared to the streams-only mass-flux velocity on that same
curve. ℓ is mean angular momentum per unit mass about the COM of the
unique exposed parcel owners, compared to those **same labels** in the
control about their own COM. In the wide run Γ increased but those
owners' mean ℓ was opposite the streams. At the near offset neither
the Γ sign nor a gain in ℓ replicated. No combined support signal.

The exact radial identity for a fixed cohort is mean(r)″ =
mean[e·(a−a_cm)] + mean[vθ²/r], using the solver's discrete conservative
forces, not an ambient Bernoulli estimate. At the times above the
two terms were −.06457 + .00692, −.01120 + .00519 and −.15942 +
.00238. The corresponding quadratic terms in streams alone were
.00915, .00811 and .00025. The fine percentage rose because the
inward force got smaller, not because spin got stronger. The next
unit of integrated radial acceleration of these fixed labels predicted
Δmean radial velocities +.1065, −.0289 and −.0307; observed +.1083,
−.0290 and −.0300. Labels do not necessarily stay on the boundary.
For comparison the qualified release-only peaks had 0.52% / 1.56%
support at coarse / fine resolution.

## Does the speed ceiling alone forbid balance?

**Not established.** For any one observed set of positions and forces,
write V for its COM speed and w=1/r. For lab speeds below 1 the
quadratic support term is strictly below both
`max(w) (1−V²)` (velocity variance) and `mean(w) (1+V)²` (triangle
inequality). Even allowing a new COM velocity it is below `max(w)`.
The actual measured inward force includes pressure and attraction.
Across all combined frames with exposed loops, the largest inward
demand divided by the tighter fixed-COM ceiling was .301 (near
coarse), .181 (near fine), .434 (wide). None of 130 inward loop
samples including reflections was forbidden by these bounds. This
is a necessary test, not a construction. At maximum clearance,
uniform relative tangential speeds balancing the mean at unchanged
positions would be .281, .115 and .558 respectively. The realized
motion neither sustained the opening nor reliably transferred enough
angular momentum. No speed escalation.

## Replay

Run `python3 graze_view.py` in `shatter` for the saved `graze.npz`
close-up (96², b=4 positive, fallback t=4). `zoomK` is a packed mask
of whole empty pixels over the central 8×8 at t=K/8, pitch 1/32,
for ±1 time unit. It does not rescore the trial. `masks` covers the
full box at scoring pitch. Unpack on the last axis, y,x order.
`frameK` stores [x,y,u,v,ρ,ax,ay] with `idK` labels in the central
12×12 every .5 from t=2 to 6.

Copy `shatter/{graze*.py,cohere2.c,cohere2.py,g35_build.py,g35rim_build.py,g35rim.py,o3kh.py}`
to an isolated cake directory. Toolchain as in [G35](G35-RESULTS.md).
Under `nice -n 15 bash`:

```bash
set -e
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
python3 graze_build.py > graze.c
clang -O3 -std=c99 -Wall -Wextra -ffp-contract=off graze.c -lm -o graze
for n in 96 128; do
  for i in 0 1 2 3 4 5 6; do
    if (( n == 128 && i > 3 )); then continue; fi
    ./graze "$n" "$i" "$n-$i.hit" > "$n-$i.bin" 2> "$n-$i.log"
    python3 graze.py "$n" "$i" > "$n-$i.json"
  done
done
python3 graze_collect.py > graze.json
```
