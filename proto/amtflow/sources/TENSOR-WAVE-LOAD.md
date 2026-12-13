# Does a weak skew wave spend static pressure?

**Binyamin’s two arguments.** In [PP §2](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L139-L156)
translation spends bulk capacity, while transverse slip and rotational
speed spend the smaller shear capacity. What remains sets the symmetric
rest diagonals. In [PP §13.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1874)
he keeps compression in the symmetric sector but derives light propagation
from skew divergence and cyclic closure: solenoidal slip couples to rotation
and travels at `c` in defect-free weak vacuum. In [CM Lecture 1](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L167)
an **uncompacted** EM oscillation has `div u=0` and `ΔP_static=0`.
Its dynamic inertia and shear modulus both carry `α`, so their ratio
gives `c²`. A closed material circulation carries baseline inertia instead,
giving `v_s²=αc²`. The [subsequent streamline budget](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L190-L201)
charges rotational **material** speed. Equal phase speeds do not identify
which speed enters a pressure square.

**Our finding.** About an unloaded rest state the two readings agree
through first order if the load-bearing speeds are small of first order.
At second order, applying PP’s slip charge to the very same nonzero wave
rules out exact zero depletion from that state. CM prints zero without an
amplitude qualifier. Reading it as *only* a first variation is a possible
reconciliation, not an instruction in the text.

## What the samples determine

Given only lower skew samples `A` over space and time, compare to the
pressure and wave claims after extracting the tensor quantities. In a
[known comoving frame](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L209)
write `e_i=A₀ᵢ`, `b=(A₂₃,A₃₁,A₁₂)`. Then `v_perp/c=−e/α` and
`t_p Ω=−b/α` in cyclic plane order. Without that frame the slip norm
requires `u^μ A_μν` and its Minkowski square; `A` alone does not supply
the [symmetric eigenframe](TENSOR-CANDIDATES.md#derive-the-frame-then-charge-the-slip).

Set `q=P_static/P_c` and `D=1−q`. If PP’s partition applies, the
[diagonal lock](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218)
and [signed bound](TENSOR-CANDIDATES.md) give

```text
D = (v₀² + |dh|²)/c² + |e|²/α³ + |λΩ dβΩ|²/(α c²)
D − |e|²/α³ ≥ 0.
```

This bounds **absolute deficit**, not the change between two unknown
loaded states. With other costs fixed the slip contribution to the change
is `ΔP_static/P_c = −Δ|e|²/α³`. The [Poynting passage](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2264)
explicitly gives the slip-only decrement. [Boundary transmission](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1895-L1905)
measures projected shear pressure; [wakefield cavitation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2236)
starts with a high-amplitude gradient. Neither specifies the complete
symmetric response of a free weak packet.

The [wedge](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L103-L125)
fixes `d(λΩ dβΩ)`, not the speed norm. Even a constant shift of `λΩ`
leaves the wedge unchanged but generally changes that norm. Under the
orthogonality and nonzero-gradient premises the last cost is
`(rΩ/l_p)² |b|²/α³`; the samples do not give `rΩ`. [PP’s centerline](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1266-L1271)
has nonzero wedge with zero rotational speed **because** `λΩ=0` there.
It is not a rule for waves.

## Amplitude orders, not derivative orders

Take `A=ε A₁` at fixed spatial and temporal scales, fixed `α>0`.
For the following expansion only, compare with an unloaded baseline,
all budget speeds `O(εc)` and a common frame approaching rest with
boost `β=O(ε)`. These are conditions, not deductions from small `A`.
[§13.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1849-L1854)
states `ΔP_macro+P_dyn ≪ P_c`; [§9.4](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1255-L1264)
also requires `P_shear ≪ Π_shear` with the other two loads zero.

| Order | Consequence under those conditions |
|---|---|
| `1` | `q=1`, `S=η` at baseline. No unique rest direction follows from `η`. |
| `ε` | Skew propagation and closure are linear. All the pressure squares have zero first variation. Solenoidal `v_perp` alone is not CM’s full displacement or a proof of exact constant pressure. |
| `ε²` | PP requires at least `ε² |e₁|²/α³` in the leading deficit (baseline rest frame). In the rest chart `S₀₀=−1+D`, `Sᵢᵢ=1+D+D²/(1−D)`. Neither the complete quadratic coefficient nor a unique pressure gradient follows. |
| `ε³` and higher | From [§3](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184), `S^0i=(1/q−q)γ²β_i=O(ε³)`; spatial boost corrections and the reciprocal remainder start at `O(ε⁴)`. This does not exclude higher terms in `D` itself. A finite background boost mixes the entries already at `O(ε²)`. |

With background slip `e₀`, the cost difference instead contains
`2ε e₀·e₁/α³`. Small wedge alone does not even establish the order of
rotational speed. Nor is [PP’s shear-free `ρ_dyn=P_dyn/c²`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L435)
CM’s `αρτ` propagation inertia.

For the [manufactured wave](../shatter/amt_transverse_check.py#L9-L16)
scaled by `ε` in the baseline rest chart, `|e|²=|b|²=2ε² cos²φ`.
The [Lorentzian contraction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
vanishes; the slip cost peaks at `2ε²/α³` and averages `ε²/α³` over
a cycle. Any frame change of order `ε` leaves that leading coefficient
unchanged. Neither [linear averaging](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L392-L403)
nor equal magnitudes cancel the positive square. The [matrix Frobenius
energy](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1170-L1173)
is a sum of squares, but conversion to the actual rotational budget
requires the radius weighting. The slip-only reduction on line 1173
requires zero wedge; `rΩ=l_p` alone retains the wedge term of line 1171.

**Diagnostic consequence, not an update.** For smooth fixed-scale data,
the quadratic symmetric perturbation above is `D I₄` to this order.
In the [flat linear stress](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L230-L246)
and [partial-divergence limit](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L423)
it contributes `(∂₀D,∇D)` to [divergence divided by `P_c`](../shatter/amt_sample.py#L109-L146).
In the [weak double dual](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
it contributes `Inc⁰⁰=∇²D/2` by spatial epsilon contraction. These are
contributions, not a test of the full nonlinear equations to second order.
For example `I₂−4` in the hyperelastic expression can itself be quadratic.
[Edge compatibility](../shatter/amt_inc_edge.py#L12-L22) needs a full
collocated history. A zero skew residual cannot certify a proposed `D`.
For a second-order stencil at fixed wavelength, linear truncation
`O(ε h²)` can mask an `O(ε²)` term; vary spacing and amplitude independently.

## Edition, formal statements and direct clarifications

At the [vendored pin](README.md#editions-and-navigation), [Condensed](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1207-L1213)
repeats the inertia cancellation and material distinction, without
specifying the pressure order. Its [edition notice](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L105-L110)
marks the full version obsolete; the [May comparison](FRONT-WAVE.md#L25)
records a different inertia convention. Do not combine their coefficients.

- Lean v6.1 [`alpha_s_crosstalk_equivalence`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L562-L572)
  assumes the partition and rotational identity. [`alpha_s_clebsch_equation_of_state`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L805-L817)
  takes the speed squares, orthogonality and nonzero gradient. The
  [Frobenius bridge](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2883-L2901)
  specifies `h_raw` and the `l_p` speed conversion.
- [PP §9.4](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1255-L1264)
  says `α_s≈1` before its unit-baseline determinant comparison.
  [`isochoric_volume_preservation`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3212-L3218)
  and the [modular version](../../../repos/asymmetric-tensor/AsymmetricTensor/Applications/Electromagnetism.lean#L162-L168)
  **insert** `U_hat 1` with x slip and xy wedge. They do not derive
  `q=1` from a wave. [`transverse_wave_propagation`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4709-L4712)
  rescales `h_wave`, with no pressure conclusion.
- [Author reply #22 §2](https://github.com/lilalittle/asymmetric-tensor/issues/22#issuecomment-6217338351)
  distinguishes signed action from positive storage in v3.0; its older
  unweighted budget differs from [PP §§2–3](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L156).
  [Reply #43 items 2–3](https://github.com/lilalittle/asymmetric-tensor/issues/43#issuecomment-6217484113)
  limits averaging to zero net polarization and identifies the curvature
  bridge as a postulate. [Reply #117 §§1–3](https://github.com/lilalittle/asymmetric-tensor/issues/117#issuecomment-7656022835)
  separates transverse propagation, phase circulation, material speed
  and drift, interprets the Clebsch pair as a director, and distinguishes
  rate from static collapse. It supplies no wave-specific pressure partition.

**Still open after checking the vendored TeX, Lean declarations and author
comments for uncompacted waves, slip, static load and isochoricity:**
Does CM’s zero refer to the linear pressure perturbation, or an exact
exception to PP’s slip charge? Are the two texts measuring the same local
static pressure against the same reference? Which tensor-derived condition
identifies load-bearing slip or trapped motion, and what fixes the rotational
speed and symmetric frame history? Neither a fitted remaining load nor a
zero rotational cost follows from the weak skew samples.
