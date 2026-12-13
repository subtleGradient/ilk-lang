# What survives a random tensor start?

**[Correction: spatial refinement](PEAK-SPACE.md).** The 7.13× peak below belongs to the 48³ grid. At the same seed-41 site and `ct=33.6`, exact time evolution gave 7.126× on that stencil and 3.152× in the chosen Fourier limit from frame zero. The original recordings and time checks follow.

[Phone replay](https://tosh.tailb4944b.ts.net/amtflow/amt-random-fine.html) · [Offline](amt-random-fine.html) · [Pilot](https://tosh.tailb4944b.ts.net/amtflow/amt-random.html) · [Frozen controls](../../../../.tasks/task-tensor-random.md) · [Run measurements](random.jsonl)

**Start with Transverse → Go to peak.** At step 672 the marked location reaches 7.13 times the spatial mean. By step 736 it is at 0.89. There is another bright region nearby, but following brightness alone would give a misleading impression of continuity.

## What was given

In [PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873), Binyamin retains compression in the symmetric sector. In weak defect-free vacuum he couples transverse momentum to the change of rotation. Raised skew divergence and lower cyclic closure give a wave for solenoidal slip. We advance only `A₀₁,A₀₂,A₀₃,A₂₃,A₃₁,A₁₂`, using the [indexed signs](../../sources/TENSOR-INDUCTION.md). The printed field-pair orientation remains open. Continuing the same numerical step on unconstrained noise is a stress test. It can preserve violations already present at initialization.

The [preparation](../../shatter/amt_random.py) draws six independent PCG64 normal planes on a periodic 48³ grid. For each seed, **raw** uses the draw directly; **smooth** removes the mean and multiplies Fourier amplitudes by `exp(−|k|²/32)` with k in cycles per box; **transverse** also removes each triple’s component parallel to the centered difference symbol and all zero-symbol modes. Each start is normalized to joint RMS `1e−7`. All preparation ends at step zero. The solver has no subsequent drive, filtering or particle state.

We also [tested whole matrices](../../shatter/amt_random_domain.py) against [rest-frame identities](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L190-L203) and the [necessary slip margin](../../sources/TENSOR-CANDIDATES.md). Of 4,096 independent uniform 4×4 draws in [−2,2), none met the rest identities. With valid rest coordinates, uniform q in (0,1] and synthetic α=1/137, none of 4,096 unit-scale skew draws passed the margin; scaling the same skew draws by 2⁻¹¹ let 1,722 pass. These counts depend on the preparation. The [boundary tests](../../shatter/amt_random_domain_check.py) include adjacent floats around zero reserve. These samples were not evolved: [wave load](STEP.md#wave-load) does not determine the next symmetric entries.

## What changed over time

The **concentration** is the sum of the six squared entries at a point divided by its spatial mean at that time. It is a display statistic in the recording frame. The signed overlap is the normalized inner product of the initial and final six-plane grids. Site correlation compares mean-subtracted concentration maps at the same locations. The [frozen fraction](../../shatter/amt_skew_modes.py) is the share of the initial squared norm that the centered curls cannot move, including longitudinal, constant and alternating null modes.

Ranges over eight [refined runs](../../shatter/amt_random_refine.py) per preparation, seeds 41–48. One nominal box transit, `Δx=1`, `Δct=.05`, 960 steps, 61 samples including step zero. Peaks are over saved times, not every integrator step.

| Input | Initially frozen | Highest concentration | Signed overlap | Site correlation |
|---|---:|---:|---:|---:|
| Raw | 33.24–33.49% | 6.51–8.03× | .333–.336 | .109–.118 |
| Smooth | 33.03–34.71% | 6.07–8.15× | .351–.375 | .100–.148 |
| Transverse | <6e−32 fraction | 5.80–7.13× | .019–.064 | −.035–.025 |

The raw and smooth starts retain substantial input by construction. Even allowing every periodic translation of the **whole** final concentration map, the best initial-map correlation for transverse starts was .076–.083. That statistic cannot rule out a moving local feature.

**Local follow-up, selected after seeing the peak.** In seed 41 the transverse site `(42,20,37)` went from 0.95× at step 608 to 7.13× at 672 to 0.89× at 736. The brightest site within ±4 cells per axis at 736 reached 5.95× at offset `(1,−4,1)`. The normalized signed overlap of its 5³ patch with the original peak patch was only .335. The best of 729 trial shifts instead scored .635 at `(2,−1,−4)`. The two choices also differed for 3³ and 7³ patches. The [patch check](../../shatter/amt_random_patch.py) recovers a known translation through all three seams. [All offsets and scores](random-patches.jsonl) use frame offsets of 16 steps each. Maximizing over shifts biases scores upward. This does not establish an object, a trajectory or physical persistence.

## How much is numerical?

The **pilot** at `Δct=.4` on seeds 41–44 passed reversal and divergence checks but still accumulated substantial phase error. The [time audit](../../shatter/amt_random_check.py) compares with [exact time propagation of the same spatial stencil](../../shatter/amt_skew_exact.py). Relative final six-plane L2 errors:

| Input | .4 | .2 | .1 | .05, including four extra seeds |
|---|---:|---:|---:|---:|
| Raw | 58.3% | 14.8% | 3.68–3.69% | .919–.921% |
| Smooth | 9.80–9.91% | 2.43–2.46% | .606–.613% | .151–.154% |
| Transverse | 12.06–12.14% | 2.99–3.01% | .746–.751% | .185–.188% |

The pilot’s 7.114× transverse peak at step 84 was 7.126× at the same site and time under exact time evolution and 7.127× on refinement. In all refined runs relative reversal error was below `3.56e−15` and divergence drift below `2.23e−14` in RMS/Δx units. The [split invariant](../../shatter/amt_skew_balance.py) drifted by at most `2.23e−16` at the audit endpoints. It is a numerical quadratic, not a physical energy prediction.

**Spatial error remains separate.** A [matched smooth control](../../shatter/amt_random_space_check.py) compared 62 fixed conjugate mode pairs with continuous Fourier evolution on a unit box at `ct=.125`. Relative L2 errors were 7.53%, 1.90%, .477% on 24³, 48³, 96³. That does not bound spatial error for the pilot’s grid-scale noise or longer duration. A spatial refinement of the same random realization must preserve wavelengths, phases and the comparison time.

## Hardware and reproduction

The [CPU kernel](../../shatter/amt_skew_cpu.py) uses three workers and matched NumPy exactly on the tested fixtures. On cake the warm 96³, eight-step median was 26.42 ms against 219.30 ms for NumPy. The [GPU benchmark](../../shatter/amt_gpu.md) on tosh’s GTX 1080 measured 164 ms versus 3.99 s for 128³, 16 steps with transfers and context setup. These are different workloads on shared hosts, not a CPU-to-GPU comparison. For the refined run we kept one device allocation across 960 steps, downloading snapshots every 16. All 183 seed-41 GPU frames, including initial samples, equalled the tosh native CPU calculation elementwise. The pilot's 183 NumPy frames also matched native stepping at the coarser interval.

Preprint blob `03763aebdefad695680bbf4619936bdbfe4d0572`. From `~/ilk-lanes/cm-front3` on each remote, choose fresh output directories. Python 3.12 on tosh, NumPy 2.5.5 on tosh and 2.5.4 on cake. Pilot seeds 41/43 on tosh and 42/44 on cake; only seed 41 uses `--record`. For the audit, omit `--record` on cake. The two `--record` options write and read respectively.

```sh
export OPENBLAS_NUM_THREADS=1
P=.ilk-remote/bin/ilk-python
S=proto/amtflow/shatter
nice -n 10 "$P" "$S/amt_random.py" 41 --record pilot
nice -n 10 "$P" "$S/amt_random.py" 43
nice -n 10 "$P" "$S/amt_random_check.py" 41 43 --record pilot
nice -n 10 flock ../amtflow-env/gpu.lock ../amtflow-env/.venv/bin/python "$S/amt_random_refine.py" gpu 41 42 43 44 --record41 fine
nice -n 10 "$P" "$S/amt_random_patch.py" fine
nice -n 10 "$P" "$S/amt_random_view.py" fine replay.html --substeps 8
# cake
nice -n 10 "$P" "$S/amt_random_refine.py" cpu 45 46 47 48
nice -n 10 "$P" "$S/amt_random_space_check.py"
nice -n 10 "$P" "$S/amt_random_domain.py"
```

Full seed-41 histories on tosh: `~/ilk-lanes/cm-front3/random01` (pilot) and `random02` (refined). [AMTSKEW1](../../shatter/amt_record.py) keeps the same 40-byte sampling header as [AMTGRID1](TENSOR.md) with a distinct magic and six little-endian float64 planes. Readers must explicitly opt in. The [viewer](../../shatter/amt_random_view.py) quantizes the display only. Both pages were exercised at 390 and 1200 px with all preparations, depths, jump and playback. Served SHA-256:

```text
b39747de743891b22fe38191493425dede3fd1bd05acbf8e09581854119d0009  amt-random.html
5051a486704775528458810108fa8aaa0103ec5d9fcf6b21d4947a75fdca2b14  amt-random-fine.html
76b256ea417395e72318ed0b407ad4ec9c154803086896f8243297e855ee7508  random02/41-iid.amt
6d950387a80e9948b6c9c9e226b479d25a88621d1030d757f05469bae3bf6837  random02/41-smooth.amt
7b0c3075c2b6f98e5f4c080ef0661fd6223696c684a8367ac79c4684f256dc11  random02/41-transverse.amt
```

Only the viewer pages are served. Compare [minimum slip cost in the original recordings](RESERVE.md) and [how the maxima moved after spatial refinement](PEAK-RESERVE.md).
