# Can arbitrarily weak three-dimensional periodic cycles have bounded energy?

## Freeze AT92

Combine [AT89](AMT-ROTATION-LONGITUDINAL.md) and [AT90](AMT-ROTATION-DILATION.md)
for the actual periodic solution, not a prescribed envelope.
Seek a uniform energy–peak-amplitude inequality independent of
period, number of harmonics, field orientation and derivative
ceilings. Test low frequency and longitudinal pieces explicitly.
Compare the planar scaling and separate any bound from existence,
species selection or dynamical instability. Analytic only.

## Result · a vanishing peak requires diverging total energy

Any nonzero periodic three-dimensional return surviving the
[AT89 reduction](AMT-ROTATION-LONGITUDINAL.md) satisfies

    a ℰ δ ≥ c > 0,      δ²=sup_x (1−g),

where ℰ is the integrated normalized field H of AT64 and a
is its radial coefficient. The constant below is independent
of the solution, even on the entire open convex branch. Thus
there is no branch with bounded energy and vanishing peak.
This does not establish that any solution attains the bound.

### 1. The two global inputs

Take AT88's returning solutions with AT89's one-slice spatial
regularity. Material rest and `L=0` for the return displacement
are necessary for a nonzero field. The normalized physical
field variables in **this note only** are the original r,d,b,p
multiplied by `√a`; all linear relations and rate equations
keep the same form with `a=1`. Set

    X=(r,d),    U=|X|²,    V=|b|²+p²,    S=U+V=1−g,
    M=∫ S,      B=∫ S²,     D=∫ ⟨V⟩,      δ²=‖S‖∞<1/3.

Brackets denote normalized period average, not a sum over
harmonics. S is stationary by [AT86](AMT-ROTATION-CLOCK.md).
If the supremum approaches the branch edge the non-strict
bound `δ²≤1/3` suffices below. The energy is
`a ℰ=∫ S(1+g)/4 ≥ 5M/12`.

The [periodic virial](AMT-ROTATION-DILATION.md#2-the-periodic-virial)
gives `∫g⟨V⟩=3B/4`, hence `D≤9B/8`. The [mode bound](AMT-ROTATION-LONGITUDINAL.md#2-above-gap-test-and-endpoints)
gives, by Parseval at each x,

    ⟨|p_t|²+|b_t|²⟩ ≤ ⟨V⟩.

Threshold frequency one is included. The latter estimate
does not grow with the number of modes.

### 2. A derivative estimate without differentiating g

Use spatial L² projections Π onto gradients and T onto
solenoidal vectors, with symbols `k⊗k/|k|²` and `I−Π`
away from zero. The zero-frequency point is irrelevant for
L² data on all space. Define an auxiliary pair

    Y=(T r+Π(g r), Π d+T(g d)).

This is an estimate on actual data, not a projected evolution
or additional state. Use spatial norms of functions valued
in the Hilbert space of square-integrable period profiles with
normalized time measure. Orthogonality gives `‖Y‖₂≤2√M`.
Since `curl r=b`, `div d=p`, `div(g r)=−p_t` and
`curl(g d)=b_t`, the spatial Fourier identity yields

    ‖∇Y‖₂² = D+∫⟨|p_t|²+|b_t|²⟩ ≤ 2D.

In particular no uncontrolled gradient of the pointwise
slowing factor is paid. The error satisfies the L² estimate

    ‖X−Y‖₂² ≤ ∫ S²⟨U⟩ ≤ δ² B.

The mixed projections are important: replacing both entries
by their transverse parts would discard the very polarization
not yet excluded. With a three-dimensional Sobolev constant
`C_S` for `‖f‖₆≤C_S‖∇f‖₂`, applied to the pointwise Hilbert
norm of Y, interpolation gives

    ‖Y‖₄ ≤ ‖Y‖₂^(1/4) ‖Y‖₆^(3/4)
           ≤ C₁ M^(1/8) B^(3/8),
    C₁=2^(1/4) (3 C_S/2)^(3/4).

### 3. Close the bound at fixed energy

Test the approximation against S X. By Cauchy–Schwarz and
the virial,

    ∫ S⟨X·Y⟩ ≥ B−δ² D−‖S X‖₂ ‖X−Y‖₂
                ≥ [1−(17/8)δ²] B ≥ (7/24) B.

By Hölder its absolute value is at most
`∫ S^(3/2) ⟨|Y|²⟩^(1/2) ≤ B^(3/4) ‖Y‖₄`.
Combining and dividing only for nonzero B gives

    M B ≥ [7/(24 C₁)]⁸.

Since `B≤δ² M`, this proves the claim with
`c=(5/12)[7/(24 C₁)]⁴`. The estimate is not optimized.
In particular `M/δ²`, the effective volume measured by squared
amplitude divided by peak squared amplitude, must grow at least
as a constant times `δ⁻³`. This is not a bound on the radius
of any one connected component, and a remote tail counts.

In physical bath units the field energy is `N ℓ³ ℰ` when N
is the action density conversion and ℓ the length unit. The
peak refers to the radial response `1−g`, not a separately
measured PP q. Joint boosts transport the bath and its energy
slice. The [sheet](AMT-ROTATION-SLAB.md) has per-area energy
decreasing with peak amplitude, but infinite total energy and
no three-dimensional Sobolev comparison of the kind used here.
No launch threshold for transient peaks or particle spectrum
follows. Analytic deduction after `bf72f7a`.
