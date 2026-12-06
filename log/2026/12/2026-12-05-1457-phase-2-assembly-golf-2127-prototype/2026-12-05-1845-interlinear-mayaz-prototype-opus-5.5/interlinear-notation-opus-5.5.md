Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5|Interlinear MayaZ-17M prototype]]

# The interlinear notation under load

This is the stress test the user asked for. It takes the run's least unfit idea, the Interlinear Kernel (a steered
candidate whose nearest star is Δ-ISA Phylogeny), with the raters' four mutations, and writes a real primitive in
it. The language below is as built in `proto/mayaz.ilk` and `proto/ilk/ilk.py`, with no idealization.

## The notation as built

```
-- col softmax : io s[M, ld] · out r[ld] · int M · int L · int ld          one column = one C-callable leaf
\in     turn each query's scores over the keys into weights …               the intent holder's words
\law    s[:M, :L] = np.exp(np.maximum(s[:M, :L] - s[:M, :L].max(0), -87.33654))
        r[:L] = 1 / np.exp(…).sum(0)                                        float64 numpy, one equation per line
\ev     rand 25: M ∈ {1, 2, 32, 96, 300}; L ∈ {1, 4, 17, 32, 96}; ld = (L + 15) // 16 * 16; s ~ Nmask(0, 4, 0.4) · tol abs 1e-7, rel 3e-6
\bud    M=96 L=96 · M=576 L=576                                             points in the evidence domain, timed warm
\cap    leaf · rewrites s in place · writes r · … · pre: M ≥ 1 · pre (t8103): ld ≥ ceil16(L)
\c99    for (long l = 0; l < L; l++) { … }                                   portable tier
\t8103  // 16 columns per group …  EXPV v0, v4, v5, v6 …                     M1 tier (AArch64, NEON, AMX)
\ane    — see gemm                                                           an explicit gap, with its reason
```

- **Format.** Each tier marker fills an 8-character field, and continuation lines start with 8 spaces. Column `_prelude`
  is emitted verbatim (types, AMX and NEON macros). `_api` is emitted after the cells.
- **Signatures** carry direction (`in`/`out`/`io`), dtype (`f32`/`i32`/`f16`), shape expressions, `opt` (may be null),
  integers, and pointers. They become AAPCS64 C prototypes, with the 9th and later arguments on the stack.
- **Lenses** are readings of the one store, not other files: `view --tier T`, `across SENTENCE` (the interlinear
  side-by-side), `extract --tier T` (plain `.c` or `.s` for stock gcc and as), and `profile` (timing wrappers).
- **The glossing checker** runs each machine cell alone against its law over its `\ev` domain. It allocates
  128-byte-aligned buffers with canary guards, checks that inputs are left unchanged, and runs aliasing cases
  (`Z0 ∈ {null, rand, =C}`).
  - Evidence kinds: `rand N` (it enumerates small domains and cycles every listed value), `exh f32 [lo, hi]` (every
    float), `golden`, `golden-poisoned` and `pairs`.
- **Binding.** `ilk_<col>` aliases the most specific cell that passed at its current hash. A driver's end-to-end
  evidence holds only under the binding it ran with. An unchecked or stale cell cannot reach the library.

## Strengths that showed up in practice

1. **Cell-level laws caught what an end-to-end test cannot localize.** Examples:
   - Every one of the 9 assembly cells passed or failed alone before it was bound.
   - The AMX GEMM was right the first time *because* its law tested `K = 1`, odd K, and residual aliasing.
   - When numerics moved (fp32 means near 100, the GELU tail), the cell's own law said exactly where.
2. **Plural tiers under one law worked as a triangulation instrument.** The `\c99` tier is a slow but portable second
   implementation, and the same law judges both tiers. Counsel used the gaps *between* tiers to find bugs: F4–F9,
   F11–F14. A skeptic without an M1 can still run the `\c99` tier against the law, which serves J3.
3. **Data-side edits became visible and checked.** Each of these was a change to a law or a signature, so each was
   re-proven, not silently trusted:
   - panel-packed weights (a block-stride generalization of the `gemm` law)
   - the attention scale folded into W_q
   - masks as the GEMM's initial accumulator (`Z0`)
   - softmax normalization moved to the small side (`colscale`)
4. **Shared macros got exhaustive evidence.** EXPV and GELUV live in the prelude. Giving each its own unary column
   (`expneg`, `gelu`) let every fp32 input be checked, about 5.4 × 10⁹ cases. Any cell that expands them inherits
   that evidence through the prelude hash.
5. **The edges stayed boring.** The edges are plain `.c` and `.s` files, gcc and binutils, an ELF shared library, a C
   ABI, and numpy as the law engine. Nothing bespoke is needed to run or verify the output, which serves B2.
6. **Budgets and cages as tiers kept speed honest.** `\bud` made every claimed speedup a measured, ledgered number
   (`ilk bud`, the profile lens). It's how the A/B tests went: fdiv against reciprocal estimates was even, and
   weight-outer against token-outer loop order was worse, so both were reverted on evidence, not taste.

## Deficiencies the prototype exposed

1. **The interlinear view degrades at real cell sizes.** The run's specimen glossed 4-instruction cells column by
   column. The real `gemm` cell is 384 instructions, so the "aligned" view became stacked blocks, and the `across`
   lens can show only each tier's first line. True interlinearity, a law glossed against the exact instructions that
   keep it, held only for small cells. The notation needs sub-cell glossing: law fragments aligned to labeled regions
   of machine text.
2. **One column = one leaf function forbids fusion, and fusion is where the remaining speed is.**
   - Softmax lives in its own cell, so S makes three trips through memory.
   - GELU can't sit in the Wi GEMM's store path.
   - NEON work can't overlap AMX work.

   Each of those would need a composite law. The notation has no way to say "these columns may be fused, and the
   fused cell is checked against the composition of their laws". Here, 23% of a short decision is `geglu` that a
   fused epilogue could hide.
3. **State across calls had no law.** The driver's law was end-to-end only. Nothing in the notation said which arena
   regions a call may read, so counsel's F1 hid behind a passing golden set: a short decision followed by a long one
   gave NaN. The fix was new *evidence* (`golden-poisoned`, `pairs`), not a law about ownership. The notation needs
   buffers with owners and lifetimes (who writes which region, and when) so that "reads only what it wrote" becomes
   checkable statically.
4. **Write footprints are declared, not checked.** `\cap` now says "writes columns to ceil16(L)". The checker verifies
   it only indirectly, through canaries at the buffer end with tight strides. Preconditions are free text, not
   predicates checked against the `\ev` domain. Counsel found 8 unstated preconditions (F4–F10, F16).
5. **The evidence language grew ad hoc.** It grew from integer lists to distributions, aliases, layout switches
   written as Python conditionals, and masked distributions. Its sampling first left listed values unrun (F22, F23).
   Enumerating small domains and cycling every list fixed that, but a real domain language would state coverage
   instead of hoping for it.
6. **Laws in float64 are not automatically better than the cell.** In GELU's negative tail, `1 + erf` in float64
   rounds to 0 below x = −8.37, while the fp32 cell is closer to the truth. The law had to be rewritten as
   `0.5·x·erfc(−x/√2)`. Every tolerance was set by hand, and twice it was set too tight (colscale, and the gelu tail
   that is conditioned on `z²·eps`).
7. **Macro dependency is coarse.** One prelude hash covers every macro, so touching GELUV voids `gemm`'s PASS as well,
   along with 4 minutes of exhaustive re-checks. Cells should depend on the macros they expand, not on the whole
   prelude.
8. **The layout rule fights the host language.** A column-0 assembler label (`1:`) reads as a stray line, so labels sit
   inside the margin. That's harmless, but the notation's own grammar leaked into the assembly.
9. **R1 is still a claim.** `\in` quotes the user where it can and otherwise was drafted. `\law` was drafted from the
   ONNX graph by the implementing lane. `@ratified no` is honest, but the notation's central promise (humans own
   intent and laws) has not been exercised yet.
10. **Binding is settled by the dynamic linker.** The driver calls `ilk_gemm` through the PLT, so the ledger certifies
    a binding that `LD_PRELOAD` could override (a counsel note). A stricter build would resolve bound names at link
    time, as hidden symbols.
11. **Evidence costs grow superlinearly.** A full check takes about 6 minutes, mostly 5.4 × 10⁹ exhaustive cases for
    two macros. That's affordable here, but it argues for per-macro hashing (item 7) and for caching evidence by hash
    across tiers.

## Reading it as 2127-ward or 2026-ward

**Toward par:**
- intent and law sit above regenerable machine tiers (R1, R2)
- per-claim evidence kinds with stated scope (J2)
- a separate attacking lane (J1)
- per-SKU tiers from one law (M1)
- declared approximations (M3)
- leaf cages (B1)
- plain ELF and C at the edge (B2)
- budgets in the ledger (M2)

**Still 2026-ward:**
- one model lineage wrote, checked and attacked everything
- the humans have not yet ratified anything
- there is no undo and no why-blame in the ledger (R3)
- fusion and state, where the next speed and the next bugs live, are outside what the notation can say
