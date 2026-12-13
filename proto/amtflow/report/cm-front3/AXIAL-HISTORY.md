# Does the frame deform at the rate packing changes?

[CM 169–188](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L188)
starts with axial shortening and lateral expansion. A 45° change of axes
exposes sliding shear. Rolling requires a further premise: offset streams
moving oppositely, with cross derivatives that do not cancel in the curl.
In the [spin argument](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L404-L408)
it is the **velocity gradient** that splits into strain rate and rotation.
Rotating a strain matrix cannot supply that gradient. See [onset](../../sources/wiki/onset.md).

[PP 145–177](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177)
charges motion and shear against ambient capacity. Remaining `q=α_s²`
weights the timelike direction, its reciprocal the spatial projector.
Hence [packing](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L713-L718)
is isotropic at rest, yet [a shear-free boost in unit ambient](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449)
already gives mixed momentum and directional spatial terms. Imposing that
example's `q=γ⁻²` generally would tie load to motion before measuring either.

## Given → derive

Give the [diagnostic](../../shatter/amt_axial_history.py) a full
[AMTGRID1 recording](../../shatter/amt_record.py) and zero-based interior
`t x y z` indices. In one fixed Cartesian chart, decode the center and
eight axial neighbors with [frame_beta](../../shatter/amt_sample.py#L22-L51).
For `P_i=S^0i`, `d=1/q−q`, solve `k²−dk−|P|²=0` for positive `k`;
`W=P/k` is the dimensionless **frame** velocity. At unity q the symmetric
tensor loses its frame. Reject even a flat temporal neighbor. Only the
stencil is sampled; no periodic wrap or whole-file content audit.

Extend the [fixed-chart readout](AXIAL.md) to each node:
`2E=(1/q−1)I+P Wᵀ`. Center differences over `ct,x,y,z` in metres.
With `G_ij=∂j W_i`, report `(G+Gᵀ)/2`, full curl (not half-spin),
`∂₀E`, `W·∇E` using central W, and their sum `along_W_E`, all in m⁻¹.
This last derivative follows the frame in chart coordinates. No material
velocity identification, displacement integration or branch admission.

## Frozen controls → comparison

Isolated 3³ grids at three times, `Δct=1/2`, `Δx=1/4`, offsets from
center, zero skew. Manufacture `P=dW/(1−|W|²)` only in the fixture writer.
Base drift `g e_z`, `g=1/4`. No evolution or observational comparison.

| Fixture | Prediction | Measured |
|---|---|---|
| `q=1/2`, add `px e_x`, `p=±1/16` | Frame `xx−yy` minus along-frame packing `xx−yy` equals p; both packing rates vanish | `±1/16`, same sign as p |
| `q=1/2`, add `(-y,x,0)/8` | Zero symmetric rate and packing rates; curl `e_z/4` | `e_z/4`, other rates zero |
| `1/q=2+ct/4` | Zero frame gradient; local and along-frame transverse rates `1/8` | `1/8`, `1/8` |
| `1/q=2+ct/4+z/2` | Same local rate; transport adds `1/16` | `1/8`, `3/16` |

For the load rows `r=1/q` gives `2Ezz=r−1+(r−1/r)/15`. Nonzero
differences span `r=2±1/8`, so multiply each transverse rate by
`1+(1+1/(4−1/64))/15` for the axial prediction. All matrix and curl
checks passed within `2e−15` absolute. Thus the readouts can differ in
either direction on chart data; which histories occur physically is open.

## Receipt

On tosh in `~/ilk-lanes/cm-axial-history` with the two imported modules:

```sh
nice -n 10 timeout 15s prlimit --as=536870912 --cpu=10 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= ../.venv-ref/bin/python -B amt_axial_history.py check
```

Five controls passed. Rejected unity q at each of nine positions, eight
boundary nodes, nonfinite neighboring skew and unknown magic. For JSON
use `rates FILE T X Y Z` instead of `check`.

### Independent CLI check

Replayed `check` and the JSON CLI on tosh with the same caps and reader
SHA-256 `dec9551cf17c8416c8a767cc4aea6500b5e2a3fab5791918a6208c81def4d8cc`.
For shape `(4,5,6,7)` and node `(2,1,3,4)`, take integer spatial index
offsets `X` from that node, `Δx=1/4`, `Δct=1/8`, `q=1/2`, skew slots
`(1,…,6)/64` and the same momentum fixture rule with

```text
128 W = (16,−8,4) + A X,     A = [ 2  3 −1 ]
                                   [−1  1  2 ]
                                   [ 1 −2 −3 ].
```

The expected symmetric gradient is `(A+Aᵀ)/64`, curl `(-4,−2,−4)/32`,
local packing rate zero. For each neighbor write `N=128 W` and compute
the directional part of packing exactly as `3 NᵢNⱼ/[4(128²−N·N)]`.
Difference each pair and contract with the central `W/(2Δx)`. All CLI
values agreed within `2e−15` absolute; the largest transport difference
was `1.312e−17`. Rewriting just the skew slots as AMTSKEW1 was rejected.
This checks the axis order and signed calculation, not convergence or
the absence of [centered-grid blind modes](../../sources/TENSOR-EDGE.md).
