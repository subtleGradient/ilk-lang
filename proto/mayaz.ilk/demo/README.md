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
[MayaZ-17M](https://huggingface.co/acl-research/MayaZ-17M) in `/var/lib/shared-models/decision/MayaZ-17M`.
The runtime uses the native weights under `proto/golden/`; these demos do not run ONNX Runtime.

For another language or a shell pipeline, `mayaz decide --json QUESTION OPTION... --state TEXT` emits one
object with `choice`, `probabilities`, and `confidence`. Benchmark timings are omitted in JSON mode.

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
  - `MAYAZ_DATA`: the folder holding `weights.f32` and `items.bin`
- **Demos are not evidence.** They consume the library, so they are outside the unit that driver evidence pins, and
  editing them doesn't stale a PASS. The numbers they print are measurements, not checks; `ilk check` is the check.
