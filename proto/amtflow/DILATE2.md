# DILATE2 — release collisions in a tensile parcel sheet

2026-12-12 · [Work order](../../.tasks/task-dilate2.md) ·
[Original freeze](DILATE2-FREEZE.md) `573947c` ·
[Lower-drive freeze](DILATE2-LOW.md) `d0c47b9`

**Transient enclosed vacuum, no persistent gap.** The aligned pair
opened a nonspinning gap at both resolutions. A sub-cell translation
removed it at both. No track reached the final 12-unit window intact,
so late area drift is undefined, not zero. The result does not establish
collision-specific formation or self-binding.

## Initial screens

At N=60 through t=32, maximum nearest-center distance d and count of
frames with at least one whole empty pixel (129 frames per run):

| Mean density | U=.65 d / frames | U=1.15 d / frames |
|---|---:|---:|
| .49 | 1.810 / 69 | 2.086 / 52 |
| .55 | 2.202 / 54 | 1.737 / 27 |
| .59 | 1.190 / 1 | 1.223 / 5 |
| 1 | .690 / 0 | .905 / 0 |

**The .55/.65 pair made a transient enclosed gap.** From t=13 to
16.25, 14 consecutive samples passed the area, radius and enclosure
tests. Maximum witness area 11.25 at 14.5, maximum empty-disk radius
1.202 at 16. Peak location went from (10.938,10.062) to (9.688,10.062);
it switched between lobes, so this is not a material velocity. Band
spin changed sign and stayed below .012 in magnitude. Initial measured
pressure −.09271; kinetic energy 19.034 versus stored 1.659. Initial
speed reached 1.399 (above c). At 32 even the upper bound on nearest
distance was .743+.089<1: the sheet covered the whole box again.
The .49/1.15 event at qualifying scale lasted only a single sample.
The [peak snapshot](shatter/dilate2_peak.npz) preserves N=60 .55/.65
at t=16 (`xyuv`, four binary64 columns); nearest center to
(10.3125,9.9375) was 2.202318 units away.

## Controls and lower-drive tests

At .55/.65 through t=48 (ambient uses 1/.65), each entry is
peak d / longest qualifying duration / d at 48:

| Launch | N=60 | N=80 |
|---|---:|---:|
| Pair | 2.202 / 3.25 / .604 | 2.134 / 1.50 / .492 |
| Translated | 1.383 / — / .664 | 1.769 / — / .769 |
| Left | 2.742 / 12.75 / .856 | 1.653 / — / .894 |
| Right | 2.742 / 12.75 / 1.094 | 1.653 / — / .954 |
| Rest | 1.827 / — / 1.761 | .789 / — / .789 |
| Ambient pair | .690 / — / .389 | .490 / — / .322 |

The refined aligned track ran t=16.25–17.75 with |spin|<.007.
Both aligned and shifted pairs at both N had d+PAD<1 at 48, ruling
out any residual vacuum then. Aligned final mass fractions at or above
b were .537 and .375. All 26 trajectories passed the numerical books:
worst sampled relative energy change <1.03×10⁻⁴, momentum change
<2×10⁻¹³. The 48-unit runs extend two screen recipes, not independent
replications. Computed on tosh, GCC 16.2.1, nice 15, ≤2 CPU workers.

At N=60 either single packet gave a **longer** track, t=9–21.75,
than the pair. Neither survived to the final window. Translating just
the pair by (.137,.219) removed its qualifying event.

The unexcited .55 lattice is stationary by exact inversion symmetry.
At N=60 its computed initial maximum acceleration was 5.10×10⁻¹⁵.
By t=48 kinetic energy rose from zero to 1.300 as internal energy fell
from 1.659 to .359. Fully 47.4% of parcels had another center closer
than half the original pitch; 47 frames had witness pixels. This is
consistent with roundoff exciting a tensile lattice instability, not a
measured physical nucleation rate. It defeats the assumption that a
negative-pressure initialization alone ensures a quiet metastable bath.

The six lower-drive pairs gave no qualifying disk even once. Maximum
d for .49/.52/.55 was 1.625/1.727/.989 at U=.12 and 1.658/1.433/1.335
at U=.30. At .49, 103 and 102 frames respectively had empty pixels:
frequent small gaps did not meet the prescribed size. No second
refinement block was triggered.

## What is being tested

The [COHERE2 model](COHERE2.md) is a proposed finite-range Hamiltonian
realization of the constant-K bulk pressure, not an AMT vacuum law. We
change the mass per parcel **uniformly**. No hole is seeded. Each
elliptical packet is initially curl-free, with a half-unit strip at rest
between the supports. The velocity points toward its own packet center,
so the facing sides pull apart. This launches releases as well as
compressions; these are not pure traveling eigenmodes. Only the initial
velocity is prescribed. No floor, altered force, drag or void switch.

The imposed mean density is fixed by mass and periodic area. Below
`b=exp(−½)` the uniform state stores energy and is tensile, but the
bulk derivative `dP/dρ=1/ρ` stays positive. Particle clumping can still
release energy: spatially averaged density and the density seen at
parcel centers need not agree. Fixed kernel range and a resolution-
dependent self term `7m/π` make microstructure a competing explanation.
An enclosed support gap means exactly zero reconstructed density there,
not just low pressure. A sub-threshold witness can be smaller than the
required cavity or connected to an extended crack. Failure of a track
does not alone imply the entire vacuum disappeared.

## Reproduction

Use a fresh scratch directory on tosh, copy the four `dilate2` scripts
from [shatter](shatter/) and extract **only** the two upstream files
from the repository with `git archive bccdd8e proto/amtflow/shatter/cohere2.c proto/amtflow/shatter/cohere2.py | tar -xf - --strip-components=3 -C "$scratch"`.
The [build driver](shatter/dilate2_build.py) produces a separate C file
with changed box, initialization, clock and stop time. The
[scorer](shatter/dilate2.py) imports the original detector, resizing
only its box, grid and grid count. With the cavity Python environment
on PATH, run serially or at most two lanes concurrently:

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 15 python3 dilate2_build.py
nice -n 15 gcc -std=c99 -O3 -ffp-contract=off dilate2.c -lm -o dilate2
for u in .65 1.15 .12 .30; do
    nice -n 15 bash dilate2_run "$u"
    nice -n 15 python dilate2.py *-"$u"-32
done
for n in 60 80; do
    nice -n 15 bash dilate2_run "$n" .55 .65
    nice -n 15 python dilate2.py "$n"-*-.65-48
done
nice -n 15 python dilate2_collect.py
```

[Receipts](shatter/dilate2.jsonl) include trajectory hashes, energy
and momentum diagnostics, density min/mean/max and mass fraction ≥b,
distance extrema and every qualified track `[t,area,spin,d−1,x,y]`.
Names are N-mode-density-U-end; modes 0/1/2/3/4 mean rest, left,
right, both, translated both. `best` is the largest persistent mean
area or zero. [Collector](shatter/dilate2_collect.py) applies the
cross-run comparison and adds post-screen microstructure diagnostics:
initial maximum acceleration and final nearest-neighbor spacing relative
to lattice pitch. Results are sampled every ¼, not continuous lifetimes.
