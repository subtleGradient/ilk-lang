# Can PP h carry the static scalar tail?

## Freeze ST1 · analytic only

At `02617fb` test whether h already supplies the positive radial branch
of [B1](AST-BOUNDARY-MASS.md). Require a gauge-independent scalar,
identified Cauchy data and longitudinal mode count, reciprocal energy
and causal principal part, and a regular stationary source reachable
from neutral rest by compact mechanical driving. Predict that matching
the exterior tensor alone passes but a localized shift-invariant
derivative coupling cannot sustain its monopole. Try to defeat that
prediction with a smooth charged ball, conserved material current,
outgoing pulse and compensating flux. Exact identities in flat physical
η, no numerical tolerance or campaign; missing source or cone is a
block under [relativistic admission](../../.tasks/task-shatter-relativity.md).

## ST1 result · the profile works, the identification fails

**PP h is a candidate coordinate for existing sound. It does not supply
a gauge-independent canonical stress or a stationary scalar source.**
Even granting that stress, regular localized derivative coupling gives
zero static monopole. These are separate obstructions.

### What the pinned h carries

* [PP 101–107](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L101)
  uses spatial Euclidean `d`: `∇h` is longitudinal velocity, so h has
  units length²/time, distinct from the action constant at the end of
  the [boundary argument](AST-ISOCHORIC.md). [Lean 1194–1206](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1194)
  has a scalar field and [1251–1256](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1251)
  actually includes its **spacetime** differential in a Clebsch
  covector. But the conserved U there takes independent admittance,
  slip and Clebsch gradients, no h. Vary h alone with these fixed:
  the constraint cannot detect even an arbitrary time history.
* [PP dressing](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1022)
  and [Lean 6194](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L6194)
  preserve the sum under `h→h+χ, s→s−∇χ` for slip s. From zero,
  this generates nonzero separate squared loads but zero total velocity.
  Enforcing [solenoidal slip](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1849)
  restricts residuals to `Δχ=0`; regularity and decay on all space
  remove spatial freedom, whereas `χ=b/r` survives on an exterior
  absent inner data. Even `χ(t)` changes a proposed kinetic energy
  without changing PP's spatial fields. Fixing phase at infinity and
  specifying the split can select a representative; neither proves a
  local gauge-invariant energy. A genuine temporal compensator or
  physical phase clock needs a law. Global constant shift below is a
  weaker symmetry than PP dressing.
* In the printed rest basis with only h loaded,
  [PP 250–263](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L250)
  gives `P=ρτ|∇h|²/2`, equal spatial stresses `P/(1−P/Pc)`,
  and [no h mixed slot](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L180).
  Neither the energy current nor momentum density of a traveling scalar
  follows. Literally conserving these entries alone would require
  `∂t P=0` and spatially constant stress in the intact domain.
  The transverse wave derivation at PP 1849 does not cure this.

### Grant a physical scalar instead (OURS)

Use `x⁰=ct`, signature `−+++`, dot `=∂₀`, `Z>0`,
`L=−Z(∂h)²/2`, `Z□h=−S`. Then

    T^{μν}=Z[∂^μh ∂^νh − η^{μν}(∂h)²/2]
    T⁰⁰=Z(ḣ²+|∇h|²)/2,   T⁰ⁱ=Tⁱ⁰=−Zḣ ∂ᵢh
    ∂μT^{μν}=−S ∂^νh .

Matter including interaction must take the opposite four-force;
scalar power per x⁰ is `Sḣ`. Compact support propagates within the
physical null cone for the free wave. Static `h=h∞+b/r` gives
`(T⁰⁰,p_r,p_t)=(P,P,−P)`, `P=Zb²/(2r⁴)`, no energy flow.
Thus `Zb²=2A`, `E_ext=4πA/R`; taking `Z=ρτ` matches the printed
gradient coefficient **once**, not an additional store. Both signs
work. The required charge `Q=−Z∮∂ᵣh dA=4πZb` has magnitude
`√(32π²ZA)`; nothing here selects it. [B1](AST-BOUNDARY-MASS.md)
still requires integrated compensating stress `+E_ext I/3`.

**One sound pair or two?** As an exact rest tangent control set `c=1`.
For irrotational barotropic motion with enthalpy density w, sound speed
`0<a≤1`, `v=∇h`, linear energy and momentum conservation give

    δė=−w Δh,    wḣ=−δp=−a²δe,    ḧ=a²Δh

after fixing the spatial constant. The conserved quadratic wave energy
is `w(|∇h|²+ḣ²/a²)/2` with flux `δp v`. Here the time derivative
is already compression; the two initial data replace longitudinal
velocity and density at nonzero wave number. Canonical coefficients
require `a=1, w=Z` in these units. Even then wave energy is not the
full material tensor: material energy flux starts at `w v`. A steady
radial material tail would also carry conserved label flux
`4πr² nγv_r`, constant and zero at a regular center, incompatible with
nonzero b for positive n. A phase gradient without transport changes
that identification. Adding a free wave alongside sound adds a second
pair unless a propagated constraint removes it.

**Principal test.** An algebraic source in undifferentiated second-order
fields need not change their highest derivatives. A current built from
first derivatives generally does. For example in the material rest
frame, normalize two kinetic terms to identity and add
`−g ∇H·∇ψ` to canonical H and sound ψ (spatial contraction with the
rest projector). Reciprocal variation gives squared speeds from
`(λ−1)(λ−a²)−g²=0`. At `λ=1` this is negative for any nonzero g:
even `g²<a²` with positive energy has a superluminal root. At zero
mixing both cones return. More generally a positive kinetic matrix K
and gradient matrix D without mixed time-space derivatives require
`K−D≥0`; a saturated diagonal forces that entire difference row zero.
Matched kinetic mixing can evade this example. No generic coupled
cone follows from the bare □; a proposed law needs its own constrained
symbol on loaded states.

### Flux test and countercontrols

For exact derivative dependence write
`J^μ=Z∂^μh+B^μ`, `B^μ=−∂L_int/∂(∂μh)`. Then

    ∂μJ^μ=0,    S=∂μB^μ,
    −Z∮∂ᵣh dA = d/dx⁰ ∫ball J⁰ dV + ∮Bʳ dA .

This is a local identity on any regular ball. In stationarity with
localized mechanics (`∮Bʳ→0`) the monopole vanishes, even without
spherical symmetry. The same holds on time average for bounded
interior charge and vanishing mean mechanical flux. For
`B^μ=g n u^μ` with conserved labels and constant g the coupling is
even a boundary term: no bulk source during driving either. A varying
coefficient can radiate. A persistent compensating `Bʳ=Zb/r²` outside
would evade the inference but needs its own extended carrier, stress
and energy. An excised center with imposed flux or secular storage of
J⁰ also changes the test. Shift symmetry alone is not the no-go.

* **Charged control.** A point source gives divergent energy as `R→0`.
  Instead prescribe `S=S₀(1−r²/R²)²` inside R, zero outside (C¹).
  Then `h′=−S₀(r/3−2r³/(5R²)+r⁵/(7R⁴))/Z` inside,
  `Q=32πS₀R³/105` and `h′(R)=−Q/(4πZR²)`. Matching the additive
  constant gives finite regular energy. A smooth compact bump works
  by the same integral. This inserts a source, e.g. `+hS` in L,
  breaking ordinary shift for fixed nonzero total S; it supplies no
  mechanism for the supporting matter. If S is itself a conserved
  charge density, initially neutral isolated data need compensation
  elsewhere; opposite separated charges have no far monopole. A
  general scalar source need not obey such a conservation law.
* **Outgoing control.** In a free exterior `h−h∞=F(x⁰−r)/r` gives
  `T⁰ʳ=Z(F′²/r²+FF′/r³)`. A compact pulse carries positive integrated
  energy `4πZ∫F′² dx⁰` and leaves zero tail. A plateau `F=b` behind
  a front has no energy flux but requires the above static flux balance
  for as long as it lasts. No compact causal drive sets the infinite
  tail at finite time. The conserved shift integral `∫J⁰` (with no
  boundary leakage) is **not** Q: a static free exterior has `J⁰=0`
  even for nonzero b. Neutrality of that integral alone proves nothing
  about b; regular stationary current balance does.

Thus a new source law or a demonstrated nonlocal-in-extent current
would have to earn the charge, reciprocal exchange and cone together.
No birth or stability inference follows from the exterior match.
