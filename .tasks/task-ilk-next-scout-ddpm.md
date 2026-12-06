---
id: task-ilk-next-scout-ddpm
level: low
status: pending
blocked_by: ["task-ilk-next-rubric"]
---

# Scout DDPM-CIFAR10, with Flow-Matching-CIFAR10 as its sibling

`/var/lib/shared-models/continuous/DDPM-CIFAR10` (Apache-2.0) holds the
original Ho et al. UNet2DModel. It has 35.7M parameters, all fp32, in 328
tensors, at 32×32×3. Its blocks have 128/256/256/256 channels, with
attention at one down and one up level. Other settings: GroupNorm 32, SiLU,
positional time embedding, and a linear-beta DDPM scheduler with 1000 steps,
clip_sample, and fixed_large. `Flow-Matching-CIFAR10` uses nearly the same
UNet with Fourier time features and more attention blocks, and integrates a
velocity field instead of sampling noise. `TAESD` is the next step up in
latent decode.

This would be ILK's first continuous-output package with no tokenizer. Its
weights are fp32, as Mayaz's were, so the golden can be exact. Find out:

- the new columns ILK would need: conv3x3, conv stride 2 and upsample,
  GroupNorm, time embedding, and spatial attention over 16×16 = 256 tokens.
  Note how they map onto the existing gemm through im2col or panel packing.
- whether a NumPy fp32 UNet written from the config and tensor names
  reproduces one eps(x_t, t) prediction, and against what. Prefer
  hand-checking a few layers over installing diffusers. If diffusers is
  needed as the oracle, record its version, as Mayaz recorded onnxruntime
  1.32.
- the primitive: eps(x_t, t) as one call, and a sampler as a second column
  (DDPM with 1000 steps, DDIM with 50 steps, Euler for flow matching), with
  the noise supplied by the caller so the golden is deterministic
- the cost of one UNet call on `gold`, and therefore the per-image budget
  for DDIM-50 and DDPM-1000
- how much of the column set Flow-Matching-CIFAR10 reuses

Done when the rubric row, one reference eps match (or the reason none
exists), one sampled image produced with a fixed caller-supplied noise
tensor, and the timings are in this task's Evidence section.

The user chose DDPM on 2026-12-06 (`task-ddpm`). `task-ddpm-oracle` now
carries this scout's reference work. When it lands, fill this row from its
evidence and don't build a second reference.
