---
id: task-nuclear-pilot-atom
level: low
status: done
blocked_by: ["task-nuclear-ilk-gas"]
---

# Pilot one atomic observable

Proposed first case: a hydrogen spectral transition. Fix the transition,
physical assumptions and accuracy target before choosing fixtures. Use a
closed-form result and an independent numerical method under the same model
to calibrate the checker; use independently published spectroscopy to
measure where that model stops being adequate.

Done when there is a checked portable baseline, a receipt per method, and a
comparison on an available machine with accuracy, gas, time and reproducible
inputs. Record how to handle effects outside the selected model.

## Evidence

Contract `29b8285`, verified native code, checker and attempt freeze `567bc39`, direct-child raw output `7c11ec6` (both hosts). `python3 -B -m unittest discover -s nuclear/cases/H-A6-replay-v1/check -v`: 11/11 synthetic checks. `tools/ilk-remote` worker commands and manifest in `attempt-v1a.md`; exact tosh assessment and three per-method receipts under `nuclear/cases/H-A6-replay-v1/receipts/`. The three implementations passed numerical fidelity, all missed the public 1 GHz use target; no independent prediction. Both hosts matched bit-for-bit on all scientific fields. Cake warm scalar timings hit zero clock ticks; its frozen aggregate scorer refused, whereas tosh supplied all required gas/time/accuracy fields. The scalar replay task requires an available host, not two timing passes. Frozen reference from the CODATA adjustment cannot validate independent prediction. Historical cb149d3 supplies no normalized frequency; current d2bda8d has an externally normalized infinite-mass line.
