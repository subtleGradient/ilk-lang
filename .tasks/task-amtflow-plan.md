---
id: task-amtflow-plan
level: low
status: in-progress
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
