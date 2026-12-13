# How isolated can the quadratic response be?

Binyamin [charges squared slip to the reserve](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156)
but derives the [free weak wave](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
from skew divergence and closure. His [stress subtracts the background](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246);
the [torsion gradient](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798)
can therefore multiply first skew at quadratic order while the symmetric
connection enters later. A free wave does **not** require a co-moving
depletion. Below we test symmetric samples against skew samples, not
against a prescribed pressure or an observation.

## Which equations?

Keep the [mixed expansion](TENSOR-MIXED-ORDER.md#connection-and-residual)
about unloaded rest, zero first connection trace, linear stress branch,
`t=x⁰=ct_physical`, `0≤t≤L`. Take smooth free first skew `F`,
`dF=0`, `∂_a F^ab=0`. Set `e_i=−F_0i`, `b=−(F_23,F_31,F_12)`,
`Z=F_ab F^ab/4=(|b|²−|e|²)/2`. If the ledger applies to this wave,
the [mixed entries](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L190-L202)
require the quadratic coefficient `D` of `1−αs²` to satisfy

```text
D ≥ S := |e|²/α³,       0<α³<1,
U := D−Z,   V := D+Z,   U_tt + ΔV = 0,   ∫ U dx = constant.
```

The last condition comes from the **first** divergence with periodic
or zero net boundary flux, stronger than affine mass from the second.
These tests suffice for the divergence rows alone: choose raised second
skew `Bⁱ⁰=−∂ᵢΔ⁻¹U_t`, `Bⁱʲ=0`. Then `∂ᵢBⁱ⁰=−U_t` and
`∂ₜB⁰ⁱ=−∂ᵢV` by decay or periodic inversion off the mean. This does
not reconstruct all loads or prove tensor evolution.

## Sharp tail threshold for compact free skew on ℝ³

Let nonzero `F` have common compact spatial support throughout the
closed slab. End data for `D` are free. **Finite mass is possible;
compact support is not.** More precisely, a solution with uniformly
finite `∫ exp(k|x|) D dx` exists for `0≤k<π/L` and none for `k≥π/L`.
Use smooth decaying solutions with integrable derivatives and no flux.

1. **Existence.** Solve `(∂tt+Δ)D=Z_tt−ΔZ` with compact smooth
   nonnegative end values whose integrals differ by `∫(Z(L)−Z(0))`.
   This fixes constant `∫U`. The decaying Dirichlet solution exists by
   the slab Green function (sine mode `j≥1` in time has spatial kernel
   `−exp(−jπr/L)/(4πr)` for the negative-spectrum Laplacian; lift end
   data by linear interpolation first). Add equal multiples of the
   harmonic extension of the same nonnegative bump on both ends,
   positive on a ball strictly enclosing all sources. This extension
   has positive minimum on the closed ball times the slab by the
   minimum principle. A finite multiple covers `S` there, preserves
   constant `∫U`, and exterior harmonicity gives `D≥0` elsewhere.
   Outside a larger ball the sine series gives `O(exp(−πr/L)/r)`
   uniformly (higher modes sum geometrically). This is a two-end
   existence witness, not an initial-value prescription.
2. **Necessity.** The [AT147 test](../AMT-RECOIL-SLAB.md#1-an-auxiliary-tensor-with-the-same-double-divergence)
   applies exactly: adding the free skew’s divergence-free quadratic
   identity gives positive directional pressure and controls the mixed
   term by the slip bound. Its [temporal bump](../AMT-RECOIL-SLAB.md#2-an-arbitrarily-short-test)
   excludes common compact support on any open interval. For general
   `a=α³<1` absorb the mixed term with a fraction `a<δ<1` of the
   spatial term and use `f=sinᵐ θ`, integer `m>max(2,1/(1−a/δ))`:
   `f″−(a/δ)f′²/f ≥ −m θ′² f`, absorbed by large spatial frequency.
   Thus `D` is
   nonzero somewhere outside the source ball, hence strictly positive
   throughout that connected harmonic exterior. Put `p=π/L` and let
   `w(r)` be the spherical average of `∫₀ᴸ D sin(pt) dt`. Integration
   twice gives `(Δ_r−p²)w=−p average[D(0)+D(L)]≤0`. Comparing on
   `r≥R` outside the ball gives `w(r)≥w(R)R exp(−p(r−R))/r`
   by the minimum principle. Even the endpoint exponential moment
   diverges. This sharpens compact exclusion without imposing any
   support speed on `D`.

For **given** end samples the Dirichlet solution is unique by the
maximum principle: check the end integrals and `D≥S` throughout.
The threshold uses compact *skew*, not just finite skew energy.
Retaining the [hyperelastic extension](../AMT-RECOIL-CRITICAL.md#1-retain-the-degeneracy-instead-of-dividing-by-it)
changes the time coefficient; the stated threshold is for `H=0` only.

## Minimal finite periodic check

On a spatial torus with a null wave (`Z=0`) the mean `M=⟨D⟩` is
constant. For three exact slices separated by `h`, any nonzero spatial
Fourier mode `q` obeys, with `C=cosh(|q|h)`,

```text
D̂₊ + D̂₋ = 2 C D̂₀,      |D̂_j − Ŝ_j| ≤ M − ⟨S_j⟩.
```

The first follows from `D̂″=|q|²D̂`, the second from nonnegative slack
and mean-normalized coefficients. For a translating null plane profile
`S(x−nt)`, `|n|=1`, the triangle inequality therefore requires

```text
M − ⟨S⟩ ≥ |Ŝ₀(q)| [C − cos(q·n h)] / (1+C).
```

One resolved nonconstant slip mode excludes a slip-only mean budget
at **any** positive spacing, even without time periodicity or a
co-moving assumption on `D`. Conversely constant `D=max S` passes
these divergence and coverage tests. Use actual Fourier coefficients
or control aliasing; the identity tests continuum histories. With
`Z≠0` the two-slice constant-`∫U` check still applies, but the mode
equation is forced: `Û″−|q|²Û=2|q|²Ẑ`.
