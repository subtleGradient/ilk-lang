---
id: task-shatter-replay-tool
level: low
status: done
blocked_by: ["task-shatter-store"]
---

# The replay tool

A browser tool on `proto/amtstream/amtstream.js` and the wallchart's shared renderer (`proto/clebsch/wallchart/trefoilgl.client.js`): scrub a run in time; draw fields, void and shattered boundaries, meshes, vortex lines and tracers; show available tensor components at a picked point; ask tosh to regenerate a stretch from its recipe or checkpoint. Use [historical and manufactured controls](../proto/amtflow/RECORD3.md) with visible status, never as physical evidence.

Done when one 3D trajectory and one constructed check replay from compact inputs alone, including missing channels, opening, recontact and unresolved stops where applicable. Show provenance and physical time, distinguish actual geometry from interpolation, and verify a phone-sized view.

## Evidence — 2026-12-12

[Replay viewer](../proto/amtstream/replay/README.md): `reconstruct.py` turns a RECORD3 compact input
(recipe + epoch) into an amtstream run on the host that wrote it; `serve.py` serves the viewer, the runs and a
Regenerate job (`stored`, `checkpoint`, `recipe`, `lost-seams`); `index.html`/`replay.js` scrub, draw exterior,
seams (shattered boundary) and element dots, pick tensor components, and show provenance, events and diagnostics.

Verified on tosh (x86_64, Chromium 158 headless with SwiftShader WebGL, lane `amt-viewer`, nice'd, one thread) by
`check.py` and `check.sh`, final run all PASS in Python, a 390 CSS px phone frame and a 1280 px desktop:

* **3D trajectory (historical MEET control, 280 steps, 4224 elements, physical `t_r`).** Reconstructed from the
  18 stored samples alone; the checkpoint mode regenerates steps 251–280 from the step-250 restart and all 8 later
  stored states match bit for bit; the recipe mode regenerates all 17 frames and matches (17 checks). Diagnostics,
  kinetic energy, volume and positions agree with numbers computed directly from the compact input. Release and
  opening at step 250 (t = .0625 t_r, missing volume reaching 1.775e-5).
* **Constructed check (octahedron, ticks only).** Release, opening, recontact and reopening events; missing volume
  0, 0, 2/3, 0, 2/3. `lost-seams` stops **unresolved** at step 3 ("rebonded on contact") and shows no later state.
* **Missing channels.** PP channels `q, slip, rotation` appear only at the MEET rest sample that stores them; elsewhere
  the pick panel says "not recorded at this step". No stress is computed for the octahedron. Vortex lines, dense
  fields, slices and tracer paths are listed as not recorded; nothing is zero-filled.
* **Actual vs interpolated.** ACTUAL at stored times; INTERPOLATED (positions only, error vs stored midpoint 2.6e-8)
  between states of one topology epoch; HELD across the release epoch change (steps 249–250). Colors, diagnostics and
  picks stay those of the earlier state and say so. Physical time is shown in `t_r` for MEET and as "no physical time"
  for the manufactured control; provenance shows recipe hash, build, sources, mode and per-state origin.
* **Phone view.** No horizontal overflow, 357 px canvas, drawn pixels, pick and stop banner work; screenshots written
  by `check.sh`.

**Gaps.** No real-device or touch-gesture test and no GPU run. No natural unresolved stop exists in the controls; the
unresolved case is an injected failure. Compact inputs are build-bound, so only the tosh epoch was reconstructed (cake
not run). The wallchart's `trefoilgl.client.js` was not reused: it only draws instanced trefoil tubes, so the viewer
has its own small WebGL2 mesh/point drawer. Opened-void volume is shown as a scalar and as seam geometry, not a solid.
Nothing here is physical evidence or a contact law.
