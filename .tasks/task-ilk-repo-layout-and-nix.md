---
id: task-ilk-repo-layout-and-nix
level: low
status: in-progress
blocked_by: []
---

# Put the ILK toolchain in a predictable layout and expose it through Nix

Give the reusable tool a clear home, such as a top-level `ilk/` for the CLI
and its build, check, and migration code. Keep the Mayaz package and its
fixtures and demos together as an example under `proto/`. Put build-time
dependencies with the code that owns them, and keep scratch output,
published binaries, and checker evidence easy to tell apart. Update the
paths in scripts and docs that depend on the current `proto/ilk/` layout.

Add a root `flake.nix` with locked inputs and expose `ilk` as both the
default app and a named package. `nix run . -- <args>` and
`nix run .#ilk -- <args>` should run the CLI; `nix profile install .#ilk`
should make `ilk` available on PATH. Supply the CLI's Python and NumPy
dependencies without relying on `proto/.venv-ref`, and make the native
compiler and backend dependencies explicit for the targets that use them.

Done when a fresh checkout can run `nix run .#ilk -- align proto/mayaz.ilk`
and invoke the installed `ilk` from outside the checkout against an explicit
package path. Verify `check` and `build` on the applicable Linux and macOS
hosts, with scratch output, evidence, and published binaries going to
writable project locations outside the Nix store. Update the root README
with the layout and commands.
