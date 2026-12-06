---
id: task-ilk-engine-routing-pit-of-success
level: low
status: done
blocked_by: []
---

# Make engine routing impossible to get wrong

Routing means which platform folder, engine, device library, driver symbol and
handle a call reaches. Today each consumer reconstructs it on its own, from
conventions that hold only while a platform has one device tier. Remove that
class of bug, not its instances: one routing record, written by `ilk build`
and read through one resolver per language, so a new engine or device tier
cannot be added without every consumer seeing it, and a wrong route fails
loudly instead of running somewhere else.

## The bug class, as found on 2026-12-06

Adding the `ane` tier beside `metal` on `cake` exposed it. `ane` sorts first
in `devices=`, and every consumer below would have routed "gpu" to it:

- `bin/mayaz` `gpu()`: the first word of `devices=` is the GPU tier.
- `demo/bench.c` `load_gpu()`: the same rule, then fixed `dlsym` names.
- `mayaz_ctypes.py`: `gpu_device()` uses the same first-word rule, and
  `Model` picks the handle type by substring (`"gpu" in symbol or "auto"
  in symbol`).
- The demos hard-code the engine list (`golden.sh`, `decide.py`,
  `engines.sh`, `duo.sh`) and gate it on `MAYAZ_GPU` alone.
- `ilk.py`: when two tiers drive one device, drivers bind to the first tier
  in name order that passed. `PLATFORM` records `devices=` in library order,
  with no role, driver or handle.

Each rule is correct for one tier and silently wrong for two. There is no
test that would notice.

## The shape of the fix

- **One record.** `ilk build` publishes, per engine (`cpu`, `gpu`, `npu`,
  `auto`, …): the library file, the driver symbol, the handle's
  open/close/poison symbols (or none), the device tier, and the self-test
  that admits it. It derives these from the binding and the spec's driver
  signatures, not from tier names or sort order.
- **One resolver per language.** The runner (sh), `bench.c` and
  `mayaz_ctypes.py` each read the record through a single function. No other
  code parses `devices=` or guesses a library name or symbol. Coordinate the
  record's syntax with
  [the platform manifest format task](task-ilk-platform-manifest-format.md)
  and its names with
  [the bin/impl naming task](task-ilk-align-bin-impl-naming.md), so there is
  one migration.
- **Refuse rather than fall through.** An unknown engine, a missing library
  or symbol, a handle from another engine, or a self-test that admitted a
  different tier is an error that names the engine and the folder. The C99
  fallback stays explicit: it is chosen, never reached by accident.
- **Say where it ran.** Every engine's output (bench, the demos, the
  ctypes `Model`) reports the tier it actually ran on, so evidence and
  benchmarks cannot be attributed to the wrong device.
- **Kill it at the root.** Add a lint (in `ilk.py`, or a repository check)
  that fails on any ad-hoc parsing of the routing record outside the
  resolvers.

## Done when

- Every consumer listed above routes through the resolvers, and the engine
  list exists in one place (the record), not in each demo.
- A routing test enumerates every engine × consumer for each published
  platform folder and asserts the library, symbol and handle that are
  reached. It also passes these mutations:
  - Add a dummy device tier that sorts before the real one. No route changes.
  - Delete one engine's library. That engine refuses with a clear message,
    and the others still work.
  - Ask for an unknown engine, or pass a handle across engines. Both refuse.
  - Run on a folder without the record (today's `PLATFORM`). It is still
    readable, or refused with the migration step.
- `cake` (cpu, metal, ane), the M1 (cpu, agx) and `tosh` (cpu, vulkan),
  or whichever of them are reachable, pass the routing test on their
  published folders. State which hosts ran it and which were not
  available.

## Evidence (2026-12-06, `gold` M1 Air Asahi, `cake` M4 mini macOS 27, `tosh` x86_64 + GTX 1080; branch `lane/platform-routing`)

- **One record.** `ilk build` writes `bin/<folder>/platform.toml` (see
  [the manifest task](task-ilk-platform-manifest-format.md)). Each `[engine.<name>]` holds the library, the driver,
  the bound tier, the handle kind and its open, close and poison calls, the admitting self-test, and the golden
  tolerance. `drivers()` and `handle_kinds()` in `ilk.py` derive them from the spec: the base driver takes only the
  model; every other driver is `<base>_<engine>` with the same arguments plus one handle, and a handle parameter's
  name sets its kind. The tier comes from the binding. `verify_routes` refuses to publish unless `dladdr` shows each
  symbol defined in the library named, not merely reachable through `libmayaz`.
- **One resolver per language,** each in a marked `ROUTING RESOLVER` section: `bin/mayaz` (sh with awk),
  `demo/bench.c` (C, with `dladdr` checks), and `mayaz_ctypes.py` (`route`, `load`, `engines`, `manifest`, using
  `tomllib` or the subset reader on Python 3.9). `bench` is engine-agnostic: one route struct and two driver
  typedefs, with no engine enum and no hard-coded symbols.
- **Demos read the engine list from the record.** `golden.sh`, `engines.sh`, `duo.sh` and `decide.py` check
  `MAYAZ_ENGINES` (the engines the manifest routes whose admitting self-test passed on the route's tier).
  `MAYAZ_GPU` and `MAYAZ_NPU` are gone.
- **Refusals.** Each case exits 2 or raises, naming the engine and the folder: an unknown engine, a missing library,
  a symbol defined in another object, a handle of another kind (`bench selftest A --handle-from B`, `Model(share=)`),
  and a self-test whose `tier=` differs from the route. The C99 fallback stays explicit: it is the `cpu` route, or a
  whole-folder fallback in the runner.
- **Where it ran.** `bench selftest` prints `tier=`. `bench` prints each engine's tier and library. `bin/mayaz`
  prints `engines: cpu (c99) gpu (agx) auto (agx)`, and `bin/mayaz routes` gives the full table. `Model` exposes
  `.route` and `.tier`. `decide --json` adds `engine` and `tier`.
- **Lint.** `routing_lint` runs in every `ilk` command, after `align`. Outside a resolver section it rejects
  `PLATFORM`, `platform.toml`, `devices=`, `lib<NAME>_`, a handle-taking driver's symbol, a handle call and
  `MAYAZ_GPU`/`MAYAZ_NPU` in `bin/<NAME>`, `demo/*` and `<root>/*.py`. Before the migration it flagged 34 sites; now
  it flags 0.
- **Routing test.** `proto/ilk/routing_test.py mayaz.ilk` runs on every published folder matching the host. It
  covers the legacy folder as published, a new-style fixture made from the same binaries (renamed device libraries,
  today's bench, no `PLATFORM`), and the four mutations.
  - gold: `linux-aarch64`, `linux-aarch64-t8103` (cpu, agx) and `linux-aarch64-cpu-t8103` (cpu): 149 ok, 0 failed.
  - cake: `darwin-arm64` (cpu, metal) and `darwin-arm64-t8132` (cpu, metal, ane, auto): 142 ok, 0 failed. This
    includes npu↔gpu handle refusals and `npu` routing to ane even though ane sorts first in `devices=`.
  - tosh: `linux-x86_64` and `linux-x86_64-x86_64_v3` (cpu, vulkan): 122 ok, 0 failed.
- **Real build path.** `cmd_build` ran on gold against a scratch copy of the package, with evidence gating stubbed.
  It published `linux-aarch64-apple-m1/` with `libmayaz_agx.gpu.so` and a verified `platform.toml`, and removed the
  same-id `linux-aarch64-t8103/`. The runner, `bench`, `golden auto` and `decide --engine gpu --json` then ran on it.
- **Not done here (per lane rules):** no `ilk check` or `ilk build`, and nothing republished under `bin/`. The
  published folders still hold `PLATFORM` and are read through the legacy branch of each resolver.
  `impl/*/README.md` still mention `libmayaz_<tier>.so`. They were left alone because files under `impl/` are hashed
  into the unit; see [the impl docs task](task-ilk-exclude-impl-docs-from-evidence-hash.md).
