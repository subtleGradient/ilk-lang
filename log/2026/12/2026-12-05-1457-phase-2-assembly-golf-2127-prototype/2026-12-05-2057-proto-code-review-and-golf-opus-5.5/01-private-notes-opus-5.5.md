Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/00-manifest-opus-5.5|review manifest]]

## Code Review Log: `proto/` at 3fd3d5b (the author's own prosecution)

This is the implementing lane (opus-5.5) prosecuting its own code. It aims where the author knows the guarantees
are thinnest: the trust chain that the [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2051-ilk-lessons-learned-opus-5.5|lessons note]]
presents as solved. The independent lanes cover the rest (`lanes/`). Every reproduction below ran on a copy of the
frozen tree in the session scratchpad (`…/scratchpad/author/proto`). The repository was not touched.

### 1. Incentive (Hypothesis)

- **Claim:** the change solves a real problem. It is a callable MayaZ-17M decision primitive with no text
  generation, matched to onnxruntime, plus a notation whose tool binds only checked code.
- **Evidence:**
  - [FILE] `ledger.json`: 38/38 cells pass at their current hash. The drivers' golden, poisoned and pairs evidence
    reaches max |Δlogit| 8.9e-6.
  - [FILE] `notes/bench-latency-cpu.txt`: 0.77 ms at 23 tokens.
  - The incentive holds for the *primitive*. For the *notation*, the incentive is the guarantee "build binds only what
    passed", and that is the guarantee attacked below.

### 2. Adversarial Attack (Falsification)

**P1 [blocker]: `_api` sits outside every hash, so a broken weight loader ships with every PASS current.**
- [CODE] `ilk/ilk.py:467-475`: `cell_hash` covers `PRELUDES[tier]` plus the column's law, evidence, cage, tier text
  and signature.
- [CODE] `ilk/ilk.py:179-182`: `PRELUDES` holds only the `_prelude` columns, plus `_agx_host` for `agx`.
- `_api` (`mayaz.ilk:1507-1576`) holds `mayaz_open` (weight order, the q pre-scale, panel packing, arena sizing),
  `mayaz_poison` and `mayaz_decide_ids`. No hash includes it.
- [RUN] Changed `*= 0.125f` to `*= 0.25f` in `RDM`. Result: `ilk build` exits 0, and all three driver records are
  still `pass` with a current hash. The shipped library gives **max |Δlogit| 2.26 and 5/22 argmax flips** on the golden
  set.
- **Fix:** hash `_api` (and any non-prelude `_` column) into every driver's hash, or into a store-level "runtime" hash
  that the drivers' records carry and `build` compares.

**P2 [blocker]: `ilk check` rewrites the shipped `build/libmayaz.so` without `build`'s refusal rules.**
- [CODE] `ilk/ilk.py:952-953`: `cmd_check` calls `write_build(prog, bound_now)`.
- [CODE] `ilk/ilk.py:568`: `write_build` aliases every *unbound* column to its `\c99` cell, whether or not that cell
  passed.
- [CODE] `mayaz_ctypes.py:43`: `Model()` loads `build/libmayaz.so` by default.
- [RUN] Broke `bilin`'s `\c99`, then ran an unrelated `ilk check --col pool`. That check rewrote `build/libmayaz.so`
  and `build/binding.json` (now `"bilin": "c99"`). `ilk build` still refuses ("no checked cell for bilin"), but
  `Model()` now returns **max |Δlogit| 3.00 and 10/22 flips**.
- The refusal guards a command, not the artifact. `binding.json` claims a binding that nobody checked.
- **Fix:** `check` builds into a scratch path (for example `build/check/`), never `build/libmayaz.so`. The shipped
  library and `binding.json` are written only by `build`, which could also stamp the library with the ledger hash it
  was built from.

**P3 [risky]: a driver's evidence records CPU cells by tier name, not by hash.**
- [CODE] `ilk/ilk.py:986-991`: the driver record stores `binding` (column → tier) and `agx` (GPU cell → hash). There
  are no `\c99` or `\t8103` hashes.
- [CODE] `ilk/ilk.py:597-607`: `build` compares only those two.
- [RUN] Edited `bias`'s bound `\t8103` cell and re-checked only `bias` (21:02). `ilk build` exits 0, although
  `decide/c99`'s end-to-end evidence was recorded at 20:42 against the old cell.
- **Narrowing:** an edit to `\law`, `\ev` or `\cap` also changes the column's `agx` hash, which the drivers record, so
  `build` catches it by coincidence. Only edits confined to `\c99` or `\t8103` text slip through.
- That is exactly the class driver evidence exists for: writes into padding, which the `[:, :L]`-sliced laws of `ln`,
  `rope`, `colscale`, `geglu` and `softmax` never compare, and state between calls (F1).
- **[SPEC] The lessons note §5** says "the ledger now records the binding (and the GPU cell hashes)… and `build`
  refuses when they differ". That is literally true, but it reads as a complete rule, and the CPU half is tier-only.
- **Fix:** record `{column: (tier, hash)}` for every bound cell. Compare hashes, not tier names.

**P4 [risky]: a mistyped evidence kind is a PASS with 0 cases.**
- [CODE] `ilk/ilk.py:983-984`: unknown kinds append "[not run by ilk check]" and add no failure.
- [CODE] `ilk/ilk.py:993`: status is `pass` whenever `fails` is empty.
- [RUN] With `rnad 12:` in `bilin`'s `\ev` and a `\c99` that returns zeros, `ilk check --col bilin` gives `PASS
  bilin/c99 0 cases`, and the ledger health line reads **38/38 pass at current hash**.
- `Model()` (through P2) returns logits `[0, 0, 0, 0]`. `build` happened to refuse, but only through P3's coincidence:
  the edit changed `bilin`'s agx hash.
- 38/38 was the health signal in the GPU note.
- **Fix:** a cell with 0 cases, or with any evidence line the checker did not run, is `unchecked`, not `pass`. Unknown
  kinds are a parse error.

**P5 [risky]: the tool's own code is not part of any identity.**
- [CODE] `ilk/ilk.py:924-943`: `toolchain()` stores `ilk.py`'s hash in the ledger header for every run, but
  `binding()` and `build` never compare it.
- The generator (`extract`, `agx_glsl`, the wrappers with their canaries and buffer copies) decides what code is
  built and how it is checked. A generator change keeps every PASS.
- **Fix:** put the `ilk.py` hash (or a generator version) into every cell record and treat a mismatch as stale.

**P6 [nit]: `rand N` can run far fewer than N cases.**
- [CODE] `ilk/ilk.py:787-794`: when the enumerated domain is at most N, the checker runs the domain once.
- [RUN] `bias` says `rand 16` and runs **6** cases. Its random `pos` and `seg` arrays are drawn once per `L`.
- The ledger's `cases` field is honest, but the evidence line overstates coverage.
- **Fix:** run `max(N, |domain|)` cases, cycling the domain, or reword the kind to `all × k`.

**P7 [nit]: ledger writes are not atomic.**
- [CODE] `ilk/ilk.py:460-461`: `write_text` in place. An interrupted 8-minute check can truncate the ledger.
- **Fix:** write to a temporary file, then `os.replace`.

### 3. Simplicity (Stability)

- **Claim:** the design is the simplest possible. It isn't, but the excess is mostly confined:
  - one store, one tool, one ledger
  - the generator emits plain C, assembly and GLSL that a reader can open in `build/`
- **Complexity that is not paying its way:**
  - three different identity mechanisms for one question ("did what ships pass?"): cell hashes, tier-name bindings
    and GPU hash maps
  - P1 to P5 are all gaps *between* these mechanisms. One per-bound-cell `(tier, hash)` map plus a runtime hash plus
    a tool hash would replace all three.
- **[CODE] `eval` of `\law` and `\ev` text** with only `ns` as globals is simple and fine for a single trusted author.
  The store is code, and the trust model should say so (lane A may say more).

### 4. Reversibility (Safety)

- **Claim:** everything can be undone without fire.
- **Evidence:**
  - all local, and now under git (`8dac1e2`)
  - `ilk check` and `build` are pure regenerations of `build/`
- **Against reversibility:**
  - `build/` products, `__pycache__`, executables, and 70 MB of `golden/weights.f32` are committed, so every rebuild
    churns binary diffs, and the weights are in history for good
  - P2 means `check` mutates the shipped artifact as a side effect
  - P7 means an interrupted check can damage the one file that holds the evidence

## What this pass did not attack (left to the lanes)

- AAPCS64 and AMX discipline in each assembly cell (lane B)
- Vulkan synchronization and resource lifetimes (lane C)
- the boundary's rendering and temperature path against the upstream server (lane D)
- claims in the notes (lane D)
- golf scoring (lane G, then the author's own in the verdict)
