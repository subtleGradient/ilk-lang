# demo: executable demos of the package

## Use Mayaz on your own data

From the repository root, run the built-in samples:

```sh
proto/mayaz.ilk/bin/mayaz triage
proto/mayaz.ilk/bin/mayaz handoff
bun proto/mayaz.ilk/demo/release-notes.ts
```

- **Triage** turns one support ticket per line into a Markdown queue grouped by owning team. Tickets below the demo's confidence cutoff go to **Needs review**.
- **Handoff** turns one shift note per line into a Markdown checklist. It keeps the original text and separates uncertain notes and informational updates.
- **Release notes** groups commit subjects into draft changelog sections. The standalone Bun script calls `mayaz decide --json` via Bun Shell once per subject. It needs no npm packages and can be launched from any directory.

Each accepts a UTF-8 file path or `-` for standard input. For example:

```sh
proto/mayaz.ilk/bin/mayaz triage tickets.txt > routing-queue.md
printf '%s\n' 'The next shift must call the carrier at 8 a.m. to confirm the pickup slot.' |
  proto/mayaz.ilk/bin/mayaz handoff -
git log -10 --format=%s | bun proto/mayaz.ilk/demo/release-notes.ts - > release-notes.md
```

These produce drafts for a person to review. The cutoffs are demo defaults; confident predictions can still be wrong.

### Setup

The text demos run locally. They need a [checked platform build](../bin/README.md), Python with `numpy` and `tokenizers`
(`MAYAZ_PYTHON` can point to your virtual environment), and `tokenizer.json` and `temperatures.json` from
[MayaZ-17M](https://huggingface.co/acl-research/MayaZ-17M) in the model directory (`MAYAZ_MODEL_DIR`, default
`/var/lib/shared-models/decision/MayaZ-17M`; without it, the copies vendored in `refs/mayaz-src` serve).
The runtime uses the packed native weights (`weights.f32`); these demos do not run ONNX Runtime.

### Where the weights are

Every entry point (the runner, `bench`, the Python loader `mayaz_ctypes.Model`, `ilk check`/`bud`/`profile`, and
the reference tools) takes the packed weights from the first of:

1. an explicit path from the caller (`Model(weights=...)`)
2. `MAYAZ_WEIGHTS`: the weights file itself, anywhere (items.bin can stay where it is)
3. `$MAYAZ_DATA/weights.f32`, when `MAYAZ_DATA` is set
4. `proto/golden/weights.f32`, the checkout's copy (`ref/spec.py --export` writes it)
5. `weights.f32` in the model directory

A path named by 1-3 must exist; a missing or wrong one is an error that says which setting to fix, never a silent
fall-back. The model directory (the source `mayaz_fp32.onnx`, `tokenizer.json`, `temperatures.json`, read by
`ref/spec.py`, `ref/golden.py`, `ref/baseline.py`) is `MAYAZ_MODEL_DIR`, else `/var/lib/shared-models/decision/MayaZ-17M`.
`bin/mayaz` prints the effective weights file and where it came from; `python3 proto/mayaz_paths.py` prints both
paths and the weights' sha256. The rules live in `proto/mayaz_paths.py` (the runner and `bench.c` follow them in
sh and C, and the runner exports the effective `MAYAZ_WEIGHTS` to every demo).

Evidence names the weights by content: `ilk` folds the sha256 of the weights' bytes into the unit identity, so a
moved copy of the same bytes keeps every PASS, and changed bytes stale the end-to-end evidence that used the old ones.

For another language or a shell pipeline, `mayaz decide --json QUESTION OPTION... --state TEXT` emits one
object with `choice`, `probabilities`, and `confidence`. Benchmark timings are omitted in JSON mode.

### Keep the model loaded

A one-shot `bin/mayaz decide` loads the weights, decides, and exits. To keep the model loaded between calls:

- **In one process:** use `proto/mayaz_resident.py`. `resident.get(engine)` returns the process's shared handle for
  that engine and those weights. `.preload()` loads it now and returns the one-time cost. `.decide`, `.logits` and
  `.logits_raw` reuse the loaded handle and reload it after an unload. `.unload()` releases it now, `.stats()`
  reports loads, unloads, evictions and the handle, and `.close()` ends it. Calls on one handle are serialized;
  unload and eviction wait for an active call.
- **Across CLI calls:** start the worker with `bin/mayaz serve [--engine E] [--idle SECONDS | --keep] &`. While it
  runs, `bin/mayaz decide` sends its decisions to it ("via worker"). It does so only when the engine, the platform
  folder and the weights file (path, size, mtime, inode) all match; otherwise decide loads its own model. Use
  `--no-worker` to opt out. Manage the worker with `bin/mayaz serve status|preload|unload|stop`. The socket is
  `$MAYAZ_WORKER`, else `$XDG_RUNTIME_DIR/mayaz-ilk/ENGINE.sock`, with mode 0600.
- **Idle timeout:** `--idle` or `MAYAZ_IDLE` sets it in seconds. The default is 600. `--keep`, or `MAYAZ_IDLE=keep`
  (also `never` or `0`), keeps the model until unload, stop or exit. A call after an eviction reloads.
- **Changed weights:** when the weights file is replaced or rewritten, the next call reloads instead of reusing the
  old handle.

What stays loaded, per engine:

| engine | kept between calls (released by unload) | stays with the process after unload |
|---|---|---|
| `cpu` | `mayaz_open`: packed f32 weights (panels, pre-scaled q, broadcast biases, rope tables, ~71 MB), the arena | nothing |
| `gpu` | plus `mayaz_gpu_open`: a GPU-visible copy of the weights and a GPU arena | the Vulkan or Metal device, queue and compiled pipelines (no weights) |
| `auto` | both of the above | as `gpu` |
| `npu` | plus `mayaz_npu_open`: fp16 weights for Core ML and the compiled multifunction model | Core ML's own caches |

The OS page cache is separate. It can keep `weights.f32` after unload, which spares the disk read but not the
repack, the upload or the compile; `proto/bench/resident_check.py` measures both. Preload measured on `gold` (M1,
Asahi, agx). Times are open, then the first decisions that compile pipelines:

| engine | cold page cache | warm page cache |
|---|---|---|
| `cpu` | 89–166 ms + 8–17 ms | 50–117 ms + 5–17 ms |
| `gpu` | 159–229 ms + 17–23 ms | 49–147 ms + 12–15 ms |
| `auto` | 114–227 ms + 33–58 ms | 44–119 ms + 30–71 ms |

On `cake` (M4, macOS 27, page cache as found), open plus first decision took: `cpu` 11–12 ms + 3 ms, `gpu` (metal)
19–71 ms + 5–8 ms, `auto` 19–47 ms + 11–16 ms, and `npu` (ane) 476–535 ms + 1 ms. The npu figure is mostly writing
the fp16 weights and compiling the Core ML model.

On Linux, unload returns memory to the OS: RSS falls by the model's ~113 MB. On macOS it goes back to the
process's allocator. That allocator reuses it on the next load (60 load/unload cycles stay flat), but it keeps it
out of the OS's hands: `phys_footprint` doesn't drop after a bare 72 MB `posix_memalign`/`free` either.

The host was shared and loaded, so the ranges are wide. The median warm call over the golden items took 2.4–9.6 ms. A one-shot
`bin/mayaz decide --json` took a median of 1380 ms with its own model and 1004 ms through the worker; most of what
remains is the runner and Python start-up.

## Inspect and benchmark the package

Run them through the runner, which picks this machine's pre-built binaries (`../bin/mayaz`):

```sh
bin/mayaz                      # the platform it picked, and these demos
bin/mayaz decide               # text in, probability distribution out (a worked example; --help for your own)
bin/mayaz golden [ENGINE]        # cpu by default; bin/mayaz lists the engines usable here
```

Or run one directly (`demo/decide.py …`): a demo started without the runner hands itself to it first.

| demo | what it shows | needs |
|---|---|---|
| `decide` | one decision from text you type, as a probability distribution, with its end-to-end time | Python with numpy and tokenizers |
| `compare` | three text decisions beside the onnxruntime reference: probabilities and time | the same, plus onnxruntime |
| `golden` | the 22 golden items: latency, and \|Δlogit\| against onnxruntime | nothing beyond the binaries |
| `engines` | each golden item on the CPU and the GPU, and which one `decide_auto` picks | a working GPU tier |
| `duo` | the CPU and the GPU deciding at the same time | a working GPU tier |
| `serve` | a local worker that keeps one engine's model loaded for later `decide` calls | Python with numpy and tokenizers |

## Conventions

- **A demo is an executable script with its language's extension and shebang.**
  - `<name>.sh` (`#!/bin/sh`) runs as is.
  - `<name>.py` (`#!/usr/bin/env python3`) runs under the Python the runner finds (`MAYAZ_PYTHON`, then
    `../../.venv-ref`, then `python3`).
  - Either way it is called by its name without the extension: `bin/mayaz decide`. Its `# demo:` line is its
    one-line description in the runner's list.
- **`<name>.c` is a native demo program.** `ilk build` compiles it against each platform's libraries into
  `bin/<platform>/<name>`, with the generated `ilk.h` on its include path. `bench.c` is the one the shell demos call;
  it is also the runner's self-test.
- **The environment the runner gives a demo:**
  - `MAYAZ_BIN`: the platform folder
  - `MAYAZ_ENGINES`: the engines usable here, in the order of the folder's manifest (`cpu gpu auto`, or
    `cpu gpu npu auto` on the M4). The manifest lists them, and each one's self-test must pass. A demo checks the
    engine it needs against this list, never against tier names. `mayaz_ctypes.Model(engine=...)` refuses any other
    engine and reports where it ran (`m.tier`). `bench` prints each engine's tier. The `npu` engine is opt-in: it
    computes in fp16, so its logits sit within about 1e-2 of the other engines'.
  - `MAYAZ_PKG`: this package
  - `MAYAZ_DATA`: the folder holding `items.bin` (and, by default, `weights.f32`)
  - `MAYAZ_WEIGHTS`: the effective packed weights file (see "Where the weights are")
- **Demos are not evidence.** They consume the library, so they are outside the unit that driver evidence pins, and
  editing them doesn't stale a PASS. The numbers they print are measurements, not checks; `ilk check` is the check.
