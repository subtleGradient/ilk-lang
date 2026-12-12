# RECORD3 — can a recipe replace a movie?

Engineering controls only. Replay the [selected compact MEET history](MEET-RESULTS.md#replay)
and the [prescribed octahedron](MATERIAL-FACES.md#prototype-and-falsifier).
This is a single mesh epoch for each of two fixed generators. The
[storage task](../../.tasks/task-shatter-store.md) owns tiers, eviction and amtstream integration.

## Evidence — 2026-12-12

**Exact within each build on cake and tosh.** Both regenerated all 17
frames, the event and conservation traces, the 30-step gap suffix and
eight post-checkpoint frames. Both controls passed both comparators.
The deliberate loss of seams at recontact failed replay on both hosts,
even with the same coordinates, as did the out-of-tolerance velocity.

Across builds, MEET released parent 774 at .06225 and ended separated
at .070 with missing volume 1.775454459429504e-5 on both. Final heat
was 9.861715232174157e-6 on cake and 9.861715232174162e-6 on tosh;
maximum relative energy errors were 1.96919557304831e-6 and
1.969195573714444e-6 respectively. These book differences pass close,
but the full states have different hashes. **Do not assume cross-build
bit identity or full-field closeness.** The manufactured states did match
across builds, retaining mass 4/3, momentum (1/6, 1/3, −1/3) and kinetic
energy .09375 through release, opening, recontact and reopening.

Bytes on disk (compressed epoch plus a separate recipe). The MEET epoch
includes the extra restart sample; the compact reference has only 17 frames.

| CPU build | Control | `run.json` | `epoch.npz` | Compact reference |
|---|---|---:|---:|---:|
| cake arm64, Python 3.14.10, NumPy 2.5.4 | MEET | 1,133 | 3,862,086 | 4,711,690 |
| cake | faces | 1,028 | 1,862 | — |
| tosh x86_64, Python 3.12.16, NumPy 2.5.5 | MEET | 1,133 | 3,862,236 | 4,711,970 |
| tosh | faces | 1,028 | 1,861 | — |

SHA-256 pairs (recipe, then hash of concatenated reconstructed state
hex digests in step order):

```text
cake MEET  23e876266c18f732f9791928af29412d556d7b896377fa48a234ee96d6608df3
           f069adb692a9ab151d0f295a7be2c9cd1cd03f1b4ad982a991e30a4e2032a2f7
cake faces 713c65414aecf159ae3f6d52fbd23fa00f35c314ab06ab4a3ccc2fb21ab17eca
           13a010aca84f96b9995f2dea1543d868ea190a3642e2e619a4d360b7fc16d5ca
tosh MEET  9a644db6749b8c1f230685dbc0048d56fee236e182c8cab7fa94e94814723945
           b6559980bb2b0f57f9c3abfd54e270f59200dec5b52bf8c94acbc8d551c2819c
tosh faces 4e8c0f77f93084e6f6904fac3f793f0432664ed7d5005aaa3b7df24449cb7e71
           13a010aca84f96b9995f2dea1543d868ea190a3642e2e619a4d360b7fc16d5ca
```

## Replay contract (frozen before execution)

* **Exact**, required within each CPU build: same sample indices, fields and
  SHA-256 over the sorted field names, dtype strings, shapes and C-order bytes
  of each reconstructed state, including static inputs. Hashes concern
  uncompressed values, not ZIP headers. No nonfinite values.
* **Close** comparator control: same keys, shapes, dtypes, time, connectivity
  and seams. Every floating value must satisfy
  `abs(a-b)/max(abs(a),abs(b)) < 1e-6` unless both are zero, which agrees
  exactly. No small-value exemption. The same criteria apply to the books.
  Neither close nor cross-machine agreement can rescue an inexact same-build
  CPU repeat. No GPU claim.
* In both modes require the same discrete events. MEET: 17 reference
  frames, trigger at .06225 on parent 774, one release, separated stop at
  .070, same trace times. Compare jumps, gap, dissipated heat and maximum
  relative energy error. Reuse the [original gates](MEET.md): positive
  signed element volumes, speed below 1, relative energy error including
  heat below .001 and positive openings after release. Pinned supports
  exchange momentum. No momentum conservation claim for this box.
* The face control releases 12 interior faces without motion, opens, touches
  and opens again. Occupied volume 4/3 closed, 2/3 open (absolute tolerance
  1e-15); unchanged mass, momentum and kinetic energy, exact memory. Restart
  independently from steps 1, 2 and 3 and check the entire suffix each time.
  This prescribes positions; velocities and memory are nonzero test payloads,
  not a solution of an impact law. Erasing the seams at contact must fail
  both comparators and break re-opening. A relative velocity change of 1e-8
  must fail exact only; a change above 1e-3 must also fail close.

## Schema `record3/1`

[Codec](shatter/record3.py) and [restart/check driver](shatter/record3_check.py).
`run.json` is sorted compact JSON with SHA-256 of that encoding before adding
`sha256`. `epoch.npz` (no pickle) binds to those 32 bytes via `recipe`.
The reader requires the original recipe and build. The tests print the hashes,
byte counts and comparisons separately from the history.

| Input | Why keep it |
|---|---|
| Schema, case/variant, seed block, generator, kick seed, rms, dt and end | Select the deterministic generator, launch and stop. No random draw after launch; no seed for the manufactured control. |
| Upstream revision, MEET commit, SHA-256 per source including the checker, CPU/host, OS, Python, NumPy version and configuration fingerprint, precision, thread count | A remote lane has no Git checkout. Identify actual source bytes including local changes, numerical build and exact-repeat scope. |
| Units and `steps` (increasing int64) | Time is `step*dt` in relaxation times; −1 labels pre-kick rest. Length unit `c*t_r`, density unit `rho_0`. The artificial control uses unit ticks. No second clock. |
| Mesh generator in the recipe | Rebuild connectivity, reference coordinates, pinned set and unit-density element masses once per epoch. No static arrays needed on disk. A remesh requires a new epoch and its own generating inputs. |
| `step/release` | Newly untied vertex triples. Geometry alone cannot distinguish recontact from rebonding. Rebuild the corner groups **after** this update. No heals in these controls. |
| `step/x`, `step/v` | One xyz vector per free group, ascending group ID. Fixed walls need no samples. A position does not determine the two sided velocities. |
| `step/memory` | Maxwell loading history cannot be inferred from instantaneous deformation. Store the upper triangle `xx xy xz yy yz zz`; finite precision deviatoric updates do not guarantee exact zero trace, so recomputing `zz` would change bits. Verify symmetry by lossless round trip. |
| `step/q`, `step/slip`, `step/rotation` | Only supplied independent PP components, one scalar and two xyz vectors per element; one row for spatially constant values. Rest is known. Moving MEET channels are absent, not carried forward. |
| `step/heat` | Only at the MEET restart: irreversible loss integrated before that step, needed for the original global energy gate. A snapshot or sparse cadence cannot reconstruct it. |

Mechanical values start from the rest mesh and inherit unchanged fields;
PP channels and heat never inherit. Floating samples are binary64. The
writer reconstructs and hashes each frame against the input, including
the static mesh. Matrices, stress, deformation, events, geometry, books,
scores and movies are read-time products.

## Restart boundary

The original [MEET driver](shatter/meet.py) keeps historical rate crossings
inside `run`. Before release, regenerate from the recipe, not a snapshot:
those latches are absent from compact MEET. After release the selected
follow-up suppresses further breaks. Take the one-drift run's step 250
(.06250) as the only extra sample; that run exposes cumulative heat.
Restore its traces, seams, memory and heat. Advance 30 full steps with
the same [material response](shatter/material_sample.py) and an independent
fixed-topology stepper. Require the exact gap at every step, all eight
later saved states bit-for-bit and identical terminal heat. There is no
dynamic continuation through contact here.

## Run

From the repository root, separately for `HOST=cake` and `HOST=tosh`:

```sh
tools/ilk-remote --lane amt-record --no-merge "$HOST" -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/record3_check.py
```

Add `--keep NEW_DIRECTORY` for persistent `meet/` and `faces/` pairs.
Otherwise outputs are temporary. With the same environment, `load(directory)`
returns reconstructed frames keyed by step. `resume_meet(read_recipe(directory),
250, frames[250])` yields the continuation from disk without rerunning the
prefix; `from_meet(read_recipe(directory), True)` regenerates the reference.

## Note for Binyamin (draft)

We replayed the same selected opening from a kick and from its first
open state. Both routes agreed on each CPU. Your tensor parametrization
lets us reconstruct the rest tensor; it supplies no memory of which
coincident material points have separated in our mesh. Dropping that
information falsely rebonded a prescribed contact. This is a limitation
of our representation, not evidence for a physical impact law. What
physical state, if any, should distinguish recontact from intact material?
