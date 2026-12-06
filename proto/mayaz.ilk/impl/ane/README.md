# ane: the Apple Neural Engine tier, through Core ML (macOS)

A device tier of backend `coreml`. Its shared code holds a graph builder (`_graph.py`) rather than shaders. It builds
into its own library, `libmayaz_ane.npu.dylib`, which links `libmayaz.dylib`. It holds one driver, `decide_npu`. There
are no kernels: the Neural Engine runs a compiled graph, not functions we dispatch, so no column below `decide_npu`
has an `ane` cell.

## What runs where

| stage | where | how |
|---|---|---|
| `embed`, `rope_gather`, `bias` | CPU | the bound cells, padded to the bucket width |
| seven layers, `final_norm`, head layer, `head_norm` | Neural Engine | one Core ML prediction (`ane_predict`) |
| `pool`, the head's gemms and norms, `bilin` | CPU | the bound cells, as in `decide` |

Core ML's compute plan puts every op of the graph on the Neural Engine (`MLComputePlan`, 287 of 287 non-const ops,
including the fp32↔fp16 casts and exact GELU). The CPU work above is the partition by design, not by fallback.

## The graph

- **Feature-major, like the CPU arena.** `x0` is `[1, 256, 1, Lb]`, `cs` and `sn` are `[1, 32, 1, Lb]`, and the masks
  are `[Lb, Lb]` (`[key][query]`, 0 or −inf). This is the Neural Engine's own layout (channels, 1, sequence), and it is
  exactly what `embed`, `rope_gather` and `bias` write. The output `h` is `[1, 256, 1, Lb]`, which `pool` reads.
- **Projections are 1×1 convolutions.** Rope is folded into the weights: the q/k projection also emits each head's
  rotate-half rows, so rope is two multiplies and an add.
- **fp16 throughout** (weights, activations, the residual stream, softmax, layer norms). This is the Neural Engine's
  arithmetic. On the golden set the logits stay within 1.34e-2 of onnxruntime fp32, with no argmax flips. That is why
  `decide_npu`'s evidence has its own labeled tolerance (abs 5e-2) instead of `decide`'s 1e-4.
- **Fixed lengths (buckets):** 32, 64, 96, 128, 192, 256, 384 and 576 tokens, one function each in one multifunction
  package that shares its weights. A row runs in the smallest bucket that holds it. Padding is exact: a padding
  token is a zero vector that sees only itself. Rows longer than 576 are refused (−1).

## Weights are written at open, not shipped

`ilk build` runs `_graph.py` under coremltools. It ships the package without its weight file, plus `graph.txt`:
the buckets, then one line per blob (where it sits in the weight file, and which canonical tensor it holds).
`mayaz_npu_open(m)` then:

1. writes the weight file from `m`'s packed weights (`ane_weights`: fp16, the same canonical tensors and order as
   `_graph.py`'s `tensors()`);
2. compiles the package once per (graph, weights, OS) into `~/Library/Caches/mayaz-ane/<key>/model.mlmodelc`;
3. loads every bucket for CPU + Neural Engine and runs it once, so each length's Neural Engine program is ready
   before the first decision.

`ilk build` checks step 1: `weightcheck` writes the weight file from the golden weights and compares it, byte for
byte, with the one coremltools wrote. A different weights file needs no rebuild. The first open with it compiles
(seconds); later opens load from the cache.

## Runtime

- **`_runtime.h` and `_runtime.m`** hold:
  - `ane_default()`: non-NULL only when Core ML lists a Neural Engine (macOS 15 or later).
  - The handle: `mayaz_npu_open`, `_close`, `_poison`.
  - `ane_predict`.
  - The arena: CPU memory that Core ML reads in place (`MLMultiArray` over the arena), with `h` written through an
    output backing.
- **Nothing aborts.** `mayaz_npu_open` returns NULL, and `decide_npu` returns:
  - −5 for a model and handle that don't belong together;
  - −10 for a failed prediction;
  - −1 for a row longer than the longest bucket.
- **One call at a time per handle.** Core ML allocates inside each prediction, so this driver is outside the CPU
  tiers' no-allocation cage (see `\cap`).
