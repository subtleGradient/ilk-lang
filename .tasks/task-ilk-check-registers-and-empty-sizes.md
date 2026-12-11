---
id: task-ilk-check-registers-and-empty-sizes
level: low
status: done
blocked_by: []
---

# `ilk check`: verify callee-saved registers, and try empty sizes

Found by [retro 2](../proto/notes/lawdd-retro-2.md). Two plausible mistakes in `gather` got past `\ev`: a counter kept in x19, and a row written
when `R = 0`. Only the slower bounded run caught them. Both checks are cheap and would cover every CPU cell, proved or not.

- **Registers:** on AArch64, call each cell through the sentinel trampoline in [a64_call.h](../ilk/bounded/a64_call.h), so that a changed
  x19 to x29, low half of v8 to v15, SP or FPCR fails the check.
- **Empty sizes:** for each size a column's `\cap` allows to be 0, run a case with it 0. Where a cell can't take 0, `\cap` must say so.
  `colscale/aarch64` is one: it still writes when `R = 0` or `L = 0`.

Done when both `gather` mutants fail `ilk check` on cake, with tests, every CPU cell still passes there or has its `\cap` corrected, and the added time is in
Evidence.

## Evidence (2026-12-11)

**Started 02:16 (EST), checks on cake done 02:55, on tosh 03:14, ended 03:16.** No token count was recorded.

**Reached: done.** Every criterion is met on cake, with one reading stated below (the mutants ran through check's own functions, not the `ilk check` command). tosh agrees. gold's records wait for gold.

### What `ilk check` does now ([ilk.py](../ilk/ilk.py) docstring, "How check calls a cell")

- **Registers.** On AArch64 every cell of a CPU tier, c99 included, is called through [abicall.c](../ilk/abicall.c), which uses
  [a64_call.h](../ilk/bounded/a64_call.h)'s trampoline: sentinels in x19 to x29 and d8 to d15 (the low halves of v8 to v15), a 4 MiB
  stack of its own with arguments past the eighth on it, and a case fails if SP, FPCR, those registers or (Darwin only, since Linux lets a callee use it)
  x18 differ afterwards, or if the 64 bytes above its stack arguments changed. There's no bound on stack use below SP, since c99 cells call libm, and no
  signal handler, so a fault ends the checker as a direct ctypes call always did. Device tiers and x86-64 get the plain call.
- **Empty sizes.** A *size* is an int that is a whole dimension in the signature (`y[R, ld]`) or ends a slice from 0 in `\law` (`:L`).
  Each size that a `rand` line draws only from values ≥ 1 gets one extra line: that line with the size set to 0, min(N, 4) cases. The exception is
  a size that `\cap` floors on that tier: `NAME ≥ k`, `A, B ≥ k`, `k ≤ NAME` or `k ≤ x < NAME`, scoped by `pre (T):`. A zero case
  whose *derived* ints break a floor is outside `\cap` and is not run. An empty output compares equal whatever its shape.
- Both are in the hashed checker region, and `checker_identity` now also hashes abicall.c and a64_call.h. `bounded.py`'s `\ev rand` step
  and `lawfast quick` call the same functions (`run_cell` with `call_kind`, `run_empty`).
- Tests: [test_abicall.py](../ilk/test_abicall.py), 9 tests, also run by `test_ilk.py` (115 pass, gold, stdlib only; 7 pass on
  cake, Darwin). They plant a cell for each rule (x19, x29, d8, FPCR, SP), and cover the high half of v8, a correctly saved x19, ten
  arguments, a negative return, sizes, floors, tier scopes and derived floors.

### The two `gather` mutants (cake)

From `gather_bounded.py`, whose `\ev rand` step runs `ilk check`'s own `run_cell` and `run_empty` with check's call, on
the mutated listing. `ilk check` has no mutant mode, so this is the run the task asked for in everything but the command name.

| mutant | `\ev` before | `\ev` now | how |
|---|---|---|---|
| `no-empty-guard` | slips | **caught** | `empty: R = 0`: wrote outside y |
| `t-in-register-t` | slips | **caught** | a callee-saved register of x19-x29 changed |
| `pad-one-too-many` | caught | caught | |
| `cols-low-12-bits` | slips | slips | built to slip; only the proof sees it |

The script still prints `PREDICTED ('slips', 'caught')` for both, because its predictions were made under the old check. I've left them
as written.

### Cells that failed the new checks, and the `\cap` corrections

Probed on cake, every column in its own process, for every tier there (aarch64, aarch64_amx, c99, metal).

| cell | failure | correction | callers never pass 0 because |
|---|---|---|---|
| `common:colscale/aarch64` | wrote outside y at `R = 0` and at `L = 0` (as retro 2 said) | `pre: R ≥ 1 · L ≥ 1` (the column; exactly the colscale-tests lane's contract) | R = 64 (mayaz) or head_dim; L = Lq = ceil16(L), and decide and denoise return -1 unless L ≥ 1 |
| `common:gemm/aarch64_amx` | **traps (SIGTRAP) at `J = 0`**, even with a plain call: the whole check dies | `J ≥ 1` in its `pre (aarch64_amx)` | every J is a model width, 64, Lq, or `nj = min(DN_GJ, J - j0)` over `ceil(J / DN_GJ)` parts |
| `mayaz:ln/aarch64`, `rope/aarch64`, `geglu/aarch64` | wrote outside y, x or g at `L = 0` | `L ≥ 1` in `pre (aarch64)` | decide passes Lq ≥ 16 |
| `mayaz:bias/aarch64` (proved) | at `Lq = 0`: wrote 4 bytes at the caller's `[sp]` (its loops are do-while) and 16 past bg and bl | `Lq ≥ 4` in `pre (aarch64)`, which is the law's own `pre_aarch64.2` (`4 ≤ Lq`). The cell matches its proved law; `\cap` hadn't said it | decide passes Lq ≥ 16 |
| `mayaz:embed` (law) | `\law` can't evaluate at `V = 0` | `pre: 0 ≤ ids < V` (dllm's embed already says so) | decide returns -2 unless every id < NV |
| `mayaz:pool` (law) | `\law` reads `hT[:, 0]`, so `ld = 0` is undefined | `pre: 0 ≤ os < ld · 0 ≤ oe < ld` | decide returns -3 unless os, oe < L ≤ Lp = ld |
| `dllm:vocab_top1` (law) | no arg-max at `V = 0` | `pre: V ≥ 1` | denoise returns before the call when `nv ≤ 0` |
| `dllm:vocab_merge` (law) | `\law` reduces over `T = 0` parts | `pre: T ≥ 1` | T = ceil(vocab / C) with a fixed vocab |

**A stale tier name made every `pre (t8103)` scope nothing.** `t8103` became `aarch64` (the NEON cells) and `aarch64_amx` (gemm) in
9d0899b on 2026-12-06, and `\cap` was never updated. I renamed the 12 clauses in common and mayaz `spec.ilk`, with a note at the top of each.
Without that, `pre (t8103): K ≥ 1` wouldn't have reached `aarch64_amx`.

**Not corrected, for later:** under my first, broader rule, tosh found `gemm/vulkan` writing outside a buffer at `K = 0`. K isn't a size
by the rule as it stands, so nothing tests it now, and agx can't be tried here. If K = 0 should be allowed, `gemm` needs a `pre (vulkan): K ≥ 1` or a fix.

Every other cell on cake passed both new checks: 37 + 58 + 274 + 5 empty-size cases across common, mayaz, dllm and hlike.

### Added time (cake, idle but for one other lane)

Rand lines only, per package, from a lane script (timing.py, not kept): `run_cell` with a plain call, then the same with check's call, then the empty lines.

| package | rand cases | plain | sentinel call | empty-size cases | their time |
|---|---:|---:|---:|---:|---:|
| common | 349 | 0.54 s | 0.45 s | 37 | 0.04 s |
| mayaz | 432 | 0.81 s | 0.83 s | 58 | 0.08 s |
| dllm | 749 | 2.13 s | 0.85 s | 274 | 0.11 s |
| hlike | 518 | 0.07 s | 0.08 s | 5 | 0.00 s |

The sentinel call costs nothing measurable; the plain pass ran first and paid the warm-up. Empty sizes add 0.23 s across all four.
abicall builds once per content (one `gcc` of 60 lines). **The one-time cost is the hash:** every exhaustive-sweep memo is keyed by the checker,
so the first check after this change sweeps again. On cake that was 37 s for expneg and 135 s for gelu. A full check of all seven packages there took 914 s, mostly dllm's end-to-end goldens.

### Records voided

The checker region is part of every cell's hash, so **every cell record on every platform is voided**, not only the corrected columns.
On master that was 373 passing records: darwin-arm64 106, linux-x86_64 125, linux-aarch64 142. `bounded` and `speed` follow the cell hash, and so do the exh memos.
Proof records don't (`ilk status` still shows bias and gather `proved (draft law)`), since their inputs don't include `\cap` or the checker.

- **darwin-arm64, redone on cake:** common 18, mayaz 39, dllm 51, hlike 3, hatom 2, all passing. `bounded` was re-earned with the cells'
  words unchanged: `mayaz:bias/aarch64` b5b77aeb2c457f67, 513,080,343 inputs in 173 s, all 5 mutants caught; `dllm:gather/aarch64`
  6323bf263e51823d, 7,805,344 inputs in 14 s. gather's `speed: slower` verdict carried over, since it's keyed by words. Both now read
  `proved (draft law) · missing: swept, golden`.
- **Not redone anywhere:** m04core and m05core. The check stops at their driver hook, because `M04 is not the pinned 03af72a file`
  (M05 likewise) on cake and tosh. This failure predates this change: the upstream file in the tree no longer matches its pin. Their c99 rand cells
  passed both new checks on cake before the stop, but no record was saved.
- **linux-aarch64: only gold can redo** its 142 records: c99, aarch64 and aarch64_amx on Linux, agx, and vulkan on gold's GPU, including 11
  end-to-end drivers. I didn't run anything on gold. That run should be a confirmation, and is the first time the register check
  meets Linux's x18 rule and the agx kernels meet empty sizes.
- **linux-x86_64, redone on tosh** (02:36 to 03:14; dllm's end-to-end goldens took 1,865 s of it): common 18, mayaz 34, dllm 45,
  hlike 3, hatom 2, all passing. No register check there (x86-64), but empty sizes ran on c99, x86_64_v3 and vulkan with no failures.
  m04core and m05core are stopped by the same pin as on cake.
