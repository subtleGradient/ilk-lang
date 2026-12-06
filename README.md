# ILK

ILK is an experimental format and toolchain for interlinear kernel packages. A `.ilk/` package puts each operation's signature, plain-language intent, executable NumPy law, evidence, and capability limits in `spec.ilk`. Implementations live alongside the spec in their native formats. A complete C99 tier provides the baseline; hardware-specific tiers can override individual operations.

## Explore the prototype

[Mayaz](proto/mayaz.ilk/spec.ilk) is the worked example: a text classifier with a C99 baseline, assembly overrides for the Apple M1 and M4 and for x86-64-v3 CPUs (AVX2 and FMA), and GPU implementations: Vulkan compute shaders for the M1 under Asahi Linux and for any Vulkan 1.2 GPU, and Metal on macOS.

From the repository root:

```sh
python3 proto/ilk/ilk.py align proto/mayaz.ilk
python3 proto/ilk/ilk.py view proto/mayaz.ilk
```

`align` checks the package layout and implementation names. `view` shows the plain-language tier. For native validation, `check` compares implementations with their laws and recorded evidence. See the [tool documentation](proto/ilk/ilk.py) for commands and requirements, and the [demo guide](proto/mayaz.ilk/demo/README.md) for running the classifier.

## Forks and feedback

[Forks](https://github.com/subtleGradient/ilk-lang/fork) are welcome. Use [GitHub Issues](https://github.com/subtleGradient/ilk-lang/issues/new) for feedback and bug reports. For a bug, include the commit, your OS and hardware, the command you ran, and what you expected versus what happened. Pull requests are limited to repository collaborators.
