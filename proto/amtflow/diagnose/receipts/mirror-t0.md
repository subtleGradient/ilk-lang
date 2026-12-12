# The t = 0 mirror miss in Gc and dmin (M0r2000.R1.A1, N 192, p against p_bar)

Stored values at t = 0: Gc 1.32456 / 1.32593 (relative difference 1.04e-3), dmin 0.28588 / 0.28552 (1.25e-3), limit 1e-3 (PREREG §7.4). n against n_bar agrees to 1e-7. From stored data only (`u_trk`, 80³, t = 0), with the campaign's `cores.core_job` unmodified ([mirror_t0.py](../mirror_t0.py), [mirror_t0_ops.py](../mirror_t0_ops.py)).

## Finding

**The first asymmetric operation is the tracker's use of the traced line's first point, not the field, the interpolation or the seeds.**

- **Field:** the exact reflection of p's stored velocity matches p_bar's to 7e-4 of the peak, and the tracker gives the same Gc and dmin on the reflected field as on p_bar's own (1.3256933 against 1.3256932; 0.284027 against 0.284024).
- **Translation control:** shifting the field by 1 or 3 cells moves the line's start with it and gives identical Gc and dmin to 1e-14. The tracker is covariant under translation and not under reflection.
- **Reflection control:** the line starts at a different point of the knot (the argmax tie on a C₃-symmetric knot resolves differently in the reflected index order), and two numbers depend on where it starts:
  1. **dmin** is the nearest pair of 480 line points. Refined on the same curve (spectral ×16) it moves from 0.2837071 to 0.2837039 for p and from 0.2840265 to 0.2837849 for the reflection; the point-sampling error of 1.1e-3 falls to 2.9e-4.
  2. **Gc** is the median over 16 stations counted from the first point. Moving the start by a few points moves it by up to 4e-3, more than the limit. The median over every point of the line does not move with the start (3.3e-5 at 240 stations, 0 at 480), and stored against reflected then differ by 1.5e-4, the line difference left.
- **Distinguished from A31 round-off:** this miss is present at t = 0 with identical fields, in float32 and float64 alike; A31 is the later growth of a ~1e-7 residual. After t = 0 the p/p_bar differences in `u_trk` grow with the flow (1e-3 at t = 0 to 1e-2 by 1.25 τ0) and v2 does not remove them: that part is the flow's, not the tracker's.

## Fix

`cores.py`, tracker v2, selected with `AMTFLOW_TRACKER=v2` and off by default (the loop's runs are v1 and unchanged): Gc and axial_flux as the median over every point of the line, and dmin from the line spectrally upsampled ×16 around the candidate pairs. Nothing else changes. Tests: [test_mirror.py](../test_mirror.py) (dmin identical to 2e-6 across start phases, reflection and reversal while the point search moves; the all-stations median does not move where the 16-station one does by more than 1e-3).

Re-tracking `u_trk` of p/p_bar at t = 0: v1 dmin differs by 1.1e-3, v2 by 2.8e-4; Gc 1.8e-4 for v1 and 1.5e-4 for v2 on this coarser field. See [receipts/retrack-n192-s0.json](retrack-n192-s0.json).

## Streams that allow re-tracking

Every campaign stream has `u_trk` (3 × 80³, every 0.25 τ0), so Gc, dmin, Wr, adet and ncomp can be recomputed at 0.25 τ0 with v1 or v2. Not at 0.05 τ0, and not at the solver's 192³ filtered vorticity: v1 on `u_trk` does not reproduce the stored values after t = 0 (it filters less than the solver's resolution), so only v1-against-v2 and run-against-mirror comparisons on `u_trk` mean anything. Refine and hero runs also have full-resolution `w_core` crops (0.25 τ0), which allow a closer replay.

## Go / no-go for fresh-seed validation

**Go**, under a new dated prereg that names tracker v2: the t = 0 mirror miss is bounded (dmin 2.8e-4, Gc under 2e-4 after the fix), below the 1e-3 limit. The frozen verdicts stay as they are. What the fix does not cover: the later growth of the mirror residual (A31).
