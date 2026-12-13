# amtstream replay viewer

A browser tool on [`amtstream.js`](../amtstream.js) for the two RECORD3 controls: the historical
[MEET opening](../../amtflow/MEET-RESULTS.md) (3D tetrahedral material, 280 steps, physical time in `t_r`) and
the manufactured [octahedron](../../amtflow/MATERIAL-FACES.md) (release, opening, recontact, reopening, ticks only).
Both are engineering controls and are **never physical evidence**; every page repeats that. See
[RECORD3](../../amtflow/RECORD3.md) for the compact input and [STORE3](../../amtflow/STORE3.md) for tiers.

```text
compact input (run.json + epoch.npz) --reconstruct.py--> amtstream run --amtstream.js--> index.html
        ^ build-bound (RECORD3)           (on demand, on the host that wrote it)         (scrub, draw, pick)
```

## What you see, and what each label means

| Item | Rule |
|---|---|
| ACTUAL | Time equals a stored or regenerated state. Positions are that state's material corners. |
| INTERPOLATED | Between two states of one topology epoch. Only corner **positions** are interpolated, linearly. Colors, diagnostics and the picked tensor stay those of the earlier state and say so. |
| HELD | The next state changes topology (seams appear), so the earlier state is shown. |
| origin | `stored`, `regenerated from checkpoint N`, or `regenerated from recipe`. Regenerated states of the stored steps are compared with the stored ones bit for bit (`verify` events). |
| exterior / seams | Surface of the material, and the released internal faces from both sides (the shattered boundary). Vertices are constraint groups, never coordinate matches. |
| elements | One dot per tetrahedron (Lagrangian centroid) colored by a channel. Tap one for all its components. |
| STOPPED | A run that ended `unresolved` shows its reason and last valid step; nothing is drawn after it. |

Channels: stored state (`memory`), products of stored `x, v` (`J`, `speed`, `F`, `vorticity`), the MEET constitutive
law at read time (`pressure`, `rate`, `stress`, tagged *failed causality*), and PP channels `q, slip, rotation` only at
the rest sample, the one place the input stores them. The octahedron has no law, so no stress. Anything else the run
lacks (dense fields, slices, vortex lines, tracer paths) is listed as not recorded; nothing is filled with zero.

## Run

On tosh, in an isolated lane, nice'd, one thread (the recipe refuses otherwise):

```sh
# compact inputs, written by RECORD3's own check, outside the synced lane tree
tools/ilk-remote --lane amt-viewer --no-merge tosh -- sh -c 'mkdir -p ~/amt-viewer-data && \
  nice -n 15 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/record3_check.py --keep ~/amt-viewer-data/archive'
# the server (binds localhost; tunnel it to a phone: ssh -L 8765:127.0.0.1:8765 tosh)
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  nice -n 15 python3 -B proto/amtstream/replay/serve.py --data ~/amt-viewer-data
```

Open `http://127.0.0.1:8765/`. "Regenerate" asks the server to reconstruct a run: `stored` (decode the epoch),
`checkpoint` (every step after the last stored checkpoint, from the independent restart), `recipe` (rerun the
generator from the recipe), `lost-seams` (octahedron failure injection that must stop unresolved). A static copy
of `runs/` still plays; only Regenerate needs the server. `?t=2.5` and `#run-id` deep-link a state.

## Evidence

```sh
tools/ilk-remote --lane amt-viewer --no-merge tosh -- bash proto/amtstream/replay/check.sh
```

`check.py` reconstructs every mode of both controls and checks diagnostics, event sequences, PP-channel presence and
regeneration against numbers computed straight from the compact input. `check.sh` then runs `selftest.js` in headless
Chromium (SwiftShader WebGL) at a 390 CSS px phone frame and a 1280 px desktop, and writes screenshots.

## Store to viewer

`store_resolve.py` turns a [STORE3](../../amtflow/STORE3.md) key into a viewer archive: a T2 entry links its epoch beside the
T0 recipe; a T1 or T0-only entry is regenerated from the recipe alone and must reproduce the receipt's state digest first.
`store_check.sh` ingests a flagged MEET diagnostic (failure + control, pre-run probability .5) with replicas into a scaled
store, settles it, resolves the flagged key and both evicted keys, reconstructs each in `stored`, `checkpoint` and `recipe`
modes, and compares recipe hash, state digest and the sha256 of every chunk with the original run. Then the viewer, driven in
headless Chromium (390 px and 1280 px), regenerates the store-resolved archive and checks its identity against the receipt.

```sh
tools/ilk-remote --lane amt-viewer --no-merge tosh -- bash proto/amtstream/replay/store_check.sh
```

## Limits

No GPU or real-device touch test; the phone check is a 390 px iframe, so overflow, layout, drawing and pick are tested but not
finger gestures. Compact inputs are build-bound: another host's epoch is listed as unreadable, as RECORD3 intends. The
renderer is its own small WebGL2 triangle/point drawer: the wallchart's `trefoilgl.client.js` draws instanced trefoil
tubes and offers nothing for meshes. Element dots hide the interior; there is no clipping plane yet.

Store path limits are STORE3's: scaled caps (124 kB per scaled GB, so 31 MB T2), replicas of one run (ranking, not independent
evidence), a single-writer batch, a fresh disposable store, no live archive, same host and build only, no cross-build exactness,
no concurrent intake. Production caps (tosh 20/130/250 GB, cake 0/5/5 GB) remain unexercised.
