# amtstream: streams of AMT continuum data

This folder holds the Python reference, the browser reader, the evidence and a sample for
[`amtstream.ilk`](../amtstream.ilk/spec.ilk). The package records what a fluid solver (first
[amtflow](../../.tasks/task-amtflow.md)) produces over time:

- dense 3D fields (the AMT tensor `U`, velocity, vorticity, strain rate, helicity density, pressure, any scalar)
- 2D slices
- vortex-core polylines with per-vertex attributes
- moving indexed triangle meshes, with shared connectivity per epoch
- tracer particles with stable ids
- scalar diagnostics
- histograms
- small JSON events

A later session can then turn a run into plots, videos and interactive viewers without running the solver again.
Every record says when it was made, on which grid and how precisely it was stored. Every run says where it came
from.

Status: drafted 2026-12-10, UNRATIFIED. The format is `amtstream/1`.

## Files

| file | what |
|---|---|
| `amtstream.py` | writer, reader, CLI, and the q16 codec laws (numpy; the CLI's `ls info verify cat events catalog locate reindex` work without numpy) |
| `amtstream.js` | the fetch-based ES-module reader for browsers, Bun and Node 18+, with no dependencies |
| `make_sample.py` | writes the SYNTHETIC sample `sample/stream/sample-trefoil-synthetic/` and `sample/expect.json` (decoded digests) |
| `test_amtstream.py` | container evidence: round trip per record type and encoding, crash safety, verify on corruption |
| `replay/` | the [replay viewer](replay/README.md): reconstruct RECORD3 controls on demand and scrub, draw and pick them |
| `test_js.mjs`, `test_js.html`, `browser_check.sh` | the JS reader against Python's decoded bytes, under Bun and headless Chromium |

## On disk

```
ROOT/runs.json                                  the run list (HTTP readers cannot list folders)
ROOT/<run>/run.json                             written once: provenance, full parameters + sha256, SYNTHETIC flag, units
ROOT/<run>/records.jsonl                        append-only, one record per line, fsync'd after its chunks
ROOT/<run>/chunks/<seq>-<name>.<part>.npy[.gz]  one .npy per array of a record; .gz = gzip -1
```

`run.json` records the git commit and whether the tree was dirty. It also records the upstream revision of
`repos/asymmetric-tensor` (the `git-subtree-split` of its last subtree merge), the solver and its version, the
device, seed, host, path, `params`, `params_sha256`, the units and `synthetic`.

Each record line holds `seq`, `kind`, `name`, `t`, `t_units`, `step`, `wall` (seconds since the run opened),
`synthetic` (per record, so a report can mix synthetic and real records and still tell them apart), `units` and
`attrs`. It also holds the fields of its kind and `parts`. Each part is
`{file, bytes, sha256, dtype, shape, enc, gz, quant}`.

| kind | parts | fields |
|---|---|---|
| `field` | `data`: `comp_shape + grid.shape` | `grid` `{shape, spacing, origin, periodic, units, axes}`, `comp_shape`, `components` |
| `slice` | `data`: `comp_shape + [n1, n2]` | the plane's `grid`, `axis`, `index`, `position` |
| `polylines` | `verts (V,3)`, `offsets (L+1,)`, `attrs (V,k)`, `line_ids (L,)`, `closed (L,)` | `attr_names`, `n_lines`, `n_verts` |
| `mesh` | `verts (V,3)`, optional `attrs (V,k)`, `faces (F,3)` only on epoch start | `attr_names`, `n_verts`, `epoch` (sequence number of topology record) |
| `particles` | `ids (N,)`, `pos (N,3)`, `attrs (N,k)` | `attr_names`, `n` |
| `scalars` | none | `values {name: number}`, `units {name: unit}` |
| `hist` | `counts`, `edges` (len + 1) | |
| `event` | none | `data` (free JSON: `reconnection`, `abort`, `deviation from catalogue item X`...) |
| `end` | none | `data.status`, written by `close()`; a run with no `end` is still open or crashed |

Layout:

- Components come first, then the grid axes, in C order. Array axis 0 is x.
- The AMT tensor is `comp_shape [3, 3]`. `U[a, b]` is row a, column b. The format does not assume `U` is
  symmetric.
- Non-finite numbers in JSON are the strings `"nan"`, `"inf"` and `"-inf"`.
- `w.mesh(name, verts, faces, t=t, step=i, units="fm", attrs_v=v, attr_names=["vx","vy","vz"])`
  starts a mesh epoch. Pass `faces` only when establishing or changing the topology
  (including vertex order). Omit it on subsequent samples of the same name.
  Faces are zero-based int32 triples; vertex and attribute values default to raw.
  Coincident vertices with distinct indices stay distinct. Python `record.mesh()`
  and JS `await run.mesh(record)` resolve the shared faces; `arrays()` lists
  only parts physically present. See [STORE3](../amtflow/STORE3.md) for the material application.

### Encodings and their error

| `enc` | stored | error |
|---|---|---|
| `raw` | dtype kept | lossless (ids, offsets, counts) |
| `f32` | float32 | lossless from float32 input. From float64 input, `quant.max_abs_err` is the measured error |
| `f16` | float16 | `quant.max_abs_err` is this chunk's measured worst error (relative ≤ 2^-11). The writer refuses non-finite input and \|x\| > 65504 |
| `q16` | int16 codes, one `offset` and `scale` per leading component | `max_abs_err` = scale/2 + \|x\| 2^-24 (stated); `measured` ≤ it. The writer refuses non-finite input |

The q16 law is `q = rint((x - offset)/scale)`, clipped to ±32767. The decoded value is `q·scale + offset`, computed
in float64 and rounded once to float32. A component's range [lo, hi] fills the codes. Use `f32` when a difference
you care about is smaller than `max_abs_err`. The same codec exists as checked C (`q16enc`, `q16dec` and `q16rt` in
the spec), so a native or GPU host can quantize before it writes.

### Why `.npy` + JSONL, not zarr v3

- **Durable.** A `.npy` file is 10 lines of header plus raw bytes, and any language can read it in about 30 lines
  (`amtstream.js` does). JSONL is plain text.
- **No dependencies.** Zarr would add `zarr` in Python and `zarrita` in JS, and pin both to zarr's own evolving v3
  spec.
- **Crash-safe in a few lines.** Chunks are written to a temp file, fsync'd and renamed. The record line comes
  after them. A reader drops a torn last line, and `verify` reports orphan chunks. Zarr v3 has no append-only log
  and no stated crash semantics for a growing time axis.
- **Indexable across hosts.** Every chunk's size and sha256 is in the record line, so `catalog` can merge hosts
  without opening arrays.
- **Compressed by the standard library.** gzip is in Python's stdlib and in every browser's `DecompressionStream`.
  It is "light": level 1. Smooth float fields still gain most from `q16`/`f16`.

What zarr would do better: chunking within one huge array. Here a chunk is one record (one time step). That is
right for fields up to a few hundred MB per step. Larger grids would call for writing slices or using `stride`.

## Python

Use any Python with numpy (`proto/.venv-ref/bin/python`, or `~/ilk-lanes/.venv-ref/bin/python` on tosh and cake).

```python
import sys; sys.path.insert(0, "proto/amtstream")
import amtstream as ams

g = ams.grid([128] * 3, spacing=0.05, origin=-3.2, periodic=False, units="fm")
with ams.Writer("/data/amtflow", label="proton-uud", params=params, synthetic=False, solver="amtflow 0.3",
                device="GTX 1080", seed=7, series="proton", t_units="fm/c", units={"length": "fm"}) as w:
    for step in ...:
        w.scalars({"E": E, "enstrophy": Z, "max_vort": wmax}, t=t, step=step)
        if step % 50 == 0:
            w.field("U", U, t=t, step=step, grid=g, units="1", enc="q16", comp_shape=[3, 3], compress=True)
            w.field("vorticity", om, t=t, step=step, grid=g, units="c/fm", enc="f16")
            w.slice("vort_z", om[2, :, :, 64], t=t, step=step, axis="z", index=64, position=0.0,
                    grid=ams.grid([128, 128], spacing=0.05, origin=-3.2, axes=("x", "y"), units="fm"), units="c/fm")
            w.polylines("vortex_core", verts, offsets, t=t, step=step, units="fm", attrs_v=wmag[:, None],
                        attr_names=["vort_mag"], line_ids=ids, closed=loops)
            w.particles("tracers", tid, tpos, t=t, step=step, units="fm")
        if reconnected:
            w.event("reconnection", {"lines": [3, 4]}, t=t, step=step)
# leaving the with block writes the end record ("ok", or the exception)
```

```python
run = ams.Stream("/data/amtflow").run("2026")          # by id prefix; or ams.open_run(path)
run.meta["provenance"], run.meta["params"], run.meta["synthetic"]
d = run.scalars()                                      # {"t", "step", "E", ...} arrays
for r in run.records("field", "U", t0=1.0, t1=2.0):   # lazy: nothing is read yet
    U = r.array(stride=2)                              # decoded float32, every 2nd point (mmap when not .gz)
    g = r.grid(stride=2)
    err = r.meta["parts"]["data"]["quant"]["max_abs_err"]
lines = run.records("polylines")[-1].lines()          # [(verts (n,3), attrs (n,k)), ...]
run.refresh()                                          # pick up records written since (live runs)
```

## CLI

```sh
P=proto/amtstream/amtstream.py
python3 $P ls      proto/amtstream/sample/stream
python3 $P info    proto/amtstream/sample/stream/sample-trefoil-synthetic
python3 $P verify  proto/amtstream/sample/stream             # sizes + sha256 of every chunk; exit 1 on a problem
python3 $P cat     proto/amtstream/sample/stream/sample-trefoil-synthetic E residual   # TSV
python3 $P events  proto/amtstream/sample/stream/sample-trefoil-synthetic
```

To find data across hosts, have each host catalogue its roots. Merge the catalogues by concatenating them, then
locate:

```sh
ssh tosh 'python3 ~/ilk-lanes/<lane>/proto/amtstream/amtstream.py catalog /data/amtflow' >  catalog.jsonl
ssh cake 'python3 ~/ilk-lanes/<lane>/proto/amtstream/amtstream.py catalog /data/amtflow' >> catalog.jsonl
python3 $P locate catalog.jsonl --run 20261211T01     # prints host:path, chunk count and an rsync command
```

Each catalogue row is `{host, path, run, file, bytes, sha256, seq, kind, name, t, step, synthetic}`. A copied run
verifies against its own record lines (`verify`), wherever it now lives.

## A video from a run's slices

```sh
python3 $P frames RUN --name vort_z --out /tmp/vz          # PPM frames; one colour range for the whole run
                                                          # (diverging blue-white-red when it spans 0); --comp K, --vmin/--vmax
ffmpeg -framerate 24 -i /tmp/vz/frame_%05d.ppm -vf scale=iw*2:ih*2:flags=neighbor \
       -c:v libx264 -pix_fmt yuv420p vort_z.mp4
```

Render videos on tosh or cake, not gold.

To make a video from 3D fields instead, cut the slice in Python first:
`r.array()[2, :, :, k]` for each `r` in `run.records("field", "vorticity")`.

## Browser / JS

```js
import { listRuns, openRun } from "./amtstream.js";
const { runs } = await listRuns("/stream/");
const run = await openRun(`/stream/${runs[0].run}/`, { verify: false });   // verify: true checks sha256 per chunk
const diag = run.scalars();                                     // { t: Float64Array, E: Float64Array, ... }
const s = await run.slice(run.select({ kind: "slice", name: "vort_z" }).at(-1));   // { data: Float32Array, shape, grid }
const cores = await run.polylines(run.select({ kind: "polylines" }).at(-1));       // { lines: [{ verts, attrs, id }] }
const U = await run.field(run.select({ kind: "field", name: "U" })[0]);            // 9 components, then x, y, z
setInterval(() => run.refresh(), 2000);                         // tail a live run (HTTP Range; torn lines wait)
```

Serve `ROOT` with any static server. `python3 -m http.server` works, but it ignores Range, so `refresh()`
re-reads the whole file.

## Evidence

```sh
proto/.venv-ref/bin/python proto/amtstream/test_amtstream.py    # 21 container tests, including mesh epochs
bun proto/amtstream/test_js.mjs                                  # 15 checks against sample/expect.json
tools/ilk-remote tosh --no-merge -- bash proto/amtstream/browser_check.sh   # the same 15 in headless Chromium
tools/ilk-remote tosh -- ilk check proto/amtstream.ilk          # the q16 cells (c99) against the Python codec
```

`make_sample.py` regenerates the sample. Its provenance (commit, host, path) changes when it does; the decoded
arrays do not.
