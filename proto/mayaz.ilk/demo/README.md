# demo: executable demos of the package

Run them through the runner, which picks this machine's pre-built binaries (`../bin/mayaz`):

```sh
bin/mayaz                      # the platform it picked, and these demos
bin/mayaz decide               # text in, probability distribution out (a worked example; --help for your own)
bin/mayaz golden [cpu|agx|auto]
```

Or run one directly (`demo/decide.py …`): a demo started without the runner hands itself to it first.

| demo | what it shows | needs |
|---|---|---|
| `decide` | one decision from text you type, as a probability distribution, with its end-to-end time | Python with numpy and tokenizers |
| `compare` | three text decisions beside the onnxruntime reference: probabilities and time | the same, plus onnxruntime |
| `golden` | the 22 golden items: latency, and \|Δlogit\| against onnxruntime | nothing beyond the binaries |
| `engines` | each golden item on the CPU and the GPU, and which one `decide_auto` picks | an Apple GPU |
| `duo` | the CPU and the GPU deciding at the same time | an Apple GPU |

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
  - `MAYAZ_DEVICES`: the device tiers this machine has hardware for, e.g. `agx`
  - `MAYAZ_PKG`: this package
  - `MAYAZ_DATA`: the folder holding `weights.f32` and `items.bin`
- **Demos are not evidence.** They consume the library, so they are outside the unit that driver evidence pins, and
  editing them doesn't stale a PASS. The numbers they print are measurements, not checks; `ilk check` is the check.
