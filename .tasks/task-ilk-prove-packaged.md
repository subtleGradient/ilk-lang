---
id: task-ilk-prove-packaged
level: low
status: pending
blocked_by: []
---

# `ilk prove` from the packaged `ilk` cannot build the Lean library

Found by [task-lawdd-bias-footprint](task-lawdd-bias-footprint.md), 2026-12-10, on cake. The `ilk` that
`tools/ilk-remote cake` puts on PATH is the flake's, run from the Nix store. `ilk prove` runs `lake build` in
`ilk/lean/` beside its own `prove.py`, which is then a read-only store path:

    error: permission denied (error code: 13)
      file: /nix/store/…-ilk-0.2/libexec/ilk/lean/lake-manifest.json
    ilk prove: building the IlkLean library failed

Workaround used for the evidence: `tools/ilk-remote cake -- ilk-python ilk/ilk.py prove …`, which runs the lane's
own `ilk.py` with the checker's Python. The system `python3` on cake is 3.9 and has no `tomllib`.

Decide one convention and write it in `ilk/prove.py`'s docstring: build the library into a writable directory
(for example a cache keyed by the library's hash), or have the flake build it at package time.

Done when `tools/ilk-remote cake -- ilk prove proto/mayaz.ilk --col bias` passes, with a test or a line in
[tools/README.md](../tools/README.md) that would have caught it.
