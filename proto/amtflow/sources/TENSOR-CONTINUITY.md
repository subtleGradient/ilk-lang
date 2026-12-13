# Unsteady compression: two currents and three rate tests

[Tensor](wiki/tensor.md) · [Onset](wiki/onset.md) · [First-slip jet](TENSOR-FIRST-SLIP.md#minimal-discriminating-control-a-transverse-drift-through-compression) · [Front momentum](FRONT-MOMENTUM.md)

Binyamin starts with [stress relative to the flat baseline](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246). In [PP §5](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449), shear-free motion depletes the scalar reserve and the boost carries momentum. The weak expansion keeps cubic momentum and quartic convective stress. In [§5.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L452-L478) he divides the **spatial** balance by two, expands the products, then assumes steady-state Eulerian conservation of the dynamic-density envelope to isolate material acceleration. The [translation current](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L996-L1001) conserves stress-energy. Calling both “continuity” does not identify their fluxes.

**Our conclusion:** the factor of two survives at the first order that resolves transport. For the nonzero jet, the temporal balance and the envelope assumption demand different rates. Dropping the assumption alone still does not admit this jet as a smooth shear-free solution of the flat linear stress equations. Neither discrepancy establishes generated slip.

Given neighboring common-frame tensor samples in space and time, derive the stress divergence first. Compare envelope continuity only where the velocity identification below is supported. Keep applied drive separate. Neither a desired rate nor observed roll-up supplies a tensor entry. This is a symbolic admission test, not physics evidence.

## Which density crosses the face?

Take `x⁰=ct`, dot `=∂₀`, fixed `Pc=ρτ c²/2`, no forcing, `α_g=1`, zero shear velocities on the spatial patch. Use [§5's weak flat reduction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L427) as the equation under test. Do not invoke exact translation invariance of this nonuniform jet: [§7.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L859-L868) requires zero tensor gradient for that symmetry.

Distinguish the boost velocity in `u`, the longitudinal `dh` charged in [the load budget](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L139-L156), and the velocity transporting `ρdyn` in [§5.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478). The following reduction takes the same `v` for all three, including spatial derivatives, and continues the equality of boost and longitudinal **squared speeds to first time derivative**. Equal instantaneous norms alone do not give that derivative or the direction of transport. Set

```text
w=v/c,   s=|w|²,   q=α_s²=1−s,   r=1/q,   b=r²−1.
```

From the [covariant symmetric part](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L158-L176), `S= r η + (r−q) u⊗u` with raised indices. Thus on this branch the normalized temporal current is

```text
e = T⁰⁰/Pc = 1 + S⁰⁰ = b−r+1 = s/(1−s)² = s + 2s² + O(s³)
Jᵢ= Tⁱ⁰/Pc = b wᵢ = (2s + 3s² + O(s³)) wᵢ.
```

The [§4.1 load identity](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L250-L257) uses `U₀₀=−α_s²`, as in the [comoving matrix](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L190-L203). It gives `s` here in that frame. In the common frame the correction starts at `s²`, so frame substitution cannot explain a leading factor of two. Use `Tⁱ⁰`, not `T⁰ⁱ`, for energy transport; they agree on the skew-free slice. In contrast, [§5's pressure-equivalent density](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L430-L435) gives `ρdyn c²/Pc=s`, with assumed normalized mass flux `s w`.

## Match derivative orders before cancelling

For a smooth weak family `w=O(ε)` varying over length `L`, count spatial derivatives as `1/L`. At acoustic time scaling `∂₀~1/L`, the quadratic density derivative precedes cubic transport. At quadratic order alone both tests merely require the leading time derivative to vanish. To resolve transport take `∂₀~ε/L` (our ordering), or compare the first nonzero rates directly as below. Write `D=div(s w)`. Then

```text
temporal stress:   0 = ė + div J = ṡ + 2D + O(ε⁵/L)
envelope premise:  0 = ṡ + D.
```

Together they require `D` and `ṡ` to vanish through cubic order, not `div w=0` in general: `D=s div w+w·∇s`. If “steady-state” means literal stationarity, `ṡ=0` already and the envelope requires `D=0`. If only the displayed continuity equation is imposed, its `∂tρdyn` permits time dependence, but the additional constraint above remains. Neither reading licenses the cancellation for an arbitrary transient.

In [the grouped spatial equation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L461-L478) retain `vᵢ[∂tρdyn+div(ρdyn v)]` unless its vanishing is independently justified. After dividing by `Pc` this term is `wᵢ(ṡ+D)`, **quartic** in this ordering, just like the convective stress divergence. Dividing the entire energy equation by two would halve its density too. It cannot produce the envelope equation. Generic pressure gradients enter at quadratic order; the jet below removes that term exactly.

## A pointwise test independent of the steady assumption

On the [tensor fixture](TENSOR-FIRST-SLIP.md#minimal-discriminating-control-a-transverse-drift-through-compression), recover `r=Sʸʸ`, `g=S⁰ᶻ/b`, `p=∂ₓS⁰ˣ/b` for nonzero drift only. Here `w=(0,0,g)`, `∂ₓwₓ=p`, all other spatial velocity derivatives vanish, `s=g²`, `∇s=0`. So `D=sp`, `div J=bp`, and `∂ⱼSʲᶻ=bgp`. Each row below is tested **separately**:

| Condition | Required `ṡ` | Leading rate |
|---|---|---|
| Temporal stress | `−bp/(2r³−r²) = −sp (2−s)(1−s)/(1+s)` | `−2sp` |
| Envelope continuity | `−sp` | `−sp` |
| Spatial z stress, no skew growth | `−bgp/[b/(2g)+2gr³]` | `−(2/3)sp` |

The last row uses `ṡ=2g ẇ_z` and `∂₀(b w_z)=−bgp`. These rational expressions use the unexpanded boost in the **flat linear** model, not a claim of exact finite-load dynamics. Indeed subtracting `g` times the temporal equation from the spatial z equation cancels the flux derivatives and gives

```text
[b/(2g) + g r²] ṡ = 0.
```

The coefficient is nonzero for `0<|g|<1`. Thus those two stress rows alone require `ṡ=0` and then `bp=0`, contrary to the nonzero fixture. This obstruction precedes any appeal to mass continuity or second derivatives. At `p=0` the rate tests agree at zero; at `g=0` use the undivided rows, which cannot extract acceleration from zero weight.

**What survives if slip starts?** On a spatially skew-free slice `∂ᵢAⁱ⁰=0` and `A⁰⁰≡0`. Allowing `∂₀A⁰ᶻ` changes the last row, not the first two. Smooth shear velocities rising from zero also have zero first derivative of their squared loads. If boost and longitudinal rates separate, `e=s/(1−s)²` need not differentiate as above; use the [two-rate form](TENSOR-FIRST-SLIP.md#minimal-discriminating-control-a-transverse-drift-through-compression) and identify the actual transport velocity before retesting. A nonzero residual is not permission to add a skew source.

## Source checks and next decision

* Lean v6.1 [`weak_field_order_beta4_stress_consistency`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1300-L1308) assumes the pressure and density identifications and retains the factor two. [`DynamicClebschFields`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1194-L1207) supplies divergence; [`bernoulli_energy_conservation`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1328-L1339) takes its temporal component. [`noether_translational_stress_conservation`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2395-L2406) uses that conservation and a translation hypothesis. None of these statements equates the two currents.
* v6.1 [`eulerian_momentum_pde_eq46`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1592-L1606) takes `h_continuity` separately from `h_conservation` and four product rules. Compare [v6.0 `material_acceleration_from_continuity`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.0.lean#L1501-L1511) and modular FieldCalculus [temporal theorem](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L389-L398) versus [momentum hypotheses](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L662-L675). The algebra accepts a nonzero density time derivative; it does not establish continuity on the jet.
* Searched the [vendored TeX and Lean family](README.md#editions-and-navigation) for continuity, mass conservation, dynamic density, temporal energy and the continuity hypotheses. [CM's stretched lobe](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L834-L843) fixes volume and flux. [Condensed's transverse inertia](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1207-L1215) is `αρτ` for an uncompacted wave; its [Eulerian boundary example](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2894-L2896) uses zero velocity divergence. These are different premises.

**Next:** for an unsteady candidate, check both ordered stress divergences and the envelope residual separately from tensor neighbors. Establish the boost/transport identification and the order of any omitted [connection](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1770-L1788) or [nonlinear stress](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235-L246) before transferring this flat test. In particular `I₂=q²+3/q²=4+4s+O(s²)` on this branch; small `I₂−4` alone does not bound the hyperelastic correction relative to the **perturbation** `Pc s`. Do not promote the jet to a physical launch.
