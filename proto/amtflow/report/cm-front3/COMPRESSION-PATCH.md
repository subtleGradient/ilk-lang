# Does the envelope add an independent compression constraint?

[PP §1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L107)
uses a spatial exact form for longitudinal motion. Its spatial gradient
is symmetric, but that says nothing about its time derivative. In the
shear-free Minkowski baseline the [pressure ledger and projector](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177)
give `q=1−s`, `s=|W|²`, for `W=dh/c`. The [boost](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449)
turns the comoving diagonals into a tensor carrying momentum. Use its
[linear stress deviation](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L235)
but the **full** invertible lower S for [Levi-Civita](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788).
Vanishing skew does not remove that connection. PP takes partial
divergence under a further weak-field approximation, then
[assumes envelope continuity](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478)
to cancel a term in expanded momentum. Identifying this premise with
the exact time row would assume the answer. See the [tensor guide](../../sources/wiki/tensor.md).

## Frozen predictions before indexed comparison

Our test combines that separate premise with untruncated boosted entries,
not a claim that PP imposes this combination at all loads. Prescribe a
local potential jet, frame boost `F=W`, zero skew, `x⁰=ct`, η signature
`−+++`. No additional stress or independently varied pressure. Derive
the stress and its first derivatives, then compare scalar operators.
Rows in order: time divergence `D⁰`, **unnormalized** `WᵢDⁱ`, envelope
`∂₀s+div(sW)`. Here D acts on `T=η⁻¹(S−η)η⁻¹` in units of Pc.
Columns: `X=∂₀s`, `Y=W·∇s`, `Z=div W`. No factor of two removed from
momentum. Use `b=q⁻²−1`, `h=s²−s+1`. Last row always `(1,1,s)`.

For partial divergence the raised entries are `T⁰⁰=b−a`, `T⁰ⁱ=bWᵢ`,
`Tⁱʲ=aδᵢⱼ+bWᵢWⱼ`, `a=q⁻¹−1`. Product differentiation gives

```text
P₀ = ((1+s)/q³, 2/q³, b)
P₁ = (s(s²−3s+6)/(2q³), (s³−3s²+4s+2)/(2q³), sb)
det P = −s(s²−4s+2)/(2q⁴).
```

For LC rotate to `W=(g,0,0)` at the point, `g≠0`. Scalar contractions
are invariant under transverse rotations and reflections; only axial
time slope, axial Hessian and transverse trace can enter linearly.
Use `∂₀W₁=X/(2g)`, `∂₁W₁=Y/(2s)`, `∂₂W₂=Z−Y/(2s)`, others zero.
Since `det S=−q⁻²`, add to the partial divergence

```text
T^μν ∂μs/q + (S⁻¹)^νd T^ab (∂a S_bd − ∂d S_ab/2).
```

Specifically let L be the g derivative of the lower time/axis block,
v the first two slopes above, H the raised stress block. The parenthesis
contracted with stress gives `LHv + ab(Z−v₁)(−1,g)ᵀ −
v[tr(HL)/2 + a(d/dg)(1/q)]` on those two slots. Multiply by the inverse
block, add the trace connection term, then project. Symbolic factoring
on cake gives

```text
C₀ = ((1+q²)(s⁵−4s⁴+5s³−s²+2s+1)/(2q⁵), 2h/q⁵, bh/q²)
C₁ = (sh(s⁴−5s³+9s²−7s+6)/(2q⁵), (1−2s²+4s³−s⁴)/q⁵, sbh/q²)
det C = −s[2+s(1−q³)][1−3s−sq³]/(2q⁶).
```

Predict negative determinants for `W=(1,−2,2)/24`, `(−2,1,−2)/96`
and signed axial `g=±1/8,±1/32`. Test all three time and six symmetric
spatial basis jets, including both entries of each off-diagonal.
For pure axial derivatives the `(X,Y,Z)` columns are `(2g,0,0)` and
`(0,2s,1)`; divide the second output by g only for this nonzero-g
comparison to unprojected momentum. At rest predict rank zero on the
original derivatives for all four divergence rows plus envelope.

Nonzero is conditional: extending the formulas formally to `0<s<1`,
P loses rank at `2−√2`; C at the unique zero of `1−3s−sq³` (derivative
`−3−q³+3sq²<0`). Include rational bracket endpoints `s=1/4,1/3`
for C and `s=1/2,2/3` for P. These are algebraic controls only.

## Indexed comparison and receipt

Frozen prefix blob `07cf9e3974297b5ef178bcbd06d1567f4e7ddc96`;
[checker](../../shatter/amt_compression_patch_check.py) blob
`4a4d534f7e9490f6c77058df6a22f373f481348f`. On cake, isolated
`~/ilk-lanes/cm-patch`, SymPy 1.14.0, `ulimit -t 40`, `nice -n 10 python3 -`
with the checker on stdin: **PASS, 11 points × 9 independent derivatives,
both divergences**, exact rational arithmetic.

The checker differentiates the full lower projector with respect to all
three W components before substitution, inverts the four-by-four S,
and sums `∂μT^μν + Γ^μ_μλ T^λν + Γ^ν_μλ T^μλ` with all 64 Christoffels.
It computes the envelope by the product rule on the original derivatives.
For each nonzero W it selects three independent **input** columns of
the coordinate map, recovers the projected matrix, and verifies its
action on all nine columns before comparing to the predictions.

| s (both signs and matched nonaxial point) | det P | det C |
|---|---:|---:|
| 1/64 | −253984/15752961 | −176120634997291/10926773975384064 |
| 1/1024 | −1071645184/1095222947841 | −802805752979842383127211/820469446800303380993409024 |

For axial `(∂₀g,∂₁g)` the envelope is `(2g,3s)`. The time and
**unprojected** first momentum rows alone give these two-by-two minors:

| g | partial | LC |
|---|---:|---:|
| ±1/8 | 999935/15752961 | 1075545711185345/16390160963076096 |
| ±1/32 | 4282392575/1095222947841 | 4821577629086380966534145/1230704170200455071490113536 |

Thus the axial restriction already exhausts its two derivatives without
the envelope. It cannot establish independence on general potential
jets. There the transverse trace supplies a third scalar coordinate.
All ten nonzero points gave rank 5 on the original nine columns
(four divergence rows and envelope), rank 3 after projection. **At
rest both original five-by-nine maps are identically zero**; the
coordinate map has rank 1 because Z survives. No division by s or
continuation of the reduced system through rest is justified.

The formal LC bracket determinants are `−2257/10368, 181/432`;
the partial bracket gives `−1, 6`. Thus neither determinant is
everywhere nonzero on the algebraic domain. The leading two-row,
two-column minors are `(1+q²)/(2q⁴)` for P and
`(q³+2s)[2+s(1−q³)]/(2q⁶)` for C, both positive, so the respective
exceptional ranks are 2. This extrapolation does not test the
[near-boundary stress extension](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L230-L235).

Where the selected determinant is nonzero, imposing all three zero
rows forces `X=Y=Z=0`. This is a conditional local constraint, not a
prescription for compression or an inferred acceleration at rest.
