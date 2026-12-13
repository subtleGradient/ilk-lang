# Compression jet: does covariant stress change the rate test?

[Tensor](wiki/tensor.md) · [Onset](wiki/onset.md) · [Flat comparison at `1c69372`](TENSOR-CONTINUITY.md)

Binyamin measures [stress from the Minkowski baseline](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246), introducing a nonlinear extension as the load approaches saturation. In [§5](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449) he starts with covariant conservation, then takes the weak flat limit. Boosting the shear-free strain leaves cubic momentum and quartic convective flux. He [assumes steady-state envelope continuity](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L452-L478) to simplify the spatial balance; he does not derive that premise from the temporal row. Likewise, [vanishing torsion on the stated contortion branch](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798) leaves Levi-Civita (LC), not necessarily zero connection.

**Result.** LC does not change the leading transport coefficients. Continuing the displayed nonlinear law down to weak load changes the temporal coefficient, but no fixed `h=2C₁/Pc` makes all three leading tests agree. That continuation is our sensitivity test, not the weak constitutive choice in §5.

## Given and derived

Take the [common-frame tensor value and spatial derivatives](TENSOR-FIRST-SLIP.md#minimal-discriminating-control-a-transverse-drift-through-compression), constant `Pc`, no forcing, `x⁰=ct`, dot `=∂₀`. Test a shear-free **spacetime** first jet: `A=∂μA=0`, so `∇A=0` and we use LC under §12's `K^λ_(μν)=0`. A skew-free spatial slice alone would not suffice. Take `α_g=1` and the [same boost, longitudinal and transport identification](TENSOR-CONTINUITY.md#which-density-crosses-the-face) through first derivatives.

Write `s=g²`, `q=1−s`, `r=1/q`, `b=r²−1`. For `0<|g|≪1`, recover `r=Sʸʸ`, `g=S⁰ᶻ/b`, `p=∂ₓS⁰ˣ/b<0`. In [§3's parametrization](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L176) this gives `w=v/c=(0,0,g)`, only `∂ₓwₓ=p` nonzero spatially, `∇s=0`, `ṡ=2g ẇ_z`. Derive the required time derivatives from each stress row separately. Compare the envelope and neighboring tensor times downstream; no rate, slip or observed onset is supplied.

Use [η raising for the invariant](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L677) and §5's raised stress convention, but the **matrix inverse** of lower `S` in [LC](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1783-L1788). These are different operations. For fixed finite `h`, put `a=4h`. The rest eigenframe gives

```text
I₂=q²+3r²=4+4s+10s²+O(s³),   F=1+h(I₂−4)
H^{μν}=T^{μν}/Pc=F S^{μν}−η^{μν}
E=H⁰⁰=1+F(b−r)=(1−a)s+(2−3a/2)s²+O(s³)
B=Fb=2s+(3+2a)s²+O(s³)
H⁰ⁱ=B wᵢ,   Hⁱʲ=(Fr−1)δⁱʲ+B wᵢ wⱼ,   Fr−1=(1+a)s+O(s²).
```

Thus small `I₂−4` alone does not make the correction small **relative to** the stress deviation. The temporal sign comes from `S⁰⁰→−1`. The spatial isotropic correction has zero gradient on this jet.

## Connection check

With primes denoting `d/ds`, the partial rows are `E′ ṡ+Bp` and `(B′+B/(2s)) ṡ+Bp` (z row divided by `g`). Add

```text
C^ν = Γ^μ_{μλ} H^{λν} + Γ^ν_{μλ} H^{μλ}.
```

Contract the **whole deviation**: LC preserves lower `S`, not the fixed background η. Since `det S=−q r³=−r²`, the trace is `∂λ ln r`, only `r ṡ` for `λ=0`. For the second contraction the leading time-derivative pieces are `Γ⁰₀₀≈−ṡ/2`, `Γ⁰ᵢᵢ≈ṡ/2` (each), `Γᶻ₀₀≈−3g ṡ` from `∂₀S₀z=−∂₀(bg)`, and `Γᶻ₀z≈ṡ/2`. Transverse time rates drop out by the block structure. The spatial derivatives contribute only to `Γ^ν_xx` via `(S⁻¹)^{νλ} ∂ₓS_{xλ}` with lower entries `−bp,bgp` for `λ=0,z`. Hence

```text
C⁰   = [(2+a)s+O(s²)] ṡ + [2(1+a)s²+O(s³)] p
Cᶻ/g = [(1+3a)s+O(s²)] ṡ + [2(1+a)s²+O(s³)] p.
```

In particular the undivided z correction starts two powers of drift beyond its leading flux. No stationary `Γⁱ₀₀` approximation was used. Adding the partial rows gives

```text
0 = [1−a+(6−2a)s+O(s²)] ṡ       + [2s+(5+4a)s²+O(s³)] p
0 = [3+(17/2+8a)s+O(s²)] ṡ      + [2s+(5+4a)s²+O(s³)] p.
```

For `g=O(ε)`, `p=O(ε/L)`, `ṡ=O(ε³/L)`, these test cubic temporal and quartic z transport. The coefficient expansions also allow the singular cases to be examined **before** dividing.

## Comparison and exceptions

* Temporal stress requires `ṡ≈−2sp/(1−4h)` away from `1−4h=0`; z stress requires `ṡ≈−2sp/3`. The envelope would require `ṡ=−sp`. At `h=0` these recover the [flat leading rates](TENSOR-CONTINUITY.md#a-pointwise-test-independent-of-the-steady-assumption). Literal stationarity already conflicts with `sp≠0`.
* At `h=1/4` the temporal leading weight vanishes. The transport-scale row leaves `2sp` uncancelled; the temporal row alone would instead give `ṡ≈−p/2` from its `4s` weight, outside that ordering and inconsistent with z. Near this cancellation retain the undivided expansion.
* `h=−1/4` matches temporal stress to the envelope at leading order and cancels the leading isotropic stress, not the z discrepancy. `h=−1/2` matches the two stress rates at leading order only. There the second row minus the first has coefficient `−35s/2+O(s²)` on `ṡ` and only `O(s³)p` left. The common leading rate `−2sp/3` fails at the next order for the fixed-coefficient extension. These are algebraic values, not fitted material parameters.
* At `p=0` zero rate satisfies both rows. At `g=0` neither recovery by `b` nor division by `g` is valid; the smooth velocity parametrization gives `ṡ=0` without selecting acceleration. No extrapolation to `q=0`, large load, or a load-dependent coefficient is justified.

[PP's transition language](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L230-L246) and [v6.1 `constitutive_stress` and `hyperelastic_stress`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L970-L978) distinguish the baseline from the boundary extension. [§5's explicit multiplication by baseline stiffness](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L449) selects the former here. A different transition prescription would need its own derivative test. The mismatch constrains this proposed shear-free continuation only; it neither admits the fixture as a solution nor establishes generated slip.
