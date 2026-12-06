Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/00-manifest-opus-5.5|review manifest]]

# Review: `proto/` at 3fd3d5b, the MayaZ-17M interlinear-kernel prototype

## Summary

`proto/` is a callable MayaZ-17M decision primitive (token rows in, one logit per option out, probabilities at the
boundary) with three engines:
- portable C
- NEON + AMX assembly
- Vulkan compute on the M1's GPU

It is written in an experimental notation (ILK), whose tool claims that the library "cannot be built with an
unchecked cell".

The review asked two questions:
1. **Is the primitive right?**
2. **Does the notation's guarantee hold?**

**The answers:**
1. **Yes**, as far as five lanes could push it.
2. **Not yet.** Four latent holes let a future edit ship wrong code while the ledger says PASS.

The GPU runtime's failure and threading contract also needs work before anything long-lived embeds it.

## Good: what survived the attack

- **Numerics, end to end.** Four lanes, working independently, found no defect on the decision path:
  - **Lane B:** 29 lengths from 1 to 1,536 and K from 1 to 64. Max |Δlogit| 7.9e-6 against onnxruntime. Bit-identical
    with the arena filled with NaN, ±inf, 3e38 or noise.
  - **Lane C:** GPU equals CPU from 289 to 1,536 tokens to within 1.12e-5, with no changed answers.
  - **Lane D:** 8 new items (real prose, CJK, Arabic, emoji, JSON), up to 1,536 tokens: ≤ 7.4e-6 on all three engines.
  - **Probabilities:** they match the upstream `mayaz.inference.Model.decide` to within 3.5e-6, including tournaments
    with K = 70 and 150.
- **The arena fix (counsel F1)** holds for every padded length to 1,536, on both engines.
- **Machine-level discipline.**
  - AAPCS64 is respected in every assembly cell.
  - AMX_SET and AMX_CLR bracket the GEMM's only path.
  - AMX state survives signal re-entry (0 of 400 results disturbed).
  - Misaligned pair loads fault, not corrupt.
  - All 19 GPU barriers are necessary, and the golden evidence detects the removal of any one of them.
  - Push constants and buffer device addresses are within spec, and SPIR-V validates.
- **The core of the trust chain works:**
  - stale cells, tier fallbacks and GPU-cell edits all make `build` refuse
  - recorded PASSes replay bit-identically
  - the ledger matches the frozen store
- **Reproducibility of artifacts.** `weights.f32` equals a fresh export from the ONNX, whose hash matches upstream's
  pin. `items.bin` and `bench` rebuild bit-identically. The committed library's code and constants equal a fresh
  `build`.
- **Process moves.** Probing the hardware first, attacking a frozen snapshot, and showing evidence fail on the known
  bug before trusting it held up. Both golf raters scored opposing counsel on a frozen snapshot as the best decision
  in the tree (−6 and −4).

## Blockers (all latent at HEAD, all in `ilk/ilk.py`)

1. **TC1: `_api` sits outside every hash.** It holds the weight loader, the q pre-scale, the arena sizing and the
   poison hook. Changing the q scale gives `build` exit 0 with every PASS current, and 5 of 22 golden answers flip.
   (P1, A1.)
2. **TC2: `check`, `cap` and `bud` overwrite the shipped `build/libmayaz.so`** that `Model()` and `demo.py` load,
   aliasing unchecked columns to `\c99`, while `build` keeps refusing. One targeted check gave 10 of 22 flips, and
   `binding.json` stayed byte-identical. (P2, A3, G.)
3. **TC3: driver evidence pins CPU cells by tier name, not by hash.** `embed` was broken outside its `\ev` domain,
   and its cell check passed. `build` bound it, and the driver then fails 16 of 22. (P3, A2.)
4. **TC4: evidence that never runs is a PASS.** A mistyped kind gives "PASS, 0 cases". On a driver it also drops the
   binding pins, so a `decide` off by +1.0 got built. `golden 22` passes on a 2-line `items.jsonl`. (P4, A4.)

**One rule closes all four (lane A's simplification):**
- `build` is the only writer of the shipped library.
- `build` re-runs the drivers' end-to-end evidence on the exact library it is about to install (3.0 s for all 506
  decisions) and refuses on failure.
- A line that ran 0 cases, or a `golden N` that ran fewer than N, is `unchecked`.
- The driver record hashes `items.jsonl` and `weights.f32`.

The per-cell laws then become diagnostics, and the tier-name binding record can go. That's about 40 lines of
`ilk.py`.

## Should fix (risky, survived the defense)

**GPU runtime.** Order these before anything long-lived uses `engine="agx"` or `"auto"`.
- **GPU2:** any Vulkan failure calls `abort()` in the host process (exit 134 without a driver), so `decide_auto`'s
  CPU fallback is unreachable, and `libvulkan.so.1` is required even by CPU callers. **Fix:** errors as values; open
  returns NULL; submit errors return a negative code; `auto` falls back.
- **GPU1:** every GPU handle shares one command buffer, fence and queue, with no lock. The docs contradict each other.
  **Fix:** a per-handle stream or a submit mutex, and one stated rule.
- **GPU3:** `decide_agx` never checks that the model and GPU handle belong together. **Fix:** one comparison.

**The boundary.**
- **BND1:** `Model().decide()` raises `ModuleNotFoundError` unless the caller has set `sys.path`. `demo.py` hides it.
- **BND2:** use after `close()` segfaults, and there is no finalizer or context manager.
- **CPU3:** one handle on two threads returns finite wrong logits with status 0. **Fix:** a busy flag that refuses,
  at the cost of one atomic.

**Cells outside `decide`'s use.** These are exported symbols, and their `\cap` preconditions admit the failing
arguments.
- **CPU1:** zero-extent calls write. `bias` at Lq = 0 writes into the caller's stack frame. **Fix:** one entry-guard
  macro; add 0 to every extent in `\ev`.
- **CPU2:** `ln/c99` (the fallback binding) is wrong at L = 1545 and smashes its stack from 1546. **Fix:** state and
  enforce L ≤ MAXL.
- **CPU4:** AMX runs with no runtime capability check. **Fix:** check `apple_amx` at open, and fall back to `\c99`.

**Evidence signals.**
- **TC5:** a PASS isn't tied to `ilk.py`, the law helpers, glslc or Mesa.
- **TC6:** the sampler runs listed values in lockstep. Gemm's attention layout and its half/half block never run at
  cell level.
- **TC7:** the exhaustive check accepts NaN.
- **TC8:** the `cap` verdict is unhashed and ignored by `build`, and it misses `ret xN`, pointer-auth branches and
  `mrs`.
- **TC9:** the GPU canaries read back as −2.9e-16, so over-reads pass.
- **EV1:** the long-input and GPU-route evidence isn't committed, and `mayaz.ilk:1495` cites files that don't
  contain it. The ledger's GPU route rests on one 565-token item.

## Nits (in the lane files)

- **GPU:** `gpu µs` is always 0 (C6, D9). The coopmat alignment, int32 narrowing and subgroup-size assumptions are
  unstated (C8). `_agx_host` hygiene (C9). A dead branch and a wrong comment (C10).
- **CPU:** no finiteness check on the logits (B5). The c99 `fmaxf` swallows NaN (B6). Input-cell preconditions live
  in the driver (B7). A stale `build/bind.s` that shows an all-C binding (B8, G).
- **Boundary and claims:** no server-style validation (D5). Energy at 71 tokens is within idle drift (D8). `duo` has
  no two-core control (D10). Demo timings are single samples (D11). The toolchain pin is ledger-wide (D12).
- **Repository:** no requirements file and hardcoded `/var/lib` paths (D13). `.pyc` files, ELFs and 70 MB of weights
  are committed (D14). `precision.py` computes in float64 (D15). The C probability API has no evidence (D16).
- **The tool:** `bud` can't fail (A9, D7). The ledger write is non-atomic, `--col` typos pass silently, and `eval`
  is the evidence language (A10, P7).
- **The library's surface:** 90 exports, no header, and the ABI is declared by hand in three places (G).

## What the review says about the lessons note

The lessons were mostly right:
- **The portable tier as scaffold**, **probe first** and **counsel is not optional** all held. Every blocker here was
  found by attacking, not by checking.
- **"The checker passes exactly what it is given"** held, and it applies to the checker itself:
  - TC4: unrun evidence
  - TC6: lockstep sampling
  - TC7: NaN in exhaustive runs

**§5's ledger rules are where it was wrong.**
- It presents "the ledger now records the binding … and `build` refuses when they differ" as the fix for "a
  driver's PASS is a property of the driver and the cells it called". The rule is half of that: GPU cells by hash,
  CPU cells by name, `_api` by nothing, and the artifact rewritten by other commands.
- The toolchain pin is not "in every check record".

**§8 asked for a claims pass before publishing.** One was done, and it still missed:
- the toolchain claim
- the ln figure (47 µs, against 54.2 in the committed file)
- the citation in `mayaz.ilk`

A claims pass by the author is weaker than one by a lane that didn't write the claims. That is the same lesson as
counsel, applied to prose.

**ILK 0.2 order, revised by this review.** Insert a new first item before "buffers with owners":

> **0. One identity for what ships.** `build` alone writes the artifact, after re-running the drivers' evidence on
> it. The record pins every input by hash: cells, `_api`, the tool, the law helpers, golden data and GPU compiler
> identity. Evidence that didn't run is `unchecked`.

It is cheap (about 40 lines), and every other item's guarantees depend on it. Lane G's ranking puts per-macro hashing
and the ABI lint next; both fit under it.

**Checklist additions:**
- [ ] No diagnostic command writes the shipped artifact.
- [ ] `build` re-runs end-to-end evidence on the exact artifact it installs.
- [ ] Count cases, not lines: 0 cases is not a pass, and `golden N` means N.
- [ ] Put every zero, every maximum, and NaN into some `\ev` domain.
- [ ] Every failure in a library returns a code. Nothing in a library calls `abort()`.

## Verdict

**REQUEST CHANGES**, scoped:
- **The primitive's numerics: approve.** No lane found a wrong answer on any input `decide` accepts, on either
  engine.
- **The notation's trust chain: request changes** (TC1–TC4). These block the claim the notation exists to make.
- **The GPU runtime and the Python boundary: request changes before embedding** (GPU1–3, BND1–2, CPU3). They're fine
  for the current single-threaded bench and demo use.

Making the changes is the user's call. None has been made: this review changed no file under `proto/`.
