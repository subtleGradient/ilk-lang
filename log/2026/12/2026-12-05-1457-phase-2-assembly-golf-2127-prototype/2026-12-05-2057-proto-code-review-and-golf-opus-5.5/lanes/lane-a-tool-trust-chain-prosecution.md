Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/00-manifest-opus-5.5|review manifest]]

# Lane A prosecution: tool and trust chain

**Lane.** This is prosecution lane A, run by opus-5.5 (`claude-opus-5-5`) in OpenCode. That is the same model lineage
as the author lane, so we may share blind spots.

**Target.** The frozen snapshot `frozen-3fd3d5b/proto/` (git HEAD 3fd3d5b): `ilk/ilk.py` (sha256 prefix
1b2d606df955c140), `ilk/bud.py`, `ledger.json`, `build/binding.json` and `mayaz.ilk` (c034f6ff979c8ed7).

**Method.** Every experiment ran on a copy at
`L=/tmp/claude-1000/-home-tom-Work-tries-2026-12-05-assembly-code/2ca0da51-a5e5-45b9-83e7-23c37b44ab4d/scratchpad/lane-a`:
- `$L/proto` is an untouched copy.
- `$L/clone.sh NAME` makes a fresh copy at `$L/NAME` (golden/ symlinked).
- `$L/logits.py DIR [ids]` runs `DIR/build/libmayaz.so`'s `ilk_decide` on golden items, each on a fresh handle, and
  prints max |dlogit| against the onnxruntime logits in `items.jsonl`.

In the commands below, `P` stands for `/home/tom/Work/tries/2026-12-05-assembly-code/proto/.venv-ref/bin/python -I -B`.

I ran no full check, no expneg or gelu check, and no benchmark. `bud` was run only with its timer stubbed out (A9).

## 1. Incentive (Hypothesis)

The problem is real. Hand-written NEON and AMX cells are easy to get subtly wrong. The earlier counsel run found 29
issues (F1–F29), and several were out-of-bounds writes or wrong results in cells that still looked fine. The design
binds a symbol only to a cell whose law check passed at the cell's current content hash. That is the right mechanism,
and its core works:
- [RUN] After a c99 cell edit, `build` refuses: `ilk: refusing to bind: no checked cell for embed (run `ilk check`)`
  (exp2, before the re-check).
- [RUN] When a bound tier falls back (colscale/t8103 marked fail), `build` refuses:
  `decide's end-to-end evidence ran under another binding (colscale differ)` (exp10).
- [RUN] A comment-only edit to an `\agx` cell makes `build` refuse (exp11).
- [RUN] Recorded PASSes replay exactly. Re-checking gemm, softmax, pool and bias gives the same case counts and a
  bit-identical `worst_excess` (exprep).

So the incentive holds. The findings below are about where the chain leaks. Most of them let `build` bind code whose
PASS no longer describes it.

## 2. Adversarial Attack (Falsification)

### A1 [blocker] The weight loader, arena sizing and the poison hook (`_api`) sit outside every hash. Editing them leaves every PASS valid, and `build` ships wrong logits

**Claim.** `cell_hash` covers a cell's law, ev, cap and machine text, its signature, and that tier's `_prelude`
([CODE] `ilk/ilk.py:467-475`, `:178-183`). The `_api` column goes into `c99.c` verbatim ([CODE] `ilk/ilk.py:291-294`;
`build/c99.c:765`) and is in no hash. Every driver depends on it:
- `mayaz_open` packs the weights, pre-scales q by 1/8, builds the rope tables and sizes the arena `ws_floats`.
- `mayaz_poison` is the hook behind the `golden-poisoned` evidence.
- `mayaz_decide_ids` is the public C entry.

`_agx_host` also sits in the same C translation unit, before every c99 cell (`build/c99.c:52`, cells from :218). It is
outside the c99 hash too. An edit there is caught only indirectly, because the drivers pin the `\agx` hashes, and those
include `_agx_host`.

**Reproduction (exp1).** Change the q pre-scale in `_api` from `0.125f` to `0.25f` (one token on `mayaz.ilk:1526`),
then build:
```
$ P ilk/ilk.py build mayaz.ilk          → built build/libmayaz.so  (exit 0; decide/c99 still "pass" at its hash)
$ P $L/logits.py $L/exp1                → synthetic/012 max|dlogit| 1.059e+00 … synthetic/017 1.504e+00
                                          over all 22 golden items: 5 argmax flips (baseline: 0, max 5.5e-06)
```
The same path is open for changes that are worse but just as silent:
- Shrink `ws_floats`, so `decide` writes past the arena.
- Turn `mayaz_poison` into a no-op, so `golden-poisoned` proves nothing and still passes.

**Fix.** Treat every `_` column's text as part of the drivers' identity. Either fold `_api`, `_agx_host` and `_prelude`
into a "unit hash" that every c99 driver record pins, or make `_api` a column with its own `\ev`. The simplest version
is §3: hash the extracted `c99.c`, `t8103.s` and the SPIR-V that a driver PASS actually ran.

### A2 [blocker] A driver's end-to-end PASS pins bound cells by tier name, not by content. Re-check one cell, and `build` binds a driver that now fails its own golden evidence

**Claim.** A driver record stores `"binding": {col: tier}` ([CODE] `ilk/ilk.py:994-998`). `cmd_build` compares only
those names ([CODE] `:604-607`). Content is pinned only for `\agx` cells (`:599-600`). If you edit a bound CPU cell, then
run `check --col <cell>` and it passes, the tier name is unchanged. `build` then binds without re-running `decide`.

That would be harmless if cell evidence covered how `decide` calls the cells. It doesn't:
- embed: the \ev has `V ∈ {50, 1000}` and `ids < 50`. decide passes `V = 50368`.
- pool: the \ev has `ld ∈ {64, 96}`. decide passes `ld = Lp`, up to 1536.
- rope, colscale, geglu and softmax: the \ev stops at L ≤ 300 (≤ 96 for several). decide runs to 1536.
- gemm: the layout of decide's two attention gemms is never run (A5).

**Reproduction (exp2).** Make embed wrong only above the \ev domain
(`(ids[l] < 1000 ? ids[l] : ids[l] / 2)` on `mayaz.ilk:1103`):
```
$ P ilk/ilk.py build mayaz.ilk               → refusing to bind: no checked cell for embed      (good)
$ P ilk/ilk.py check mayaz.ilk --col embed   → PASS embed/c99 10 cases · PASS embed/agx 10 cases
$ P ilk/ilk.py build mayaz.ilk               → built build/libmayaz.so   (exit 0)
$ P $L/logits.py $L/exp2                     → 012 max|dlogit| 1.500e+00 argmax ok False; 020 8.5e-01 argmax ok False
$ P ilk/ilk.py check mayaz.ilk --col decide  → FAIL decide/c99 506 cases … argmax flips 16 (golden), 336 (pairs)
```
`decide_auto` pins `decide: c99` by name in the same way, so an edit to `decide` doesn't stale `decide_auto` either.

**Fix.** Record `{col: [tier, cell_hash(col, tier)]}` for every bound cell in a driver record, and compare hashes in
`cmd_build`. Better still, have `build` re-run the driver evidence, which took about 3 s (§3).

### A3 [blocker] `check`, `cap` and `bud` overwrite the shipped `build/libmayaz.so` and `binding.json` with unchecked or failing cells, and skip every refusal `build` makes

**Claim.** The docstring says "A column whose cells have not passed cannot be bound, so the library cannot be built with
an unchecked cell" ([SPEC] `ilk/ilk.py:23-24`). But three commands call `write_build(prog, binding(...))` directly:
- `cmd_check` ([CODE] `:951-952`)
- `cmd_cap` (`:1054`)
- `bud.run` ([CODE] `ilk/bud.py:86`)

`write_build` aliases every unbound column to its c99 cell, checked or not ([CODE] `:568`). It writes the same
`build/libmayaz.so` and `build/binding.json` that `mayaz_ctypes.Model()` and `demo.py` load by default
([CODE] `mayaz_ctypes.py:41`, `demo.py:22`). In `binding.json`, an unbound column reads `"c99"`, exactly like a
checked binding.

**Reproduction (exp3).** Edit bilin c99 to divide by 8 instead of 16, and don't check it:
```
$ P ilk/ilk.py build mayaz.ilk   → refusing to bind: no checked cell for bilin
$ P ilk/ilk.py cap mayaz.ilk     → … PASS cap bias … (exit 0)
  build/binding.json sha256 prefix: e085b8e7148c80d8 before and after (unchanged); build/libmayaz.so rewritten 21:04:25
$ P $L/logits.py $L/exp3         → synthetic/004 max|dlogit| 3.212e+00, 012 3.976e+00 (every logit doubled)
```
A failed check leaves its library behind in the same way. In exp2 after `FAIL decide/c99`, `build` refuses, but
`build/libmayaz.so` still holds the failing `decide`, and `logits.py` gives max |dlogit| 1.5. `cmd_check` also saves
the ledger only at the end (`:1007`). A crash mid-run, such as a segfaulting cell (F9) or a decide refusal raising
`ValueError` in `golden_check`, leaves the library rewritten but the ledger unchanged.

**Fix.** Have check, cap, bud and profile build into a scratch path (for example `build/scratch/`). Only `cmd_build`
should write `build/libmayaz.so`, atomically (temp file plus rename), with a stamp that the loader verifies
(ledger digest plus binding with hashes).

### A4 [blocker] Evidence that never runs counts as a PASS: unknown `\ev` kinds give 0 cases, and golden counts are never enforced

**Claim.** An `\ev` kind that isn't `rand`, `exh`, `golden` or `pairs` gets the note `[not run by ilk check]`
([CODE] `ilk/ilk.py:988-989`). Status is `"fail" if fails else "pass"` (`:990`), so zero cases is a pass. If a
driver's golden lines are renamed or mistyped, the driver also records no `binding` and no `agx` pin (`:994`). That
switches off both of `build`'s staleness checks for it.

The `N` in `golden N` and `pairs N` is never compared with what ran ([CODE] `:1018`, `:1023-1025`). `golden/items.jsonl`
isn't hashed, so dropping items shrinks the evidence silently.

**Reproductions.**
- exp4, a cell. Change bilin's `\ev` from `rand 12:` to `Rand 12:` and break its c99. Result:
  `PASS bilin/c99 0 cases`, `PASS bilin/agx 0 cases` (exit 0), and the ledger records
  `{'status': 'pass', 'cases': 0, 'worst_excess': -inf}`. Here `build` happened to refuse, but only because the
  `\ev` edit changed bilin's `\agx` hash, which the drivers pin. A column without an `\agx` tier would have been bound.
- exp5, the driver. Capitalize decide's three `\ev` kinds and add `z[0] += 1.0f` after `ilk_bilin`:
  ```
  $ P ilk/ilk.py check mayaz.ilk --col decide → PASS decide/c99 0 cases   (ledger: binding None, agx None)
  $ P ilk/ilk.py build mayaz.ilk              → built … ilk_decide <- c99   (exit 0)
  $ P $L/logits.py $L/exp5                    → every item off by exactly 1.000e+00
  ```
- exp9, the golden set. With `items.jsonl` cut to 2 lines, `check --col decide` gives `PASS decide/c99 6 cases`, but
  the ledger evidence still reads `golden 22: … / pairs 462: …`. `build` then succeeds.

**Fix.**
- Treat an unknown kind as a FAIL, or as an "unrun" status that `binding()` refuses.
- Require `cases > 0` for every line, and `cases == N` for `golden N` and `pairs N`.
- Hash `items.jsonl` and `weights.f32` into the driver record.

### A5 [risky] The `rand` sampler runs every value list in lockstep, so `\ev` lines claim coverage the checker never runs. gemm never sees the layout decide's attention uses

**Claim.** When the domain product is larger than N, each value list cycles in its own shuffled order, indexed by the
same case number `i` ([CODE] `ilk/ilk.py:791-793`). Lists whose lengths share a factor are locked together.

**Evidence.** [RUN] I reconstructed the checker's plan at seed 1000:
```
gemm ev0: domain 2160, plan 40 cases, 30 distinct combinations (10 repeats)
   (I,J): 6/36 pairs ever run · (I,Z0): 6/18 (each I always gets the same Z0) · (lp,lq): 2/4 → only (0,1), (1,0)
pool ev0: domain 36, plan 12 cases, 6 distinct combinations · (ld,qs) 2/4 · (qe,K) 3/9
```
(lp, lq) = (0, 0) means both operands are plain row-major. It is never run at cell level by gemm's c99, t8103 or
`\agx` tier. It is the layout decide uses for Q·Kᵀ and P·V: `ilk_gemm(s, mask, qk…, qk…, Lq, Lq, 64, Lp, Lp, Lp, Lp, 32, 32)`
and `ilk_gemm(oT…, NULL, s, v…, …, Lp, Lp, Lp, 256, 32, 32)` at `mayaz.ilk:1378,1380`. The `\bud` line even names it as a
workload (`I=576 J=576 K=64 lp=0 lq=0`).

So a gemm edit that breaks only that layout would pass `check --col gemm`. A2 then lets `build` bind it.

The F22/F23 fix also silently changes what `rand N` means. When the product is ≤ N, the checker runs `size` cases,
each with one random draw ([CODE] `:787-790`):
- rope `rand 24` runs 5 cases.
- geglu `rand 16` runs 4 cases.
- bilin `rand 12` runs 4 cases.
- A `rand` line with no `∈` list runs 1 case. In my toy store, `rand 4: n ∈ {64}` ran 1 case.

F22/F23's specific complaints are fixed (embed L = 565 runs; gemm K = 1 with Z0 = null runs). The general one,
"every value a ledger line names is actually run", now holds per value but not per combination.

**Fix.**
- Enumerate the product when it is affordable (gemm's 2160 combinations would be about a minute), or use a seeded
  pairwise covering array.
- Run at least `N` random draws, cycling the enumeration if needed.
- Record the distinct combinations in the ledger.

### A6 [risky] The exhaustive checker (`exh`) accepts NaN outputs, and its stats hide them

**Claim.** `run_exh` flags only `(err > t)` ([CODE] `ilk/ilk.py:916`). A NaN output gives a NaN `err`, and `NaN > t`
is False. `worst` and the stats skip NaN for the same reason (`max(worst, nan)` keeps `worst`, and `nan > max_abs` is
False). `run_cell` gets this right: `ok = (err <= tol) | …` at `:846`.

**Reproduction** (`$L/mini/mini.ilk`, a toy store). The same cell, `y = x > 1.00005f ? NAN : x`, with law `y[:n] = x[:n]`:
```
toyexh  (exh f32 [1, 1.0001]) → exhaustive 840 floats: max abs 0 · max rel 0 · PASS toyexh/c99 840 cases
toyrand (rand 4, same range)  → FAIL toyrand/c99 … 33/64 out of tolerance; got nan
```
About half the outputs are NaN, and the exhaustive line records "max abs 0".

**Impact today:** latent. The frozen gelu and expneg cells gave no NaN on a 1/97 bit-pattern stride (44.1M and 11.5M
finite inputs, all four cells, [RUN]). But the strongest evidence class in the store ("every float32") can't certify
NaN-freedom.

**Fix.** Use `bad = ~((err <= t) | ((got == want) & np.isinf(want)))`, and report NaN counts in the stats.

### A7 [risky] A PASS doesn't go stale when the law's meaning, the checker or the toolchain changes. The "generator pin" is overwritten by any partial check

**Claim.** A law's meaning depends on code outside the hash:
- the helpers in `law_namespace` (`ln0`, `gelu`, `blk`, `softmax0`, `rope_rows`, `mask_bias`; [CODE] `ilk/ilk.py:652-709`)
- `ref/spec.py` (`spec.masks`, `spec.gelu`)
- for drivers, `golden/items.jsonl`, `weights.f32` and `mayaz_ctypes.py`

The shipped code depends on the compile flags (`-ffp-contract=off` and others, `:582`), the extraction code, gcc, as and
glibc libm (c99 gelu calls `erfcf`; the PLT has `erfcf`, `expf`, `exp`). The `\agx` tier also depends on glslc and the
Mesa driver. `toolchain()` records some of these but omits glslc, Mesa, glibc and onnxruntime ([CODE] `:924-942`).
`cmd_check` overwrites `led["toolchain"]` and `led["store"]` for the whole ledger, even on `--col X` (`:948-950`).
Nothing compares them at build.

F24's fix was exactly this kind of change: `gelu` in `law_namespace` became the erfc form while the law text stayed
`y[:n] = gelu(x[:n])`. The frozen ledger's gelu stats (max rel 6.8e-6) show the erfc form was in use. But nothing in
the hash would have forced that re-check.

**Reproduction (exp8).** Set `ln0`'s default `eps` from `1e-5` to `1e-2` in `ilk.py`:
```
before: toolchain ilk.py 1b2d606df955c140 · ln/t8103 pass 2026-12-05 20:33
$ P ilk/ilk.py check mayaz.ilk --col bilin  → PASS (an unrelated column)
after:  toolchain ilk.py bc253ada632dff1f · ln/t8103 pass 2026-12-05 20:33   ← ledger now attests ln under the new ilk.py
$ P ilk/ilk.py build mayaz.ilk              → built … ilk_ln <- t8103
$ P ilk/ilk.py check mayaz.ilk --col ln     → FAIL ln/t8103 22 cases worst excess +2.57e-02 (c99, agx: FAIL too)
```
**Fix.**
- Record per cell the `ilk.py` and `spec.py` digests, the compile flags and the toolchain it was checked under.
- Have `binding()` treat a mismatch as stale. Even a warning would do; it is better than a global field that the last
  partial run rewrites.
- Add glslc, the Vulkan driver version and the glibc version to the pin.

### A8 [risky] The cage lint (`cap`) misses indirect and conditional escapes and global reach, its verdict is unhashed, and `build` ignores it

**Claim.** `cmd_cap` is a deny-list. It flags `bl`, `blr`, `br`, `svc`, `hvc`, `smc`, `eret` and `msr*`, flags `adrp`
unless `\cap` says `globals`, and flags unconditional `b` to another symbol ([CODE] `ilk/ilk.py:1073-1078`).

It doesn't flag:
- `ret xN` (an arbitrary indirect jump)
- the pointer-auth branches `blraaz` and `braaz`
- `mrs` (for example `tpidr_el0`, which reaches thread-local storage)
- `adr` plus `add` arithmetic, or literal `ldr` (global reach without `adrp`)
- `cbz`, `b.cond` and `tbz` to other functions

The prefix test `<ilk_{name}` also lets `rope` branch to `ilk_rope_gather…`.

The result is stored under the cell's ledger record with no hash (`:1082`). `binding()` and `cmd_build` never read it
(`:488-502`, `:591-613`). The footprint lines in `\cap` ("writes columns to ceil8(L)") aren't tested either. Every
`\ev` sets `ld` to exactly that footprint, so a write past it but inside the buffer can't be seen.

**Reproduction (exp7).** Append dead code after colscale/t8103's final `ret`: `ret x5`, `blraaz x9`, `braaz x9`,
`mrs x9, tpidr_el0`, `adr x9, .`, `add x9, x9, #0x20, lsl #12`, `ldr x10, [x9]`, `cbz x0, ilk_geglu__t8103`,
`b.ne ilk_geglu__t8103` and `tbz x0, #0, ilk_geglu__t8103`. objdump shows them all, with the branches going to
`<ilk_geglu>`.
```
check --col colscale → PASS ×3 ;  cap → "PASS cap colscale 32 insns, 0 AMX words, leaf" (exit 0)
+ append `svc #0`, re-check → PASS ×3 ;  cap → FAIL … violations: ['svc\t#0x0'] (exit 1)
build → built … ilk_colscale <- t8103 (exit 0)
```
**Fix.**
- Switch to an allow-list of opcodes.
- Resolve every PC-relative target (branches, `adr`, literal `ldr`) and require it to fall inside `[start, end)` of the
  cell.
- Flag `ret` with an operand, pointer-auth branches, `mrs` and `sys`.
- Store the cap verdict with `cell_hash`, and have `binding()` require it.
- State in the docs that c99 `\cap` lines are prose only.

### A9 [nit] `ilk bud` can't fail with this store: driver budget misses are printed but dropped from the exit code

**Claim.** Only the drivers' `\bud` lines carry budgets ([RUN] `bud._workloads` gives `None` for every cell workload).
The golden branch discards `_report`'s return value ([CODE] `ilk/bud.py:109`), so `over` counts cell rows only (`:116`).
Also, `_report` judges the minimum over tiers rather than the bound tier (`:125`). That is latent while cells carry no
budgets.

**Reproduction (expbud).** Stub `bud._time` to return 1e9 µs, so nothing is timed. All 9 driver rows print `OVER`, and
`bud.run exit code: 0`. The real decide_agx misses (004 and 012 OVER) are visible in `notes/bud-drivers.txt`, so a
person reading the output would see them. The exit status says otherwise.

**Fix.** `over += _report(...)` on line 109, and judge the bound tier.

### A10 [nit] Smaller trust-chain edges

- **Lost updates.** The ledger is written with `write_text` (truncate, then write) at the very end ([CODE]
  `ilk/ilk.py:460-461`). Two concurrent `check` runs each save their own snapshot. The later save can bring back an
  older PASS over a newer FAIL at the same hash. They also race on writing `build/libmayaz.so`.
- **Misspelled `--col`.** `check --col decied` checks nothing, exits 0, and still rewrites `toolchain`, `store` and
  `history` ([RUN] exp9: exit 0).
- **Laws are code.** Law and `\ev` text go to `eval(…, {}, env)`, and empty globals still get `__builtins__`. So a
  `.ilk` runs arbitrary Python at check time. That doesn't widen trust, since the machine tiers run anyway. But a
  "numpy reference equation" is a convention, not something the checker enforces.
- **ev names shadow the namespace.** Derived names in `\ev` override law names: gemm's `\ev` defines `np = …`, so
  inside gemm's law env `np` is an int ([CODE] `:799`, `:832`). That is harmless today and would fail loudly.
- **Vacuous laws pass.** A law whose LHS slice is empty passes with 0 elements compared (`ok.all()` of an empty array).
- **Wrong CPU label.** `toolchain()["cpu"]` reads "apple t8103 (M1)" on any CPU with the `apple_amx` flag
  ([CODE] `:934`).
- **False refusal message.** The CPU driver `decide` also pins every `\agx` hash. An `\agx` edit therefore makes
  `build` say "decide's end-to-end evidence used GPU cells", which isn't true. It errs on the safe side (exp11).

## 3. Simplicity (Stability)

It isn't the simplest design, and the extra parts are where it leaks. Trust rests on five mechanisms, each with its own
staleness rule:
1. the per-cell `cell_hash`, which covers text only
2. the driver's tier-name `binding`, which compares names only (A2)
3. the driver's `agx` hash dict, which does pin content
4. a single `toolchain` and `store` record, which nothing enforces (A7)
5. the `cap` verdict, which is unhashed and not consulted (A8)

Each gap above sits between two of them. A simpler chain needs one rule: **a library is installed only if its exact
build inputs passed.**
- Hash the inputs the end-to-end check actually ran: the extracted `c99.c`, `t8103.s`, the GLSL or SPIR-V, the flags,
  the toolchain, `ilk.py`, `spec.py`, `mayaz_ctypes.py` and the golden files.
- Have `build` re-run the driver evidence on the library it is about to install.

That evidence is cheap. [RUN] `check --col decide` ran all 506 decisions (golden, poisoned and pairs) in **3.0 s**
(exp2). Per-cell law checks would then be diagnostics, and the tier-name binding record could go entirely. The lockstep
sampler (A5) is also more complex than either honest choice: independent draws, or full enumeration.

## 4. Reversibility (Safety)

- **Store, ledger and binding.** These are plain files in git. A bad ledger write (A10) or a wrong PASS can be reverted
  with git. Changing `cell_hash` or the pin scheme invalidates every PASS. The cost is one full re-check: per the frozen
  history, about 8 minutes (20:33→20:41:27), almost all of it the gelu/expneg exhaustive runs.
- **Blast radius of the fixes.** It is small: `cell_hash`, `binding`, `cmd_build`, `write_build`'s output path,
  `run_exh`'s comparison, and `bud.py:109`. None of them touch a cell.
- **What git can't undo is A3.** The trust chain is only as good as the artifact on disk. `check`, `cap` and `bud`
  replace `build/libmayaz.so` in place. So any consumer that loads it between such a run and the next good `build` gets
  unchecked code. That consumer is `mayaz_ctypes.Model()`, `demo.py`, or a long-lived process. `binding.json` gives no
  sign of it. Reverting files afterwards doesn't undo decisions already made with that library.

## Checked and found sound

- **Ledger matches the frozen snapshot.** [RUN] All 39 cell records' hashes equal `cell_hash` of the frozen store.
  `binding()` equals `build/binding.json`. The ledger's `toolchain["ilk.py"]` equals sha256(`ilk.py`)[:16]
  (1b2d606df955c140), and `store.sha256` equals the store (c034f6ff979c8ed7).
- **The hash covers what it claims.** Editing law, `\ev` (including tolerances), `\cap`, machine text, signature or
  `_prelude` stales the PASS. [RUN] exp2's first `build` refused, and the exp4 `\ev` edit staled bilin's `\agx` record.
- **Fallback and refusal.** `binding()` requires status `pass` and a hash match. A failing t8103 cell falls back to c99,
  and `build` then refuses on the driver's binding record (exp10). `\agx` edits are caught by the drivers' pins (exp11).
- **NaN handling in `run_cell` is right.** NaN output fails (toyrand). An infinite `want` needs exact equality. The
  relative tolerance is dropped where `want` isn't finite. `golden_check` uses `not (exc <= 0)`, so NaN fails, and it
  counts argmax flips.
- **Determinism.** Seeds are fixed per `\ev` line (`1000 + i`), and every tier gets identical inputs. A replay of
  gemm, softmax, pool and bias gave identical case counts and bit-identical `worst_excess`.
- **Input and alias handling.** Inputs are checked for modification (`array_equal`, `equal_nan`). Canaries catch writes
  within 64 elements of either end. Z0 = C aliasing is set up before the `before` copies are taken. Buffers are
  128-byte aligned.
- **Frozen gelu and expneg cells.** No NaN or spurious inf on a 1/97 bit-pattern stride, so A6 is latent today.
- **`cap` does catch `svc`** (exp7) and unconditional tail calls. AMX words are counted by the `0x00201` pattern, and
  the nop padding isn't counted as AMX.
- **F21's relabel holds.** The driver `bud` rows say "bound build (via ctypes)".
- **Prior fixes in my scope.** F22/F23's enumeration works where the product is ≤ N (embed runs all 10 (L, V) combos,
  including L = 565). F24's erfc law is in use (gelu max rel 6.8e-6 in the ledger).
