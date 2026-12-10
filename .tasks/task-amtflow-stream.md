---
id: task-amtflow-stream
level: low
status: in-progress
blocked_by: []
---

# A reusable ILK package for streams of AMT field data

`proto/amtstream.ilk/`: a chunked, append-only format for time series of AMT tensor fields, derived fields (velocity, vorticity, strain, helicity), vortex-core lines, tracers and scalar diagnostics, with per-record metadata (time, units, grid, provenance: git commit, upstream revision, parameters hash, host, device, seed). Readers and writers in Python and browser JS; quantization with stated error bounds; an index that spans hosts.

Done when round-trip evidence passes for every record type, and a sample stream loads in both Python and the browser.

## Evidence (2026-12-10, sonnet-5.5 subagent)

- Format: `.npy` chunks (optional gzip -1) + append-only fsync'd `records.jsonl` + write-once `run.json` per run, and
  `runs.json` per root. Why not zarr v3: [README](../proto/amtstream/README.md#why-npy--jsonl-not-zarr-v3).
- `python3 proto/amtstream/test_amtstream.py` on gold: 18/18 pass in 0.25 s. The round trip is exact for f32 and raw
  and stays within the stated `max_abs_err` for f16 and q16, for field, slice, polylines, particles (joined by id),
  scalars (NaN and inf included), hist and event. Also covered: time range and stride, read while writing, a torn
  last line (loses only that record), an orphan chunk, a flipped byte (sha256), a truncated or missing chunk, the
  catalogue and provenance.
- `bun proto/amtstream/test_js.mjs` on gold: 15/15. All 72 sample chunks decode bit-identical to Python (sha256 of
  the decoded arrays). Also checked: scalars, slices, polylines, particles, events, live Range refresh with a torn
  line, and refusing a corrupted chunk.
- `browser_check.sh` on tosh (Chromium 158, headless): the same 15/15.
- `ilk check proto/amtstream.ilk`: q16enc, q16dec and q16rt (c99) PASS on tosh (linux-x86_64) and cake
  (darwin-arm64). q16enc/q16dec are exact against the Python codec. q16rt's worst error is 1.41e-7 below the stated
  bound.
- Sample: `proto/amtstream/sample/stream/sample-trefoil-synthetic` (SYNTHETIC; 68 records, 72 chunks, 0.96 MB).
  `amtstream.py frames` + ffmpeg renders it.
