# Does seed 41’s 7.13× peak survive spatial refinement?

[Phone replay](https://tosh.tailb4944b.ts.net/amtflow/amt-peak-space.html) · [Offline copy](amt-peak-space.html) · [Replay recipe](#replay-receipt)

Follow-up: [spatial budget](PEAK-BUDGET.md) → [finite-step prediction](PEAK-SPLIT.md) → [resident GPU trials](PEAK-GPU.md) → [signed comparison](PEAK-PARITY.md). See [all three peak locations](PEAK-RESERVE.md#results) before interpreting brightness.

**Source and scope.** In [PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1874)
Binyamin leaves compression in the symmetric diagonals. In defect-free
vacuum with macro plus dynamic load small against Pc, raised skew divergence
couples transverse momentum to rotation. Lower cyclic closure supplies the
change of rotation; substituting it gives the wave equation at c for
solenoidal slip. [Raising flips mixed entries only](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
Using raised components inside lower closure would change induction.
We use the [indexed reading](../../sources/TENSOR-INDUCTION.md) in one
Cartesian frame, not a resolution of the printed field-pair orientation.
See the [tensor guide](../../sources/wiki/tensor.md). This is a synthetic
discretization check only.

**The 7.13× magnitude disappears; a weaker enhancement remains.** At
`ct=33.6`, `(42,20,37)` falls from 7.126× with exact time on the original
stencil to 3.152× in the Fourier limit. Even sampling every quarter cell
within ±4 per axis gives only 3.965× at offset `(+3,+4,+4)`, on the search
boundary. The signed patch still has cosine .820. The brightest original-grid
site changes to `(6,16,20)` at 5.166×. Different maxima do not identify a
moving object. These are sampled maxima, not bounds between samples or times.

## Frozen before execution

The [earlier peak](RANDOM.md) selected this comparison after observation.
Given only frame zero of the hash-checked refined transverse recording,
derive all six lower planes at frames 38, 42 and 46. Reserve later recorded
frames, peak site, neighborhood, and scores for comparison. No draw, new
filter, renormalization of the start or transverse reprojection.

* Period 48, spacing `h=48/n`, n doubling from 48 to 1536. Keep the
  normalized Fourier series of each real plane. Split the alternating
  coefficient equally between −24 and +24 on **each** Nyquist axis (weight
  2⁻ʳ on r such axes). This chooses cosine with no unobserved sine, preserves
  conjugacy and recovers every node. The samples do not specify a unique
  extension. Those planes together carry 4.90e−17 of lifted squared norm.
* For signed indices m use `k=2πm/48`, `q=sin(kh)/h` componentwise
  (alternation exactly zero at n=48), or `q=k` for the limit. For
  `e=A₀ᵢ`, `b=(A₂₃,A₃₁,A₁₂)` our indexed generator is
  `G(e,b)=(−i q×b,+i q×e)`. Keep both parallel parts fixed; on the
  perpendicular parts apply `cos(|q|ct) I + sin(|q|ct) G/|q|`.
  At zero symbol keep everything. Only 49³ coefficient slots are needed:
  this linear operator cannot populate other modes. Fold aliases back
  only after propagation to compare at identical nodes.
* Discrete transversality is not continuous transversality. Stationary
  squared fractions including nulls in lifted coefficients are 5.06e−32
  (48), 9.75e−5 (96), 1.674e−4 (1536), 1.677e−4 (limit). The latter
  retains the longitudinal mismatch as a numerical control outside the
  fully constrained transverse premise. Changing the stencil changes
  both phase and polarization axes; this test measures their combined effect.

## Same coordinates, exact time

Each entry is **site concentration / signed patch cosine / relative L2 (%)**.
Concentration divides six-plane squared magnitude by its own simultaneous
48³ spatial mean, also used for the quarter-cell search. Cosine compares
unshifted 5³ six-plane patches centered at the site; L2 compares all six
planes over all 48³ sites. Both use the same-time continuum limit as reference.

| n | ct 30.4 | ct 33.6 | ct 36.8 |
|---:|---:|---:|---:|
| recorded split 48 | .950 / .609 / 91.89 | 7.127 / .821 / 95.84 | .887 / .555 / 99.27 |
| 48 | .951 / .608 / 91.93 | 7.126 / .820 / 95.88 | .885 / .554 / 99.31 |
| 96 | 1.431 / .965 / 37.39 | 3.756 / .976 / 40.68 | 1.098 / .941 / 43.82 |
| 192 | 1.672 / .998 / 10.24 | 3.240 / .998 / 11.30 | 1.007 / .995 / 12.36 |
| 384 | 1.817 / .99985 / 2.583 | 3.164 / .99989 / 2.855 | 1.045 / .99968 / 3.126 |
| 768 | 1.860 / .999991 / .646 | 3.155 / .999993 / .714 | 1.057 / .999980 / .783 |
| 1536 | 1.871 / .9999994 / .162 | 3.153 / .9999996 / .179 | 1.060 / .9999987 / .196 |
| limit | 1.875 / 1 / 0 | 3.152 / 1 / 0 | 1.061 / 1 / 0 |

The final doublings reduce whole-grid error about fourfold. Relative
errors over the full Fourier series agree to the displayed precision.
Recorded versus exact-time 48 errors are only .118%, .131%, .143%.

| ct | exact 48 maximum within ±4 (offset) | limit quarter-cell maximum within ±4 (offset) | limit global on 48³ (site) |
|---:|---|---|---|
| 30.4 | 4.596 (−1,−3,−3) | 3.933 (.25,−3.75,1) | 6.728 (43,29,21) |
| 33.6 | 7.126 (0,0,0) | 3.965 (3,4,4) | 5.166 (6,16,20) |
| 36.8 | 5.957 (1,−4,1) | 3.625 (.25,−4,−.75) | 4.371 (0,21,33) |

## Receipt

[Audit](../../shatter/amt_peak_space.py), preprint blob
`03763aebdefad695680bbf4619936bdbfe4d0572`. On tosh, NumPy 2.5.5,
copy the script and its sibling modules `amt_record`, `amt_sample`,
`amt_skew_exact` into `~/ilk-lanes/cm-peak-space` and run there:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 prlimit --as=1073741824 -- \
  ../.venv-ref/bin/python amt_peak_space.py ../cm-front3/random02/41-transverse.amt
```

Input SHA-256 `7b0c3075c2b6f98e5f4c080ef0661fd6223696c684a8367ac79c4684f256dc11`.
Local output coordinates start at offset −4; subtract four per axis.
Initial round trip relative L2 5.74e−16; agreement with the
[independent centered calculation](../../shatter/amt_skew_exact.py)
within 2.21e−15 relative at all three times. Checks passed for imaginary
residuals, lifted norm and direct quarter-grid evaluation at common nodes.

## Replay receipt

**Go to peak** compares the actual split recording (7.127×) with the
chosen Fourier limit (3.152×), not the exact-time 48 control (7.126×).
**Start** returns to the shared initial sample. Play or scrub all 61 saved
times, `ct=0…48` by .8. Rings mark the same site on z=37, x right and y
down. The traces join site measurements. Only the images are quantized
(8 bits, fixed 0–8×, range checked); levels and signed patch cosines
come from the six float64 planes before display conversion.

Copy the [generator](../../shatter/amt_peak_view.py) and
[template](../../shatter/amt_peak_view.html) beside the audit on tosh
in `~/ilk-lanes/cm-peak-space`. Use a fresh output name for a rerun:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 prlimit --as=1073741824 -- \
  ../.venv-ref/bin/python amt_peak_view.py ../cm-front3/random02/41-transverse.amt amt-peak-space.html
```

Only the generated HTML was linked into the existing private replay
directory using `ln -T` without replacement. Offline, generated and
HTTPS SHA-256: `a72c5c0c61ac22323f8254efcb60965da550cb4792ab018be02225a064516b5b`.
On tosh, Chromium 158 with GPU disabled (nice 15, 1 GiB scope) rendered
the served URL at 390×844 and 1200×940. Both screenshots showed the
marked maps, `ct=33.6`, 7.127×, 3.152× and signed overlap .821.
Checked matching starting images, play/pause, scrub to 36.8, return to
peak and viewport fit at both widths.
