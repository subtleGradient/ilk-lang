# Independent audit of the AT280 solenoidal front

## Freeze

Review [AT280](AMT-CONE-SOLENOIDAL.md), working blob
`61776997ce36c09bcc6f8aabb222203c28a92d3f`, against the
[flat current conventions](AMT-CONE-NULL-BIRTH.md) and
[parcel projection](AMT-CONE-PARCEL.md). Exact identities only,
for every stated P and b on a sufficiently small strip with R
bounded above and away from zero. No numerical tolerances or run.

* Reconstruct both first-index residuals from the tetrad. Require
  exact cancellation and detect transposed skew and a wrong exponent.
* Check the first failed tensor derivative and distributional flux
  of both currents. Test both ray limits independently of axis speed.
* Recover the signed slip, projected divergence, potential and budget.
  Distinguish spacetime divergence and check what boundary conditions
  the lift can support. Identify the incoming data and limits on
  [relativistic admission](../../.tasks/task-shatter-relativity.md).

## Verdict · passes as a local flat balance and rest-sheet lift

The null edge, signed balances and projected split all check out.
The slip is a nonzero harmonic field fixed by the construction.
It cannot decay transversely in this planar extension. The example
also fails a source-free **baseline** wave equation for the skew.

### Signed residuals

Keep λ positive and arbitrary through differentiation. Set
`a=√(λs/R)`, `e=1−q`, `p=e/q`, `d=e+p=λz/q`. With `η^sr=−2`,
`u=(a,1/a)` and `N=(−a,1/a)`, the symmetric deviation
`d u⊗u+p η⁻¹` gives `(A,B,C)=(a²d,2e−d,d/a²)` and transverse
pressure p. The [raised skew](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
has sr entry `2αV=K` since `(u∧N)^sr=2`.

Write `D=z∂z`, so `2De=d` and `DK=(1+λ)d/(2Pλ)`.
Differentiating the explicit factors as well as z, with `∂r=−∂R`,
gives the two columns

    (R/λ) ∂μJ^μs = d + P D(2e−K),
        s ∂μJ^μr = −d/λ + P D(2e+K).

Both equal `d[(2P+1)λ−1]/(2λ)`. Thus changing λ in the ansatz
breaks both on load. At the required λ, transposing J instead
gives scaled residuals `+(1+λ)d/λ` and `−(1+λ)d/λ`, respectively.
The two transverse columns vanish by translation invariance.

### Edge and parcel flux

All coefficient functions are smooth up to the loaded boundary
on the stated R strip. The lowest power is in
`C=b R^(1−Pλ) s^(P−1)/q`; A has two more powers, p and K one
more, and `B=−e²/q`. In the lower tensor the ss deviation is C/4.
Its right derivative of order `P−1` at zero is
`(P−1)! b R^(1−Pλ)/4`, versus zero on the left. Hence exactly
`C^(P−2)` matching, with no single smooth member. The normal row
`J^sν` has zero trace from both sides, excluding a delta source.

For `j=√(λz) u`, an independent stream function is

    F = 2√b/(P+1) s^((P+1)/2) R^((1−Pλ)/2).

Indeed `j^r=∂s F`, `j^s=−∂r F` since `1−Pλ=λ(P+1)`.
Extend F by zero: the first derivatives have zero trace and mixed
distributional derivatives commute. There is no vacuum sink. Yet
`j^r>0` enters from the large-R face of a truncated strip. Also
`w=(1−a²)/(1+a²)→1` while `e→0`, so the finite charged-drift
hypothesis of [AT279](AMT-CONE-PARCEL.md) fails.

### Reciprocal cone

In the baseline tetrad the symmetric metric has diagonal
`(−q,1/q,1/q,1/q)`. Future axial null vectors `u±qN` have slopes

    m₊ = a² λz/(1+q)²,          m₋ = a² (1+q)²/(λz).

These scale as `s^(P+1)` and `s^(1−P)` respectively. Thus
`dx/dt=(1−m)/(1+m)` tends to +1 and −1 despite the singular boost.
Every rest direction has baseline speed q, so the whole metric
cone is contained in the baseline cone. The normal ds has inverse
metric norm `−A<0` on load and zero at the edge. This checks
geometry only; no principal symbol follows.

### What the rest split supplies

`N(z)=0`, and the two constant transverse directions also annihilate
z. On these orthogonal sheets choose `ξ=−2√(λsR)/(1+λ)`.
Then `Nξ=1` and the induced longitudinal line element is `dξ²`.
For either fixed sign of L, the intrinsic gradients of `Lξ` and
`Vξ` are `LN` and `VN`. Both are constant in sheet Cartesian
coordinates. In particular the latter has zero divergence and curl,
whereas its spacetime divergence is

    ∂μ(V N^μ) = V ∂μN^μ = −V(1+λ)/(2√(λsR)) ≠ 0.

The acceleration term in the projected divergence removes precisely
this contribution. The axis is hypersurface orthogonal and constant
Clebsch fields give zero rotational velocity and wedge.

At the selected λ, `V=(P+1)e/(Pα)`. The [load ledger](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
with zero background therefore admits `L²=e−V²/α>0` whenever
`0<e<α³P²/(P+1)²`, uniformly achievable near the edge for fixed
positive α. This proves local realization, not uniqueness from the
total field: a boundary prescription excluding the harmonic slip
would remove this witness. Neither velocity component accounts for
the near-light axis drift.

Finally `∂s∂r K=P²λ D²K/(sR)>0` since `DK` is a positive multiple
of the strictly increasing d. Thus `□η K=−4∂s∂r K` is nonzero
even away from the join. This excludes the extra homogeneous flat
wave condition if imposed on this skew slot. No conclusion about
full connection dynamics, compact birth or admission follows.
