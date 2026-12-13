# Does transport of both tensor slots recover the transverse rate?

[PP 164–177](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177)
weights the normalized timelike direction by `−q` and its orthogonal
projector by `1/q`, with `q=α_s²`. The symmetric part is diagonal at
rest; a common sampling chart need not be at rest. To test symmetry,
[PP 846–868](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L846-L868)
transports the entries and transforms both covariant slots. A constant
translation kills the two generator derivatives, leaving just a directional
derivative. Extending that shortcut to varying generators loses deformation.
In the vortex trough [CM 396–408](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L396-L408)
splits a spatial velocity gradient into exterior strain and core rotation,
using half the curl for rotation. This does not identify our generator
with the material velocity. See [tensor and frame distinctions](../../sources/wiki/tensor.md).

## Given → derive

Use the [axial stencil](AXIAL-HISTORY.md) of nine AMTGRID1 samples.
Conditionally set `X=(1,W)` with W the recovered eigenframe speed over c.
For spatial indices `∂i X⁰=0`; symmetrizing the Lie derivative eliminates
the skew sector. In the fixed chart, rates in inverse metres are

```text
S_sp = I/q + k W Wᵀ,   G_ij = ∂j W_i,   D = sym G
T = q (∂ct + W·∇) E,   2E = S_sp − I
B = q/2 (S_sp G + Gᵀ S_sp)
L = T + B = q/2 (Lie_X S)_sp
```

Only transport permits subtraction of I. The q multiplier is outside
the derivative. For an ordered orthonormal pair a,b perpendicular to
central W, report `ΔM=aᵀMa−bᵀMb`. Hold those vectors fixed. Then
`ΔB=ΔD`; in smooth calculus `ΔT=0` because the isotropic derivative
cancels and every differentiated rank-one term retains a factor W.
Centered differences need not obey this product rule.

## Frozen comparisons

Manufacture only in controls: centered offsets, `Δct=Δx=h`, three
nodes per axis, `P=kW`, `k=(r−1/r)/(1−|W|²)`, `r=1/q`.

* At `h=1/4`, `r=2`, `W=e_z/4+p x e_x`, `p=±1/16`, pair x,y:
  expect zero T and `L=B=D=diag(p,0,0)`.
* Let `n=(3,4,0)/5`, `a=(4,−3,0)/5`, `b=e_z`, `s=ct+x`,
  `W=n/4+a s/8+n z/16`, `r=2+s/4`. Expect `ΔD=1/10`,
  `B=D+(n bᵀ+b nᵀ)/640` from the longitudinal gradient.
  At the two s endpoints `k±=(r±−1/r±)/(15/16−h²/64)`.
  Since the transverse squared excursion is `h²/64`, predict
  `ΔL−ΔD=(1+3/20) h (k+−k−)/512`, positive, shrinking by a factor
  between 3.99 and 4.01 per halving from `h=1/4` through `1/32`.
  Absolute numerical budget for both controls: `1e−14`.

## Receipt · tosh, cm-lie-history

Run the [reader](../../shatter/amt_lie_rate.py) beside
[axial history](../../shatter/amt_axial_history.py),
[record](../../shatter/amt_record.py) and [sample](../../shatter/amt_sample.py):

```sh
nice -n 10 timeout 15s prlimit --as=536870912 --cpu=10 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= ../.venv-ref/bin/python -B amt_lie_rate.py check
```

For JSON replace `check` with `rates FILE T X Y Z ax ay az bx by bz`
(zero-based interior indices). Use an immutable recording. The reader
reconstructs G by adding half the curl cross-product matrix to D. It
decodes S without adding and subtracting skew (controls have all six
skew entries `2^60`). It rejects unresolved frames,
invalid pairs and loss of transverse action: pair Gram, perpendicularity
to unit drift and `qS_sp v=v` for both vectors must agree within 32
float64 epsilons per entry. These checks do not certify small differences
against cancellation or stencil error.

The first check stopped after two oblique rows: `p=1/16` and `h=1/16`
shared a filename. Prefixed affine filenames and repeated unchanged
controls. Both affine signs passed, as did the oblique matrix and
refinement checks and rejection of repeated, longitudinal and nonfinite
vectors, central rest and unresolved `P_z=2^60`.

| h (m) | Measured ΔL−ΔD (m⁻¹) |
|---:|---:|
| 1/4 | +9.37031436501e−5 |
| 1/8 | +2.34040474012e−5 |
| 1/16 | +5.84965471667e−6 |
| 1/32 | +1.46232888246e−6 |

Finite-grid equality fails at every oblique spacing. The discrepancy tracks
the predicted transport term; no output was corrected to enforce the
smooth identity. These are synthetic chart checks only.

### Loaded rest versus an unloaded sample

The original reader rejected every zero drift. The [exact control](LIE-RATE.md)
shows why this was too restrictive: when `q<1` and `W=0`, **any supplied
orthonormal pair** is transverse. Still reject a flat center, where the
axis itself is undetermined. At `r=2`, `W=x e_x/16`, `h=1/4` and the
oblique pair above, predict zero transport and a signed difference
`(4/5)²/16=1/25` at the origin. The flat fixture uses `q=1, W=0` in
the generator; no velocity is passed to the reader.

On tosh the revised reader (SHA-256
`bf66b228c3df04d685a54bdd76dfc259e66073a626afa1cb397c1572cdad78ef`)
passed the same capped check including the new loaded-rest and flat
fixtures. Also checked the JSON command on a `(3,4,5,6)` recording with
`Δct=1/8`, `Δx=1/4`, `q=3/4`, `W=(z−z_center)e_z/16` at node `(1,2,3,2)`.
The ordered `(z,y)` and `(y,z)` contrasts returned `±0.062499999999999986`
against `±1/16`, both with zero transport.
