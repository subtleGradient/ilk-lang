---
id: task-ddpm
level: high
status: pending
blocked_by: ["task-ilk-shared-code", "task-ddpm-package"]
---

# DDPM-CIFAR10 as an ILK package

The intent holder chose DDPM on 2026-12-06 as the next ILK package after
Mayaz. This is ILK's first continuous-output model: 32×32 RGB images, no
tokenizer, with every weight in fp32. Results can therefore be checked to
tight tolerances, as Mayaz's were.

The model is the Ho et al. UNet2DModel in
`/var/lib/shared-models/continuous/DDPM-CIFAR10` (Apache-2.0, 35.7M
parameters in 328 tensors). Its blocks have 128/256/256/256 channels, two
layers each, with attention at 16×16 on the way down and up. Other
settings: GroupNorm 32 (eps 1e-6), SiLU, and a positional time embedding.
The scheduler is linear-beta, 1000 steps, with clip_sample and
fixed_large variance. Flow-Matching-CIFAR10 uses nearly the same UNet, so
the column set should be built to serve it next.

The package is `proto/ddpm.ilk`. It reuses shared ILK code instead of
copying from `mayaz.ilk`, which is why it waits for
`task-ilk-shared-code`.

Done when `ddpm.ilk` has passing evidence on c99 and at least one CPU and
one GPU tier on `gold`, and published binaries. A person can then run
`bin/ddpm sample --seed N` and get an image identical to the oracle's for
that seed and noise.
