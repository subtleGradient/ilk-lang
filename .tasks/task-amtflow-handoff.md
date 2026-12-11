---
id: task-amtflow-handoff
level: low
status: done
blocked_by: ["task-amtflow-overnight"]
---

# Handoff to the morning session

[`proto/amtflow/HANDOFF.md`](../proto/amtflow/HANDOFF.md): what ran, where the data lives (host, path, size, hash), how to load each product in Python and the browser, the verdicts with confidence, the known problems, and ready-to-run recipes for a video of a run's time evolution and for the main comparison plots.

Done when a fresh session can make a video of the proton and neutron runs from HANDOFF.md alone.

## Evidence (2026-12-11)

- [proto/amtflow/HANDOFF.md](../proto/amtflow/HANDOFF.md) covers: start here; what ran; the key runs with host, path, size, manifest sha and fields by tier; the AMT tensor rebuild; loading in Python and the browser, with a Range-capable server on the tailnet; verdicts in three readings; known problems; traps; the loop.
- The video recipe [handoff/video.py](../proto/amtflow/handoff/video.py) was run from HANDOFF's command on tosh: 27 s for 75 frames of p and n, one log scale, labelled with time, medium and REAL. [handoff/amt_tensor.py](../proto/amtflow/handoff/amt_tensor.py) and [handoff/serve.py](../proto/amtflow/handoff/serve.py) were run too (Range returned 206).
