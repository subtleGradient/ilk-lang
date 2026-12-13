# Exact curvature jets

[PP §4](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
maps ordered strain to linear curvature before averaging. In
[§12](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798)
invertible symmetric strain supplies Levi-Civita and the covariant gradient
of skew distortion supplies torsion. The half-torsion split fixes only
the antisymmetric lower pair; taking it for all contortion assumes away
the symmetric part. [Riemann](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1835)
uses derivative slot first and two ordered products. In defect-free weak
vacuum [raised divergence and lower closure](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
yield transverse waves. That does not extend the linear double dual to
second amplitude order. See the [tensor guide](../../sources/wiki/tensor.md).

## Frozen before calculation

Local polynomial controls only, `x⁰=ct=t` in units `c=1`, η = diag(−1,1,1,1).
Given lower `U=η+εu` at the origin through two derivatives, derive Γ,
Riemann, `Ric_ij=R^r_{i r j}`, and unsymmetrized trace reversal E.
Compare `−Eᵀ/2` with lower Inc from the [linear bridge](../../sources/TENSOR-CURVATURE-BRIDGE.md)
(ec493dc); test metric compatibility and separately `K=T/2`.
Use the full connection on both skew slots and symmetric inverse lift.

* Linear: unit Hessian in each ordered tensor slot × each unordered
  derivative pair, value and slope zero. Also closed `u₁₂=−u₂₁=x²/2`.
  Try omitting the transpose.
* Quadratic: skew only, `u=f(q·x) q∧dy`, `(f,f′,f″)=(1,2,3)`,
  `q=dt−dx`. Controls: replace q by dx; superpose the original and
  `q=dt+dx` with identical profile; try omitting each derivative product
  rule term or the connection products. Record full Riemann support
  and trace-reversed correction. No ε² input, so its linear contribution
  is zero. No quadratic target or observations supplied.

## Indexed calculation and results

The prefix above was frozen as Git blob `84e4d625061fe180640a40fd980fac90f15f2db6`.
Run the [checker](../../shatter/amt_curvature_jet_check.py) with Python 3
and assertions enabled (tested on cake, `cm-curvature`, nice +10, 30 CPU
seconds limit). All arithmetic is integer or rational.

The checker splits each differentiated sample by transpose and builds
the linear connection from Christoffel plus lowered contortion. For the
metric case it cycles the torsion indices to solve `K_rij = −K_jir`;
it checks both metricity and torsion by substitution. It forms all 256
ordered curvature components before contracting. Independently it sums
signed permutation pairs in [the printed double dual](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L374-L377)
and lowers both free indices with η.

**Linear:** `L = −Eᵀ/2` on 160/160 metric basis jets, hence on the
entire commuting Hessian space by linearity. Omitting transpose failed
72; half contortion failed 84. For the closed `x²/2` control L and
metric R vanish; half gives only `E₁₂=−1/2`, hence bridge `21:1/4`.

**Quadratic:** subscripts in parentheses denote coefficients, not
factorial-weighted derivatives. With S fixed, write `G=Γ_(1)`, `A=εu`.
Expanding the [covariant gradient](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1798)
with full Γ gives

```text
T_(2)rij = −Σk (G^k_ri u_kj + G^k_rj u_ik).
```

There is no Γ_(2) on the right since the background skew vanishes.
Differentiate both factors in each summand, apply the same linear
contortion solve to each derivative, then antisymmetrize the derivatives
of Γ_(2) and add both [ordered G products](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1825).
The reported correction B is `−E_(2)ᵀ/2`, with trace taken using η.

| Input | Metric B | Half B |
|---|---|---|
| `dt−dx` | 0 | 0 |
| `dx` | 0 | diag(−11,−3,3,11)/16 |
| Both null directions | diag(0,0,−8,−8) | diag(−1/2,7/2,0,4) |

**Single null jet:** all 256 quadratic Riemann entries vanish in both
completions. Metric linear R also vanishes. Half linear R has 16 entries
of magnitude 3/2 despite zero Ricci. A traced null check alone would
miss the difference.

**Omission controls:** for both null directions together the metric
`R_(2)^0_101 = R_(2)^1_001 = −16` plus last-pair reversals only.
Omitting `G·∂u` changes both transverse B entries to +8; omitting GG
changes them to −16. Dropping `∂G·u` leaves metric B unchanged across
the frozen fixtures. For half on `dx` that omission gives
diag(−1/2,0,0,1/2). To exercise it also under metric completion, **after**
the frozen run I added constant `dx∧dz` to the spatial skew jet.
Then only `B₂₃=3/4`, `B₃₂=−3/4` survive; dropping `∂G·u` zeros both.
The checker prints every nonzero R entry in `ρσμν` order for these
quadratic fixtures and verifies that each omission is detectable.

These are local coefficients of a chosen continuation. The null zero
neither selects that continuation nor implies zero correction for
superposed waves or vanishing curvature of a loaded medium.

## Independent counterpropagating basis

[PP’s weak-vacuum argument](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
combines raised divergence with lower cyclic closure to propagate
transverse strain. Adding solutions of these linear equations need not
add their curvatures. [Inc](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
retains ordered slots but only at linear order. For this extension I
keep the metric completion of the [covariant gradient](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798)
and derive the mixed coefficient from [ordered Riemann](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1835),
including both implicit derivative terms and GG. This is our contraction,
not a quadratic equation attributed to PP.

**Freeze before comparison.** Checker blob `5c12764809fa9e752932413b6d7c4b2916103215`
used the six unit jets per direction in order `y0,y1,y2,z0,z1,z2`
(polarization and derivative order). With `s=t−x`, `w=t+x`, the lower
input is `ds∧(f_y(s)dy+f_z(s)dz) + dw∧(g_y(w)dy+g_z(w)dz)`.
For every distinct pair the checker subtracts the two single responses
from the sum's response, **without dividing by two**. All 12 squares
and 30 same-direction mixed R coefficients vanish. The other 36 give:

| Output | Nonzero columns | Image rank by rational elimination |
|---|---:|---:|
| Riemann | 8 | 4 |
| B | 2 | 1 |
| symmetric B | 2 | 1 |
| spatial symmetric trace-free B | 2 | 1 |

Only `y1,y1` and `z1,z1` survive contraction. Each has `R^0_101 =
R^1_001 = −4` and last-pair reversals only. Orthogonal polarizations
give nonzero R for derivative orders `(0,2),(1,1),(2,0)` in either
polarization order, with opposite signs on exchanging y and z. All
six have zero B. Thus there are four independent R contributions:
the slope dot product and the three transverse determinants of those
derivative pairs. A zero trace reversal does not imply flatness.

By quadraticity these coefficients exhaust arbitrary profiles through
second derivatives. Put `D=f′_y g′_y + f′_z g′_z`. Equivalently for
constant transverse polarizations p and q and scalar profiles f and g,
`D=(p·q)f′g′`. In `(t,x,y,z)` order the **full** result is

```text
B = sym B = diag(0,0,−2D,−2D)
spatial trace = −4D
spatial STF = diag(4D/3,−2D/3,−2D/3).
```

The scalar bilinear form D has matrix rank two on six-by-six jet
coordinates, distinct from the one-dimensional tensor output span.
For the original matched pair `D=4`, the spatial STF is
`diag(16/3,−8/3,−8/3)`. This calculation supplies no symmetric
second-order input or evolution law.

**Comparison after freezing the result** (report blob `8634af1ce9f5038e217cf6d414e3ac4323879fbe`):
with `f=(2,−3,5,7,4,−1)` and `g=(−2,6,3,1,2,−5)` in the same jet order,
direct evaluation agreed with the bilinear reconstruction on all 256
entries. `D=−10`, `B=diag(0,0,20,20)` and spatial STF is
`diag(−40/3,20/3,20/3)`. The cake rerun passed the rank, basis,
original null and pair Riemann, bridge and metric omission assertions.
