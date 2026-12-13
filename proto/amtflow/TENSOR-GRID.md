# Tensor Grid · one comoving sample

Binyamin starts with a finite pressure budget. Background, translation, slip and rotational motion draw on it. In the [comoving frame](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L139-L184) the remaining fraction fixes one negative time entry and three identical reciprocal spatial entries. The [skew pairs](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L187-L218) encode slip and **frequency** differently. Converting the latter into a rotational speed requires the [orthogonal Clebsch construction and its length](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L109-L125).

[Open on Tosh](https://tosh.tailb4944b.ts.net/public/tensor-grid.html) · [Standalone HTML](public/tensor-grid.html) · [Source guide](sources/wiki/tensor.md)

The controls specify illustrative tensor entries. Each view isolates one sector, with other skew pairs zero. The readouts are algebraic checks of that sample. There is no evolution, stability test or comparison to observations. The graph markers replace the upload’s object placements with numerical examples.

## Checks to try

- **Volumetric Strain:** choose **¼ left**. The diagonal is `(−¼, 4, 4, 4)` and the comoving clock rate is ½. Drag the direction probe from the center to X. Its weights are squared unit-direction components. The contributions to `nᵀ S n` in the [isotropic spatial block](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L180-L184) go from `(4/3, 4/3, 4/3)` to `(4, 0, 0)`. The total stays 4. Tap **equal** to reset.
- **Macro crossover:** with the upload’s approximation `α = 1/137`, the diamond is the [macroscopic ratio](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1362-L1375) `De_macro = 1`. Distinguish the [local ratio](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1340-L1345) and the [diverging spatial entries at exhaustion](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518).
- **Transverse Shear:** choose **+50%**. Each first-row component is the signed amplitude times the square root of its share. Moving the split to X keeps the sum of squares constant. The cost `Σ U₀ᵢ² / α³` is ¼, not the squared slip speed alone. Reversing the sign reverses the slip but preserves that cost.
- **Rotational Vorticity:** choose **α** with the multiplier at +100%. The YZ, ZX, XY entries give `tₚ|Ω| = 1`. Reversing the multiplier reverses each ordered pair. A nonzero norm `B` of these three cells implies the conditional bound `|rΩ|/ℓₚ ≤ √(α³(1 + U₀₀))/B` because the other charges are nonnegative. The grid does not assume `rΩ = ℓₚ` or assign a universal spin limit.

## Publish and verify

Tosh’s `~/public/tensor-grid.html` and `~/.local/share/amtflow/replays/tensor-grid.html` are hard links. The existing `amtflow-replay.service` serves static files on loopback. Tailscale Serve maps only `/public/tensor-grid.html` to `http://127.0.0.1:37641/tensor-grid.html` on the tailnet. The page opens offline and its content policy blocks connections. Keep check code outside both static directories.

From the repo root, update the existing inode so both names keep pointing to the same file:

```sh
rsync --inplace --checksum proto/amtflow/public/tensor-grid.html tosh:public/tensor-grid.html
curl -fsS https://tosh.tailb4944b.ts.net/public/tensor-grid.html | cmp - proto/amtflow/public/tensor-grid.html
```

Run the [browser check](tensor-grid-check.cjs) in a scratch directory on Tosh with `playwright-core` installed and Chromium at `/usr/bin/chromium`. Give it a `file:///…/tensor-grid.html` URL before publishing and the HTTPS URL after. It checks the matrix, slider limits, split, sign reversal, tabs and request count at phone and desktop sizes.
