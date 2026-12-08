# Cake residual surface: charge radius (fm)

**Fixed candidate: pass 64.** Five inner folds, 546 development nuclides.
Pass 64 improves RMSE over simple interpolation in each fold. Fold −1 radii
were never parsed or scored. Overall promotion belongs to the
[common benchmark](BENCHMARK.md); these comparisons alone do not establish it.

| Output | Synthetic RMSE | Dev RMSE | Dev MAE |
|---|---:|---:|---:|
| Simple interpolation | .00810 | .04222 | .03136 |
| Pass 1 | .02113 | .05069 | .03984 |
| Pass 4 | .00803 | .04354 | .03323 |
| Pass 16 | .00444 | .03523 | .02414 |
| Pass 64 | .00343 | .03093 | .02030 |

CPU least squares fits an intercept and slope against cube-root mass number.
Measured training residuals anchor a rectangular `(Z,N)` lattice; unknown
residuals start at zero. Each Metal Jacobi step clamps anchors and updates
unknowns with weights .10 on self, .35 on each neutron neighbor and .10 on
each proton neighbor. A missing boundary neighbor repeats the current value.
After each checkpoint the fitted trend is added back. The update is deterministic
heat diffusion (harmonic inpainting), with no score network, stochastic sampler,
or denoising of measured anchors. Far from anchors the trend dominates.
The comparator is linear interpolation along each isotope chain with constant
end extension, or the nearest training coordinate if the chain is absent.

On cake's Apple M4 (Metal registry ID 4294968347), the 21,830-coordinate
dev grid took 0.55 ms to fit and 51.36 ms for all outputs, including Metal
process startup and readback, excluding executable compilation. GPU intervals
for steps 1, 2–4, 5–16, and 17–64 were respectively .012, .022, .080 and
.314 ms; host submit-through-completion times were 1.64, .50, .49 and .74 ms.
These are single-run batch timings under shared host load, not first-response
latencies: the Python callable returns all checkpoints together.
The [dev receipt](cake_dev.json) and [invented-surface receipt](cake_synthetic.json)
include actual device times and fold results. A missing GPU or command-buffer
timestamp fails the run.

**Integration:** [inner predictions](cake_dev_oof.csv) join on `Z,N,fold`.
The [frozen grid](cake_dev_grid.npz) was fit on all nonnegative folds. Read
`np.load(path)["pass_64"][Z-1, N]` for integer `1 <= Z <= 118`,
`0 <= N <= 184`; grid membership makes no claim about isotope existence.
For independent query coordinates on Metal, use `compile_solver(binary)`
then `predict(binary, train_zn, train_r, query_zn)` from
[cake_radius.py](cake_radius.py).

From the repository root, run `tools/ilk-remote --lane nuclear-anytime-cake-radius
--no-merge cake -- ilk-python nuclear/anytime/cake_radius.py synthetic`
or replace `synthetic` with `dev`. The executable is built in a temporary
directory using Apple's compiler and frameworks.
