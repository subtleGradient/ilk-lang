# Which tensor entries does each operator differentiate?

Binyamin starts with **raised stress** for motion. Far from the core, torsion decay leaves a symmetric connection; only the additional weak flat-background approximation lets him neglect that connection in the divergence. The shear-free momentum example then specializes the load [PP §5](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435). For linearized curvature he instead differentiates **ordered lower strain** twice. He retains both sectors locally; cancellation of shear belongs to a subsequent averaging argument with restrictions on polarization [PP §4](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L403). Reading “Inc” as one interchangeable zero test would change both the input and the output.

Below is our component translation for smooth tensor samples in one fixed Cartesian chart, using spatial and temporal neighbors for derivatives. The polynomials are operator controls, not admitted states, evolution laws or observations. Physical comparison comes after independent predictions. This is a source reading, not a Lean build. Edition key: [modular v5.9 imports](../../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8-L29) versus the [v6.1 draft](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L55-L92). See also [tensor](wiki/tensor.md), [Lean](wiki/lean.md), [induction](TENSOR-INDUCTION.md) and [edge contraction](TENSOR-EDGE.md).

## Divergence: same first slot, different argument

Write `M = U_lower`, `s = (−1,1,1,1)`, `R(M)μν = sμ sν Mμν` (no sum), `D(N)ν = Σμ ∂μ Nμν`. In [PP’s matrix](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L190-L203), `M01 = −α v⊥x/c`, `M10 = −M01`, `M12 = −α tₚ Ωz`. [Raising both slots](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701) flips 01 and 10 but preserves 12. Transposition would flip 12 too. [PP’s translation balance](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L996-L1001) writes the partial stress divergence as `P_c D(R(M))`. Thus, with `i,j` spatial:

```text
D(R(M))0 =  ∂0 M00 − Σj ∂j Mj0
D(R(M))i = −∂0 M0i + Σj ∂j Mji
```

| Declaration | v6.1 | Modular v5.9 | What the body or type supplies |
|---|---|---|---|
| `U_hat`, `raiseBoth` | [matrix](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L844-L865), [raise](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L623-L624) | [MatrixAlgebra matrix](../../../repos/asymmetric-tensor/AsymmetricTensor/MatrixAlgebra.lean#L214-L233), [raise](../../../repos/asymmetric-tensor/AsymmetricTensor/MatrixAlgebra.lean#L71-L72) | The matrix has PP’s lower signs. Raising is a separate two-index contraction. |
| `partial_deriv`, `metric_divergence` | [definitions](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1167-L1179) | [FieldCalculus](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L233-L245) | Coordinate basis derivative, then `D` on the supplied array. The upper-index comment fits an already raised argument. |
| `DynamicClebschFields.conservation` → `covariant_conservation` | [field and witness](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1194-L1239), [use and expansion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1328-L1351) | [FieldCalculus field and witness](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L260-L306), [use and expansion](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L389-L411) | A constructor owes `D(U_hat)=0` everywhere. The vacuum witness inhabits the structure. The theorem projects the opaque state’s proof; temporal and spatial corollaries select components. No `raiseBoth` here. |
| `raiseBoth_eta_entries`, `raised_contravariant_divergence_bridge` | [statements](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1357-L1396) | [FieldCalculus](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L417-L459) | The lemma checks five entries for any matrix. The theorem assumes both potential gradients have zero time component, matches comoving 00, 11, 01, then gives dynamic column-1 function equalities (01 negated) and spatial derivative equalities for 11, 21, 31. Its conclusion contains no raised zero sum. |
| `flat_connection_divergence_limit` | [definition and theorem](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4522-L4533) | [Geometry](../../../repos/asymmetric-tensor/AsymmetricTensor/Applications/Geometry.lean#L804-L815) | All connection entries zero at the point ⇒ the connection terms vanish for the **same** argument. This neither raises it nor proves conservation. |

**Our test.** Let `(u,x,y,z)` denote coordinates 0–3. Set `H=M−η`, `H01=u`, `H21=−y`, include their skew partners, all else zero. Only column 1 contributes: `D(M)1=1−1=0`, `D(R(M))1=−1−1=−2`. Reversing the differentiated slot on the raised skew perturbation gives `+2`. More generally on `D(M)=0`, raised conservation additionally requires `∂0 M0i=0` and `∂0 M00=0` by the two rows above. This distinguishes operators on arrays, not solutions of the constrained structure. For the PP partial balance, pass `fun y => raiseBoth eta_metric (M y)` to `metric_divergence` and test that result independently.

## Compatibility: how four slots contract to two

[PP §6.2](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L715-L726) uses spatial symmetric `e=(S−δ)/2`. The [condensed derivation](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4120-L4129) starts with symmetric displacement strain and gives the same signs. In both [v6.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1900-L1919) and [modular FieldCalculus](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L806-L825), `cauchy_strain` halves the supplied difference from η; it does not symmetrize its argument. `saint_venant_inc` takes an arbitrary `MetricField` and four `Fin 4` indices, so time slots are representable. With the outer derivative written first:

```text
C(F)ijkl = ∂j∂l Fik + ∂i∂k Fjl − ∂j∂k Fil − ∂i∂l Fjk
```

`linearized_riemann` is defined as `C`. `linearized_riemann_kroner_identities` gives that equality, antisymmetry within either pair and repeated-pair zeros for arbitrary input, not pair exchange or flatness [v6.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1992-L2003), [modular](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L874-L885). The additional v6.1 [Christoffel comparison](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2008-L2035) assumes `Fli=Fil`, `Flj=Fjl` as functions and commuting `ji,ij` derivatives of `Flk` at the point. It does not license those swaps on an arbitrary asymmetric sample.

**Our contraction of [PP §4](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380).** Choose `E⁰¹²³=+1` for both alternating symbols. Sum all repeated dummy slots over 0–3. For `H=M−η`:

```text
K^μν = (1/4)  Σ E^(μ a g r) E^(ν b d r) s_r ∂a∂b Hgd
     = (1/16) Σ E^(μ a g r) E^(ν b d r) s_r C(H)agbd .
```

In `C(H)agbd`, the second term is already `∂a∂b Hgd`. Swap `a↔g` and `b↔d` in the first, only `a↔g` in the third and only `b↔d` in the fourth. Each minus cancels one symbol reversal, giving four equal contributions without transposing `H`. Reversing both orientations changes nothing. The shared time slot contributes **minus**. With smooth samples transposing `H` transposes `K` by exchanging the symbols and commuting the derivatives. For the symmetric sector alone, extending `e=(S−η)/2` to four dimensions gives coefficient `1/8` on `C(e)`; spatial `e` alone does not supply the whole sum.

Two hand checks (unlisted entries zero):

1. `H12=z²/2`. `C(H)3132=1`. Only `K^21` survives: `E^2310 E^1320 s₀/4 = (−1)(+1)(−1)/4 = +1/4`; `K^12=0`. A transpose moves the signal, and taking the symmetric part splits it equally.
2. `H11=−H22=(u²+z²)/2`. Up to pair reversals, `C0101=C1313=1`, `C0202=C2323=−1`. Off-diagonal `K` vanishes. In order `00,11,22,33`, `4K` has diagonal `C1313+C2323`, `C0202−C2323`, `C0101−C1313`, `C0101+C0202`: all zero. Yet spatial `C(e)1313=1/2`. Thus even for symmetric data the contracted zero does not imply spatial compatibility.

Finally, [PP’s formalization note](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2309) distinguishes these roles. In [v6.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1107-L1130) and [modular FieldCalculus](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L174-L197), `VolAvg` is `symPart` on one matrix; `macroscopic_torsion_nullification` takes a linear matrix map `Inc` commuting with that projection and concludes equal projected outputs for full and symmetric inputs. Our transpose identity explains why the smooth field operator commutes with symmetrization, but a single matrix does not supply its Hessian. Neither projection nor the theorem measures spatial cancellation. Keep [PP’s background zero condition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518), the four-slot test and the averaged statement distinct.
