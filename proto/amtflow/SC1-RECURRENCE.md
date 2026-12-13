# SC-1 + R1 · can a localized flow recur?

**No recurrent mechanical lump under the hypotheses below.** In smooth
intact SC-1 + R1 on flat full space, a localized state periodic up to a
translation has the background velocity and density everywhere. At rest it
can retain **arbitrary static heat**, with relaxed memory. For a nonzero
translation per period relative to that background, even the localized heat
must vanish if it recurs with the state.

This is an analytic exclusion for **our proposed closure**, not for AMT
generally. It answers the open uniqueness question in
[AMT-LOCALIZE L3](AMT-LOCALIZE.md#3-an-exact-static-family-isobaric-heat-spots-l3)
in a specified class. The new step is a second, kinematic divergence
identity after heat production vanishes. A stress trace argument alone
leaves a label-deficit loophole. No neutrality, zero heat, vanishing
vorticity, rest frame of the pattern or selected length is assumed.

## 1. Domain and statement

Use signature `−+++`, `c=1`, Minkowski space, and the unforced, uncoupled
[R1 equations](SC1-RELAX.md#2-state-and-algebraic-rates) with finite positive
relaxation time, `α>0`, proper label density `s>0`, compatible spacelike
label gradients `Ψ=dψ`, positive unimodular memory `γ` and `χ≥0`. Assume
classical solutions (in particular `u` twice continuously differentiable),
no cuts, sources, interfaces or singularities. In the far-medium lab frame
`u→U=(1,0,0,0)` and `s→1` at spatial infinity. The far medium is cold.
Write `u=(Γ,q)` with `|q|²=Γ²−1`, **not** three-velocity, and `z=u−U`.

For some `T>0` and fixed `v`, suppose the Eulerian fields `u,s,χ` repeat:
`f(t+T,x+vT)=f(t,x)`. In fact only the return of `u` and the lab heat
density `H=sχΓ` is needed. The material labels need not recur. Include
stationarity, lab periodicity, rigid travel and breathing in translating
coordinates. No boost of the nonvacuum background is made.

For `y=x−vt`, let `A_R` be the spacetime shell `0<t<T, R<|y|<2R`.
Sufficient tail conditions, with ordinary Euclidean component norms:

    ∫_{A_R} H = o(R),                  ∫_{A_R} |z|² = o(R²).

Finite spacetime integrals of both suffice. Section 4 gives a natural
relative-energy criterion. The weaker shell tests allow some infinite
totals; neither requires the stress deviation or first moment to be in L¹.

## 2. Irreversible heat implies shear-free motion

The exactly conserved label current is `su`. With `D=u·∂`, R1 gives

    ∂μ(sχ u^μ) = s Dχ = Q = αs² tr[(dev Y)²]/(2τ) ≥ 0,
    Y = γ⁻¹ C,       C = s^(2/3) h⁻¹,       h = Ψ η⁻¹ Ψᵀ.

Integrate against a smooth nonnegative cutoff `φ_R(y)` equal to one for
`|y|≤R`, zero for `|y|≥2R`, with derivatives of orders one and two bounded
by constants times `R⁻¹,R⁻²`, including time derivatives. End terms cancel
by translation. The absolute shell term is at most
`const (1+|v|) ∫_{A_R} H/R`, since `|q|≤Γ`. It tends to zero. Every
compact interior therefore has zero production. `Y` is similar to a
positive symmetric matrix of determinant one, so `Q=0` forces `Y=I`,
`γ=C`, `Φ=0`, `Dγ=DC=0`, `Dχ=0`. This is not `χ=0`.

Let `A^μ_ν=∂νu^μ`, `θ=tr A`. At any event choose a fixed inertial frame
instantaneously at rest with the material. Normalization makes the top row
of `A` zero. Write its spatial block as `B=θ I/3+Σ+Ω`, symmetric trace-free
shear rate `Σ` and antisymmetric rotation `Ω`. The acceleration column
is free. Compatibility and `Ψu=0` imply `DΨ=−ΨA`. Thus with `Ψ=(0,P)`,

    Dh = −P(B+Bᵀ)Pᵀ,          D log s = −θ,
    DC = 2 s^(2/3) P⁻ᵀ Σ P⁻¹.

Consequently `Σ=0`. Instantaneous zero stress without sustained relaxation
would not give this conclusion. Rotation and expansion are still possible
at a point.

## 3. A second divergence excludes both expansion and rotation

Define `F^μ=z^μ θ−z^ν∂νu^μ`. Commuting ordinary derivatives cancels the
second derivatives. Since `U` is constant,

    ∂μ F^μ = θ²−tr(A²) = 2θ²/3 + ‖Ω‖² − ‖Σ‖² =: K.

The norms are spatial Frobenius norms in the instantaneous rest frame.
The acceleration column drops out of `tr(A²)`. This flat kinematic
identity is of Raychaudhuri type; the sign is **not** definite before
the R1 step. To avoid assumptions on velocity derivatives in the tail,
use `w=φ_R²` and `F^μ=2z^μ θ−∂ν(z^μ z^ν)`. Exactly,

    ∂μ [ w F^μ + (∂ν w) z^μ z^ν ]
      = w K + 4φ_R θ (z·∂φ_R) + z^μ z^ν ∂μ∂ν w.

Integrate over the period. The entire time-boundary current cancels,
including the moving-cutoff derivative. Bound the mixed term in absolute
value by `φ_R² θ²/3 + 12(z·∂φ_R)²`. With `Σ=0` this yields

    ∫ φ_R² (θ²/3 + ‖Ω‖²) ≤ const(v,φ) R⁻² ∫_{A_R} |z|² → 0.

So `B=0` everywhere. In lab indices only acceleration can remain:
`∂νu^μ=−a^μ u_ν`, `a=Du`. To eliminate it without assuming geodesic
motion, fix an event and a nonzero constant spatial direction `d`
perpendicular to its `q`. On the entire straight line through that point
at fixed lab time, `d(q·d)/dλ=−(a_spatial·d)(q·d)`. Zero initial value
stays zero. Then `du/dλ=0` on this line. Far rest forces `u=U` at the
event. This is where full spatial extent and the far state matter.

**Remaining fields.** At rest the projected momentum equation is
`∇(s²/2)=0`, hence `s=1`. Now `∂tχ=0`. A static nonnegative smooth heat
spot satisfying the tails is indeed exact, since its stress increment is
zero and `ΔT=χ U⊗U`. For `v≠0`, recurrence makes this spot periodic in
space along `vT`; a nonzero copy repeated indefinitely violates the heat
shell condition (also cold infinity). Thus it vanishes. The compatible
body map is time independent with unit spatial Jacobian in the chosen
orientation and `γ=C`. Static volume-preserving label changes need not be
the identity; globally invertible ones are R1 relabelings, not residual
elastic stress. A heat spot boosted **with the entire medium** moves in
another frame; it is not travel relative to the far medium.

## 4. Lab budgets without assuming label compensation

Here `m=1/2` or `1`. Write `J=T−T₀` with cold rest background,
`n=sΓ−1`, `r=Γ−1`, `δ=s−1`, `N=∫n`, `E=∫J⁰⁰`. `N` is a label excess,
not electric charge. First, without assuming relaxation, define the local
relative energy `R=J⁰⁰−(m+1)n`. In the rotation-free boost from rest let
`B_el` be R1's spatial elastic tensor (similar to `Y`). Boosting
`S=bI−αs² dev B_el` gives

    R = H + n²/2 + s(m+χ)Γr + s²|q|²/2
        + αs² [Φ + 2Φ|q|² − qᵀ(dev B_el)q].

Indeed the boosted energy is `e+(eI+S):qqᵀ`. Since
`λ_max(dev B_el) ≤ 2 tr(B_el)/3` and `2Φ=tr(B_el)−3`,
the square bracket is at least `Φ−2|q|²`. Thus for the R1 value
`α<1/4`, `R≥H+n²/2+s(m+χ)Γr+s²(1/2−2α)|q|²+αs²Φ`.
Finite integrated `R` over the period implies both tail tests if `s` is
bounded below outside a compact region (e.g. uniform far rest), since
`r²≤|q|²`. This argument uses the **combined density** even when separate
`E,N` diverge. Its current `J^{μ0}−(m+1)(su^μ−U^μ)` is conserved;
constancy of a full-space integral still requires control of its flux.

For the following **additional** identities take integrable deviations
and fluxes with vanishing virial shell terms, as in
[L1](AMT-LOCALIZE.md#1-lab-identities-for-moving-candidates-l1).
Use period means inside spatial integrals. There is no imposed sign on
`N`. The lab scalar trace gives

    ∫⟨ δ(s+1−m) + 2αs²Φ − χs ⟩ = v·P−E = −(1−|v|²)E.

Symmetry yields `P=vE`; it does not imply `E>0` for background-subtracted
matter. Note `χs` here, not `H`. After `Q=0`, set `W=s(m+χ+s)`. The
label and heat dipole balances give `∫⟨sq⟩=vN` and
`∫⟨sχq⟩=v∫H`. Subtracting both advected currents leaves

    v (E−(m+1)N−∫H) = ∫⟨[WΓ−s(m+1+χ)] q⟩.

The spatial pressure virial has a useful completion after relaxation:

    V = tr₃ J − 3n = 3(s²−1)/2 + W|q|² − 3n
      = 3/2 (δ+2sr/3)² + s(m+χ+s/3)r² + s(2m−1+2χ)r ≥ 0,
    ∫⟨V⟩ = |v|² E − 3N.

Thus a stationary or lab-periodic profile with `N≥0` must have `N=0`,
`s=1,q=0`; heat is unrestricted by this balance. A nontrivial stationary
mechanical candidate would need **negative** `N`. Rarefaction at rest
actually makes `tr₃J<0`, so one cannot just drop that budget. For moving
profiles even `N=0` leaves the `|v|²E` term. The kinematic proof in §§2–3
closes both gaps without these stronger integrability assumptions.

For example, with positive orientation `sΓ=det ∂xψ`. A compact perturbation
of the identity has `N=0` by the Jacobian boundary formula. Pointwise
approach to identity alone does not suffice: a radial map with image
radius `(ρ³+b(ρ))^(1/3)`, `b=0` near zero and a small constant `b∞`
outside a shell, has displacement `O(ρ⁻²)` yet `N=4πb∞/3` by volume
change. Either sign is possible with positive derivative. This is a
kinematic datum, not an equilibrium. A deficit in a moving observation
window may also be compensated by an outgoing shell. Neither the window
nor that whole transient is an isolated recurring solution. No independent
electromagnetic charge or compensating field is included in this law.

## 5. Recurrent returns and escapes

* **Beyond exact periods.** On a smooth forward solution suppose along
  `t_j→∞` the two finite integrals `∫H` and `∫F⁰` return to their initial
  values. They are translation invariant; `F⁰=z⁰∂i uⁱ−zⁱ∂i u⁰` needs
  only spatial derivatives. For example strong returns of `H` in L¹
  and `z` in H¹ up to shifts suffice. Require the same shell bounds on
  each finite slab with stationary cutoffs and finite endpoint `∫|z|²`.
  First `∫₀^{t_j}∫Q=∫H(t_j)−∫H(0)→0`, forcing `Q=0`. Then the cutoff
  inequality holds with the additional final-minus-initial `∫F⁰` term
  as `R→∞` (the endpoint cutoff-gradient term vanishes). Taking each
  finite slab limit first, then `j→∞`, forces zero expansion and rotation
  on every compact slab. Same static conclusion. This is not inferred
  from a recurring shape or a subsequence converging only locally.
* **Heat need not share the pattern** if `u` and the production `Q` recur
  up to translation and total heat remains bounded forward with vanishing
  heat flux at infinity. A positive production integral in one period
  repeats indefinitely, impossible. Then §3 applies to recurring `u`;
  static heat may remain independently of the pattern's nominal velocity.
* **Limits.** Dipole-sized velocity tails `O(|x|⁻³)` pass the squared
  velocity test, though absolute momentum may diverge. Heat `O(|x|⁻²)`
  is borderline for this cutoff; no conclusion from that rate alone.
  Nonvanishing boundary supply, a heat wake outside the return norm,
  shocks, vacuum, curved spacetime, additional forces or altered memory
  and heat laws require new arguments. A force changing only momentum
  balance cannot by itself evade the kinematic zero-flow step while all
  its hypotheses hold, but it could support a static pressure gradient.
  No convergence, lifetime, orbital stability or generic formation follows.

## Exact controls

Freeze `03f14a2`, [checker](shatter/sc1_recurrence_check.py) `83bc6a7`,
[receipt](shatter/sc1_recurrence.jsonl), tosh 2026-12-12, exit 0. All
72 rational budget cases and 18 kinematic jets passed. The tests compare
the full R1 tensor against the scalar and relative identities, and
differentiate the improved cutoff current with mixed time/space terms.
They check algebra, not existence of a solution or the limiting argument.

```sh
tools/ilk-remote --lane amt-recurrence --no-merge tosh -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/sc1_recurrence_check.py
```

**Draft for Binyamin, unsent.** Our intact relaxation model permits
stationary stored heat but excludes localized periodic flow under isolated
full-space conditions. The obstruction uses the conversion of shear into
retained heat and the resulting shear-free motion. Which part of that
closure should change if circulation is to recur without external supply?

## Preregistration · 2026-12-12

Analytic work, OURS, on [the R1 law](SC1-RELAX.md), not a claim about
other AMT closures. [AMT-LOCALIZE](AMT-LOCALIZE.md) L1–L3 give budget
identities and static heat spots but explicitly leave uniqueness open.
Before executable checks:

1. Test the proposed exclusion for smooth localized full-space lab-periodic
   or translation-periodic flows: integral heat balance forces `Q=0`,
   compatible gradients and stationary natural memory force shear-free
   kinematics, then a spacetime divergence controls expansion and rotation.
   Try absorbing the first-derivative shell term using a squared cutoff
   instead of assuming integrability of stress moments. Give explicit
   flux/decay hypotheses, an extension or limit for nonperiodic returns,
   and retain static heat, label freedom and moving backgrounds correctly.
2. Independently derive the lab trace, label, heat and energy budgets and
   complete squares for the relative pressure virial. Do not set the label
   excess or heat to zero. Distinguish global compensation from a local
   window. Identify where a trace-only argument fails.
3. Exact rational controls for both SC-1 masses: compare boosted R1 tensors
   to scalar and spatial traces, heat/label subtractions and completed
   squares. Include nonneutral rarefaction, translation, static heat and a
   failure of an unjustified sign. Test the compatible-gradient derivative
   against rest-frame shear on boosted, accelerating, expanding and rotating
   jets, and the divergence and twice-integrated cutoff algebra including
   indefinite shear and the moving time derivative. Require exact equality
   and correct nonzero counterterms. No trajectory or campaign. Preserve
   failures; local controls do not prove a global theorem.
