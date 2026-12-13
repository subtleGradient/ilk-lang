# What survives when two transverse waves cross?

**Binyamin's argument.** In [defect-free weak vacuum](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
raised divergence couples transverse slip to rotation; lower cyclic
closure supplies the induction step that yields wave propagation. The
[linear double curl](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
keeps the strain slots ordered before averaging. Superposition at that
order does not remove products from [the covariant skew gradient that
supplies torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798)
or from [Riemann](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1835).
In particular cyclic closure is not zero torsion, and a scalar action
does not choose the two free indices of a nonlinear continuation.

**Our conditional result.** For the [single-wave continuation](TENSOR-CURVATURE-QUADRATIC.md)
(`e4cb6d3`), parallel waves with overlapping nonzero slopes produce a
spatial trace-free residual no scalar deficit or second skew can cancel.
Orthogonal waves give zero rank-two correction, even though full curvature
can survive. Neither result is a restriction from the linear wave law alone.

## Given samples and test assumptions

In one chart `t=x⁰=ct_physical`, `η=diag(−1,1,1,1)`, take smooth
fixed-scale lower samples about unloaded rest through two derivatives:

```text
S = η + ε² D(t,x,y,z) I₄ + o(ε²),       A = ε F + ε² W + o(ε²)
s=t−x, r=t+x, k=ds, l=dr, m=a dy+b dz
P=k∧dy, Q=l∧m, F=f(s)P+g(r)Q, p=f′(s)g′(r).
```

The [regular small-frame expansion](TENSOR-SECOND-VARIATION.md#from-sampled-lower-tensors-to-the-first-pressure-term)
uses [squared loads and the rest projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L184).
Read D from S, not from F. For fixed `α>0` the [slip charge](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L187-L203)
requires `D ≥ ((f+ag)²+b²g²)/α³`. W is arbitrary skew. Derive the
quadratic coefficient first; the jet, conservation test and observations
are comparisons only.

Assume `∇S=0`, full Γ in `T_rij=∇r A_ij` after lowering the derivative
lift with S, derivative slot first in `Γ^a_ij`. Continue the
[linear bridge](TENSOR-CURVATURE-BRIDGE.md) as `−Eᵀ/2` with
`Ric_bj=R^i_{b i j}`, `E=Ric−S tr_S(Ric)/2`. Test its vanishing
through quadratic order. These are our choices. Subtract the linear
response to `D I₄+W` throughout the cross calculation. Indices below
use η; letters a,b in index positions are indices, not polarizations.

## Derive the cross term before tracing

Each null covector is perpendicular to both polarizations, so `dF=0`
and `∂^i F_ij=0`. Raise the first slot of a two-form for matrix
products and lower it again for displayed two-forms. Metric contortion
and closure give `G_i=Γ⁽¹⁾_i=∂i F`. The two minus signs from the
connection on the lower skew slots give `G_i F−F G_i` since G is
η-skew. Thus with `C=[P,Q]` and `w=f′g k−fg′ l`,

```text
C = −a k∧l + 2b dy∧dz                    (k·l=−2)
T⁽²⁾_rij |cross = w_r C_ij
2K_aib |cross = w_a C_ib + w_b C_ai + w_i C_ab
R_abij |cross = ∂i K_ajb − ∂j K_aib + p (k∧l)_ij C_ab.
```

The third row cycles torsion using `K_aib=−K_bia`; the last term is
`[G_i,G_j]` in [PP's order](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1825).
Both factors of the implicit response must be differentiated:

```text
∂i w_a = f″g k_i k_a − fg″ l_i l_a + p(l_i k_a − k_i l_a)
dw = −2p k∧l,                 ∂^i w_i = 0.
```

* **Parallel part.** For `C=−a k∧l`, `w∧C=0`, hence `K_aib=w_i C_ab`.
  The derivative contributes `−2p` and the product `+p` multiplying
  `(k∧l)_ij C_ab`. Thus `R_abij=a p (k∧l)_ab (k∧l)_ij`.
  Since `(k∧l)₀₁=2`, `R⁰₁₀₁=R¹₀₀₁=−4ap`. Lower Ricci is
  `4ap diag(1,−1,0,0)` with trace `−8ap`.
* **Orthogonal part.** For `C=2b dy∧dz` and longitudinal derivative
  slot i, `K_aib=w_i C_ab/2`. Its curl on two longitudinal slots
  cancels the product exactly. Two transverse derivatives give zero.
  For longitudinal A,I and transverse B,J the remaining entries are
  `R_ABIJ=(∂I w_A) C_JB/2` and pair sign reversals. Tracing A,I
  gives zero by `div w=0`; tracing B,J gives zero by antisymmetry.
  Mixed traces vanish by block orthogonality. For example at
  `f=g=1, f′=g′=2, f″=g″=3`, `R_tzxy=b(−3+4+4−3)=2b`.

The calculation is linear in C after the self terms vanish. For any m
the entire rank-two correction is symmetric:

```text
N = −E_crossᵀ/2 = diag(0,0,−2ap,−2ap)
N_spatial,TF = (2ap/3) diag(2,−1,−1).
```

At the [parallel jet](../report/cm-front3/CURVATURE-JET.md#indexed-calculation-and-results) (`b8cea14`,
`a=1,b=0`, same slopes), the two raised R entries are `−16` plus
last-pair reversals only; `N_yy=N_zz=−8`. Omitting the product gives
`−16` in each transverse slot; omitting `G·∂F` instead leaves `+8`
since the pure second derivatives drop out of `dw`. These match the
[indexed controls](../shatter/amt_curvature_jet_check.py#L87-L127).

## Can any D and W cancel it?

The [second-variation projection](TENSOR-SECOND-VARIATION.md#symmetric-projection-of-the-printed-operator)
gives raised `2B⁰⁰=ΔD`, `2B⁰ⁱ=−∂t∂i D`, `2Bⁱʲ=δij ∂t²D` for
`B=Inc(D I₄)` and purely skew `Inc(W)`. Therefore:

* Wherever `ap≠0`, even one point rules out cancellation: xx needs
  `D_tt=0`, yy needs `D_tt=4ap`. No assumption on travel or transverse
  variation of D enters.
* On a connected spatial patch times an interval with `ap=0` throughout
  (including orthogonal polarization), cancellation requires and suffices
  for this curvature test that `D=H(x,y,z)+λt` with `ΔH=0` and constant
  slope λ, and `Inc(W)=0`. Indeed mixed derivatives force spatially
  constant `D_t`; xx fixes its time derivative. `W=0` works. A constant
  D can cover bounded slip locally; zero spatial boundary data or decay
  in all directions on regular whole slices forces D zero, incompatible
  with nonzero slip. This is not a construction of the other loads.

Independently, [stress conservation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435)
in the [mixed-order test](TENSOR-MIXED-ORDER.md#connection-and-residual)
has `G^i_il=0`, `I=F_ij F^ij=−8afg`, `□I=32ap` since
`□(fg)=−4p`. Taking another divergence eliminates W. For
`h=0` or `2C₁/Pc` in the [stress branches](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246)
the necessary scalar condition is

```text
(∂t²+Δ)D + 4h(−∂t²+Δ)D + (8+32h)ap = 0.
```

At `a=1` this reproduces the [corrected crossing coefficient](../report/cm-front3/QUADRATIC.md#calculation)
(`8e07f74`), twice the frozen target. Curvature already requires
`D_tt=ΔD=0`; the scalar then agrees for `ap=0`. Even if `1+4h=0`
removes the scalar source, it cannot remove the trace-free obstruction.
For orthogonal waves constant D and zero W also pass the mixed vector
test (`I=0`); generic harmonic-plus-affine D need not with zero W.
The scalar comparison alone neither enforces curvature nor solves all
four conservation equations.
