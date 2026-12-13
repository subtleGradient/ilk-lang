# Does the source require orthogonal Clebsch gradients?

## Analytic freeze

At [the pinned revision](AMT-CHANNELS.md#source-and-assumption-ledger)
distinguish a definition or universal postulate, a chart convention, a
conditional identity and a propagation theorem for spatial
`G = ∇λ·∇β = 0`. Check PP and Cavitation Mechanics against both Lean
entry paths. Require actual hypotheses and a time argument for propagation.
Test the conversion defect including degeneracies, transformations at
fixed wedge versus fixed velocity, and preservation versus loss under
the [AT13](AMT-PLANAR-GRADIENT.md) reduction (including its
[known controls](AMT-PLANAR-GRADIENT-REVIEW.md)). State exactly which
ambiguities can be excluded. Source reading and exact algebra only;
no [physical admission](RELATIVITY.md).

## Verdict · conditional conversion, real restriction on a lift

At upstream `02617fb634d5f106eee3da2daedf8ab296c72378` (subtree
`7b8736a85ba4f2066972d6a08726605353ce18c8`), **require G on regular
patches if both PP load formulas must agree throughout**. The sources
do not establish that every rotational velocity admits such a chart,
or that initial G propagates. Keeping the velocity ledger alone leaves
AT13 an additional branch restriction. This is an audit of statements
and exact implications after `42454a3`, not a Lean build.

### What is being called orthogonal?

* [PP 103–124](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L103)
  introduces “orthogonal conjugate components” of velocity, defines
  the spatial wedge by minors, then says **“For orthogonal Clebsch
  surfaces”** at the norm conversion. The two gradients are not two
  of the velocity summands. [PP 151–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L151)
  uses the rotational speed first and the radius rewrite second;
  the [diagonal lock](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213)
  inherits that qualification. [Induction](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1849)
  advances the wedge, not its two factors separately.
* [Cavitation Mechanics 781–794](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L781)
  gives an actual compatible **straight shaft**. Write `Ω₀` for core
  spin, `τ` for neck twist. Off axis with `Ω₀≠0`, radial `∇λ` is
  perpendicular to `∇β=eφ/ρ−τ e_s`. Thus `rΩ²=ρ²/4` (squared
  Clebsch radius), `|Ω|²=Ω₀²(1+ρ²τ²)` and their product is exactly
  `|λ∇β|²`. Yet `∇h·(λ∇β)=−v_s λτ` need not vanish. The shaft
  therefore supports G but contradicts a universal pointwise
  pairwise-velocity reading of PP if the same channels are identified.
  Its axial confinement calculation uses the axial flow; the full
  rotational velocity also has an axial component. The axis itself
  has a singular phase. [CM's spin energy](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1101)
  uses the direct speed. Neither example supplies a transport law for G.
* [Standalone v6.1 theorem 3a](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L433)
  takes `h_orth` and `h_dlam_ne` as inputs, as do the
  [bridge](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L755)
  and [equation-of-state theorem](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L796).
  The unrestricted expression `alpha_s_sq_clebsch` above that theorem
  is a definition, not an unrestricted equality. The
  [modular imports](../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8)
  instead include the older [three-speed sum](../../repos/asymmetric-tensor/AsymmetricTensor/Model.lean#L409);
  no gradient condition follows from that scalar sum.
  Both [modular](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L241)
  and [standalone](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1192)
  `DynamicClebschFields` supply scale separately and require divergence
  conservation, not G or the ledger equality.

### Exact checks (ours, Euclidean spatial derivatives)

Set `a=∇λ`, `q=∇β`, `g=a·q`, `r=λq`, `b=curl r=a×q`.
Expanding the three squared minors gives, for `|a|>0`,

    |r|² − λ² |b|²/|a|² = λ² g²/|a|² ≥ 0.

Thus the radius substitute undercounts depletion and overstates
`α_s²` by this defect divided by `α c²` for positive α. Equality
requires `λg=0`. At `λ=0` speed equality tests no angle; at `a=0`
the ratio is undefined even if G holds (constant nonzero λ and
`β=y` give nonzero speed). Parallel nonzero gradients can lose the
entire speed squared. On a regular patch with `λ≠0`, matching the
two formulas through **second** time order only forces `g=g_t=0`:
the second defect derivative there at `g=0` is `2λ² g_t²/|a|²`.
To force `g_tt=0` by this route requires fourth-order agreement
(`t⁴` coefficient `λ² g_tt²/(4|a|²)` once both lower jets vanish).

**Chart test.** Starting with `(λ,β)=(x,y)` on `x>0`, changing
β to `y+kx` keeps b but adds `d(kx²/2)` to the rotational one-form
and increases speed squared by `k²x²`. Compensating in h preserves
the sum, not the separate budgets. [PP's U(1)](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1022)
leaves both scalars alone. Even at fixed r take instead

    β′ = ∫₀ʸ exp(t²s) ds,    λ′ = x exp(−t²y).

Then `r′=x e_y`, `b′=e_z`, but `g′=−xt²`: initial G and its first
derivative hold and the second fails. With constant positive scale
and coupling and zero slip, [U_hat](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L846)
is constant because it uses only spatial minors. This passes the
bundled divergence condition even as the chart loses G. It does
not impose both ledgers. The original chart still works.

**Existence test independent of labels.** Locally where `r≠0`, an
orthogonal representation exists iff

    r·b=0,     curl W=0,     W=(r×b)/|r|².

Indeed `b=∇log|λ|×r` and G force `W=∇log|λ|`. Conversely integrate
`W=∇L`; then `W×r=b`, so `exp(−L)r` is curl-free and gives `∇β`,
with `λ=exp L` and G. This is local, with no period or boundary
claim. A nonzero wedge ensures the radius denominator here is regular.

### AT13 · loss of existence versus loss of a chosen chart

For `r=J∇ψ` planar, `W=R∇ψ`, `R=Δψ/|∇ψ|²`; test `dR∧dψ=0`.
In the [free bath reduction](AMT-NONAXIAL-RATE.md) take Cartesian
`ψ±=±x+M(y,t)`, `M_tt=M_yy`, `M(y,0)=−log cos y`, `M_t(y,0)=0`
on `0<y<π/2`. Write `p=tan y`, `d=1+p²`. Initially `b_z=d`,
`R=1`, `R_t=0`. Since `M_tt=d`,

    R_tt=(d″−2p d′)/d=2d,     ∂y R_tt=4pd ≠ 0.

Both signs lose **every** orthogonal chart, even though their loads
agree forever locally (`|r±|²=1+M_y²`, common slip). Thus G is not
necessary for equal futures. In contrast `M=−log cos(y±t)` gives
`R=1` throughout with nonzero slip. Neither test assumes PP's full
nonlinear dynamics. In particular slip perpendicular to b is automatic;
slip perpendicular to r is not.

For actual **unequal** futures the [polar control](AMT-PLANAR-GRADIENT-REVIEW.md#signed-controls)
has normalized contrast acceleration `−8s²d` despite both lower
compatibilities. Requiring G through second order on **both** lifts
excludes it. [AT13](AMT-PLANAR-GRADIENT.md) and its
[paired classification](AMT-PLANAR-GRADIENT-REVIEW.md#the-remaining-equation-fixes-the-wave)
then give a common local load and a traveling mean wave for distinct
regular planar lifts with equal open-slice `(e,b,D,D_t)`, nonzero
wedge and nonvanishing difference. They do not select the hidden
sign, establish propagation for arbitrary single data, or close the
three-dimensional theory. A law claiming the radius identity must
provide compatible evolution or restrict its data and prove preservation.
