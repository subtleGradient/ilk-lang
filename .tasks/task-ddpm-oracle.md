---
id: task-ddpm-oracle
level: low
status: pending
blocked_by: []
---

# DDPM fp32 oracle and golden fixture

Mayaz has `proto/ref/spec.py` and `proto/golden/`. Produce DDPM's
equivalents, beside where the package will live:

- **A NumPy reference UNet** written from `config.json` and the
  safetensors tensor names. Compute eps(x_t, t) in float64 with fp32
  weights.
- **Samplers.**
  - DDPM ancestral sampling, 1000 steps, matching the scheduler config.
  - DDIM, 50 steps, η = 0.
  - Every random draw is an input: x_T and the per-step noise come from
    the caller, so a seed fully determines the image.
- **An independent check.** The publisher's `modeling_ddpm.py` is a thin
  wrapper around diffusers, so it is not an oracle itself. Prefer
  confirming a few layers and one full eps by hand. If you use diffusers in
  a separate venv as the cross-check, record its version, as Mayaz records
  onnxruntime 1.32. Note where diffusers' scheduler differs from the
  original paper, for example the timestep indexing and the clip.
- **Weights.** An export in the layout the kernels will want
  (channels × pixels, feature-major like Mayaz, padded to 32), with a TOML
  index such as `golden/weights.toml`. The 4×4 level holds 16 pixels,
  below the 32-float row stride, so record how it is padded.
- **Golden items.**
  - eps at several t (0, 1, 250, 500, 999) on fixed inputs, with per-block
    taps in the style of `taps.npz`, so a failing column can be found
    quickly.
  - A short DDIM-50 run and a few full DDPM-1000 steps from fixed seeds,
    with the resulting images saved as PNGs to look at.

This task carries the reference work from `task-ilk-next-scout-ddpm`. The
scout can file its rubric row from this evidence.

Done when the reference matches the independent check to fp32 rounding
(state the maximum |Δeps|), the golden files and PNGs are committed (or
fetched by a documented script if they are too large), and the timing of
one reference eps on `gold` is recorded.
