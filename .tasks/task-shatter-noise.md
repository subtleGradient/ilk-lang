---
id: task-shatter-noise
level: low
status: done
blocked_by: ["task-shatter-null"]
---

# Panels A–C · Turn the noise starting point into a measurable comparison

Keep [N0](../proto/amtflow/SOLUTION.md) as a synthetic illustration. For each panel define the prediction unit, observable, conditioning information, noise generator, simple competing forecast, score, uncertainty, abstentions and cost. Separate random forecasts, randomized driving and measurement noise. Never score the illustrative strips as observations.

Done with a reproducible synthetic dry run that catches leakage, counts misses and non-events, and distinguishes chance, a useful predictor and an inapplicable panel. Protect fresh seeds and physical targets. Keep [species calibration](task-shatter-calibrate.md) separate.


## Evidence

2026-12-12: [SHATTER-NOISE.md](../proto/amtflow/SHATTER-NOISE.md). Design frozen and committed (`7a5e39b`, hash in the note) before the run; synthetic only, no physical targets, protected seeds ≥ 10⁹ untouched.
- **Run:** [noisebench.py](../proto/amtflow/shatter/noisebench.py) on cake (nice, lane `amt-noise`, 23 s), receipt `shatter/receipts/noisebench.json`; harness tests 11/11.
- **Result:** all frozen acceptance rows pass for A, B and C: false `useful` ≤ 0.5 % under no signal; power 97–100 % under planted signal; 100 % `inapplicable` when the observable, events or qualified pairs are absent; random forecaster never useful; label-peeking forecaster caught by future invariance (a score alone would have passed it).
- **Limit:** instrument check on easy planted worlds; it does not locate detection limits or say anything about the medium. Real panels need their own freeze, fresh seeds and re-run at real noise levels.
