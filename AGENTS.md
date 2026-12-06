# Working on ILK

The tool lives in `ilk/` (`ilk/ilk.py` is the CLI and documents the format; `flake.nix` packages it). The worked example lives under `proto/`. `proto/mayaz.ilk/spec.ilk` is the Mayaz contract. Read the relevant README under `proto/mayaz.ilk/impl/` before changing a native tier.

## Git workflow

- Own the local Git workflow. Review, stage, and commit the changes for your task. Keep unrelated work out of the commit, and handle routine Git cleanup yourself.
- Leave pushing to the user. Finish with local commits and report what you committed.

## Package conventions

- Keep hardware-neutral signatures, laws, evidence, budgets, and capability limits in `spec.ilk`. Tier markers occupy an eight-character field; continuation lines start with eight spaces.
- Name each native implementation after its column. Use an underscore prefix for shared tier code. Keep the C99 tier complete so an absent CPU override can fall back to it.
- Treat `proto/ledger.json` as checker output. A passing result applies to the implementation and build identity that produced it. Regenerate evidence with `check`; publish platform binaries with `build`.

## Validation

From the repository root, check package structure first:

```sh
python3 ilk/ilk.py align proto/mayaz.ilk      # or: nix run .#ilk -- align proto/mayaz.ilk
```

For native changes, run `check` in the NumPy environment (`proto/.venv-ref`, or `nix run .#ilk --`) on the relevant platform. Use `--col NAME` for a focused check and `cap` for CPU assembly capability checks. Run a full `check` before `build` when publishing binaries. State which tiers you verified and which you could not run on your hardware. Demo output is useful for inspection; the checker records the evidence used by `build`.
