You are a spot surveyor. The last round's satellites clustered in regions
nobody surveyed:
  (1) pre-transformer large-vocabulary output layers in NLP/MT: class-based and adaptive softmax, binary-code
      outputs, lexical shortlists, copy/pointer mechanisms, NAT post-processing, hierarchical softmax, etc.;
  (2) 2000s GPGPU-through-the-graphics-pipeline folklore: depth-buffer argmin, mip/min-max reductions, blend
      accumulation, linear-sampling arithmetic, texture-compressed weights, render-to-texture ping-pong, etc.;
  (3) distributed/asynchronous image-diffusion inference: AsyncDiff, PipeFusion, DistriFusion, StreamDiffusion,
      approximate caching across requests, patch parallelism, etc.
The category is: ways to raise tokens/s of masked-diffusion text generation (Qwen3-0.6B MDLM, 151936-word tied
head, 28-layer bidirectional encoder per step) on an M1 Air, an i7-7700K + GTX 1080, and an M4 mini.
Catalog 15-30 bright stars across these regions, as different
from each other as possible, each with a name, one line, and a citation (or
"cliché"). Skip anything already in /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/02-catalog.md or in /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/02b-seen-r1.md. Write them to
/home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/02a-spot-survey.md (start it with "Source: [[00-frame]]") and add each one to the stars
in /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/sky-r2.toml with a placement on every slice (S1..S17; read /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/03-slices.md and the S17 table in
/home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/sky-r2.toml for the slice meanings). Name each star "spot <name>". Don't touch glimpses.
Validate with: python3 /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/.agents/skills/coronagraph/scripts/darkness.py /home/tom/Work/tries/2026-12-05-assembly-code-wt/dllm-toks/log/2026/12/2026-12-06-1129-coronagraph-dllm-tokens-per-second/sky-r2.toml
Return only the path and a one-line status.
