s1. [intent m:intent.1] a ludicrously fast, directly callable semantic decision primitive
s2. [intent m:intent.2] taking a question, context and candidate choices and returning a probability distribution without generating text
s3. [drafted m:drafted] @intent: “…” for MayaZ-17M on the M1: “…”
s4. [drafted m:drafted] \in: who may look at whom: shared tokens see everything, an option sees the shared text and itself, local layers also stay within 64 positions; padding sees only itself
s5. [drafted m:drafted] \cap: leaf · reads pos seg · writes bg bl · no syscalls, no globals pre (t8103): Lq a multiple of 4 · 0 ≤ pos < 2^30 (int32 differences; decide enforces pos < 512)
