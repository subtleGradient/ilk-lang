# Compression jet: can the boost change independently of the load?

[Tensor guide](wiki/tensor.md) · [Original jet](TENSOR-FIRST-SLIP.md#minimal-discriminating-control-a-transverse-drift-through-compression) · [Flat continuity test](TENSOR-CONTINUITY.md) · [Covariant one-rate test](TENSOR-COVARIANT-JET.md)

Binyamin [charges translation and shear against the ambient reserve, then builds symmetric strain from the remaining reserve and a rest-frame projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177). In the [shear-free Minkowski example](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435), the longitudinal speed also sets the boost. This makes the mixed symmetric entry cubic at small speed. He [assumes dynamic-density continuity to cancel a term in spatial momentum transport](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478); the [v6.1 momentum theorem](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1592-L1606) likewise takes continuity and conservation separately. Reading the cancellation as a consequence of temporal stress would add a premise. And [torsion depends on a derivative of skew](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798): a skew-free slice need not have a torsion-free first jet.

**Our test.** Given the same common-frame tensor and spatial derivatives, free only the *time tangent* of the symmetric projector relative to the reserve. Derive what covariant stress fixes. Compare the envelope, the differentiated speed identification and, independently, derivatives from adjacent tensor times. No new medium state or applied forcing. This is a first-order algebra check, not a continuation or a prediction of slip.

**Answer.** With no first skew growth, the two independent longitudinal rates do solve the two stress rows uniquely at nonzero drift. Under compression the reserve **and** the squared boost speed both decrease. That contradicts the differentiated identification by sign. The reserve also falls faster than the envelope permits. Freeing the boost alone therefore does not rescue the envelope.

## Hold the spatial jet fixed

Take `x⁰=ct`, dot `=∂₀`, constant `Pc`, `α_g=1` through the jet, and the [linear stress deviation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246) `H=T/Pc=U↑↑−η` with [η raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L666-L677). For `q=α_s²`, `r=1/q`, `D=r−q` and boost `w`, write

```text
S↑↑ = r η + D u⊗u,   u=γ(1,w),   γ²=1/(1−|w|²),   B=D γ².
```

Initially `w=(0,0,g)`, `s=g²`, `q=1−s`, `γ²=r`, `B=b=r²−1`. The only spatial boost derivative is `∂ₓwₓ=p` (`p<0` for compression); `∇q=0`. Equivalently supply the raised entries and transposes

```text
S⁰⁰=b−r,  S⁰ᶻ=bg,  Sˣˣ=Sʸʸ=r,  Sᶻᶻ=r+bs,
∂ₓS⁰ˣ=bp,  ∂ₓSˣᶻ=bgp;   all other values and spatial derivatives zero.
```

Recover `r=Sʸʸ`, `g=S⁰ᶻ/b`, `p=∂ₓS⁰ˣ/b` when `0<|g|<1`. Set `h=−q̇`, `a=ẇ` independently. Then `ṙ=r²h`, `Ḃ=r(1+r²)h+2rgb a_z`. Differentiating `B=b` instead would already impose the disputed tangent. In this chart `h=Ṡʸʸ/r²` and `Ṡ⁰ᶻ=gḂ+b a_z`; the latter's coefficient on `a_z` is `b(1+2rs)`. Use the **symmetric** part of both ordered samples for these comparisons.

## No skew growth: four stress rows

Take `A=∂μA=0`. On [§12's zero symmetric contortion branch](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788) use Levi-Civita `Γ` of **lower** `S`, with its matrix inverse. Contract the whole deviation, differentiating the first index:

```text
J^ν = ∂μH^{μν} + Γ^μ_{μλ} H^{λν} + Γ^ν_{μλ} H^{μλ}.
```

For a short derivation, use a **constant** Lorentz change of basis to `u,eₓ,eᵧ,n` at the event, `n=γ(g,0,0,1)`. Keep derivatives of the varying field, not derivatives of a succession of reset rest matrices. In that basis `S_lower=diag(−q,r,r,r)`, `H=diag(s,t,t,t)` with `t=r−1`. Put

```text
k=γ(1,0,0,g),    β=(γ a_x,γ a_y,r a_z),
V_mi=∂′ₘu′ⁱ=k_m β_i + γ p δ_mx δ_ix.
∂′ₘS′₀₀=k_m h,   ∂′ₘS′ᵢⱼ=r² k_m h δᵢⱼ,   ∂′ₘS′₀ᵢ=−D V_mi.
```

Here `k_m=∂′ₘx⁰`, so even a purely common-time derivative has a rest-space component. Since `det S=−r²`, the trace is `r k_m h`. With `v=Σᵢ V_ii`, the three contributions to `J′` are

| Term | Temporal | Spatial i |
|---|---|---|
| Partial | `k₀h+Dv` | `r²kᵢh+Dk₀βᵢ` |
| Trace | `rs k₀h` | `rt kᵢh` |
| Other connection term | `−r[s k₀h/2−t(Dv+3r²k₀h/2)]` | `−q[s Dk₀βᵢ+(s+t r²)kᵢh/2]` |

Define positive coefficients on this slice:

```text
L=1+rt,    M=1−qs=L/r²,
C=1+rs/2+3r³t/2,    N=r²+rt/2−qs/2.
```

Thus the temporal and z entries of `J′/γ`, together with the two transverse **common-frame** rows, are

```text
F₀ = J⁰−gJᶻ = C h + D L (p+g r a_z)
Fz = Jᶻ−gJ⁰ = g N h + D M r a_z
Jˣ = r D M a_x,    Jʸ = r D M a_y.
```

Specifically `J⁰=r(F₀+gFz)`, `Jᶻ=r(Fz+gF₀)`: neither common row alone selects `h`. As a check, putting `a_z=h/(2g)` returns the [one-rate rows](TENSOR-COVARIANT-JET.md#connection-check) at linear stiffness: coefficients `1+6s+O(s²)` on `h` in `J⁰` and `3+17s/2+O(s²)` in `Jᶻ/g`, with common drive `(2s+5s²+O(s³))p`.

Subtract `g r² Fz` from `F₀`. The determinant of `(J⁰,Jᶻ)` against `(h,a_z)` is `r² D M Z`, where

```text
Z = C−s r² N = L(r²+1)/(2r) > 0.
Z h + D L p = 0,       D L = s(r³+1).
h = −2b p/(r²+1),     a_z = g r N p/Z,     a_x=a_y=0.
```

**Rank.** For `r>1` all four rates are fixed. The [flat partial-divergence minor](TENSOR-FIRST-SLIP.md#minimal-discriminating-control-a-transverse-drift-through-compression) loses rank at `1+q−r=0`; the covariant one does not. At unloaded rest `r=1`, `D=b=0`: only `h=0` survives, all boost directions disappear from the tensor differential, and `p` cannot be read back. At `q=0` the chart itself is undefined. These exact domain statements concern the linear algebraic branch, not its constitutive validity at large load.

## Two independent comparisons

Keep the initial transport velocity and its spatial derivatives as above. With fixed ambient reserve and smooth shear velocities starting at zero, the [squared shear charges](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L156) have zero first derivative. Thus `h` measures the rate of `|dh|²/c²` (longitudinal load), even if that rate differs from `2g a_z`.

* **Envelope:** if `ρdyn c²/Pc` tracks that load, [§5.1 continuity](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478) asks for `h=−sp`. But the stress rate divided by this rate is `2r(r+1)/(r²+1)>2` for `r>1`, tending to two at weak drift. Even after freeing `a_z`, both stress rows and this envelope are inconsistent for `gp≠0`. If density tracks boost speed squared instead, continuity would require `2g a_z=−sp`, also impossible by sign. A different transport flux requires its own spatial jet.
* **Differentiated shear-free identification:** `q=1−|w|²` through first order asks for `h=2g a_z`. But `2g a_z=2s r N p/Z` starts at `2sp`, opposite to `h`. Equal speeds on one slice do not establish equal rates. At `p=0`, nonzero drift, both comparisons pass with zero rates.

## If first skew growth is allowed

Now keep `A=∂ᵢA=0` but leave `Rᵢ=Ȧ⁰ⁱ`, `Wᵢⱼ=Ȧᵢⱼ` unknown. The direct partial term adds `(0,R)` to `J`. In particular `A⁰⁰≡0` does **not** remove the connection response. Under [§12's gradient identification](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1807), `∇A=∂A` here. For a conditional calculation keep `K=Torsion/2` and write `ℓ^μ` for column zero of the derivative lift. Then `K^μ_{μλ}=ℓ^μ Ȧ_{μλ}/2`, while `K^ν_{μλ}H^{μλ}=0` by symmetry. This uses [derivative-first order](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1825) and `Ȧ₀ᵢ=−Rᵢ`. The [lift and completion](TENSOR-AFFINE-DOMAIN.md#choose-a-lift-and-a-completion-separately) are distinct assumptions; the [v6.1 wedge derivative](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4603-L4623) alone does not choose this full calculation.

For the two lifts below the additions are `−g X R_z` to `F₀`, `Y R_z` to `Fz`, and `(1−tℓ⁰/2)Rᵢ+tℓᶻ W_zi/2` to `Jⁱ` for `i=x,y`.

| Lift | `(ℓ⁰,ℓᶻ)` | `X` | `Y` |
|---|---|---|---|
| `η⁻¹` | `(−1,0)` | `1−s/2` | `1+t/2` |
| `S_lower⁻¹` | `(−q−b,−bg)` | `1−qs/2` | `1+rt/2` |

Hence total stress fixes **combinations**, not the skew or symmetric rates separately:

```text
Z h + D L p − g(X+r²Y)R_z = 0,     g N h + D M r a_z + Y R_z = 0.
```

At rest `J⁰=h`, `Jⁱ=Rᵢ`; neither `W` nor the boost rates are selected. At nonzero drift one longitudinal freedom remains. Eliminating the unknown mixed derivative gives

```text
(Y C+s X N)h + Y D L p + g D r (Y L+X M)a_z = 0.
```

Imposing only the load envelope leaves a nonsingular pair for `(a_z,R_z)` but requires a nonzero mixed contribution for `gp≠0`. The necessary boost rate starts at `−p/(4g)`, outside the `O(gp)` transport ordering of the no-growth solution. Imposing only the differentiated identification also leaves a nonsingular pair, now for `(h,R_z)`. Imposing **both** for `gp≠0` requires

```text
P = Y(r³+1−C−D L r/2) − X(s N+D M r/2) = 0.
```

This follows by eliminating `R_z` before substituting `h=−sp`, `a_z=−gp/2`. Since `P→1` at rest, even this enlargement fails for sufficiently weak nonzero drift. Formally there is one positive-`t` zero per lift (respectively `s≈0.23552, 0.23610`): expand `4r⁴P`, `4r⁵P` respectively in ascending `t=r−1`; the signs are `++--------` and `+++---------`, one change each. These are algebraic exceptions only. A different symmetric contortion requires redoing the contractions. If [§13.1's separate weak transverse divergence and cyclic closure](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1862) apply, they force `R=W=0` on this patch, returning the no-growth test. No residual here supplies a skew production rule.

## Exact signed reader check

Use `g=±1/2`, `p=−1/8` in inverse sampling lengths as a rational control, not a weak-load estimate. For positive `g` the no-growth solution has `q̇=−7/100`, `a_z=−549/5200`; the envelope residual `h+sp=31/800`, identification residual `h−2g a_z=913/5200`. The common partial rows are `−5047/70200, −98/1755`; connection terms must cancel both. Reversing drift flips the z signs only. Keeping both extra conditions instead gives **nonzero** common covariant rows `3481/248832, 7033/124416` for positive drift.

Run with Python 3. This check builds the lower derivatives and Christoffels directly in the common chart, without the projected coefficients or a solve for skew.

```python
from fractions import Fraction as Q
I = range(4)
sign = (-1, 1, 1, 1)

def rows(g, p, h, a):
    q = 1-g*g
    r = 1/q
    b = r*r-1
    w, dw = (1, 0, 0, g), (0, 0, 0, a)
    db = r*(1+r*r)*h + 2*r*g*b*a
    def eta(i,j): return sign[i]*(i == j)
    def H(i,j): return (r-1)*eta(i,j) + b*w[i]*w[j]
    def inv(i,j): return q*eta(i,j) - b*w[i]*w[j]
    def d(k,i,j):  # lower S
        if k == 0:
            x = r*r*h*eta(i,j) + db*w[i]*w[j] + b*(dw[i]*w[j]+w[i]*dw[j])
        else:
            x = (k == 1)*b*p*((i == 1)*w[j]+w[i]*(j == 1))
        return sign[i]*sign[j]*x
    def G(n,i,j):
        return sum(inv(n,k)*(d(i,j,k)+d(j,i,k)-d(k,i,j)) for k in I)/2
    partial = [sum(sign[i]*sign[n]*d(i,i,n) for i in I) for n in I]
    total = [partial[n]+sum(G(i,i,j)*H(j,n)+G(n,i,j)*H(i,j)
                            for i in I for j in I) for n in I]
    return partial, total

for e in (-1, 1):
    g, p = Q(e,2), Q(-1,8)
    h, a = Q(7,100), -e*Q(549,5200)
    partial, total = rows(g,p,h,a)
    assert partial == [-Q(5047,70200),0,0,-e*Q(98,1755)]
    assert total == [0]*4 and rows(g,0,0,0)[1] == [0]*4
    assert (h+g*g*p, h-2*g*a) == (Q(31,800), Q(913,5200))
    assert rows(g,p,-g*g*p,-g*p/2)[1] == [Q(3481,248832),0,0,e*Q(7033,124416)]
```
