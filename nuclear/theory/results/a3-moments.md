# ³H/³He magnetic moments: both state sources fail the IA screen

Both M03 and M04 LOCV miss the [preregistered](a3-moments-prereg.md) AV18+UIX one-body
benchmark in both isotopes. The misses are **0.123–0.224 \(\mu_N\)** against a tolerance of
**0.050 \(\mu_N\)**. At the same operator order, M04 is farther from the benchmark than M03
despite the better M04 charge radii and binding energies. All numerical gates passed.

| Source | ³H \(\mu/\mu_N\) | ³He \(\mu/\mu_N\) | \(\Delta_{\rm IA}\), ³H / ³He | \(\Delta_{\rm exp}\), ³H / ³He | IA gate |
|---|---:|---:|---:|---:|---:|
| M03 `d2bda8d` | +2.754071 | −1.872424 | +0.185071 / −0.123424 | −0.224891 / +0.255201 | Fail / Fail |
| M04 LOCV `03af72a` | +2.792847 | −1.913043 | +0.223847 / −0.164043 | −0.186115 / +0.214583 | Fail / Fail |
| AV18+UIX HH IA | +2.569 | −1.749 | — | −0.409962 / +0.378625 | Reference |
| AV18+IL7 GFMC IA | +2.556(1) | −1.743(1) | −0.013 / +0.006 | −0.422962 / +0.384625 | Cross-check |
| LiveChart measured | +2.978962460(14) | −2.12762531(3) | — | — | Context |

Residuals are model minus reference, in \(\mu_N\). Conventional values are the HH and GFMC
IA rows in Pastore et al., [PRC **87**, 035503 (2013), Table III](https://arxiv.org/abs/1212.3375v2);
HH IA has no reported uncertainty, and GFMC parentheses are statistical uncertainties.
Measurements are the ground-level rows in the
[2026-12-07 LiveChart snapshot](../../cards/data/ensdf/moments.csv), cutoff 30-Jun-2015
(see the [preregistration](a3-moments-prereg.md) for provenance). Both model rows happen to be
closer to the full measurements than the AV18+UIX IA is. The signed wavefunction-level
residuals and the conventional IA-to-experiment residuals oppose each other; the closer
agreement with experiment is therefore uncredited under the one-body gate.

## Mirror split and wavefunction diagnostics

The isoscalar moment is the mirror half-sum, and the isovector moment is the ³H-minus-³He
half-difference.

| Source | Isoscalar (\(\mu_N\)) | Isovector (\(\mu_N\)) | \(P_D\), ³H / ³He | \(P_{S'}\), ³H / ³He |
|---|---:|---:|---:|---:|
| M03 | 0.440823 | 2.313248 | 0.002592% / 0.002598% | 1.22375% / 1.37123% |
| M04 LOCV | 0.439902 | 2.352945 | 0% / 0% | 0.03292% / 0.05950% |
| AV18+UIX HH IA | 0.410 | 2.159 | — | — |
| AV18+IL7 GFMC IA | 0.4065 | 2.1495 | — | — |
| LiveChart measured | 0.425669 | 2.553294 | — | — |

M03's like particles carry \(\langle S_z\rangle=0.004106\) (³H) and 0.004304 (³He) in units
of \(\hbar\); the proton orbital contribution is only \(1.23\times10^{-5}\) and
\(1.36\times10^{-5}\ \mu_N\), respectively. M04's positive-parity projection leaves the
like pair in a spin singlet: the odd proton or neutron carries the full \(\langle S_z\rangle=1/2\).
Orbital expectations vanish to roundoff. A conventional \(L=2,S_{\rm spin}=3/2\) D component
is absent by spin. The nonzero M04 \(S'\) values are mixed spatial-permutation weights in
the projected lab orbital state: different packet shapes can yield mixed spatial symmetry
while leaving the pair a singlet. The GCM CM coordinate need not factor, so these weights are
not quoted as intrinsic partial-wave probabilities. This result concerns the exported states
and the IA operator; it does not evaluate a separate LOCV pair correlator in the current.

## Reproduction

The [raw output](a3-moments-model.json) was committed in `d45475d`, after preregistration
`84cfc22` and before applying the [scorer](../machines/a3_moments_score.py).

```sh
tools/ilk-remote --no-merge --fetch nuclear/theory/results/a3-moments-model.json tosh --lane a3-mom -- \
  env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 ilk-python -B nuclear/theory/machines/a3_moments.py \
  --out nuclear/theory/results/a3-moments-model.json
python3 -B nuclear/theory/machines/a3_moments_score.py \
  --model nuclear/theory/results/a3-moments-model.json \
  --out nuclear/theory/results/a3-moments-score.json
```

Model: `tosh`, **19.01 s wall**, **125.55 MiB peak RSS**; lane cleaned after fetch.
[Score](a3-moments-score.json): `gold`, **0.029 s wall**, **85,616 KiB peak RSS**, timed
with `perf_counter` and `getrusage` around the scorer. Max M03 norm and \(J_z\) errors were
\(1.12\times10^{-13}\) and \(2.21\times10^{-13}\). For M04 the max rescaled export-overlap
error was \(6.04\times10^{-7}\), max Hermiticity error \(1.69\times10^{-17}\), and max
translation error \(1.30\times10^{-18}\) across reported order-12 runs; changing angular
order moved the moments and probabilities by at most \(1.34\times10^{-15}\).

## For Binyamin

The same LOCV A=3 exports that improved the charge radii give exactly the free odd-nucleon
IA moments, +2.79285 for ³H and −1.91304 for ³He. In the exported three axial packet modes,
parity projects the like pair onto a spin singlet. Against AV18+UIX with the same current
order (+2.569/−1.749), M04 misses by +0.224/−0.164 \(\mu_N\), larger than M03's
+0.185/−0.123. Is there a separate state export with tensor-coupled spin components or
with the LOCV pair correlations applied to the state used for magnetic observables?
