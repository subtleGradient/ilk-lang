---
id: task-amtflow-stream
level: low
status: in-progress
blocked_by: []
---

# A reusable ILK package for streams of AMT field data

`proto/amtstream.ilk/`: a chunked, append-only format for time series of AMT tensor fields, derived fields (velocity, vorticity, strain, helicity), vortex-core lines, tracers and scalar diagnostics, with per-record metadata (time, units, grid, provenance: git commit, upstream revision, parameters hash, host, device, seed). Readers and writers in Python and browser JS; quantization with stated error bounds; an index that spans hosts.

Done when round-trip evidence passes for every record type, and a sample stream loads in both Python and the browser.
