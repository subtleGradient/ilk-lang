# Opposing planar shear packets — threshold experiment

2026-12-12 · [Frozen design](SHEARHIT-FREEZE.md) `81c9fdd` ·
[Work order](../../.tasks/task-shearhit.md) · [All grids](shatter/shearhit.csv)

**Only the A=.65 same-polarization pair hit the speed threshold**, in
the elastic and weakly relaxing runs. All 24 linear configurations passed
the frozen checks. All six product configurations lost resolution.

512 cells/L, same sign, initial A=.65 pair energy 0.830957:

| Law | First hit bracket or end | Peak before stop | Near time | E | Loss | Load |
|---|---|---:|---:|---:|---:|---:|
| Reference | (1.04296875, 1.044921875] | .998339 | .031250 | .830957 | 0 | 1.101041 |
| Maxwell .1 | (1.078125, 1.080078125] | .998703 | .037109 | .752291 | .078665 | 1.068908 |
| Maxwell 1 | end 3 | .777126 | 0 | .224312 | .606645 | .370518 |
| Maxwell 10 | end 3 | .650000 | 0 | .216045 | .614912 | .430196 |

Every linear single and reversed run peaked at its initial A; reversed
center speed stayed zero. Same-sign .45 peaks in table order were .900000,
.848528, .538010, .450000. Across all four grids the worst relative
linear energy residual was 3.79e−14 or less and reference field error
below 9e−16. At 256 cells/L the two hits had the same left endpoints,
twice the bracket width and near times .031250 and .035156. The exact
reference center reaches 1 at `1.5−sqrt(log(1.3)/(1+log(1.3)))`
= 1.044110. No above-threshold duration was simulated.

**Product softening:** all three .65 controls stopped at t=.859619 on
the finest grid, on a G jump −.050107 at x=−1.419922, also present
without a second packet. Same-sign stop times by refinement were .48633,
.71387, .81055, .85962; final center .45926, E=.708626 from .693929
with +.014697 exchange. The .45 same/single/reversed stops were at
1.69775/1.80688/2.14282, peaks .78655/.45/.45. No shock or threshold
verdict from these stops. The smooth product obstruction in the
[audit](OPENING-KINEMATIC.md#test-3--does-using-the-local-modulus-rescue-material-loading)
requires gradient control precisely where this computation loses it.

## Reading the experiment

These are material-wave reductions from [the kinematic audit](OPENING-KINEMATIC.md),
in a fixed unperturbed frame. Only the transverse momentum equation
`V_t = stress_x` is common. Reference: `G_t=V_x`, stress G. Maxwell:
stress itself evolves by `stress_t=V_x−rate stress`; rate is L/(a t_r),
not a fitted damping term. Product: `G_t=V_x`, stress `(1−V²)G`.
The last is a conditional reading of a modulus, not a sourced stress
update. Its initial **strain**, not stress, matches the reference.
The common incoming profiles are exact traveling modes only for the
reference. Density stays constant by simple shear; no normal momentum,
induced Clebsch channel or pressure evolution supplies the full AMT load.
The large initial strain also exceeds a controlled small-strain test.

The [solver](shatter/shearhit.c) records time in L/a. `step,t` are the
last accepted endpoint, `stage` 1–4 denotes RK evaluation at fractions
0,½,½,1, 5 a proposed endpoint, 0 completion. `x,value` are the first
offending grid point in array order and signed reading (jump from left
for jump stops); they need not locate the continuous maximum. `peak`
and `center` are running maxima of absolute speed through accepted
states only. `near` is global near-threshold time, not time at a
particular point. For the linear laws the rejected trial only brackets
the event, with no step taken beyond it.

Energy per area in ρa²L integrates half V² plus half G² (stress² for
Maxwell, qG² for product). `loss` integrates stress² times rate during
the exact relaxation substeps; `work` integrates −VG²V_t by RK stages.
`maxResidual` tracks max |E+loss−work−E0|/E0. `exactError` applies
only to reference V,G. `load` is final ∫V² dx, the conditional slip
budget charge in P_c L, **not** energy in the same units. No electric
charge can be inferred: there is no electric source variable or closed
surface in these data. Neither a vanishing diagnostic nor a steepening
front is evidence of a void.

## Reproduction

On tosh in an isolated directory with the C and [gate script](shatter/shearhit_check.py)
copied in, GCC 16.2.1, one CPU thread:

```sh
nice -n 15 gcc -Wall -Wextra -std=c99 -O3 -ffp-contract=off shearhit.c -lm -o shearhit
nice -n 15 ./shearhit > shearhit.csv
nice -n 15 python3 shearhit_check.py
```

[Last accepted product states](shatter/shearhit-safe.tar.xz) are
`safe-A-s-r.bin`, 16r consecutive little-endian binary64 (V,G) pairs
starting at x=−8. The CSV identifies the rejected stage and step.
