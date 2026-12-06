Source: [[2026-12-06-1129-coronagraph-dllm-tokens-per-second|coronagraph dllm tokens per second]]

# r2 · Role Reversal: the golden answer is the client, tosh's units file the requests

Test-bed: tosh (i7-7700K, AVX2, 2 FMA ports, 8 MB L3, 4C/8T) and its GTX 1080 (DP4A, fp32, 2 MB L2).
In every glimpse, the hardware files a change request against the weights and the golden temperature-0 corpus accepts or rejects it.

## Gauge-Fixed Weights

**Sketch:** The network has exact symmetries: scale an `up` row by 2^k and the matching `down` column by 2^-k, or a V row and its O column the same way. The GTX 1080 picks those exponents so each 32-row warp tile has one shared exponent byte, and the weights ship as lossless "shared exponent + 24-bit mantissa" words that the 1080 widens back to fp32 in registers, cutting weight traffic by about 20% with the arithmetic still bit-identical.

**Specimen:**
```
REQUEST gtx1080#0007  layer 14 ffn  unit 2211
  scale up[2211,:] *= 2^-3   down[:,2211] *= 2^+3     # exact: powers of two never round
  tile 69 exponent spread: 5 -> 0   packed 128 B -> 104 B
GOLDEN  bitwise identical, 512/512 rows   ACCEPT (no corpus run needed)
```

**Aimed at:** S3=T x S4=T, the bit-exact corner. The weight values change, but only along an exact symmetry, and the hardware's memory format chooses the gauge.

## Outlier Lodge

**Sketch:** AVX2 asks for a permutation of the 1024-dim residual stream, applied to the embedding columns, every norm gamma, and every matrix that reads or writes the residual, so that Qwen's few massive-activation dimensions sit together in lane 0 of one `ymm` register. That register stays fp32 and the other 127 registers drop to int16 `vpmaddwd`.

**Specimen:** A floor plan of the residual stream after the move: `[ymm0: d847 d12 d390 d1001 d5 d77 d640 d3 | ymm1..ymm127: the quiet dims]`. A sticky note on ymm0 reads "fp32 only, do not quantize". The golden corpus diff reports `0 tokens changed / 31,744 committed`.

**Aimed at:** S3=T x S4=T. The residual layout serves the register file, and only the quiet registers are approximated.

## Neuron Fission

**Sketch:** DP4A wants every weight inside the int8 range of one per-row scale. Each FFN unit with an outlier weight splits into 2^k identical half-units, with the `down` column split by an exact 2^-k. The outlier then fits the range, so the 1080 runs a slightly wider but fully DP4A FFN, and the golden corpus has the final say.

**Specimen:**
```
layer 3: units 3072 -> 3104  (16 units split in two; 0 in four)
max |w|/median |w| per row: 412 -> 23
DP4A ffn 3.1x vs fp32 path   golden: 0 diffs   ACCEPT
layer 27: units 3072 -> 3200 ... golden: 2 diffs (row 118 pos 40) REJECT, layer 27 stays fp32
```

**Aimed at:** S3=T x S4=T, with S12 width growing. The network gets wider so the hardware can do less precise work per unit.

## Canonical Order Treaty

**Sketch:** The golden tokens are re-minted with the summation order that AVX2's 8-accumulator FMA chain wants. Every other host then permutes the K dimension of its packed weights so its native tile walk reproduces that rounding sequence exactly. Each host runs its fastest kernel, and every host matches the golden tokens bit for bit.

**Specimen:** One line in `spec.ilk`, `\ev order=avx2-8acc-k-interleave`, and below it: `aarch64_amx: K-permute 0,8,16,...,1,9,17,... -> bitwise == x86_64_v3`. tosh's gemm loses its 0.3 ms reduction fix-up because the reference now comes from tosh's own order.

**Aimed at:** A reversal of "the kernel must match the reference": the reference is fitted to the hardware. The weights are permuted while the tokens stay bit-exact.

## Parallel Blocks by Consent

**Sketch:** For each layer, the golden corpus votes on converting the sequential `x += attn(x); x += ffn(x)` into the parallel `x += attn(x) + ffn(x)`. In every layer that passes, the 1080 computes attention while the CPU computes the FFN at the same time.

**Specimen:**
```
consent sweep (golden: 512 prompts x MDLM/Coder/BD3LM)
L00 reject  L01 accept  L02 accept ... L26 accept  L27 reject
19/28 layers parallel   per-step critical path 41 ms -> 29 ms on tosh(cpu+1080)
```

**Aimed at:** S4=T x S12=T, an empty cell (the graph is reshaped while the golden tokens stay). The golden answers decide which layers the hardware may rewire.

## KV Head Pooling by Consent

**Sketch:** The 1080's L2 asks for 8 KV heads to become 4 in each layer where averaging a pair of K/V projections leaves every golden token unchanged. Half the K/V stays resident, and attention tiles double their reuse.

**Specimen:** A heat strip with one cell per layer: green means pooled and grey means the golden corpus objected (`L05 L11 L23`). Next to it, `nvidia-smi dmon` shows L2 hit rate going from 61% to 88% during attention.

**Aimed at:** S4=T x S12=T. The model's attention shape is negotiated per layer against the golden tokens.

## Golden-Aligned Basis

**Sketch:** An orthogonal rotation of the final hidden state, folded into the last `down`/O projections and the tied embedding, is chosen to concentrate golden commit margins in the first 64 coordinates. The head scores all 151936 words in 64 dims. A per-row bound on the 960-dim tail proves which words cannot win, and only the survivors are completed in full.

**Specimen:**
```
pos 31: coarse top = 'return' 18.2 ; tail bound per row <= 2.9
survivors: 'return' 'yield' 'raise' (3 of 151936)  -> full 1024-dim dots on 3 rows
committed 'return'  (== golden)
```

**Aimed at:** S3=T x S4=T, plus the head. The basis is chosen by the golden answers instead of by PCA or by chance.

## Tie-Break Passport

**Sketch:** The 1080 renumbers the vocabulary so rows run in descending norm, which lets a bounded scan stop early. Each row carries its original token id as a 32-bit passport, and ties resolve to the lowest passport. The renumbered head therefore picks exactly the golden tokenizer's argmax, including its tie-break rule.

**Specimen:** `row 0 = id 198 '\n' |e|=3.41` ... `row 151935 = id 151646 (pad) |e|=0.02`. The scan ends at row 4,310 because `h_norm * |e_4310| < best`. A wavefront ties at 14.0625 and the lower passport, id 11, wins as it does in the golden run.

**Aimed at:** S3=T x S4=T. The weights are permuted for the hardware's scan, and the tokens are kept because the tie-break is honoured.

## The Attic

**Sketch:** 151936 = 128 x 1187, and 1187 is prime, so the 1080 asks for exactly enough cold vocabulary rows to be evicted to make V a multiple of its 2048-row tile. The evicted rows move to an attic on the idle CPU, which scores them only when a norm bound says one of them could win.

**Specimen:**
```
V_gpu = 151552 (74 x 2048)   attic = 384 rows (pad + never-emitted tokens)
attic wakeups this generation: 0 of 4,096 position-steps
```

**Aimed at:** S3=T x S4=T, with S10 (several units). The tiling decides which words are evicted, and the bound keeps the golden tokens.

## Base-Two Treaty

**Sketch:** QK-norm bounds every attention score by Σ|γq·γk|/√d. The 1080 asks for log2(e) and that bound to be folded into the q-norm gamma. Softmax then runs as `ex2.approx(s − B)` on Pascal's SFU, with no max pass and no exp polynomial. The golden corpus accepts the change layer by layer.

**Specimen:** A line in the kernel, `p = ex2.approx.f32(fma(s, 1.0, -B_l))`, with `B_l` baked per layer: `L00 B=9.81 ... L27 B=14.2`. The golden corpus reports 0 diffs, and the attention kernel goes from 3 passes to 1.

**Aimed at:** S3=T x S4=T, relighting the ember "QK-norm bounds the softmax max". The hardware's native exponential sets the constant folded into the weights.

## Tolerance Bond

**Sketch:** The golden corpus issues a bond, a per-layer ε derived from its smallest commit margin pushed back through layerwise Lipschitz bounds. tosh's units spend it: the 1080 buys int8 for layers 4–19, and AVX2 buys bf16 storage for the head. Any purchase that would exceed the bond is refused before any test runs.

**Specimen:**
```
BOND golden-v3  min margin 0.41 nats  -> eps budget per layer
  L07 ffn  int8 DP4A   cost 0.0031  balance 0.0112
  L22 attn fp16        cost 0.0140  DECLINED (insufficient)
```

**Aimed at:** S3=T x S4=T, relighting the ember "margin certificates". Here the certificate is a budget the hardware spends, not a per-step check.

## Golden CI on the Idle Cores

**Sketch:** tosh's four cores idle while the 1080 decodes, so they run as a CI farm. Each hardware tier opens weight-change "pull requests" (prunes, permutations, precision drops), and the golden corpus replays as the test suite. Accepted changes stack, and the shipped weights are whatever has merged by morning.

**Specimen:**
```
#412 gtx1080: zero 8 FFN units L09 (warp-aligned)       golden ✓  merged
#413 avx2:    int16 down-proj L10                       golden ✗ (row 77 pos 12)  closed
#414 gtx1080: pool kv heads 2,3 L15                     golden ✓  merged
weights@2026-12-07: 41 merged, step 61 ms -> 38 ms
```

**Aimed at:** S3=T x S4=T, with S16 (made by search) and S7, relighting the ember "idle CPU as verifier". The verifier runs offline as a merge gate instead of inside a decode.

## Warp-Shaped Pruning

**Sketch:** The 1080 proposes pruning only in units it can actually skip, whole 32-unit FFN slabs and whole heads. The golden corpus vetoes any slab whose removal moves a token. The CPU offers 8-unit slabs for its own copy of the weights, so each host ends up with a different model that yields the same tokens.

**Specimen:** Two weight files on disk, `mdlm-tosh-cpu.ilkw` (3072 → 2792 units/layer) and `mdlm-tosh-1080.ilkw` (3072 → 2816), both with `sha(golden_tokens) = 9f1c…`.

**Aimed at:** S3=T x S4=T. Each host has its own weights, and the golden token hash is the only identity they share.

## Zero Lanes for Turbo

**Sketch:** The 7700K drops its clock under heavy AVX2 load. The CPU asks for the FFN to be permuted and pruned until whole `ymm` lanes are exactly zero, so the kernel skips those FMAs. That keeps the package under the AVX offset, and the core holds 4.5 GHz instead of 4.2 GHz. The golden corpus picks which lanes may go dark.

**Specimen:** `turbostat` side by side. Before: `Bzy_MHz 4200 PkgWatt 91`. After: `Bzy_MHz 4500 PkgWatt 78`. The golden tokens are unchanged, and tok/s rises 1.09x from clocks alone, above what the FMAs saved.

**Aimed at:** S3=T x S4=T x S11=T, relighting the ember "weights shaped to hold boost clocks". The weights are shaped by power, not by FLOPs.

## A Mask Embedding Fitted to the Hardware

**Sketch:** `[MASK]` is one embedding row, so the 1080 asks for it to be replaced by the vector whose layer-0 RMSNorm output is exactly representable in int8 with a power-of-two scale. Every mask row's layer-0 gemm then becomes an int8 DP4A exact product. The golden corpus confirms the replacement didn't change any token.

**Specimen:** `E[MASK] := round_to_grid(E[MASK], 2^-6)`. After that, `||rmsnorm(E[MASK]) - q8(...)||_inf = 0`. Of the 291 rows, 230 masks take the DP4A path, and the golden corpus reports 0 diffs.

**Aimed at:** S3=T x S4=T, relighting the ember "the empty-prompt prior". The model's vocabulary of one special token is reshaped for the matrix unit.

## Stale Mantissa

**Sketch:** Each weight splits into a bf16 head and an fp32 remainder. The 1080 runs every step on the heads. The CPU computes the remainder's contribution to the final hidden state one step late and adds it before the next commit. The golden corpus confirms the lag never flips a commit.

**Specimen:**
```
step k   gpu: logits_hi(k)            cpu: delta_lo(k-1)
commit k uses logits_hi(k) + delta_lo(k-1)   -> 'self' (== golden)
```

**Aimed at:** S3=T x S7=T, a thin cell (altered weights with overlapped steps) with golden tokens kept. The split weights are scheduled across two clocks.

## Delayed Class Resolution by Renumbering

**Sketch:** The vocabulary is renumbered into two halves, word-start pieces and continuation pieces. At a position whose left neighbour has committed a word-final piece, the 1080 scans only the word-start half. A position goes back into the queue while its neighbour is still masked. The golden corpus certifies that no golden commit crosses the halves under that rule.

**Specimen:** `pos 18 left='print' (word-final) → scan rows 0..83,211 only`. `pos 19 left=[MASK] → defer one step`. The head reads 45% fewer rows per committed token.

**Aimed at:** S3=T x S4=T, relighting the ember "delayed class resolution". The vocabulary's order encodes which neighbour a position waits for.

## RoPE Pairs Interleaved

**Sketch:** The 1080 asks for each head's 128 dims to be permuted from split-half RoPE pairing (i, i+64) to adjacent pairs (2i, 2i+1). The same permutation applies to q, k, both norm gammas, and the V/O dims that sit alongside them. Each rotation then becomes one `float2` load and one complex multiply, and the golden corpus confirms the reordered dot product changes no token.

**Specimen:**
```
before: ld.f32 q[i]; ld.f32 q[i+64]   (2 transactions, 256 B apart)
after:  ld.v2.f32 q[2i:2i+2]           golden 0 diffs; rope+qknorm 1.6x
```

**Aimed at:** S3=T x S4=T. The weight layout inside a head is fitted to the 1080's vector load.

## Forced-Position Rows Removed

**Sketch:** The golden corpus lists the (left context, position) cases where one token always wins, such as `:` after `def f()` and `\n` after `:`. The 1080 asks for those cases to become a lookup table. Positions matching the table commit without a head scan, and the CPU later replays the full pass to confirm them.

**Specimen:** `table: 312 forced pairs · hits this answer: 9/64 · audit replays: 9 agree`.

**Aimed at:** S2=T x S4=T, relighting the ember "forced positions as free commits". The golden answers supply the table that replaces part of the head.
