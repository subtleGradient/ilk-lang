---
id: task-nuclear-measurement-inference
level: low
status: in-progress
blocked_by: ["task-nuclear-pilot-nucleus"]
---

# Rank plausible explanations for a measured spectrum

Start with a bounded spectroscopy example: infer which transitions or
isotopes best explain measured lines. Declare the candidate set, forward
response, noise and calibration uncertainty, and any prior assumptions.
Report ranked hypotheses with goodness of fit and sensitivity to assumptions.
Include ambiguous and out-of-model fixtures, and allow several plausible
answers or no adequate explanation.

Done when reproducible synthetic fixtures and held-out reference measurements
check ranking, ambiguity and abstention, with uncertainty, gas and wall time
recorded under the solution standard.

Split: this work order delivers the synthetic and exposed-catalogue benchmark;
`task-nuclear-inverse-heldout` delivers the held-out measured test. Close
this component on verified synthetic ranking/ambiguity/abstention and the
catalogue receipt or authorized gap, **not** the parent inference task.
