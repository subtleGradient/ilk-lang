# ILK

We’re using ILK to help Binyamin Tsadik Bair-Mosheh test his [asymmetric-tensor approach](repos/asymmetric-tensor/README.md) to atomic and nuclear physics. His research scripts sometimes contain a calculation before it appears in the manuscript. We [trace the equation and code to a specific revision](nuclear/upstream/history-light-results.md), replay the calculation as written, and compare it with conventional physics on the same observable. If a measurement helped set a model parameter, reproducing it is a calibration check, not an independent prediction.

**ILK checks whether the code computes the equation. Experiment checks whether the equation describes nature.** The [hydrogen pilot](nuclear/cases/H-A6-replay-v1/contract.md) asks for the frequency between the 1S and 2S levels. We check a numerical solver against the closed-form answer for the same reduced-mass model. Separately, we compare that model and Binyamin’s formula, which treats the nucleus as infinitely heavy, against the same measured line.

The point of writing the numerical law first is that we can keep a [checked portable baseline](proto/hatom.ilk/spec.ilk) while making individual operations faster on the CPUs and GPUs we have. Each hardware-specific implementation has to pass the same law, and a speedup has to be measured on the hardware that delivers it.

## How ILK works

ILK is an experimental format and toolchain for interlinear kernel packages. A `.ilk/` package puts each operation's signature, plain-language intent, executable NumPy law, evidence, and capability limits in `spec.ilk`. Implementations live alongside the spec in their native formats. A complete C99 tier provides the baseline; hardware-specific tiers can override individual operations.

## Explore the prototype

**New to machine code?** Open [dusk](proto/dusk.ilk/web/index.html) in a browser: download it and double-click it. You turn a photo of a day to dusk by dragging
the numbers inside a real program, and by the end you have changed one for the processor, the graphics chip and the neural chip. It asks for no
knowledge of code, and [its README](proto/dusk.ilk/README.md) says what was checked.

[What if the machine code were the source?](ilk/mc/STORY.md) follows the experiments from a greeting to a streaming HTTP server and two JavaScript runtimes sharing live objects across machines.

[Mayaz](proto/mayaz.ilk/spec.ilk) is the worked example: a text classifier with a C99 baseline, assembly overrides for the Apple M1 and M4 and for x86-64-v3 CPUs (AVX2 and FMA), and GPU implementations: Vulkan compute shaders for the M1 under Asahi Linux and for any Vulkan 1.2 GPU, and Metal on macOS.

## Layout

```text
ilk/                      the tool: ilk.py (the CLI; its docstring documents the format and commands),
                          its helpers (bud, lawfast, lawprof, migrate01, routing_test) and tests
ilk/lean/                 the Lean subset that law proofs are written in: SUBSET.md (charter),
                          subset.toml (the lists the gate reads), ADMISSIONS.md (what was let in, and why)
ilk/third_party/          build-time dependencies the tool owns (Vulkan headers for device tiers)
proto/                    the worked example, Mayaz, and everything ilk reads or writes for it
  mayaz.ilk/              the package: spec.ilk, impl/<tier>/, demo/, web/, bin/ (published binaries)
  ref/spec.py             the package's executable spec (the laws call it); golden/ holds its golden data
  dusk.ilk/               one small program for four kinds of chip, and a page that teaches with it
  ledger.json             checker evidence (written by `check`, read by `build`)
  build/                  scratch output (ignored by Git)
  mayaz_ctypes.py, ...    the package's Python boundary; adapters/, systemone/, bench/ consume it
flake.nix, flake.lock     `ilk` as a Nix package and app
```

ilk takes the package path as an argument and writes only beside it: scratch builds to `PKG/../build/`, evidence to
`PKG/../ledger.json`, and published binaries to `PKG/bin/` (only `build` writes there). Nothing is written next to
`ilk.py`, so an installed copy in the Nix store works on any writable checkout.

Proofs that a native cell obeys its law for every input use a strict subset of Lean 4, described in
[the Lean subset charter](ilk/lean/SUBSET.md). Anything added to it has to be paid for in
[the admissions ledger](ilk/lean/ADMISSIONS.md).

## Run the tool

With Nix (flakes), from the repository root:

```sh
nix run .#ilk -- align proto/mayaz.ilk        # or: nix run . -- align proto/mayaz.ilk
nix run .#ilk -- view proto/mayaz.ilk
nix profile install .#ilk                     # then, from anywhere: ilk align /path/to/repo/proto/mayaz.ilk
nix develop                                   # a shell with the same Python and tools, for tests and scripts
```

The Nix package supplies Python with NumPy, SciPy, onnx, tokenizers and PyYAML. On Linux it also supplies gcc,
binutils and glslc, placed after the host's own tools on PATH so a host toolchain wins when present (published
binaries then link against the host's libc, not a Nix store path); the Vulkan loader and GPU driver are the host's.
On macOS the CPU, Metal and Core ML tiers use Apple's command line tools (Xcode CLT), and Core ML needs a Python
with coremltools (`$ILK_COREML_PYTHON` or `proto/.venv-coreml`).

Without Nix, use any Python with those packages (for example `proto/.venv-ref`):

```sh
python3 ilk/ilk.py align proto/mayaz.ilk      # package structure: stdlib only
python3 ilk/ilk.py view proto/mayaz.ilk
proto/.venv-ref/bin/python ilk/ilk.py check proto/mayaz.ilk --col colscale
proto/.venv-ref/bin/python ilk/ilk.py check proto/mayaz.ilk && proto/.venv-ref/bin/python ilk/ilk.py build proto/mayaz.ilk
python3 ilk/test_ilk.py && proto/.venv-ref/bin/python ilk/test_check.py
```

`align` checks the package layout and implementation names. `view` shows the plain-language tier. For native validation, `check` compares implementations with their laws and records evidence; `build` publishes binaries only from checked cells. See the [tool documentation](ilk/ilk.py) for commands and requirements, and the [demo guide](proto/mayaz.ilk/demo/README.md) for running the classifier.

## Forks and feedback

[Forks](https://github.com/subtleGradient/ilk-lang/fork) are welcome. Use [GitHub Issues](https://github.com/subtleGradient/ilk-lang/issues/new) for feedback and bug reports. For a bug, include the commit, your OS and hardware, the command you ran, and what you expected versus what happened. Pull requests are limited to repository collaborators.
