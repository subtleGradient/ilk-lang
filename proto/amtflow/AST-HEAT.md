# Can retained heat move the cone without preloading rest?

**Yes locally, with a change to R1 in a field.** A material wave
freezes advected heat and memory in its principal part. Their accumulated
values still change the optical metric. Cold shear can start this process;
isotropic compression alone cannot. With no incident or initial Maxwell
field the geometry can change but the field stays zero. The construction
has a local causal symbol, not a global law through all loads.

## Freeze · 2026-12-12

Before code or checks. **OURS**, local intact-law discriminator, not
[admission](RELATIVITY.md). Keep [SC-1 R1](SC1-RELAX.md) in η and
the [constant pullback Maxwell action](AST-DRIFT.md#4-post-freeze-counterexample-to-a-broader-exclusion)
with constant normalization. Replace its coefficient by `c(χ)γ_AB`,
γ the covariant natural body metric, χ retained heat per conserved
label. Require `c(0)=0`, `c≥0`. Use `c=χ` in R1 dimensionless units
as an unfitted witness, not a measured scale. Both masses, `α=1/137`.

* Derive the η current, momentum and heat exchange by varying **all**
  metric inputs. Predict a field-dependent heat denominator. Challenge
  unmodified R1 memory for negative heat production; if it fails, test
  the same mobility acting on total conjugate force. Check fixed-flux
  energy and noncoaxial memory variations as well as zero field.
* Predict advected variables escape [strain rigidity](AST-UNLOADED.md)
  at principal order. Reduce Gauss, coordinate shift, physical elastic
  and internal blocks including zero-speed separation. Independently
  check the loaded second variation; seek a local all-normal margin,
  denominator and stiffness failures and a hot zero-field cone failure.
* Test held shear versus compression at zero field and cold rest.
  Separate moving geometry from generation of Maxwell field. State
  clock, irreversibility and source costs. Exact rational identities
  and counterexamples, no evolution campaign or fitted law.

## 1. Two metrics and one energy ledger

Use [R1 notation and rates](SC1-RELAX.md#2-state-and-algebraic-rates)
with background η, signature `−+++`. Denote the mass by `m₀=1/2,1`,
the optical metric by m, the natural target by N and proper derivative
by `D=u·∂`. In R1 units

    Ψ=dψ,  Ψu=0,  η(u,u)=−1,  h=Ψη⁻¹Ψᵀ,  s=√det h,
    N=s^(2/3)h⁻¹,  Y=γ⁻¹N,  μ=αs²,  Φ=(tr Y−3)/2,
    e=(m₀+χ)s+s²/2+μΦ,           det γ=1,  γ>0,  χ≥0,
    m=η+c(χ) ΨᵀγΨ,   V=√(−det m)/√(−det η),
    ℒ=−e−κ V F_μν F_m^μν/4,     dF=0,  ∂_μ(V κ F_m^μν)=0.

Use Cartesian η coordinates; subscript m raises **both** field indices
with m. `γ_AB` is covariant: under unit-volume relabeling by R it becomes
`R⁻ᵀγR⁻¹`. Using its inverse here would make the cone label dependent.
The last line defines reversible derivatives at fixed internal state,
not Euler equations varying χ and γ freely. The examples use `κ=α`,
`c=χ` after normalizing energy per label, with no fitted constants.
The heat-to-geometry law is an additional assumption.

In η material rest let `P=Ψ_spatial`, `H=PᵀγP`, `M=I+cH`. Then
`m=diag(−1,M)`, `V=√det M`, and the squared null **normal** speed is
`r²(n)=nᵀM⁻¹n` for η-unit n. Material proper time agrees for both
metrics **on u** since `m u=η u`; the R1 clock τ needs no extra factor.
Spatial lengths, off-flow clock rates and volume do not agree. A unit
η-density of conserved labels corresponds to `1/V` per m-volume in
this frame. The mechanical energy, pressure, balance and density stay
η-based. Maxwell rods and clocks would measure unit local light speed;
the comparison with matter uses the same coordinates for both.

## 2. Reciprocal work, not a passive optical display

Write `T_f=V T_Maxwell(m)` with both indices upper:

    T_f^μν=κV(F_m^μρ F_m^νσ m_ρσ − m^μν F_ρσ F_m^ρσ/4).

At fixed F the metric variation of the field action is `T_f:δm/2`.
Therefore define

    J=(c/2) Ψ T_f Ψᵀ,  U=(c′/2) tr(γ Ψ T_f Ψᵀ),  d=s−U,
    Π_eff=Π_R1−c γ Ψ T_f,          Π_R1=∂e/∂Ψ.

Vary η at fixed labels, memory and heat. Since `δm=δη` in that variation,
the **total upper η current** is `T=T_R1+T_f`, lowered with η for
translation balance. In η rest `T_R1` has energy e, zero momentum
and spatial momentum flux `(s²/2+μΦ)I−μ dev(s^(2/3)H⁻¹)`.
This already includes heat inertia; keep `T_f⁰ⁱ` as well as its stress.
In a canonical calculation the outer-label momentum correction converts
the field's m-lowered index to η. Do not add that correction a second time.

Maxwell's equations imply
`∂_μ(T_f^μρ m_ρν)=T_f^ρσ ∂_ν m_ρσ/2`. Expand m, commute label
derivatives and combine with [R1 momentum](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter):

    ∂_μ T^μ_ν = Ψ^A_ν ∂_μ Π_eff,A^μ
                + (J−e_γ):∂_νγ − d ∂_νχ.

Use the three u-orthogonal projections of this balance, including
spatial γ and χ gradients. The fourth projection requires

    d Dχ = (J−e_γ):Dγ = tr(A L),
    L=γ⁻¹Dγ,     A=dev(μY/2 + Jγ).

In particular the denominator is **not s**. Independent check at fixed
P, magnetic flux B (`F_xy=B_z` cyclic) and electric displacement
`𝒟=κV M⁻¹E`, `E_i=F₀i`: the η field Hamiltonian is

    W=T_f⁰⁰=(𝒟ᵀM𝒟/κ + κ BᵀM B)/(2V).

Its derivative is `−J:δγ−U δχ`. Holding E fixed instead of 𝒟 would
give the wrong thermal derivative. At `c=0` a nonzero `c′` still matters.

### A failure of the unmodified memory equation

Keeping `τL=dev Y` gives the old nonnegative loss **plus** `J:Dγ`
on the right. At positive c the latter can be linear in small signed
shear while the loss is quadratic. The exact example uses `χ=5/4`,
`γ=I`, `P=I+g e₁e₂ᵀ`, `g=2(1+χ)u₀/(χ−u₀²)`, `u₀=1/1000`,
`E=(0,0,1/5)`, `B=(1,−1,0)`. The denominator is positive but
`tr(A L_R1)<0`. Keeping the original heat rate instead breaks energy
balance. Arbitrarily weak nonzero field stress can win by taking
the strain sufficiently close to relaxed at fixed positive c.

**Proposed repair:** retain R1's mobility but drive it by the total
force. On `d>0` use

    L=2A/(μτ),     Dγ=γL,     Dχ=2 tr(A²)/(μτ d).

Both terms of A are self-adjoint in γ. Thus the rate is symmetric,
trace-free in the memory frame and produces nonnegative heat. With
specific entropy `ζ′(χ)>0`, `∂·(sζu)=sζ′ Dχ≥0`. The effective
fixed-flux thermal derivative per label is `d/s`; this is not a
calorimetric temperature prediction. The repair changes the relaxation
target in a field. It reduces exactly to R1 at `F=0`. Preserve positivity
and finite rates as domain requirements; no continuation through `d=0`
is supplied.

## 3. Why the strain obstruction does not apply

Use first-order compatible variables Ψ, F, five memory components
and χ. The rates contain no gradients on their right sides. A variation
of u multiplying an existing internal gradient is lower order. The
principal matrix is triangular: derivatives of the internal variables
enter momentum and Maxwell, but the reverse block vanishes. The
internal diagonal is `(u·k)I₆` after dividing by the regular rates'
coefficients. At `u·k≠0`, `δχ=δγ=0`. This is **not** replacing
accumulated heat by a function of instantaneous h.

Write `δΨ=z⊗k`, `ξ=c Ψᵀγz` (covector), `w=m⁻¹ξ`. The metric variation
is `k⊗ξ+ξ⊗k`, with no derivative of c or γ in this block. Shift the
potential by `i_w F`, as in [AST-DRIFT](AST-DRIFT.md). For the second
variation, a linear coordinate pullback by `I+ε w⊗k` reproduces the
field variation exactly and has determinant `1+ε k·w`. The true
metric differs from that pullback at order ε² by

    ε² (c zᵀγz − ξᵀm⁻¹ξ) k⊗k.

The coordinate part contributes no second derivative. The mixed block
vanishes for all k by the Maxwell flux identity. For `z=P a`, the
remaining quadratic form added to the mechanical pencil is exactly

    (aᵀ B_c a) T_f^μν k_μ k_ν,       B_c=I−M⁻¹≥0.

The shift is a congruence, not potential gauge. Restore Coulomb gauge
by adding a multiple of k. At nonzero spatial normal the scalar pivot
is `κV nᵀM⁻¹n>0`; eliminating it leaves two Maxwell polarizations at
`v=±r(n)`. At zero speed the shifted electromagnetic spatial block is
invertible on the physical transverse space. With internal amplitudes
present, Gauss also solves for their induced longitudinal electric
response; it imposes no independent propagating scalar. In a first-order
description use transverse magnetic flux and electric displacement,
enforcing both divergences and label curl. If the static mechanical
block is invertible too, solve the static wave equations for the
response to each internal amplitude. The six advected modes are then
semisimple, not a Jordan chain hidden by freezing.

### A local all-direction domain

Let `M₀,Q₀(n)` be the hot [SC-1 inertia and acoustic matrices](SC1-CONE.md)
in spatial displacement variables. For `k=(−v,n)` the reduced material
pencil is

    v²(M₀+W B_c) − 2v T_f⁰ⁱ n_i B_c − [Q₀(n)−T_fⁱʲ n_i n_j B_c].

Require positive d, positive inertia and positive bracket for every n.
The symmetric quadratic pencil then has a positive energy linearization
(stiffness and inertia on the diagonal). At both `±r` the correction
is nonnegative by Maxwell null energy in m. Thus the strict cold-field
margin `r² M₀>Q₀` at the **current heat** suffices: each scalar
polarization polynomial has one root on each side of zero and is
positive beyond these endpoints. These statements give uniform
directional margins on compact subsets with strict inequalities.

For example, sufficient scalar tests with `λ_min,max` denoting extreme
eigenvalues and `Q_min,max` taken also over n are

    λ_min(M₀)/λ_max(M) > Q_max,
    Q_min > W λ_max(B_c)/λ_min(M),
    s > |c′| W tr(M⁻¹H)/2.

They use `−W M⁻¹ ≤ T_f^ij ≤ W M⁻¹` in rest coordinates. At cold
identity and zero field the bounds reduce to `m₀+1>1+4α/3`,
`α>0`, `1>0`. Continuity gives a relative neighborhood with χ≥0,
both signs of density and shear perturbation and small fields for
both masses. This is a frozen local symbol result, not a proof of
an invariant domain, nonlinear signal support or relaxation stability.

## 4. Excitation and first exits

* **No field required to move geometry.** Holding a cold simple shear
  `P=I+g e₁e₂ᵀ` with initial `γ=I` and `F=0` gives positive `Dχ`
  for `g≠0`. [R1 held relaxation](SC1-RELAX.md#2-state-and-algebraic-rates)
  yields `χ_final=αg²/2`, `γ_final=N`, `H_final=I` and
  `r_final²=1/(1+χ_final)` at s=1. During a sufficiently small
  smooth shear from rest the same positive source starts once elastic
  shear appears; the held formula counts only the specified initial
  stored strain. Pure isotropic loading from relaxed rest leaves
  `Y=I`, χ zero and m flat. The change is irreversible, advected,
  and costs mechanical work. No spontaneous classical field generation:
  Maxwell remains homogeneous in F, so zero data and zero incoming
  field stay zero in a regular unique evolution. A probe supplied
  separately can detect the delay.
* **Thermal singularity.** At identity, χ zero, pure magnetic field,
  `d=1−κ|B|²/4`. With `κ=1/137`, `B=(22,8,0)` gives exactly zero.
  Even zero numerator then fails to determine the heat rate. Larger
  fields can reverse the thermal sign while the frozen pullback
  correction is still zero.
* **Stiffness first on another path.** At relaxed identity `χ=5/4`,
  `A₀=1+χ`, `B=(0,0,b)`, E zero, a transverse label wave normal to
  B has stiffness `α−Wχ/A₀²`, `W=κb²/(2√A₀)`. It is positive at
  `b=3` and negative at `b=4`, with `d=1−W/(2A₀)>0` at both.
  Here Poynting flux vanishes, so the negative stiffness gives an
  imaginary speed. A thermal guard alone misses this exit.
* **Even without a field**, relaxed `s=1` gives longitudinal margin
  `(m₀+χ+1)/(1+χ)−(1+4α/3)`. It reaches zero at
  `χ=3m₀/(4α)−1` and is negative above. Added heat slows the
  mechanical front in η units but the optical front eventually slows
  more. These are state-space failures, not claims that a launch can
  reach them. Stop at the first unresolved boundary; no clipping.

## Scope and replay

The [CM shear time and R1 source costs](SC1-RELAX.md#1-inputs-and-choices)
remain. The optical metric, its identification with measured light,
the independent Maxwell field and the field-driven memory rate are
additional hypotheses. This is not [PP load accounting](AST-RING.md):
heating need not track instantaneous slip, and shear can make the
spatial cone anisotropic. There is no heat sink, return to cold rest,
particle mechanism or independently admitted solver here.

[Module](shatter/ast_heat.py) · [checks](shatter/ast_heat_check.py)
· freeze `a126c32`. Five exact checks passed on tosh in 1.483 s,
including noncoaxial relabeling, the gauge-improved translation current,
fixed-flux Hamiltonian derivatives, shifted Hessians, null and static
Gauss controls, and the signed failures above.

```sh
tools/ilk-remote --lane amt-split-resume --no-merge tosh -- nice -n 15 ilk-python proto/amtflow/shatter/ast_heat_check.py
```
