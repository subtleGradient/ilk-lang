# How can a small optical-line inverse test distinguish unique, ambiguous and absent candidates?

Decide the benchmark for `task-nuclear-measurement-inference` before scoring.
Do not run or tune a classifier on reference measurements now. Prior: use a
bounded classroom spectroscopy problem (ordinary visible Balmer lines in neutral
hydrogen), analytic Rydberg response, not a broad search across all nuclides.
Allow several candidate transitions and abstention. An unresolved doublet,
calibration offset, undeclared use of reference wavelengths in templates, or
air/vacuum error can produce a confident wrong answer.

Specify the exact candidate roster, wavelength/frequency convention, primary
or evaluated measurement rows (do not claim Ritz-calculated rows are measured),
permitted constants and exposure, rank statistic, error model and calibration
sensitivity, prior choices, rule for plausible sets and abstention. Give
synthetic unique/ambiguous/out-of-model fixtures and a held-out test split;
if uncontaminated measured inputs cannot be pinned, say so and distinguish
synthetic evidence from a reference catalogue sanity check. Set tolerances,
CPU resource limits and gas treatment in advance. Prefer stdlib or C99 on
one worker. Require a replayable receipt with per-candidate scores, raw inputs,
uncertainties, timings and all failures. Do not broaden the domain to justify
success. [`nuclear/working-decisions.md`](../working-decisions.md) and [`nuclear/solutions/v1/template.md`](../solutions/v1/template.md)
give the provisional rules; this is never a claim of predicting new lines.
