# Brief for mayaz:bias

Write the formal law from this alone.

## Anchors (rank 1-3)
- onnx-mask (rank 1): ../golden/mask.onnx -- covers: upstream's own mask, for any positions and segments, padding included: the nodes that build the additive global and local masks, cut unchanged out of mayaz_fp32.onnx (sha256 0a0a9827..., the file upstream's server/app/models.json pins) by ref/mask_onnx.py; its --check extracts again and compares bytes. Says nothing of memory layout, sizes or registers
- items (rank 1): ../golden/items.jsonl -- covers: logits of the whole model on 22 items under onnxruntime: single rows without padding, segments 0 to 64, positions 0 to 511. Sees the mask only through the logits
- render (rank 1): ../refs/mayaz-src/src/mayaz/model/render.py -- covers: upstream's renderer: what segment ids mean, and collate, which pads a row with position 0 and segment -1
- m:spec (rank 2): spec.ilk -- col bias -- covers: the column's signature and text tiers
  > -- col bias : out bg[Lq, ld] · out bl[Lq, ld] · in i32 pos[L] · in i32 seg[L] · int L · int Lq · int ld
  > \in     who may look at whom: shared tokens see everything, an option sees the shared text and itself, local
  >         layers also stay within 64 positions; padding sees only itself
  > \law    bg[:, :Lq] = mask_bias(pos, seg, L, Lq, False)
  >         bl[:, :Lq] = mask_bias(pos, seg, L, Lq, True)
  > \ev     rand 16: L ∈ {1, 5, 17, 32, 33, 140}; Lq = (L + 15) // 16 * 16; ld = Lq; pos ~ ints(0, 140); seg ~ ints(-1, 4) · tol abs 0, rel 0
  > \bud    L=96 Lq=96 ld=96 · L=576 Lq=576 ld=576
  > \cap    leaf · reads pos seg · writes bg bl · no syscalls, no globals
  >         pre (t8103): Lq a multiple of 4 · 0 ≤ pos < 2^30 (int32 differences; decide enforces pos < 512)
- m:ref:hooks.py (rank 2): hooks.py -- covers: the executable reference and its helpers
- m:ref:../ref/spec.py (rank 2): ../ref/spec.py -- covers: the executable reference and its helpers
- m:intent.1 (rank 3): spec.ilk
  > a ludicrously fast, directly callable semantic decision primitive
- m:intent.2 (rank 3): spec.ilk
  > taking a question, context and candidate choices and returning a probability distribution without generating text
- m:source.2 (rank 1): ../golden/weights.f32 -- covers: golden/weights.f32 from ref/spec.py

## Drafted prose (rank 4: agent-written; it explains and never settles)
- m:drafted:
  > @intent: “…” for MayaZ-17M on the M1: “…”
  > \in: who may look at whom: shared tokens see everything, an option sees the shared text and itself, local layers also stay within 64 positions; padding sees only itself
  > \cap: leaf · reads pos seg · writes bg bl · no syscalls, no globals pre (t8103): Lq a multiple of 4 · 0 ≤ pos < 2^30 (int32 differences; decide enforces pos < 512)

## Interface

column bias(out bg: f32[Lq, ld]; out bl: f32[Lq, ld]; in pos: i32[L]; in seg: i32[L]; int L; int Lq; int ld)
machine models (law_<T> binds the arguments to a run of the cell): aarch64: IlkLean.A64.Cell.MayazBiasAarch64
