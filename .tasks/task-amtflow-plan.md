---
id: task-amtflow-plan
level: low
status: done
blocked_by: ["task-amtflow-subtree-pull"]
---

# Plan, governing equations, preregistration and the report's shape

Work in `proto/amtflow/` (docs only):
- `GOVERNING.md`: the equations of motion of the AMT medium, the proton and neutron (and lobe) initial conditions, and every parameter, each quoted from his sources (Lean theorem, tex line, module code line) or labelled OURS with a reason. List his gaps.
- `PREREG.md`: H0 and H1 as falsifiable predictions with metrics, effect sizes, thresholds and controls, frozen (hash) before any real run. Controls must include a chaos control (proton against a slightly perturbed proton), a numerical control (resolution and step ladders) and a null swap (identical knots with only the twist exchanged).
- `REPORT-SHAPE.md`: the final report's sections, tables and figures as data products (each with a schema), and the gap list against reality (measured p/n properties) and against the ideal state.
- `PLAN.md`: the method (standard CFD, cited), the experiment queue, the refinement loop, what the loop may tune and what it must never tune, hardware split and budget.

Done when the four documents exist, PREREG's hash is recorded here, and the builders can start from them.

## Evidence

- [PREREG.md](../proto/amtflow/PREREG.md) frozen 2026-12-10, sha256 `94ca1d6c37fa28021dd3227bcb7df8248ca8ace9ab4d0ec88bfa197583245a55`. The frozen file is not edited; corrections go in [PREREG-AMENDMENTS.md](../proto/amtflow/PREREG-AMENDMENTS.md).
- [GOVERNING.md](../proto/amtflow/GOVERNING.md): his equations with Lean theorem names and tex lines, five model levels (M0 ours, M1–M3 his), three flow readings, two amplitudes, 16 initial-condition rows, 14 questions for him.
- [REPORT-SHAPE.md](../proto/amtflow/REPORT-SHAPE.md): stream records, tables, figure data, verdict rows, and the gap list (10 against reality, 11 against the ideal).
- [PLAN.md](../proto/amtflow/PLAN.md): pseudo-spectral Navier–Stokes with the AMT terms on top; queue Q0–Q10; loop, refinement and stop rules; what may and may not be tuned; tosh and cake; 400 GB and three check-ins.
- Three amendments (A-001 to A-003) were logged before any run, while GOVERNING was drafted.
- Not verified: the literature citations in PLAN §1 are from memory; the time and size estimates precede any throughput measurement.
