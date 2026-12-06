Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/00-manifest-opus-5.5|review manifest]]

# Defense Brief

The author lane (opus-5.5) switches sides here and tries to rebut every `[blocker]` and `[risky]` item, from its own
private notes (P) and from lanes A, B, C and D. Items found by more than one lane are merged; the IDs in brackets
point to each lane's write-up under `lanes/`.

The defense ran these checks of its own:
- **A rebuild of HEAD** in a scratch copy:
  - the generated `c99.c` and `t8103.s` are byte-identical to the committed ones
  - the library's `.text` and `.rodata` are identical to the committed `libmayaz.so`. Only the file hash differs,
    from symbol-table and ELF metadata.
  - golden: cpu 8.94e-6, agx 8.11e-6, auto 8.94e-6, 0 flips
- **Re-runs** of D1, D6, D7/A9, B8, D12 and the AMX gate.

Where a lane's reproduction was destructive to the shared machine (core dumps, GPU races), the defense cites it and
does not repeat it.

**A framing that applies to every trust-chain item:** at HEAD, nothing shipped is wrong.
- The ledger's 39 records match the store's hashes (A, "checked and found sound").
- The committed library is what `build` would produce.
- Four lanes independently found the numerics sound to 1,536 tokens:
  - B: 29 lengths, 7.9e-6
  - C: GPU = CPU to 1.1e-5
  - D: 8 new real-text and unicode items, 7.4e-6
  - the author: golden
- The blockers are therefore **latent**. Each is a path by which a *future* edit ships wrong code while the ledger
  says PASS. For a notation whose whole claim is "the library cannot be built with an unchecked cell"
  (`ilk/ilk.py:23-24`), a latent hole in that claim is still a blocker for the claim.

## Trust chain

### TC1: `_api` sits outside every hash [P1, A1]
- **My claim:** an edit to the weight loader keeps every PASS current, and `build` ships wrong logits.
- **Defense hypothesis:** `_api` isn't a cell, the guarantee is stated per cell, and the next driver check would catch
  the edit anyway.
- **Evidence search:**
  - Nothing *triggers* that next driver check. [RUN] (author and A) a q-scale edit gives `build` exit 0 with driver
    records still current, and 5/22 flips.
  - The docstring says "the library cannot be built with an unchecked cell", and `_api` is compiled into that
    library.
  - `mayaz_poison`, the hook the poisoned evidence relies on, also lives here, so the evidence that is meant to catch
    a loader bug can itself be emptied silently.
- **Verdict:** `survives`. Blocker for the guarantee; latent at HEAD.

### TC2: `check`, `cap` and `bud` overwrite the shipped library without `build`'s refusals [P2, A3, G]
- **My claim:** the library that `Model()` loads by default is rewritten by any targeted check, with unchecked
  fallbacks.
- **Defense hypothesis:** checking has to build something, and `build` remains the release step.
- **Evidence search:**
  - [CODE] `write_build` is the only writer, and three non-release commands call it (`ilk.py:952`, `:1054`,
    `bud.py:86`). `mayaz_ctypes.py:43` and `demo.py:22` load `build/libmayaz.so`. There is no separate release path.
  - [RUN] (author) after `check --col pool`: 10/22 flips, while `build` keeps refusing.
  - [RUN] (A) after `cap`, `binding.json` is byte-identical while the library changed, and a failed check leaves its
    failing library behind.
- **Verdict:** `survives`. Blocker; latent at HEAD (the committed library equals a fresh `build`).

### TC3: driver evidence pins CPU cells by tier name only [P3, A2]
- **My claim:** re-checking one CPU cell refreshes the binding without re-running the drivers.
- **Defense hypothesis:**
  - Every column with an `\agx` cell has its law, evidence and cage pinned through the drivers' `agx` hash map, so
    only edits to `\c99` or `\t8103` text slip through.
  - The cell's own law catches those.
- **Evidence search:** the narrowing is real ([RUN], author: a `\ev` edit made `build` refuse through the agx map).
  The second half fails, because cell evidence doesn't cover how `decide` calls the cells. [RUN] (A) `embed` made
  wrong only for ids ≥ 1000, which no `\ev` draws:
  - `check --col embed` passes
  - `build` exits 0
  - a re-check of `decide` fails with 16/22 flips
- **Verdict:** `survives`. Blocker, upgraded from my own `risky`, because A proved the consequence.

### TC4: evidence that never runs counts as a PASS [P4, A4]
- **My claim:** a mistyped evidence kind is a PASS with 0 cases, and golden counts are never enforced.
- **Defense hypothesis:** no record at HEAD has 0 cases, so this is about typos that haven't happened.
- **Evidence search:**
  - [RUN] (author) no zero-case records at HEAD.
  - But [RUN] (A) mistyping the *driver's* kinds also drops its binding and agx pins, which switches off both of
    `build`'s staleness checks: a `decide` off by +1.0 got built. A 2-line `items.jsonl` passes `golden 22`.
  - The guard is one comparison.
- **Verdict:** `survives`. Blocker; latent at HEAD.

### TC5: a PASS isn't tied to the tool, the law helpers, the toolchain or the GPU compiler [P5, A7, C4, D12]
- **My claim:** generator or helper edits keep every PASS.
- **Defense hypothesis:** the GPU tier hashes `AGX_GEN_VERSION`, and the toolchain is recorded on every run.
- **Evidence search:**
  - [CODE] `AGX_GEN_VERSION` is bumped by hand, and the CPU tiers have nothing like it.
  - [RUN] (author) the toolchain is one ledger-wide field: 0 cell records carry it, and history entries hold only
    `at`, `cmd`, `failed`, `generator` and `only`.
  - [RUN] (A) changing `ln0`'s eps in `ilk.py` leaves `ln/t8103` attested and buildable, and a re-check then fails.
  - Mesa (a `-devel` snapshot) compiles every shader at runtime and is pinned nowhere.
- **Verdict:** `survives`, risky. My P5 is narrowed for the GPU tier, but A7 broadens it to the law helpers, which is
  worse.

### TC6: listed evidence combinations are not run [P6, A5, B3]
- **My claim:** `rand N` lines read as cross-coverage that the sampler doesn't produce.
- **Defense hypothesis:** the code is correct on the missing combinations.
- **Evidence search:**
  - True: [RUN] (B) all 540 gemm edge combinations pass, and (C) 48 extra GPU shapes pass.
  - But the gemm layout used by attention (lp = lq = 0) and `GEMM_BLOCK 1,1` never run at cell level, and with TC3
    an edit that breaks only them would ship.
- **Verdict:** `survives`, risky, as a signal defect. No wrong result exists today.

### TC7: the exhaustive check accepts NaN outputs [A6]
- **Defense hypothesis:** the shipped `expneg` and `gelu` produce no NaN.
- **Evidence search:** [RUN] (A) no NaN on a 1/97 stride. But the strongest evidence class can't certify NaN-freedom,
  and `run_cell` gets this right.
- **Verdict:** `survives`, risky; latent.

### TC8: the cage lint misses escapes, and `build` ignores its verdict [A8]
- **Defense hypothesis:** the lessons note already says `cap` checks only leaf-ness, syscalls and `adrp`.
- **Evidence search:** the scope was disclosed. Not disclosed:
  - `ret xN`, pointer-auth branches, `mrs` and conditional branches out of the cell pass
  - the verdict is unhashed
  - `build` binds a cell whose `cap` FAILs ([RUN], A)
- **Verdict:** `survives`, risky. The disclosure covers what is checked, but not that nothing depends on it.

### TC9: GPU canaries can't see over-reads [C3]
- **Defense hypothesis:** no current shader reads out of bounds.
- **Evidence search:** C checked every index expression and agrees. But [RUN] (C) the same off-by-one read FAILs
  `bilin/c99` and PASSes `bilin/agx`, while the ledger presents both PASSes as equal.
- **Verdict:** `survives`, risky; latent.

## GPU runtime

### GPU1: one process-wide command buffer, no lock [C1, D2, G]
- **Defense hypothesis:** `decide_agx`'s `\cap` says "one call at a time per process", and `bench duo` respects it.
- **Evidence search:**
  - [RUN] (C) two handles share ctx, cb, fence and queue.
  - The rule is stated in one `\cap`, contradicted by `decide`'s "separate handles share nothing", and missing from
    `decide_auto` and `mayaz_ctypes` ("one call at a time per Model").
  - The upstream reference takes a lock (`inference.py:68`).
- **Verdict:** `survives`, risky. Not run live, on purpose.

### GPU2: any Vulkan failure aborts the host process [C2, D3, G]
- **Defense hypothesis:** this is a prototype on a known machine.
- **Evidence search:**
  - [RUN] (C and D independently) no driver gives exit 134, and a hidden render node gives a loader abort.
  - `decide_auto`'s "ag may be NULL" fallback is unreachable.
  - `libvulkan.so.1` is NEEDED even by CPU-only callers.
  - The user asked for a "directly callable primitive". Killing the caller is the one failure a primitive must not
    have.
- **Verdict:** `survives`, risky. It's the highest-blast-radius item in the review.

### GPU3: `decide_agx` doesn't check that `m` and `ag` belong together [C5]
- **Defense hypothesis:** this is API misuse.
- **Evidence search:** [RUN] (C, computed and not dispatched) the weight addresses land inside other live buffers,
  which predicts silent wrong logits with status 0. `decide` refuses every other bad input, and this check is one
  comparison.
- **Verdict:** `survives`, risky.

## CPU cells and boundary

### CPU1: zero-extent calls write, and `bias` at Lq = 0 writes into the caller's frame [B1]
- **Defense hypothesis:** `decide` never passes 0.
- **Evidence search:** true. [RUN] (B) a 29-length sweep down to L = 1. But the symbols are exported, and their own
  `\cap` preconditions admit 0. Counsel's F3/F9 fix went to three cells and not their siblings.
- **Verdict:** `survives`, risky (memory safety outside `decide`'s use).

### CPU2: `ln/c99` uses fixed `MAXL + 8` stack arrays [B2]
- **Defense hypothesis:** `decide` stays at or below 1,536.
- **Evidence search:** true. But `ln/c99` is the fallback binding, and the bound is stated nowhere. [RUN] (B) L = 1545
  is silently wrong, and L ≥ 1546 smashes the stack.
- **Verdict:** `survives`, risky.

### CPU3: one handle on two threads gives silent wrong logits [B4]
- **Defense hypothesis:** counsel's F2 was settled as a documented contract.
- **Evidence search:** [RUN] (B) 18 finite-but-wrong and 46 NaN results out of 80, all with status 0. A documented
  contract with silent violation is the failure mode the store's own lessons warn against. A busy flag costs one
  atomic.
- **Verdict:** `survives`, risky.

### CPU4: AMX is used with no runtime capability check [author golf, G]
- **Defense hypothesis:** this kernel advertises `apple_amx`, and Asahi enables AMX.
- **Evidence search:** [RUN] the store has no `getauxval`, `apple_amx` or HWCAP check. On a kernel without AMX
  support, the AMX words are undefined instructions. That's inferred and not run.
- **Verdict:** `survives`, risky; untested.

### BND1: `Model.decide` fails unless the caller has set `sys.path` [D1]
- **Defense hypothesis:** `demo.py` shows the intended use.
- **Evidence search:** [RUN] (author) `import mayaz_ctypes; Model().decide(...)` raises `ModuleNotFoundError: No
  module named 'mayaz'`. `demo.py:6` hides it. The headline text-level API fails on its first call.
- **Verdict:** `survives`, risky. It fails loudly, with a 3-line fix, but it is the API the notes advertise.

### BND2: using a Model after `close()` segfaults; no finalizer [D4]
- **Defense hypothesis:** this is misuse.
- **Evidence search:** [RUN] (D) exit 139. Python callers expect an exception, not a dead interpreter.
- **Verdict:** `survives`, risky (low).

### EV1: long-input and GPU-route evidence isn't in the repository, and the store cites files that lack it [D6, C7, G]
- **Defense hypothesis:** the long-input results were real, and they were run.
- **Evidence search:**
  - The substance holds: [RUN] (C) 289 to 1,536 gives GPU = CPU to 1.12e-5, and (D) 8 new items to 1,536 stay within
    7.4e-6.
  - But [RUN] (author) none of the committed notes holds 1535, 1015, 144.8 or 60.6.
  - `mayaz.ilk:1495` cites `notes/bench-latency-*.txt` for them, which is a false citation.
  - The ledger's GPU route rests on one item (565 tokens).
- **Verdict:** `survives`, risky, as an evidence and claims defect. The fidelity claim is true.

## Downgraded or withdrawn

- **D7/A9, `bud` can't fail:** `downgraded` to nit. [RUN] confirmed (`bud.py:109` discards `_report`). But no gate
  consumes `bud`'s exit code, and its printed OVER rows and the ledger are honest. It is a nit until something depends
  on the exit status.
- **D15, `precision.py` computes in float64:** `downgraded` to nit. Float64 activations *under*-state fp16-weight
  error, so the measured 3e-3 is a lower bound, and the fp32 decision stands.
- **D8, energy at 71 tokens:** `survives` as a nit. Within idle drift, the conclusion "the CPU is cheaper at 71 tokens"
  isn't established.
- **P7/A10, non-atomic ledger and lost updates:** `survives` as a nit.
- **No item was withdrawn.** Every finding I attacked had a reproduction or a code citation that held.

## Claims the defense concedes (corrections recorded in the review index, not by editing old notes)

| Claim | Where | Status | Evidence |
|---|---|---|---|
| the toolchain pin goes into "every check record" / "each record carries" it | lessons §5; prototype index | false | one ledger-wide field, overwritten by every run (D12) |
| "build refuses when they differ" as a complete rule | lessons §5 | overstated | CPU cells pinned by name only (TC3); `_api` unhashed (TC1); check rewrites the library (TC2) |
| "the lens showed DRAM-bound weight streaming" | lessons §6; prototype index | overstated | gemm time grows 2.2× for 2.5× the columns with the same weights (D) |
| GPU `ln` 178 → 47 µs | GPU note | contradicted | `agx-stages-565.txt`: 54.2 µs |
| "At 71 tokens the CPU is cheaper" | GPU note | not established | idle drift of 1.9 W (D8) |
| "2.3× the CPU alone" from `duo` | GPU note | overstated framing | baseline is one core; no two-core control (D10) |
| long-input rows (307 to 1,535 tokens) and "6 new rendered items" | GPU note; `mayaz.ilk:1495` | true but uncommitted; citation false | EV1 |
| text-level demo "max \|Δprob\| ≤ 1.1e-6" | prototype index (18:45) | stale at HEAD | 1.4e-6 now (D); true when written, before the erfcc change |
| "interleaved, they're identical" (`decide_auto` vs `decide`) | lessons §6 | not in the files | it was run in this session's transcript (814 against 816 µs), but no committed file holds it; the ledger's `bud` rows show +7.5% |
| F2 (two threads on one handle) is "by design", so documenting it was enough | opposing-counsel note | accurate as stated; the review disputes the design | silent wrong results with status 0 (CPU3); a busy flag would turn them into refusals |
