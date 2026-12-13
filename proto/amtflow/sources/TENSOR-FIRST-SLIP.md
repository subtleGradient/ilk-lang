# First slip: which half of the momentum changes?

[Onset](wiki/onset.md) · [Tensor](wiki/tensor.md) · [First update](FIRST-UPDATE.md) · [Front slip](FRONT-SLIP.md) · [Momentum](FRONT-MOMENTUM.md)

In [CM 167–188](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L167-L188), Binyamin resolves axial compression with lateral expansion on a tilted plane. He then takes offset layers moving oppositely: their couple turns the material between them. Rotating a symmetric strain preserves symmetry; prescribing those streams supplies the sliding. In [PP §5](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449), even shear-free translation carries **symmetric** momentum. In [PP §13.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1874), defect-free weak-load transverse propagation couples slip and rotation through **antisymmetric** divergence and closure. Applying the latter to every mixed load, or assigning all momentum change to slip, would decide the question by assumption.

**Our result:** a compressive gradient can demand a nonzero change of *total* transverse momentum even where the scalar pressure gradient vanishes. The temporal conservation equation gives a sharp test of whether symmetric momentum alone can carry it. A nonzero residual below rejects a particular continuation; it is **not** an established production law for skew strain.

Given common-frame tensor samples and sampling coordinates, with external drive recorded separately, derive both ordered momentum entries, their derivatives and any recoverable slip and wedge. Compare signed curl, circulation and later onset only downstream. No independent velocity or Clebsch history. This is a local algebra control, not a front solution or physical prediction.

## The first derivative in the mixed equation

Use `x⁰=ct`, dot `=∂₀`, spatial indices summed, both indices raised with η. Take constant `Pc`, the [linear constitutive branch](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246) and [flat partial divergence, first index differentiated](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L452-L459). On a whole initial spatial patch `A=0` (not just a node), without applied forcing there, expand `∂μ(S+A)^{μν}=0`:

```text
E = S⁰⁰,  Mᵢ = S⁰ⁱ,  Fᵢ = ∂ⱼ Sʲⁱ
Ė = −∂ⱼ Mⱼ                  (A⁰⁰ ≡ 0)
Rᵢ ≡ Ȧ⁰ⁱ = −Fᵢ − Ṁᵢ         (∂ⱼ Aʲⁱ = 0 on this slice)
```

These derivatives have units of inverse length. The reverse entry has derivative `Ṁᵢ−Rᵢ`, not another copy of the conserved row. [Raising flips the mixed sign](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701). The [covariant assembly](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L176) must be evaluated in one chart before differencing; zero comoving `S⁰ⁱ` at a point does not set `Ṁᵢ=0`.

In the [shear-free Minkowski example](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L444), write `w=v/c`, `s=w·w`, `r=γ²=(1−s)⁻¹`, `b=r²−1`. Direct substitution into §3 gives

```text
E = b−r,    M = b w,    Sʲⁱ = r δʲⁱ + b wⱼ wᵢ
Fᵢ = ∂ᵢ r + ∂ⱼ(b wⱼ wᵢ).
```

The scalar term has zero spatial curl. The second term, starting with `∂ⱼ(2s wⱼ wᵢ)` at fourth order in amplitude, need not. For a local algebra example `w=(f(x),0,g)` with `g` constant, `curl w=0` but `(curl F)ᵧ=−g ∂ₓ²(b f)`. For affine `f` this starts at `−12 g f (f′)²`. Neither `curl F` nor `curl M` is velocity curl. In particular even a nonzero `curl F` can cancel against `curl Ṁ` in `R`.

## Minimal discriminating control: a transverse drift through compression

Use only the following **tensor jet** (value and first spatial derivatives). The letters `g,p` label a synthetic fixture, not evolved fields. With `0<|g|≪1`, `p<0` of dimension inverse length, take `s=g²` and the above `r,b`. Supply raised symmetric entries

```text
S⁰⁰=b−r,  S⁰ᶻ=bg,  Sˣˣ=Sʸʸ=r,  Sᶻᶻ=r+bg²
∂ₓ S⁰ˣ=bp,  ∂ₓ Sˣᶻ=bgp
```

Include transposes; all other entries and first spatial derivatives vanish, including skew. This is the previous example at `f=0, f′=p`: local compression across x with uniform z drift, no imposed sliding gradient `∂ₓw_z` or `∂_z w_x`. Equivalently read `r=Sʸʸ`, `g=M_z/b`, `p=∂ₓM_x/b` on this nondegenerate fixture. No division at rest. Here `∇r=0`, yet `Ė=−bp`, `F_z=bgp`. Thus the **convective** term alone demands `∂₀U⁰ᶻ=−bgp`.

* **Test a shear-free tangent.** If `α_s²=1−s` continues to first order with the same boost velocity, then `Ė=(2r³−r²) ṡ`, `Ṁ_z=(b/(2g)+2gr³) ṡ`. Substitution gives

  ```text
  R_z = bp [ b/(2g) + g r² ] / (2r³−r²) ≠ 0.
  ```

  This is a contradiction **for a continuation that stays shear-free** (`R_z=0`). It does not prove the jet admits any solution. If the separate [§13.1 skew divergence](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1852-L1862) applies, it requires `R=0` here. One cannot keep both that condition and this tangent for the nonzero fixture. The spatial cyclic equation also gives `Ȧᵢⱼ=0` on the slice. The [source-free wave equation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L819-L843) alone needs initial rates too.
* **Expose the exact alternative.** Write `Q=α_s⁻²`, `B=(Q−1/Q)/(1−|w|²)` for the general §3 boost, so `E=B−Q`, `M_z=B w_z`. Initially `Q=r, B=b`. Without imposing the tangent, conservation gives `R_z=−g Q̇−b ẇ_z` since `F_z=−g Ė`. Thus zero skew growth requires **`g Q̇+b ẇ_z=0`**, while energy requires `(r+1/r−1) Q̇+2grb ẇ_z=−bp`. These two scalar rows have determinant `b(1+1/r−r)` in energy-first order, nonzero near but not at rest. They select a distinct candidate tangent if the two rates can vary independently. [PP §2](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L139-L156) charges longitudinal `dh` and squared shear velocities separately. Smooth shear velocities starting at zero have zero first load derivative. The question is whether the **boost rate** must track the longitudinal rate through onset, and whether these data are admissible at all. Do not free `Q̇` as a new state variable.

Reverse `g`: `Ė` stays even and the required total z rate and conditional residual reverse. Set `p=0`: both drivers vanish. Compare the ordered rates from adjacent tensor times, `Ṁ_z=∂₀(U⁰ᶻ+Uᶻ⁰)/2` and `R_z=∂₀(U⁰ᶻ−Uᶻ⁰)/2`, against the two rows separately. A prescribed difference, incident `A`, or boundary couple is applied shear. A residual calculated from only the forward entry cannot establish generated shear.

## What could decide it?

* **Curl versus wedge.** [CM 182–187](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L182-L187) admits a density–pressure cross product at zero material curl; constant baseline density kills it. [PP §1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L121) and [Condensed 3131–3133](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3131-L3133) give `dv=dv⊥+dλ∧dβ`. Only the last term supplies the [comoving spatial skew](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L187-L203). [Nuclear Geometry 471–473](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L471-L473) also uses Ω for transverse curl in the rotational restoring argument; its [exterior functional](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L639-L644) has surfaces already. Do not identify those two derivatives by notation.
* **Lean component check.** v6.1 [`DynamicClebschFields`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1194-L1207) carries conservation. [`kinematic_accel_f` through `geometric_navier_stokes`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1476-L1526) and [modular `geometric_navier_stokes`](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L583-L591) use a supplied column sum; the acceleration definition uses `−Pc ∂₀U₀₁` and the diagonal is reciprocal compliance. The [raising bridge](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1378-L1394) explicitly changes the mixed sign. That component calculation is not a second equation for the reverse entry of a boosted sample.
* **Other exchange terms.** [PP spin balance](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1004-L1009) has torque `2Pc A`, zero initially; [v6.1 `noether_lorentz_spin_conservation`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2417-L2426) assumes balance and zero residual. The [hyperelastic correction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235-L246) multiplies skew by a scalar, not an additive skew stress. [Torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1807) involves derivatives of `A`; a zero spatial slice does not zero its time derivative. The flat test cannot settle connection effects.

**Next action:** test symbolic prolongation of this jet against [linearized incompatibility](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380), [§5.1 continuity and stress partition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L491) and the [compatible-domain restriction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518), matching orders before combining limits. In particular, if the weak continuity identification `ρdyn∝s` holds through this instant, it requires `ṡ=−sp`, whereas the shear-free energy row requires `ṡ=−bp/(2r³−r²)` (leading `−2sp`). Resolve that admission issue before interpreting any skew rate. No physics run.

Search scope: [pinned family](README.md#editions-and-navigation), local TeX and Lean searches for offset fronts, roll-up, longitudinal/transverse conversion, divergence and spin balance; direct checks linked above. For the May Master and author replies see the [earlier search record](FRONT-SLIP.md#other-conversions-and-their-starting-objects), not a fresh verification here. Proposed [tensor wiki](wiki/tensor.md) pointer: “A zero pressure gradient need not zero the mixed flux divergence. Check the temporal row before assigning the remainder to slip.”
