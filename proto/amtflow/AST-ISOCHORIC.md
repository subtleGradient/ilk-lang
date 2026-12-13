# Does skew stress force the continuous velocity to preserve volume?

**No. Correct the source attribution, keep the campaign verdict.**
[PP 1973](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1973)
really does assign `div v=0` to **“the continuous velocity field”**, without
a core, equilibrium or small-speed qualifier in that sentence. It is stronger
than a statement about slip. Calling every such constraint ours, or saying
the author only invokes it at the core, misses this evidence. Its demonstrated
use is a spherical **exterior** flux ansatz. Reading it as restricted to that
calculation is our reconciliation, not an explicit exception in the text.
A literal universal reading is an additional constraint in tension with the
same-field compressive mode. Neither reading derives a time advance or a
pressure projection.

## What the argument actually uses

* [PP 101–112](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L101)
  defines the Euclidean spatial one-form `v=dh+s+λ dβ`, `s=v⊥`;
  [PP 1849–1869](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1849)
  retains a compressive scalar in the symmetric diagonals, then invokes
  solenoidality of **s** for the weak defect-free transverse wave. The
  [intervening measurement and shielding arguments](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1892)
  do not identify the full velocity with s.
* [PP 1968–1992](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1968)
  starts a new forces section. With spherical **flow** symmetry the physical
  tangential components vanish and `∂r(r²v_r)=0` gives `C(t)/r²`.
  A round surface alone gives no such symmetry. Angle-independent components
  still leave `v_θ cot θ/r`; integrated divergence fixes only the mean radial
  flux. Squaring that mean need not give mean pressure. The printed `r⁻⁴`
  uses radial speed alone and constant `ρτ`. [PP 1994–2055](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1994)
  then integrates to infinity, sets `E=2πρτ C²/r`, takes a **transverse**
  period `2πr/c`, imposes `ET=κ`, fixes `C²`, and uses the reduced Compton
  radius to obtain `κ=h`. No sign, source of through-flow or propagation
  of a changed boundary value follows. A regular filled origin forces C=0
  (otherwise flux `4πC` through arbitrarily small spheres); so does a
  stationary impermeable inner sphere. A material moving wall instead
  requires `C(t)=R²Ṙ`. Updating that everywhere instantly is not causal.
* [Standalone Lean v6.1 4855–4885](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4855)
  and [modular WavesForces 231–255](../../repos/asymmetric-tensor/AsymmetricTensor/Applications/WavesForces.lean#L231)
  take `h_v` and `h_P_dyn` as hypotheses. The next theorem takes action,
  period and integrated energy as inputs. [The wave theorem](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4708)
  assumes `h_wave`; [DynamicClebschFields](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1192)
  requires entry conservation with independently supplied admittance and
  no `h_phase_f` in that equation. These are source reads, not Lean builds.

## Strongest skew inference and its counterexample

Use the [metric-rest split](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L166)
in one fixed inertial frame with [PP's matrix](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L195),
constant positive α and Minkowski raising. Skew trace vanishes algebraically;
it is not the trace of the velocity gradient. For smooth skew A,
`J^ν=∂μ A^{μν}` satisfies `∂ν J^ν=0` identically by commuting derivatives.
This neither sets J to zero nor identifies it as material transport.
Even **imposing** `J^i=0` as in §13.1 only propagates `∂t div s=0`
since `J⁰=−α div s`; zero needs initial data or `J⁰=0`. With variable α
the constraint is on `div(αs)`. For full raised `U=S+A` instead, the
temporal conservation equation is `−∂t q−div(αs)=0`, `q=α_s²`.
See [the current audit](AMT-CHANNELS.md) for sign and connection limits.
None removes `Δh+∇λ·∇β+λΔβ` from `div v`. Even exact `Ω=dλ∧dβ`
gives closure `dΩ=0`, not that scalar condition.

**Witness.** Set Clebsch rotation and macro load to zero, `s=b e_z`,
`h=±a R`, `R²=x²+y²>0`, `a,b>0`, `q=1−a²−b²/α>0` with arbitrarily
small loads. Orthogonal channels give the same constant U for both signs;
all raw and raised partial divergences vanish, as do `dA` and J.
Yet `div v=±a/R`. This tests even simultaneous flat tensor conservation
and skew equations, not an evolving material solution. Identifying the
metric rest velocity with the spatial composite would change the split.
An alternative reading `v^i=∂j B^{ji}` for spatial skew B would indeed
force zero divergence, but is not the PP definition. A smooth globally
defined such potential also gives zero flux on a closed sphere by Stokes,
even in a shell; nonzero C needs more than this representation.

## Three inequivalent volume tests

**OURS, conditional on interpreting the radial field as transport.**
In Minkowski coordinates, `u=γ(1,v)` and a conserved positive proper label
density satisfy `u·∂ log n=−Θ`, `Θ=∂μu^μ=γ div v+(∂t+v·∇)γ`.
Steady spherical flow conserves `r² n γ v`, not generally `r²v`.

| Steady radial input | Flat spatial divergence | Proper expansion | Conserved choice |
|---|---|---|---|
| `v=C/r²`, `r²>|C|` | 0 | `−2γ³v³/r` | `n=n∞/γ` |
| `u^r=C/r²`, `v=C/√(r⁴+C²)` | `2v³/r` | 0 | constant n |

The first compresses outward and expands inward. The second would replace
`C²/r⁴` in the speed-squared pressure by `C²/(r⁴+C²)`. Neither tests an
equation of state. Even in flat space the spatial criterion depends on
slicing: for uniform `v(t)` along x, boost by B along x and differentiate
`v'=(v−B)/(1−Bv)` at fixed `t'`. Then `∂x'v'=B v̇/[γ_B(1−Bv)²]`
while Θ at the event is invariant.

**Different current in the paper.** [PP 423–435](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L423)
defines weak shear-free `ρdyn=ρτ v²/2`; [PP 476](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L476)
and [Lean 1593–1602](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1593)
assume continuity in the momentum reduction. For the first profile,
`div(ρdyn v)=−4ρdyn v/r`, nonzero even at the leading retained flux order.
Thus imposing both on the same nonzero steady radial velocity fails.
Separate effective fields or regimes need an explicit bridge.

**Different physical measure.** If rods and clocks instead use
`ds²=−q dt²+q⁻¹(dr²+r²dΩ²)`, write `v=dr/dt`, not local speed `v/q`.
For a radial vector with component v, slice divergence is
`∂r(r²q^(−3/2)v)/(r²q^(−3/2))`. Physical expansion of steady motion is
`∂r(r²q⁻¹uᵗv)/(r²q⁻¹)` with `uᵗ=(q−v²/q)^(−1/2)`, `|v|<q`.
Insert n inside the derivative for the conserved current. Both divergences
have sign opposite C at the frozen loaded points. This tests a stipulated
coordinate-speed load map, not a decision on [physical cones](AST-CONES.md).

## Compatibility with compression

[CM 142–167](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142)
uses displacement dilation and a longitudinal elastic term, distinguishing
an isochoric shear wave. Its quoted `K/ρτ` bulk speed squared differs from
the displayed operator's longitudinal `(K+4μ/3)/ρτ`, also printed in
[NG 403](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L403).
[CM 218–229](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L218)
assumes an incompressible collapse comparison and separately describes a
tangent stream; [CM 266](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L266)
puts a lock at the core. [NG 340](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L340)
assumes tangent isochoric circulation; [NG 641–650](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L641)
imposes zero divergence throughout the equilibrium exterior **and** zero
normal wall velocity. These do not supply nonzero radial material flux.

**Positive control, not AMT.** In the frozen fluid `p=n^(4/3)`,
`dp/de=1/3`. Circular `u=γ(1,0,ω,0)` in cylindrical coordinates has
`Θ=0` and `p'=4pγ²ω²r` balances centripetal acceleration. At uniform
rest `n=1`, `δn=sin(x−t/√3)`, `δv_x=δn/√3` solves the linearized
balances with nonzero divergence. Thus even exact isochoric solutions
do not determine compressibility. Conversely enforcing either flat
zero-divergence condition universally on the single transport velocity
removes that linear density wave: `∂t δn=−n₀ div δv=0`. A separate
scalar wave could survive, but must specify its transport and feedback.
Keep the [bulk-response test](RELATIVITY.md); do not infer a unique
relativistic replacement from this source tension.

## Freeze · 2026-12-12

Independent source challenge to the [retrospective](COMPRESSIBILITY-RETRO.md).
Pin [02617fb](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378),
subtree `7b8736a85ba4f2066972d6a08726605353ce18c8`. Apply
[relativistic admission](../../.tasks/task-shatter-relativity.md) as a falsifier
only. No solver, inference of stability, or campaign. OURS: test implications
in smooth patches, units c=1. [Exact checker](shatter/ast_isochoric_check.py),
SymPy 1.14.0 on cake; no tolerance. Require every identity and signed
counterexample below, otherwise stop and record the discrepancy.

1. On a cylindrical annulus, constant axial slip and `h=±a sqrt(x²+y²)`
   give identical constant loaded tensor (including nonzero skew), opposite
   nonzero total divergences. Test both tensor divergences and skew closure.
2. In flat spacetime on `r²>|C|`, steady `v=C/r²` has zero spatial
   divergence but expansion `−2γ³v³/r`. Constant lab label density works,
   constant proper density and PP's steady dynamic-density flux fail for
   nonzero C. Reverse control: `u^r=C/r²` preserves proper volume but
   `div v=2v³/r`. Test both signs. Also test the same coordinate profile
   against physical spatial and spacetime measures if the symmetric metric
   is physical, `q=1−v²>|v|` at `r=1,C=±1/2`.
3. Flat compressible perfect fluid control `e=3p=3n^(4/3)`: rigid rotation
   inside the light cylinder with `n=γ³` has zero expansion and balanced
   pressure, while a longitudinal sound wave about rest in the same law
   has nonzero divergence. Require linear number, energy and momentum balance.

## Receipt

Freeze `e1d762f`; all three exact groups passed on cake, isolated
`~/amt-isochoric`, `nice -n 15 python3 proto/amtflow/shatter/ast_isochoric_check.py`
from the archived checker. No campaign or candidate admission.
