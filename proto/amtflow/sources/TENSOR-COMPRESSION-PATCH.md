# Can a smooth shear-free patch compress?

[Tensor guide](wiki/tensor.md) · [Continuity on the drift jet](TENSOR-CONTINUITY.md) · [Transport identification](TENSOR-TRANSPORT.md) · [Independent rate test](TENSOR-RATE-SPLIT.md)

Binyamin's [longitudinal velocity is a spatial gradient](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L107). Zero curl permits compression. He [charges squared speeds against the ambient reserve and uses a timelike axis to assemble the symmetric tensor](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L177). In the [shear-free Minkowski example](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449), the longitudinal speed also sets the boost. The [linear stress deviation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L235) then carries cubic momentum and quartic convective flux at weak load. He [assumes dynamic-density continuity to cancel a product-rule term in spatial momentum](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478). Identifying that assumption with temporal stress, or deleting its time derivative because he says “steady-state,” would change the test.

**Our result.** If the displayed envelope equation and all stress rows hold exactly throughout this smooth common-velocity patch, the velocity is locally constant. This holds for both the flat partial and Levi-Civita (LC) tests below. Stress alone leaves a compressive direction in the first derivatives. An admissible first derivative at one event does not exhibit a solution on a neighborhood.

## Given patch and signed rows

Given common-chart tensor samples and their spacetime neighbors, derive the symmetric part, skew, reserve, rest axis and derivatives where recoverable. Test the stress rows first; compare the envelope separately. No observed compression, independent velocity, potential history or applied drive supplies an update.

Use `x⁰=ct`, dot `=∂₀`, constant `Pc`, `α_g=1`, zero shear velocities and `A=0` on an **open spacetime patch**. Take the [common-field identification](TENSOR-TRANSPORT.md#what-follows-on-the-initial-slice) through derivatives: `W=∇φ` is both the boost and the longitudinal velocity in units of `c`, `F=W` transports the envelope, and `∇` here is Euclidean spatial differentiation. This is stronger than equality of instantaneous norms. Write

```text
s=|W|²,   q=α_s²=1−s>0,   r=1/q=γ²,   b=r²−1,   D=r−q,
u=γ(1,W),   S↑↑=r η+D u⊗u,   Π=T/Pc=S↑↑−η,
Π⁰⁰=E=b−r+1,   Π⁰ⁱ=Πⁱ⁰=b Wᵢ,   Πⁱʲ=(r−1)δᵢⱼ+b Wᵢ Wⱼ.
```

Use [η raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L666-L677). The mixed-index symmetric tensor has eigenvalues `q` on the timelike line and `r` on its complement. For `0<s<1`, read `Wᵢ=Π⁰ⁱ/b` in the common chart. Define

```text
X=ṡ,    Y=W·∇s,    θ=div W,    Z=X+Y,
J^ν=divergence of Π on its first index,    T₀=J⁰,    P=W·J_space.
```

The [envelope premise](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478) with `ρdyn c²/Pc=s` gives the comparison row `H=X+Y+sθ`. Use this same coordinate equation also for the LC comparison; it is an added test there, not a proposed covariant mass law.

## Flat partial divergence first

Test the [weak flat reduction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L430) as an equation with the **unexpanded** entries above. With primes `d/ds`, `b′=2r³`, `E′=b′−r²`, and `a=Ẇ+(W·∇)W`,

```text
T₀ = E′ X + b′ Y + b θ,
J_space = b a + r² ∇s + W (b′ Z+b θ),
P  = (b/2+s b′) X + (r²+b/2+s b′) Y + s b θ,
H  = X + Y + s θ.
```

Here `W·a=Z/2` without a curl assumption. In particular the pressure gradient contributes `+r² Y`. Setting `Y=0` first could erase the very derivative that permits a compressive stress jet.

Subtracting rows gives `T₀−P=(1+b/2)Z+Dθ` and `P−sT₀=(s r²+b/2)X+(r²+b/2)Y`. Thus in row order `(T₀,P,H)` and column order `(X,Y,θ)`,

```text
det_flat = r² [s(1+b/2)−D] = s r² (r²−2r−1)/2.
```

It starts at `−s`. Near small nonzero drift the three equations require `X=Y=θ=0`, with no imposed stationarity or spatial uniformity.

## Levi-Civita comparison

Since `A` vanishes on the patch, [its covariant gradient vanishes](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1798). On the [zero symmetric contortion branch](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788), take LC of **lower** `S`, using its matrix inverse. Do not use the stationary acceleration approximation. Add `Γ^μ_{μλ} Π^{λν}+Γ^ν_{μλ} Π^{μλ}` to partial divergence, contracting the whole deviation.

For the derivation, rotate the spatial axes at the event so `W=g e_z`, `g=√s>0`. Use a constant Lorentz change to the instantaneous rest basis with z axis `n=γ(g,0,0,1)`. A star denotes components there. With `t=r−1`, `S*_{lower}=diag(−q,r,r,r)`, `Π*=diag(s,t,t,t)`. Put `k_m=∂*ₘs`, `V_mi=∂*ₘu*ⁱ`, `v=ΣᵢV_ii`. Differentiating the fields in this fixed basis gives

```text
∂*ₘS*₀₀=k_m,   ∂*ₘS*ᵢⱼ=r² k_m δᵢⱼ,   ∂*ₘS*₀ᵢ=−D V_mi.
```

The LC trace is `r k_m` from `det S=−r²`. The other connection contraction has entries `−r[s k₀/2−t(Dv+3r²k₀/2)]` and `−q[s D V_0i+(s+t r²)kᵢ/2]`. Adding partial and trace terms gives

```text
J*⁰=C k₀+D L v,       J*ⁱ=N kᵢ+D M V_0i,
C=1+rs/2+3r³t/2,      N=r²+rt/2−qs/2,
L=1+rt,               M=1−qs=L/r².
```

These are the [independent-rate contractions](TENSOR-RATE-SPLIT.md#no-skew-growth-four-stress-rows) with general derivatives. Here `k₀=γ Z`, `k_z=γ(sX+Y)/g`, `v=∂μu^μ=γ(θ+rZ/2)` and `V_0z=γ r Z/(2g)` by differentiating the boost. Transversely `V_0⊥=r a⊥`, `k⊥=(∇s)⊥`. Thus both cases have the same signed system, using `C=L=M=1, N=r²` for flat:

```text
B=C+b L/2,     G=D L,     U=s N+b M/2,     V=N+b M/2,
R=T₀−P   = B X+B Y+G θ,
K=P−sT₀  = U X+V Y,
H        =   X+  Y+s θ,
T₀=r(R+K),    P=r(sR+K),    J⊥=N(∇s)⊥+b M a⊥.
```

Indeed `J*⁰=γR`, `g J*ᶻ=γK`. The row change has determinant `q`; `V−U=qN`. Consequently

```text
det(T₀,P,H) = N(s B−G),
det_LC = s N (2r⁴−3r³+r−1) = s N (−1+3t²+5t³+2t⁴).
```

Again the determinant starts at `−s`. The difference between a vanishing connection and a vanishing torsion affects the coefficients even with exactly zero skew.

## What does the envelope add?

For `0<s<1`, `B,G,N,U,V` are positive. The two projected stress equations have rank two and allow

```text
Z=−G θ/B,     X=V Z/(qN),     Y=−U Z/(qN),     H=(s−G/B)θ.
```

Thus compression `θ<0` requires `X>0` and `Y<0` under stress alone. In particular a spatially constant speed to first order cannot carry it, as in the [original jet](TENSOR-CONTINUITY.md#a-pointwise-test-independent-of-the-steady-assumption). These data can satisfy all stress rows at an event: take `W=g e_z`, `Ẇ_z=X/(2g)`, `∂zW_z=Y/(2s)`, `∂xW_x=θ−∂zW_z`, other derivatives zero. The spatial derivative is symmetric and the transverse rows vanish. The envelope alone would constrain only `Z=−sθ`.

**Exact check.** At `W=e_z/2`, take unit inverse length for rates. To reconstruct each column independently use `Ẇ_z=X`, `∂zW_z=2Y`, `∂xW_x=θ−2Y`, varying `(X,Y,θ)` over the three unit vectors. Differentiate `Π` in the common chart, then add both LC terms for the second matrix. The signed rows should be

```text
flat:  [ 80/27     128/27    7/9  ]     LC:  [ 38425/7776  1664/243  91/81  ]
       [ 85/54     181/54    7/36 ]          [ 15769/7776   956/243  91/324 ]
       [  1          1       1/4  ]          [     1           1      1/4   ]
det:   −34/81                                −2257/10368
```

The flat input `(273/400,−21/80,−1)` gives `(0,0,17/100)`. This is a signed algebra control, not evidence for a finite-load constitutive choice.

**Rank exceptions.** The flat determinant also vanishes at `r=1+√2`; LC has one positive `t` root (`s≈0.299001`) by strict increase of its bracket. There the envelope duplicates a stress combination at a point. Neither isolated speed supports an open compressive patch: in the interior of such a level set `X=Y=0` and `Gθ=0`; at its boundary use continuity from nonexceptional points. At `s=0` the formal rows reduce to `X+2Y,Y,X+Y` (rank two), but `X=Y=0` already follows from smooth `W=0` at that event. No first derivative of `W`, including `θ`, is fixed there by the rows. Recovery by `b` fails; `q=0` is outside the chart.

## From pointwise constraints to rigidity

On an open nonzero-speed region obeying all three equations, `X=Y=θ=0`. This alone does **not** set `∇s=0` at a point. For a spatial gradient, `(W·∇)W=∇s/2`. Both `Ẇ` and `∇s` are now transverse to `W`, so the remaining momentum gives

```text
b M Ẇ + V ∇s = 0.
```

Differentiate the identity `Y=0` in time **on the region**:

```text
0 = ∂₀Y = Ẇ·∇s + W·∇X = −V |∇s|²/(b M).
```

Hence `∇s=Ẇ=0`. Finally `ΔW=∇θ=0` by curl freedom, so `0=Δs/2=|∇W|²+W·ΔW` forces every spatial derivative to vanish. This excludes directional strain as well as volume compression. Smoothness suffices; the argument uses second derivatives and cannot be applied to isolated first jets. On a connected patch each nonzero constant component is also relatively closed by continuity, so either the whole patch has that constant velocity or it is entirely at rest.

## What survives weak truncation?

The determinant and rigidity proof use exact equations **within** the selected chart and linear constitutive branch. For the [transport ordering](TENSOR-CONTINUITY.md#match-derivative-orders-before-cancelling) `W=O(ε)`, `∇~1/ℓ`, `∂₀~ε/ℓ`, both stress choices give

```text
T₀ = X+2Y+2sθ + O(ε⁵/ℓ),    P = Y + O(ε⁵/ℓ),    H = X+Y+sθ.
```

At cubic order, setting all three leading residuals to zero removes the leading `Y`, `X` and `sθ`. Where the leading drift is nonzero it removes leading compression. It does not force every higher coefficient to vanish. In particular the projected convective terms enter at fifth order after multiplication by `W`; the [weak expansion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L430-L449) alone does not license differentiating an exact zero on a patch. This is a constraint on the joint premises, not a general prohibition on longitudinal compression or a mechanism for generating shear.
