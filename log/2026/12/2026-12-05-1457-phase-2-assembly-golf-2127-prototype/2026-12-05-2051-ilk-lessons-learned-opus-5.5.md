Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5|2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5]]

# Lessons from writing ILK code

These are hands-on lessons from the implementing lane (opus-5.5) after writing the MayaZ-17M primitive as an
interlinear kernel, from 18:45 to 20:47. The design-level read is in the prototype's notation note. This note is the
workshop view: what was pleasant, what bit, what I got wrong, and what I would change before writing the next one.

## The work at a glance

- **The store:** `proto/mayaz.ilk`, 1,576 lines, 19 columns.
- **Cells:** 38 machine cells across three tiers:
  - `\c99`: portable C
  - `\t8103`: AArch64 with NEON and AMX
  - `\agx`: GLSL on the G13 GPU
- **Drivers:** three, for the CPU, the GPU, and routing by length.
- **Tools:** `ilk/ilk.py` (1,137 lines) and `ilk/bud.py` (132). The tools grew *during* the work: the first
  version was about 500 lines, and much of what came after was written in reaction to something that went wrong.
- **Checking:** 51 check runs in the ledger, 6 of them with failures. A full check takes about 8 minutes, mostly
  1.6 × 10¹⁰ exhaustive cases (two macros × three tiers).
- **Outside attack:** 29 findings from opposing counsel, 8 attack scripts.

## 1. The loop that worked

One column at a time, always in this order:

1. **`\law` first**, one numpy line per equation, drafted from the ONNX graph.
2. **`\ev` next**, before any machine code. That means saying which shapes, strides, aliasing and values will be run.
3. **`\c99`**, written to be obviously correct, not fast.
4. **`ilk check --col X`** until `\c99` passes.
5. **The end-to-end driver** (`decide`) on the golden set. At 6.7e-6 this proved the *plan* (layouts, masks, head)
   before any assembly existed.
6. **The fast tier** (`\t8103`, later `\agx`), checked against the same law, then bound.
7. **`ilk profile` and `ilk bud`** to pick the next cell to make fast.

What made it work:

- **The portable tier is the scaffold.** Every assembly and GPU cell had a working reference with the same ABI beside
  it. A failing fast cell never meant a broken program, only an unbound cell.
- **The driver's golden check is the plan's test.** All layout decisions (feature-major, `Z0` as the GEMM's initial
  accumulator, panel strides, the Lq/ld split) were validated end-to-end in C first. When assembly later failed, I
  never had to wonder whether the design was wrong.
- **Binding only what passed** meant the library was always shippable. When `ln`'s assembly cell failed its new
  mean-100 evidence, the binding fell back to its `\c99` cell, and the driver still built and still passed.

## 2. What the checker caught, and what it could not

**Caught, because the evidence named the case:**
- `gemm` with K = 1 and odd K
- `Z0 = C` aliasing (it caught the GPU wrapper bug)
- edge blocks of 16
- panel versus row-major layouts
- masked columns in softmax
- tight strides, where canary guards caught overruns, once counsel made the strides tight
- every exhaustive float: the CPU and GPU `exp` both at 1.9 ulp

**Missed, because nothing named it:**
- **State between calls.** This was opposing counsel's F1: a short decision then a long one gave all NaN. Every cell
  passed; the bug lived in the *order* of decisions.
- **Write footprints.** The cells wrote up to ceil8/ceil16 columns, and the loose strides hid it.
- **The checker's own sampling.** "rand N" never drew some of the listed values.
- **Tolerances I set.** Twice they were wrong in a way that looked like a cell bug (§4).

**Lesson:** the checker passes exactly what it is given. Its blind spots are the author's blind spots, so an attacking
lane is not optional. The actionable counsel findings each became an evidence line (or, where evidence couldn't reach,
a stated precondition or a boundary check). The arena finding's new evidence was shown to fail on the old build and
pass on the new one. That conversion is the real deliverable of an attack.

## 3. Writing machine code inside the store

### Layout and naming

- **The 8-character tier margin fights assembly.** A column-0 label (`1:`) parses as a stray line. Labels moved inside
  the margin, which GNU as accepts. It's harmless, but the notation's grammar leaks into the hosted language.
- **Generated code shares a namespace with the author's names.** Each of these broke a build once:
  - the wrapper's locals `g`, `n`, `t`, `k` collided with parameters (a LayerNorm gain `g`, a length `n`)
  - GLSL `#define x pc.x_.v` would have broken every `.x` swizzle

  Fixes: generated identifiers take an `ilk__` prefix, and GLSL refers to parameters as `$name`, substituted by the
  generator. Never use the preprocessor to inject names into a language with member access.
- **Shape expressions must be computable on every side.** `gemm` first sized P and Q with `np`/`nq`, names that existed
  only in the evidence domain. The checker could allocate them; the generated GPU wrapper could not. Sizes became
  signature expressions over real parameters, written with Python's `//`, which the generator rewrites to C's `/`.
  One expression language, translated per side, would be better.

### Calling conventions and hardware rules

- **They live in prose.** Whether a cell is safe depends on the cell's own discipline:
  - the 9th and later arguments arrive on the stack
  - d8–d15 must be saved
  - AMX pair loads fault below 128-byte alignment (found by a probe, not documentation)

  `ilk cap` checks only leaf-ness, syscalls and `adrp`. A cell that clobbered d8 would pass every law and corrupt its
  caller.
- **Probe first, then encode as law.** The AMX operand semantics were pinned by a 60-line C probe before any GEMM was
  written: the tile layout, skip-Z, pair loads, and the 128-byte rule. The GEMM then passed its 28 cases on the first
  try. That probe is the reason.

### Macros

- **Shared prelude macros are effective but coarse.** EXPV, GELUV and GEMM_BLOCK kept the numerics identical across
  cells. Giving each macro its own unary column (`expneg`, `gelu`) made it exhaustively checkable. But one prelude hash
  covers everything, so touching one macro voided every assembly cell and cost 4 minutes of exhaustive re-checks each
  time.
- **I added the prelude to the cell hash only after realizing that an edited macro would otherwise keep stale
  PASSes.** Dependencies should be per macro.

## 4. Numerics: what fp32 taught me through the laws

- **A float64 law is not automatically the truth.** In GELU's negative tail, float64 `1 + erf(x/√2)` rounds to 0 below
  x = −8.37, so the fp32 cell was *more* accurate than the law. The law had to be rewritten as `0.5·x·erfc(−x/√2)`.
  Write laws in the numerically stable form, not the textbook form.
- **Absolute error bounds hide relative failures.** The first erf (Abramowitz–Stegun 7.1.26, 1.5e-7 absolute) was fine
  for erf and terrible for GELU's tail. The tail is tiny, so relative error was about 25% at a = −5, and the `up` branch
  then multiplied it by up to 68. Numerical Recipes `erfcc` (1.2e-7 *relative*) fixed it. Ask which error metric the
  consumer of the value needs.
- **Conditioning sets the floor, not the implementation.** At x = −11, rounding the argument −z² ≈ −59 to fp32 costs
  about 3e-6 relative in any fp32 erfc, glibc's `erfcf` included. The tolerance had to say so: rel 1e-5, with an
  absolute floor of 1e-20.
- **fp32 cannot hold `mean + correction`.** The corrected two-pass LayerNorm still failed on N(100, 1) inputs until the
  correction was applied as a separate term: `((x − mean) − c)·rstd`. Folding it into the mean lost it to ulp(100)/2.
- **Tolerances are claims, and I got two wrong.**
  - `colscale` at tolerance 0 against a float64 law: an fp32 multiply rounds, so the right bound is one ulp.
  - `gelu` at rel 3e-6 in the far tail.

  Both failures looked like cell bugs for a minute. A tolerance needs a one-line justification next to it.
- **Statistics need the same care as tolerances.** The exhaustive "max rel 6.97e270" came from subnormal reference
  values. Report relative and ulp figures only where the relative bound applies.
- **Clamps are approximations, and approximations are labeled in the cage.** Masked attention keys get exp(−87.34) ≈
  1.2e-38, not 0. That is harmless numerically, and it was also part of how F1's stale padding could reach real tokens.

## 5. Ledger and binding: the rules I had to add

- **A driver's end-to-end PASS is a property of the driver *and* the cells it called.** I learned this when a "decide"
  check took 342 s. A prelude edit had voided the assembly PASSes, so the driver was silently checked under an all-C
  binding. The ledger now records the binding (and the GPU cell hashes) with the evidence, and `build` refuses when
  they differ. I tested the refusal on purpose. It then fired legitimately when adding `decide_auto` changed the
  binding.
- **Evidence must be shown to fail before it is trusted.** The new `pairs` evidence was run against counsel's frozen
  pre-fix build first, and it failed exactly 3 of 462 pairs, the pairs counsel had reported. Evidence that can't fail
  on the known bug isn't evidence.
- **The toolchain pin earned its keep cheaply.** gcc, binutils, numpy, scipy, the kernel and the `ilk.py` hash go into
  every check record. It cost nothing and made "what produced this PASS" answerable.

## 6. Performance work inside the notation

**The profile lens beat intuition every time:**
- I expected arithmetic to dominate short decisions. The lens showed DRAM-bound weight streaming: 18 MB of fp32
  weights per decision that never fit the 12 MB L2.
- I expected `fdiv` to slow GELU. The A/B showed no change.
- I expected weight-outer loops to help. They were slower.

Each idea that failed was reverted on evidence, and the reversion is recorded.

**Measurement artifacts were the most common wrong conclusion:**
- the Python ctypes overhead (hence `bench.c`)
- 3 warm-ups right after a fresh handle copied 70 MB, which made `decide_auto` look 400 µs slower than the CPU path it
  calls (interleaved, they're identical)
- the GPU's clock ramp: the same kernel ran at 0.32 TFLOP/s cold and 0.70 warm
- a background load of 9–11 W, which made energy-above-idle only indicative

**Rule:** before believing a number, re-measure it interleaved with its comparison.

**GPU-specific lessons:**
- The driver returns zero timestamps, so wall-clock bisection with probes is the tool.
- Per-dispatch and per-barrier costs (about 5 µs) set the floor, which no kernel tuning can beat.
- Thread-per-column reductions are latency-bound on a GPU, because GPU threads don't overlap their own loads. Moving
  them to a 32 × 8 row split was the biggest GPU win (`softmax` 321 → 68 µs), bigger than any GEMM change.

**Hypotheses I ruled out, and how:**
- *Arrays of cooperative matrices were spilling.* I rewrote every tile as a named variable: no change.
- *Loads were uncoalesced.* Shared-memory staging made no difference.
- *Loads weren't being reused across subgroups.* vec4 staging also gave no gain.

The remaining GEMM gap is open, and it says so. Recording what was ruled out is as useful as recording what worked.

## 7. Opposing counsel

**Opposing counsel was the most valuable thing done during the build.** Counsel worked on a *frozen snapshot*
(hashes recorded) while I kept building, so nothing moved under it. The best findings were structural:
- F1, state between calls
- F4–F10, undeclared footprints
- F21, a ledger timing that measured the bound build but was labeled "c99"
- F22–F23, sampling gaps in my own checker

Counsel is the same model lineage and said so. That limits what its silence means: it found no fault in AMX state
under preemption, but a different lineage might.

## 8. My own errors while writing about the work

The prose needed the same discipline as the code. In this session I:

- wrote a lane count (18, really 17) and invented an explanation for an extra glimpse in a finder chart, then traced
  the real cause: a lane's own status line undercounted
- mapped two raters' alternatives by assuming a pure reversal. The first agreement table was wrong until I matched
  alternatives by label.
- claimed a 68M version would be "mostly a new `@source`". Three cells hardcode the 17M widths.
- wrote "10 of 13 GPU cells passed first time". It was 12 of 13, and the failure was in the generated wrapper, not
  the shader.

All four were caught by re-reading against the files before the turn's summary went out, but only because I
re-read. **Lesson:** run a claims pass (every number and every causal sentence against a
file) before publishing a note, exactly like `ilk check` before a build.

## 9. What I would change for ILK 0.2, by expected value

1. **Buffers with owners and lifetimes.** Declare what each column reads and writes, region by region, and what a
   driver guarantees between calls. "Reads only what it wrote this call" (F1) and write footprints (F4–F10) would
   become static checks, not evidence lines found by an attacker.
2. **Fused columns with composite laws.** "These columns may fuse; check the fused cell against the composition of
   their laws." That is where the remaining CPU speed is (GELU in the GEMM epilogue, softmax beside the scores). It
   would also let a GPU cell be several dispatches with a reduction in between, instead of cramming split-K into one
   kernel.
3. **A batch dimension in laws.** The four attention heads are four calls, four dispatches and four barriers because
   no law can say "for each b".
4. **Sub-cell glossing.** Align law fragments to labeled regions of a large cell, so `across` can show the 384-line
   GEMM as a gloss and not just its first line.
5. **Per-macro dependency hashing** and **evidence caching by hash**, which together would make a full check fast
   enough to run on every edit.
6. **A typed domain language for `\ev`.** It needs declared coverage, preconditions checked against domains,
   enumeration by default, and a justification slot for each tolerance.
7. **One expression language for shapes and grids,** translated to C, Python and GLSL, so the GEMM's "big" test can't
   drift between the host and the shader.
8. **An ABI lint for machine tiers:** callee-saved registers, stack alignment, the AMX 128-byte rule, and AMX_SET and
   AMX_CLR pairing.
9. **Ratification as a workflow, not a flag.** A command shows the intent holder each `\law` beside its evidence and
   records their signature in the ledger. R1 stays a claim until a human uses it.
10. **Undo and why-blame in the ledger.** Every reverted optimization should be one command to restore, with its
    measurement attached.

## A checklist for the next ILK author

- [ ] Probe the hardware's semantics in plain C before writing the first cell that depends on them.
- [ ] Write `\ev` before machine code; include aliasing, empty inputs, edge widths, and the *real* value ranges.
- [ ] Get the portable tier and the driver's golden check green before any fast tier.
- [ ] Give every tolerance a one-line reason; write laws in their numerically stable form.
- [ ] Use tight strides in evidence so canaries see footprints; declare footprints in `\cap`.
- [ ] Add arena-poisoned and pairs evidence to every driver, then make sure it fails on a known-bad build.
- [ ] Profile before optimizing; re-measure interleaved before believing a speedup; revert on evidence.
- [ ] Freeze a snapshot and give it to a lane that didn't write it, and convert every finding into evidence.
- [ ] Run a claims pass on the write-up.
