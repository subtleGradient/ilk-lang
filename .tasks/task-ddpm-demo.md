---
id: task-ddpm-demo
level: low
status: pending
blocked_by: ["task-ddpm-c99"]
---

# ddpm demo: sample images from the command line

Add `demo/` programs and the `bin/ddpm` runner. The runner follows Mayaz's
platform-folder and self-test routing through the shared runner code, not a
copy of it.

`bin/ddpm sample --seed N [--steps ddim50|ddpm1000] [--engine cpu|gpu|auto]
[-o out.png]` writes a PNG and reports the time per step and per image. Add
`--grid K` to draw K×K seeds into one image. Write the PNG with a small
encoder in the demo, not a new dependency. Optionally add `--frames` to
save every Nth x_0 prediction, so the denoising can be watched.

Done when, on `gold`, the demo's image for each golden seed is
byte-identical to the oracle's PNG on c99 and matches within the spec's
tolerance on the faster tiers. The demo README must show the commands and
the measured times.
