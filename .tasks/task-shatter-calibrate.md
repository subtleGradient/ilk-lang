---
id: task-shatter-calibrate
level: low
status: pending
blocked_by: ["task-shatter-null", "task-shatter-detect", "task-shatter-freeze"]
---

# Repair the failed species-selection test

The [original calibration](task-shatter-null.md) measured 67.5% false species and 28% power in relevant cases. It is not a pass. Test continuous debris, correlated repeats, rare injected families, censoring and the full adaptive search through the real detector and classifier, against equal-cost random search. Freeze nulls and cuts first. Keep calibration separate from confirmation and physical holdouts.

Done with fresh trial counts, uncertainty, family-wise false selections and power against preregistered limits. A miss blocks species scoring and requires another independent calibration.
