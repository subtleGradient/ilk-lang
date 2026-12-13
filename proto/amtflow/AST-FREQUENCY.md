# Which clock speeds up in a boost?

**A fixed detector can see a faster phase while the moving object
completes fewer turns.** The first rate tracks total energy for a
carrier with no rest spatial phase gradient. A standing pair can have
exactly that carrier. Neither result implies accelerated Clebsch
circulation. No independent rest frequency or surviving AMT rotor
has been established.

## Freeze · 2026-12-12

Independent paper audit of PP 2292 at [upstream 02617fb](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378).
Follow [relativistic admission](../../.tasks/task-shatter-relativity.md).
No admitted dynamics, phase observable, torque closure or localized solution
assumed for AMT. No simulation, Lean build, fitted mass or added phase law.

Before execution: [exact controls](shatter/ast_frequency_check.py) pin six
source files. In flat spacetime with c=1 test signed axial and oblique
joint boosts at speed 3/5. Predict γ for a spatially uniform rest phase
at a fixed lab probe, 1/γ along the center per lab time, unity per center
proper time. Reject universal γ with opposing wavevectors, comoving
and slipping azimuthal modes. Compare closed orbit recurrence to local
rates. Test invariant phase increment against energy times elapsed time.
Require a stress-balanced ring with nonzero spin but E ≠ ΩJ and opposite
spin at equal energy; show spatial Clebsch data do not fix a phase tick.
Exact fractions, zero discrepancy, stop on any mismatch. These are
countercontrols to implications only; missing physical channels stay open.

## What the source actually fixes

* [PP 2292](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2292)
  says “increasing internal frequency (relativistic mass)” and “Internal
  Clebsch circulation accelerates proportionally.” It gives no observer,
  phase readout or proportionality equation. Test the strongest simple
  reading, the same **ratio** as `m_rel=E/c²` in [Cavitation Mechanics
  475–484](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L475)
  at zero static offset: γ, not the longitudinal force coefficient γ³.
  [Lean 132](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L6158)
  and [modular statement](../../repos/asymmetric-tensor/AsymmetricTensor/FutureTargets.lean#L739)
  assume contracted length and a common area; see [rotation](AST-ROTATION.md#relativity-and-what-volume-contracts).
* [PP 1121](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1121)
  and [1178–82](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1178)
  give `r_c ω₀=c`, explicitly **postulating** `E₀=Mc²=ℏω₀`.
  [Lean 156c](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2757)
  and [MechanicsMass](../../repos/asymmetric-tensor/AsymmetricTensor/Applications/MechanicsMass.lean#L274)
  assume `r_c=ℏ/(Mc)` and `Ω_core=c/r_c`. In contrast
  [156d](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2804)
  assumes material shear speed `√α c`, a stress and a locked volume
  energy. At the same radius that speed would give `√α ω₀`, not ω₀.
  The phase speed c cannot be a massive parcel speed.
* [PP 1997–2019](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1997)
  uses exterior work `E=2πρτ C²/r` and `T=2πr/c`. Thus `ET=4π²ρτ C²/c`
  is radius-independent at fixed C. [Lean 92](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4880)
  and [WavesForces](../../repos/asymmetric-tensor/AsymmetricTensor/Applications/WavesForces.lean#L251)
  take both formulas and `κ=ET` as hypotheses. [PP 2035–51](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2035)
  matches back to the Compton radius. This recovers the input normalization,
  not an independent measurement of κ, a turn count or an energy integral
  for an isolated solution. No radius selected from a target mass here.

## Same events, different derivatives

OURS. Use flat physical rods and clocks, signature −+++, c=1 below.
Boost the entire experiment from its center-of-momentum frame (primes)
to a lab where the center moves with **V**, `γ=(1−V²)^−½`. Require
finite isolated conserved total momentum including binding stresses and
fields, no boundary exchange, timelike total. Then `(E,p)=γE₀(1,V)`
by slice independence; a selected rotating subsystem need not obey this.
This is a [joint boost, not drift](AST-CONES.md). In another physical
metric use its local orthonormal frames and proper times; the global
flat boost need not exist.

For a differentiable scalar phase `dθ=ω dt−k·dx`, pull back with
`t′=γ(t−V·x)`, `x′∥=γ(x∥−Vt)`, `x′⊥=x⊥`. At corresponding events,

    ω = γ(ω′+V·k′),    k∥ = γ(k′∥+Vω′),    k⊥ = k′⊥.
    dθ/dt along w = ω−k·w;     dθ/dτ = Γ_w(ω−k·w) = U·dθ.

The last rate is signed; use its magnitude divided by 2π for cycles
per proper time. For emitted signals use the **ray** phase at reception:
the received/emitted ratio is `(U_rec·dθ_rec)/(U_emit·dθ_emit)` for
matched crests. A flash clock seen remotely is not a fixed local probe.

At `k′=0` the lab time partial scales as γ, the derivative following
the center per lab time as `1/γ`, and the center proper rate is unchanged.
Then `(ω,k)=(ω₀/E₀)(E,p)` follows by transformation, without assuming
a universal action. Conversely demanding the energy ratio for every
boost forces `V·k′=0` for every V, hence `k′=0`. One transverse test is
insufficient. With units restored `k=ωV/c²`, so the axial phase speed
is `c²/|V|`, not a front speed. [PP 1310](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1310)
quotes a phase/group product at one speed; that product alone supplies
neither a dispersion relation nor a measured internal mode.

**Standing-wave control.** Two coherent equal rest frequencies with
opposing `±k′` give `2 cos(k′·x′) cos(ω₀t′)`. The half-sum phase has
zero rest gradient. Its time partial is γω₀ even though the two lab
lines are `γ(ω₀±V·k′)`. At `|V|=3/5` parallel null components give
`2, 1/2` in units of ω₀, mean `5/4`, center tick `4/5`. A single
component fails; the mean need not itself be a spectral line. For a
localized envelope measure the components coherently during overlap,
not a Fourier peak of the whole transit. At nodes an inferred local
phase may be undefined. This algebra does not confine a wave.

## Rotating countercontrols

In the center frame at radius R take `θ=ω′t′−mφ′`, integer m,
`k′=m eφ/R`. A parcel at angular rate Ω, `b=RΩ`, `|b|<1`, measures
`Γ_b(ω′−mΩ)`. A locked mark reads zero on itself; reversing m at
`ω′=Ω>0`, `|m|=1` gives `2Γ_b Ω`. The lab time partial varies with
azimuth for an in-plane boost. Locally
`dt/dt′=γ(1+V·b_vec)`; dividing `ω′−mΩ` by this gives the parcel's
lab-time derivative. Over a full return to the same center-frame point
`Δx′=0`, hence `Δt=γ 2π/|Ω|`, `Δτ=2π/(Γ_b |Ω|)`. These compare
successive crossings of a **moving** fiducial, not equal lab positions
or the [two pulse returns](AST-RING.md). A steady axisymmetric current
can turn forever with no visible time harmonic at all.

**An isolated stress control.** Take a stationary thin circular line,
local rest energy per length μ and tension `μb²`. Boost its tangential
block `diag(μ,−μb²)` to the center frame. The energy, momentum and
hoop flux per length become `μ(1+b²), μb, 0`. Zero hoop flux cancels
the curvature force; the constant tangential energy current has zero
divergence, and opposite arcs cancel linear momentum. Thus this is a
localized conserved distribution, not dust on unexplained orbits.
`E₀=2πRμ(1+b²)`, `J_z=2πR²μb`, `E₀−ΩJ_z=2πRμ`. Reversing b reverses
J without changing E. An axial boost preserves `J_z` while increasing
E and lengthening the recurrence. No stability or AMT realization
claimed. The [flat PP stress exclusion](AMT-SCALE.md) matters here.

**Which action?** For the uniform carrier the invariant phase over
one center cycle is proportional to `EΔt−p·Δx=E₀T₀`; `EΔt=γ²E₀T₀`
on that same path. `E(2π/ω)=E₀T₀` instead uses a fixed-position
phase period. Neither product generally equals a mechanical orbit
integral. For a canonical cyclic angle with constant conjugate J,
`∮J dφ=2πJ` for a positive turn; the Hamilton action also subtracts
`∫H dt`. At fixed other actions `Ω=∂H/∂J`, not generally `H/J`.
For a single linear canonical traveling mode with phase angle ψ and
action I, `H_mode=ωI`; a rotation shifting ψ by `m δφ` has generator
`J_mode=mI` by the canonical one-form `I dψ`. Only for that mode
does `H_mode=(ω/m)J_mode` follow for nonzero m. Equal opposite modes
add energy and cancel J. Neither a linear mode normalization nor
identification with **total** J follows from `κ=ET`.

## Which circulation? What could be tested?

[PP 100–126](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100)
and [Lean 379–433](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L379)
distinguish `v=dh+v⊥+R_C`, `R_C=λ d_space β`, `W=d_space R_C`.
[PP 192](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L192)
uses `−α t_p W_ij` in the spatial skew slots. On an annulus
`λ=a r²`, `β=φ−s t` locally give speed `ar`, loop integral `2πar²`,
axial curl `2a` for **every** s. The formal phase rate s changes
without changing those spatial data. This is not an asserted gauge
of spacetime derivatives or a family of solutions. Conversely even
fixed total v need not fix W ([split control](AST-LOOP.md)); a
[material Kelvin integral](AST-KELVIN.md) measures another channel.
κ has dimensions of action, not velocity circulation.

[PP 1004–09](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1004)
requires opposite orbital and spin exchanges `±2P_c A`; [Lean 84](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4612)
expands a torsion spin definition into a wedge derivative. Neither
provides the missing clock, moment of inertia or power transfer
([spin flux audit](AMT-SPIN-FLUX.md)). A literal spin-up under physical
drift needs a sourced evolution term, compensating torque and energy
including heat and radiation, and a change in a rest-frame observable
after subtracting the joint-boost prediction. If the proposed γ
increase refers to **lab turn count** of a physically altered rotor,
it needs γ² times the initial center-frame rate at steady drift.

**Surviving test, conditional.** Require a repeatable phase already
resolved in an independently localized state, with a specified scalar
readout and rest gradient measured before boosting. For a standing pair
resolve both signs independently. Transform the full state and detector
array; compare at matched events under opposite, axial and oblique
boosts. Measure total energy separately. Test
`ω_lab/ω₀=E_lab/E₀`, `k_lab/ω_lab=V/c²` and the inverse recurrence
factor together. A gradient along V, unresolved sidebands or a clock
constructed from E cannot establish this interpretation. Where the
source boundary postulate applies, separately test `E₀/ω₀=ℏ` without
setting either input from the other. The ratio test alone is kinematics;
it predicts no transfer into W. No source-derived proportional
acceleration of circulation survives these implications.

## Receipt

Freeze `cfcfad4`, cake, 2026-12-12:

```sh
tools/ilk-remote --lane amt-frequency --no-merge cake -- nice -n 15 python3 proto/amtflow/shatter/ast_frequency_check.py
```

PASS: six pins; six boosts; carrier, null pair, helical modes, ring and
Clebsch controls. Exact identities at the frozen points only. The
general derivations above are paper arguments.
