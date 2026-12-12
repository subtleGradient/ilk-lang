# SC-1: what is the mass, and what pays for a new surface?

2026-12-12 · Independent isotropic audit of [PROPOSED SC-1](CAUSAL-MATERIAL.md#changing-inertia-pressure-counts-as-inertia).
Names follow the [tangent preregistration](SC1-TANGENT-PREREG.md#correction-carried-in).
Paper results and [exact controls](shatter/sc1_energy_check.py) only.

**SC-1a fixes the total energy at reference density, not the mass of a
free unit of material.** If that mass must be one, and interactions vanish
on dilution, the unique correction at fixed pressure is SC-1b: add `s/2`
to the energy. Neither normalization is selected by the intact AMT sources.
Neither admits a traction-free, pressure-only cut at positive density.
Expansion releases finite energy per reference volume; it supplies no
positive work of fracture per area. A vacuum edge is a different limit.

## 1. One integration constant, three readings

Use `c = ρ_τ = n₀ = 1`, `P_c = ½`, proper density ratio `s = n/n₀ = 1/J > 0`,
and pressure-positive momentum flux (Cauchy stress `−p I`). Assume **one
conserved material current**, a reversible isentrope with no field exchange,
and isotropic states. `e` is total energy per current proper volume, with
empty space assigned zero. The first law and the SC-1 reading of the
loaded moduli give

    K = s p′ = 2p,   p(1) = P_c,   μ = 2αp,   s e′ = w = e+p,
    p = P_c s²,      (e/s)′ = p/s² = P_c,
    e = m s + P_c s²,    w = s(m+s),    e₀ = m+P_c.

Thus `e(0)=0` fixes **nothing**. Positive inertia down to arbitrarily
small `s` requires `m≥0`, also sufficient for `e≥p`. Any two solutions
differ by a multiple of `s`. It is a constant per conserved label, not a harmless zero of
relativistic energy: it changes inertia, energy flux and speeds. The
dilute energy `lim e/s = lim w/s = m` is a free rest mass only if this
branch continues to dilution with zero residual internal energy. In
dimensional units `m` denotes `n₀ m_free c²/(ρ_τ c²)` under that assumption.

| Extra datum | m | e₀ | w₀ | Interpretation |
|---|---:|---:|---:|---|
| Reference inertial coefficient `w₀ = 1` | 0 | ½ | 1 | Stiff fluid before adding shear |
| SC-1a: reference **total** energy `e₀ = 1` | ½ | 1 | 3/2 | Half dilute energy, half compression energy at reference |
| SC-1b: unit dilute rest mass | 1 | 3/2 | 2 | Unit mass plus the same compression energy |

**Binding is a hypothesis about the endpoint.** Calling the bare mass one
in 1a leaves specific internal energy `(s−1)/2`, hence **−½ even at zero
density**. A bound constituent could carry that offset permanently. It
would still cost ½ per label to unbind it into unit free masses. Writing
`e = [1−b(s)]s + P_c s²` changes pressure by `−s² b′`; preserving the
pressure forces constant `b`. No choice of energy zero gives both 1a's
reference energy and 1b's dilute mass.

In fact `e₀−m = ∫₀¹ p(s) ds/s² > 0` on **any** such nonnegative-pressure
branch positive near rest. A stronger causal bound follows without
assuming the power law. For `p ≥ 0`, `w > 0`, `K ≤ w`:

    d[(e²−p²)/s²]/ds = 2p(w−K)/s³ ≥ 0.

Thus `m² ≤ e₀²−p₀²` if `p/s → 0`, or `(e_b/s_b)² ≤ e₀²−p₀²` at a
finite-density first zero `p_b=0`. The inequality is strict if there is
a positive-pressure interval with subluminal bulk speed. For `e₀=1`,
even changing the positive causal release curve cannot give a free unit
of energy one at either endpoint: the upper bound is `√3/2`.
Also `(w/s²)′=(K−w)/s³ ≤ 0`, so `e_b/s_b ≥ s_b w₀`. Together these
require `J_b ≥ √[(e₀+p₀)/(e₀−p₀)]` for a finite positive-inertia zero:
at least `√3` from 1a's reference state or `√2` from 1b's, **even if**
one changes the release law. SC-1 itself has no such zero.

## 2. Which datum does AMT supply?

Pinned [upstream 02617fb](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378).
The [Lean entry point](../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8)
and standalone v6.1 (L6) are different texts. These are source readings,
not a Lean build.

* [Cavitation Mechanics (CM) 142–167](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142)
  gives **baseline** mass density, the wave equation with coefficient
  `ρ_τ`, and moduli. [CM 1143–1151](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1143)
  scales the moduli by the static reserve and retains that coefficient.
  [L6 84–85](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L84)
  defines constants. Identifying the reserve with a work pressure on a
  conserved-density isentrope, `K=s p′`, is **ours**.
* The [preprint (PP) 518–549](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L518)
  gives `ρ_τ c² + P` in a relativistic tensor **for a yielded
  defect**. [Modular Lean 728–745](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L728)
  and [L6 1658–1675](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1658)
  define its inertia and assume its balance. Setting `P=P_c` reproduces
  1a's `w₀` at one state. PP instead [partitions P and describes its divergence](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L553)
  at exhaustion; it is not the dwindling reserve. Holding `e=1` through
  dilation would violate `s e′=w`. PP 518 assigns `ρ_dyn` to intact flow;
  it vanishes at rest. The [locked mass `½ρ_τ V_τ`](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2800)
  is for circulation over a **displaced strain volume**, not a dilute
  parcel. The factor ½ does not select 1a.
* The [condensed sheet 1541–1567](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1541)
  and [L6 5794–5806](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L5794)
  use `w=Tσ` and the first law. Even taking entropy as the conserved label
  (`σ=σ₀s`) gives `Tσ₀=m+s`, not a value of `m`. The [binding offset](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3163)
  is a particle Lagrangian term `P_shear²/(2α P_ambient)`, zero without
  shear. The [packing density](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2474)
  is `ρ_τ/√q`, `q=P_static/P_c`. If used as `s` with `p=P_static`,
  it gives `K=−2p`, the wrong sign. With SC-1's `q=s²` it scales as
  `1/s`, not `s`.

## 3. Speeds and the load ledger

Assume the isotropic rest-frame formulas in [CAUSAL-MATERIAL](CAUSAL-MATERIAL.md).
With the CM moduli and positive `w`, in units of the local relativistic
light speed:

    c_T² = αs/(m+s),    c_L² = (1+4α/3)s/(m+s),
    c_L² ≤ 1   iff   m ≥ 4αs/3.

For `0<s≤1` causality requires `e₀ ≥ ½+4α/3`, not a unique `e₀`.
The longitudinal mode is luminal at `s=3m/(4α)` (about 51.39 and 102.78
for 1a and 1b); no finite `m` works for unbounded compression. Those
compressions already exceed the source reserve. At reference:

| Variant | c_L² | c_T² | Remaining `q` if the shear load speed is set to this c_T |
|---|---:|---:|---:|
| 1a | `2(1+4α/3)/3` | `2α/3` | 1/3 |
| 1b | `(1+4α/3)/2` | `α/2` | 1/2 |

The last column uses only [CM 191–201](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L191),
`q=1−v²/α` for pure circulation. Retaining `√α` as a **load threshold**
is possible, but identifying it with the transverse characteristic forces
`m=0`, hence `c_L²=1+4α/3`. No common inertia restores both speeds.
Nor does changing `m` recover CM's loaded `c_local=√q` as the bulk speed
on an interval: at `q=s²` that would require `m=1/s−s` in the same
units. A coordinate light speed and a proper speed must not be compared
without a metric map.

**The two definitions of pressure do not supply independent inputs.**
[PP 131–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L131)
gives `q=1−(sum of nonnegative normalized loads)`. Imposing `q=s²`
both forbids compression and forces `δs=0` at first order about zero
loads. It eliminates an independent linear compressional perturbation.
The [PP energy deviation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L251),
also [L6 994–1010](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L994),
is `P_c−p`. Used as proper stored energy plus any `m s`, it generates
pressure `−P_c−p` and modulus `−2p`.

There is a narrow exact **energy** match. Test [active longitudinal loading](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1424)
by identifying that speed with the material speed `v` in the metric
frame. Then `s²=q=1−v²`, so lab label density `D=γs=1`. Boost the
material current `T=w u⊗u+pη`, `u=γ(1,v)`:

    T⁰⁰−e₀ = P_c v² + m(γ−1),      Tˣ⁰ = (1+mγ)v.

PP's deviation counts exactly the **quadratic sector** (`m=0`), not the
kinetic energy of the transported mass. Even there the [flat PP matrix](AMT-CHANNELS.md#force-energy-and-moving-faces)
has zero mixed flux for pure longitudinal loading. Also `D=1` and label
conservation force `∂ₓv=0` in 1D. This special match is not a wave law.
The limit `s→0` on this path has `γ→∞`, not an empty lab volume.

## 4. What would a new free face require?

Take a timelike planar face with conormal `N=(−V,n̂)` against a genuinely
empty gap. Assume no surface store, impulse, field stresses or transfer.
At `s>0`, zero label flux requires `N·u=0`; hence

    N_μ T^μν = p N^ν = (p V, p n̂).

There is **no finite J** at which this vanishes. A moving cut cannot
remove the pressure or its work. [Nuclear Geometry 637–654](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L637)
balances **total** traction on existing walls, with a different pressure,
deviatoric and field stresses. Cancellation by such stresses is not
excluded. A zero in an independent velocity reserve is not a zero of
this mechanical pressure; see the [traction audit](OPENING-TRACTION.md).

**Vacuum offset test.** Interpreted as a flat energy-momentum current,
[PP 269's `−P_c η`](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L269)
has `(e,p)=(P_c,−P_c)` and `w=0`; the sign of spatial momentum flux is
opposite to Cauchy stress. Adding `−Bη` shifts `(e,p)→(e+B,p−B)`,
leaves `w,K` unchanged and cancels from both sides of a jump if common.
Subtract the same background before taking a dilute mass. A matter-only
offset gives a root `s_b=√(B/P_c)` for `B>0`, but changes `p(1)` and
gives `K=2(p_net+B)`. The source-sized `B=P_c` puts the root at **rest**,
with tension on expansion and an additional energy `B(J−1)` per reference
volume. Even rescaling the quadratic coefficient cannot keep both
`p(1)=P_c` and `K(1)=2P_c` unless `B=0`.

**Conditional escape with one extra scalar (ours).** Treat `r` as the
remaining reserve fraction at *reference* density, `p(1,r)=P_c r`,
and take `K=2p` at frozen `r`. This changes the identification in PP.
Integration forces

    p = P_c r/J²,     J e = m(r)+P_c r/J,
    d(J e) = −p dJ + [m′(r)+P_c/J] dr.

With fixed dilute mass, unloading the reserve at `J=1` releases exactly
`P_c(1−r)` to another channel. At `r→0` it permits a pressure zero but
also sends both moduli to zero. This is a required exchange term **if**
`r` is an internal variable, not a prescription to insert a velocity
into a potential. No evolution, receiving current, surface conversion or
regular PP trace follows. In particular [PP's linear normal flux](AMT-CHANNELS.md#c3--no-matched-free-face-trace)
diverges at exhausted reserve. Stop before loss of domain.

## 5. Finite work is not a fracture energy

For both variants the energy per reference volume is `W(J)=J e=m+P_c/J`.
Expansion to infinite volume **releases** `∫₁^∞ p dJ=P_c`. Against a
constant exterior pressure `P_c`, the required work including displacement
is instead `W(J)−W(1)+P_c(J−1)=P_c(J−1)²/J`, unbounded for a fixed parcel.

For the volumetric part alone, spread a layer of reference thickness `h`
over `h+d` at fixed area (shear relaxed). It remains filled for every
`h>0`. Per area,

    ΔW = −P_c h d/(h+d),     −∂d ΔW = P_c h²/(h+d)²,
    ΔW + P_c d = P_c d²/(h+d).

At fixed opening `d>0` as `h→0`, the release tends to **zero** and the
confined cost tends to `P_c d`, a volume cost with no positive surface
term. This is not an elastic uniaxial test or a derivation of a zero-cost
split. The [sheet's yield estimate](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3809)
scales as area to the power `−½`, not an additive area energy; the
[CM neck work](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L860)
is for a stretched double leg.

**Fixed box check.** For arbitrary `D=γs` with `∫ D dV=V_box`, the
same isotropic material current gives the exact excess over uniform rest:

    T⁰⁰ − (m+1)D + P_c = P_c(D−1)² + m D(γ−1) + P_c D² |v|².

In empty space the left side is `P_c`; no vacuum velocity is needed.
For an empty volume fraction `f<1`, Cauchy–Schwarz on the occupied volume
gives `∫ D² dV ≥ V_box/(1−f)`, so

    E − e₀ V_box ≥ P_c V_box f/(1−f).

Equality for a nonzero gap would need the rest of the material at rest
with `s=1/(1−f)>1`, beyond the reserve, and would not balance the face.
This necessary energy bound assumes no other energy carriers. It does not
predict opening or select an area.

## 6. The vacuum exception: a fluid control only

At bounded `γ`, `s→0` gives vanishing material current and both speeds
vanish for 1a and 1b. The jump no longer selects the edge speed.
Along a regular worldline `d log s/dτ=−∂_μu^μ`; finite integrated
expansion cannot empty a positive label. This leaves singular or
discontinuous data open.

For example, **drop shear** and use just the isentropic relativistic
fluid, independently of the PP loads. Replace the velocity difference
in the [Newtonian release](OPENING-SOFTENING.md#3-the-exact-discontinuous-release-threshold)
by a *rapidity* difference in the planar two-rarefaction test. Write
`y=atanh v`, `u=(cosh y,sinh y)`, `b=(sinh y,cosh y)`. Conservation gives
`u·∂ log s=−b·∂ y`, `u·∂ y=−a² b·∂ log s`, where `a²=K/w=s/(m+s)`.
Thus `y±H` are constant along `u±a b`, with

    H(s) = ∫₀ˢ a(r) dr/r = 2 atanh a(s)     (m>0).

For `m=0`, `a=1` and this integral diverges. For `m>0`, the fan
edges have rapidities `y_L+H_L` and `y_R−H_R`. A positive
vacuum interval requires the second to exceed the first; equality gives
only touching. From symmetric separating states at `s=1`, each speed
must exceed `tanh H(1)`, whose square is **24/25 for 1a, 8/9 for 1b**.
This supplies a subluminal vacuum example with a prescribed velocity
jump, not a positive-density crack, smooth onset, or a prediction for
the elastic material. Substituting `c_L` into that integral would ignore
deviatoric work.

## Reproduction

```sh
tools/ilk-remote --lane amt-sc1-energy --no-merge cake -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B -O proto/amtflow/shatter/sc1_energy_check.py
```

2026-12-12, cake, single thread: **8/8 OK**. Seven Git blob pins,
exact quadratic interpolation, rational boost and moving-face tests,
work and box bounds, and the squared fluid threshold. The point checks
include the expected mismatches; the interval statements follow from
the derivations above. No simulation or change to frozen evidence.
