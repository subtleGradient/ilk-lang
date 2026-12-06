---
id: task-ilk-engine-routing-pit-of-success
level: low
status: pending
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
