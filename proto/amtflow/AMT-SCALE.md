# Can an AMT texture select its size without a cavity?

2026-12-12 · **Paper audit, ours, unratified** · [Exact controls](shatter/amt_scale_check.py)

**No isolated stationary or time-periodic texture in the flat PP current.**
Its spatial stress has strictly positive trace wherever the medium is
loaded. The skew part cannot cancel that trace. This exclusion survives
fixed charges, a moving metric rest frame and the PP hyperelastic correction
with nonnegative coefficient. With PP torsion there is also a **weak-branch**
exclusion below. Neither is a theorem for arbitrary nonlinear connections.

**The integrated wedge square scales as inverse length on a fixed-flux
dilation.** But the rotation in PP's `T₀₀` costs the speed squared. Where
rewritable it has a radius **squared** multiplying that wedge square.
Its integral scales as length. The separate trace action has both
powers and even a strict minimum along a fixed-profile dilation. It fails
an independent amplitude variation. Gauge changes cannot erase a physical
wedge, and topology of a single global Clebsch pair does not fix its strength.

## Which functional?

Same six [source pins and conventions](AMT-CHANNELS.md#source-and-assumption-ledger)
at [upstream `02617fb`](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378).
PP = preprint, L6 = standalone v6.1 Lean, CM = Cavitation Mechanics,
NG = Nuclear Geometry. The [Lean entry point](../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8)
imports the modular development. The controls check blob identities and
algebra, not a Lean build.

Take all of flat three-space filled with smooth subcritical medium,
unloaded at infinity. No wall, puncture, external load, singular source
or imposed period. Require the integrals used below finite and the
indicated boundary terms zero. In the rest slice, with `v₀=0`,
`0<α<1`, `ℓ=c t_p`, `P_c=ρ_τ c²/2`, write

    L = dh,     V = dressed solenoidal slip,     R = λ dβ,
    Ω = dR = dλ ∧ dβ,        e = α V/c,        b = α t_p *Ω,
    D = 1−q = |L|²/c² + (|V|²+|R|²)/(αc²),     q = α_s² ∈ (0,1].
    U = S+A,   S = diag(−q,1/q,1/q,1/q),   A₀ᵢ=−eᵢ,   Aᵢⱼ=−εᵢⱼₖ bₖ.

`*` is the spatial dual; count each wedge plane once. Use the speed in
[PP 149–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149).
`|R|² = r_Ω² |Ω|²`, `r_Ω=λ/|dλ|`, needs orthogonal gradients and
`|dλ|≠0` ([PP 122–124](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L122),
[L6 433–443](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L433)).
Else use `λ²|dβ|²` directly. A constant nonzero λ is a simple counterexample
to recovering that speed from Ω. Stop at the [domain boundary](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2307).

| Density divided by `P_c` | What it measures |
|---|---|
| `D` | [PP 250–257](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L250) rest `T₀₀` of the linear constitutive current. [PP 213–218](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213) weights the magnetic square by `(r_Ω/ℓ)²/α³` where the rewrite applies. |
| `(∥e∥²+∥b∥²)/2` | [PP 1168–1173](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1168), [L6 2840](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2840) stored Frobenius shear. [L6 2883–2901](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2883) assumes a raw load with rotational speed `ℓ∥Ω∥`. That is not a general identity for `∥R∥`. Even `Ω=0` alone need not imply `R=0`. |
| `f(D)+(∥b∥²−∥e∥²)/2`, `f(D)=(q²+3/q²−4)/4` | [PP 1131–1159](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1131) first line of `L_kin`, using the **full** contraction. The later longitudinal approximation is conditional ([L6 2930–2975](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2930)). [PP 701](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701) takes the **opposite** sign for the Maxwell Lagrangian. |

These are different tests. Adding the unweighted square to `T₀₀` would
define another energy. Stationarity of a static action is sign independent;
identifying its positive sign as a Hamiltonian needs additional justification.
Use PP's flat coordinates and volume for the tests, not a passive change
of units or [PP's conformal Lie derivative](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L905).

## Two variations, not just one

Expand physical size by `s>0` with constants and clocks fixed, `y=x/s`.
For `a>0` set `λ_s=a λ(y)`, `β_s=β(y)`, `h_s=a h(y)`, `V_s=(a/s)V(y)`.
Then `R_s=(a/s)R(y)`, `Ω_s=(a/s²)Ω(y)`, `D_s=(a/s)²D(y)`.
This preserves homogeneous linear kinematic constraints such as solenoidal
slip, and any original orthogonality. Restrict to `a² max D < s²`.
For corresponding loops and spanning patches, `Φ=∮R=∫Ω` by Stokes.

| Held fixed | `a` | Flux factor | Load integral factor | Wedge-square integral factor |
|---|---:|---:|---:|---:|
| scalar potentials, hence corresponding circulations | 1 | 1 | s | 1/s |
| physical velocity components, hence q | s | s | s³ | s |
| wedge components | s² | s² | s⁵ | s³ |
| integrated PP rest load | 1/√s | 1/√s | 1 | s⁻² |

An independent frozen `U(x/s)` would give `s³` for every algebraic
density, but generally fails the simultaneous `R, dR` relation at fixed
velocity. The radius in the load scales as `s r_Ω`, **not** `r_Ω`.
Frobenius shear integrates to `a²(s E_e+E_b/s)` for initial electric
and magnetic contributions `E_e,E_b`; scaling V independently changes
the first power again. In particular a magnetic field alone at fixed
flux just lowers that cost by spreading.
At fixed flux the load alone decreases under contraction all the way
to the first loss of domain, not an interior equilibrium. A path ending
at `q=0` is not a restoring force. With `a=s` even that endpoint is absent.

**Finite, localized control.** In unit length coordinates take
`F(t)=(1−t²)⁴` for `|t|<1`, zero outside, `λ=δ F(x)F(z)`,
`dβ=F(y)dy`, `L=V=0`. All physical fields have compact support.
The rectangle `0≤x≤1, −1≤y≤1, z=0` has flux `−256δ/315`;
`∫|Ω|²/∫|R|²=68/7` in inverse length squared. Exact polynomial integrals
give the multipliers `a, a²/s, a²s` for flux, wedge square and speed
square. This is a kinematic test, not a solution.

### A real minimum on the wrong slice

For static independent channel profiles the spatial integral of the
printed trace Lagrangian per `P_c` is

    I(s,a) = ∫ [s³ f(a²D/s²) + a² (|b|²/s − s |e|²)/2] d³y.

At `(1,1)` the two necessary first variations are

    I_s = ∫ [3f − 2D f′ − (|b|²+|e|²)/2],
    I_a = ∫ [2D f′ + |b|² − |e|²] ≥ ∫ [(2−α³)D + |b|²].

Here `f′=(3/q³−q)/2 ≥ 1` and `|e|²≤α³D`. Thus **no nontrivial
critical point** if that amplitude variation is allowed. Even the single
path `a=s` has `I_s+I_a>0`: shrink at fixed physical speeds. This
is a variation of configurations, not a prediction of dissipative evolution.
If slip is a time derivative it is not an independent static coordinate;
the slip-free proof still works. A periodic constrained orbit instead
needs the current test below.

At **fixed** `a=1`, `f(D)=D+5D²/2+…` has positive coefficients for
every higher power. The linear term contributes `s∫(D−|e|²/2)>0`
for nonzero load; all higher powers give positive multiples of `s^(3−2n)`
for `n≥2`, and the magnetic term gives `1/s`. Hence strict convexity.
For smooth nonzero localized D the integral diverges as `s²↓max D`:
near a maximum `max D−D(y)≤C|y−y_max|²`, and the squared pole is
nonintegrable in 3D at contact. There is exactly one minimum on that ray,
even without the magnetic term.

**Falsifiable scale test.** For nonzero pure rotation and `0≤D≤1/10`, a zero of
`I_s` requires a nonzero wedge and

    α³ℓ²/2  <  ∫|R|² / ∫|Ω|²  ≤  (9720/6197) α³ℓ²/2.

Indeed `(3f−2D f′)/D` decreases from 1 to `6197/9720` by the same
series. This is a ratio of norms, not a geometric core radius. The
weak-load length would be **below ℓ** for `α=1/137`. Satisfying this
necessary condition would still leave `I_a>0` and the momentum test.

### What could forbid the amplitude direction?

* **Gauge is not amplitude.** [PP 1022–1031](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1022)
  shifts h and bare slip oppositely; the Clebsch pair is neutral.
  Reciprocal rescaling of the pair preserves R and Ω. The
  [spin audit's remap](AMT-SPIN-FLUX.md#setting) `λ→λ+kβ` adds
  `d(kβ²/2)` to R: Ω and the field-only energy are invariant but the
  load generally changes. Compensating h can keep total velocity, not
  generally q. Rescaling λ alone changes Ω physically. Quotienting by
  remaps preserving Ω neither removes the wedge cost nor fixes Φ.
* **Flux through what?** `∫∂B Ω=0` everywhere. On an open patch the
  [printed induction equation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1859)
  gives `t_p Φ̇=−∮V` for a fixed contour (opposite orientation in the
  [raised matrix reading](AMT-CHANNELS.md#c1--first-order-orientation)).
  A moving loop adds `∮ι_w Ω` to `Φ̇`. Neither identity gives universal
  frozen-in flux. [L6 1973–1980](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1973)
  assumes area, λ step, winding and contour value, with real `n_wind`.
  Even integer β winding alone does not fix the λ step.
* **Even a finite set of prescribed loop integrals is insufficient**
  for the unconstrained smooth-pair action. Vary `δλ=χλ` alone, leaving
  the loops untouched. Then `δΩ=χΩ+dχ∧R`. Take χ equal to one except
  in radius-ε tubes around the loops and outside a large ball. The
  derivative term paired with Ω costs `O(ε²/ε)` on each smooth compact
  loop and vanishes at infinity by `R,Ω∈L²` with a broad outer cutoff.
  The limiting variation is `∫[2|R|² f′/(αc²)+|b|²]`. Thus no rotating
  extremum. This local test requires free variations off the loops; do
  not use it if one must preserve gradient orthogonality or `div(L+V+R)=0`,
  or with a singular line or material advection of **all** labels.
* **Charge is not the name of a shape.** For a single global pair
  `R∧Ω=0` identically. An added `dh` contributes only a boundary term
  to its integral. This does not kill helicity of independent slip or
  of patched fields. A genuinely fixed nonzero helicity would generally
  prohibit `a≠1` (`∫R∧dR` scales as `a²`). [CM 808–814](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L808)
  instead defines a sphere degree, zero for a smooth director extending
  across every ball. A neutral Hopf map is possible, but identifying
  its curvature with Ω and replacing `|λ dβ|²` by `|dn|²` is the
  [clebsch package's T1 change](../clebsch/README.md#the-physics-and-what-we-changed).
  See [the charge audit](ALT-CHARGE-MAP.md). A nonzero Hopf sector need
  not admit this global amplitude variation.
* **A conserved integral needs its density and dynamics.** A fixed
  volume charge under self-similar spreading needs density `s⁻³`, not
  fixed amplitude. Holding the integrated rest load gives the last
  row above; minimizing that same energy at fixed energy is vacuous.
  [PP 1972–2019](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1972)
  gets `E∝1/r` from exterior radial flux `4πC` and `ET=κ` with
  `T=2πr/c` ([L6 4880–4884](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4880)).
  A smooth globally solenoidal field has zero such net flux. The
  [Compton inputs](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1178)
  specify a boundary mode, not a bulk conserved charge of every texture.

## Virial independent of allowed variations

Assume flat conservation `∂_μ J^μi=0` for the stress **deviation**,
and a stationary or time-periodic current in some inertial frame. With
`x⁰=ct`, average over a period and test against `x_i χ(|x|/B)` with χ
one inside the unit ball and zero beyond two. Its gradient is symmetric:
the spatial skew part drops out even in the cutoff shell. If the averaged
symmetric spatial stress is integrable, the shell error goes to zero.
Thus, without any moment assumption on the skew tail,

    0 = ∫ ⟨tr₃ J⟩ d³x.

**PP.** Use the η-raised [PP 230–246](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L230)
and [L6 972–978](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L972)
stress with `C₁=0` or, conditionally, `C₁≥0`. From the rest invariants
and [covariant S](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164),
for any local timelike u (`u⃗` its spatial four-velocity components),

    X = U:U−4 = 4f(D)+2(|b|²−|e|²) ≥ (4−2α³)D+2|b|²,
    tr₃ J = (P_c+2C₁ X)[3/q+(1/q−q)|u⃗|²] − 3P_c ≥ 3P_c D/q.

So `D=0` everywhere. All load speeds vanish; smooth `R=0` everywhere forces
`Ω=0` (also for projected gradients: wherever λ is nonzero the projected
`dβ` vanishes; on open zero sets `dλ=0`, then use continuity). This
extends [C2](AMT-CHANNELS.md#c2--the-symmetric-current-cannot-carry-the-changing-load)
to periodic loads and varying u **without** assuming `div V=0`. It also
applies to the raw-entry [L6 conservation hypothesis](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1192)
if the load ledger holds: raising changes mixed signs but not spatial
trace. Independently, imposing [PP 838–843](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L838)
`□U=0` makes the period mean of `U₀₀+1=D+(1/q−q)|u⃗|²` harmonic and
decaying, hence zero.

The sign condition matters: [modular 57–60](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L57)
instead gives rest trace correction `χ[3(q⁻²−1)+|e|²−2|b|²]`, indefinite.
There is no coefficient choice here. [PP 997–1000](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L997)
prints the partial law; [PP 423](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L423)
limits that reduction to weak flat backgrounds. Conservation is an
assumption of this test, not derived by varying the trace action.

**Maxwell reading.** For the [improved field current](AMT-SPIN-FLUX.md#the-sourced-skew-structure-that-survives)
`κ M(A)` with any positive normalization, `tr₃ J=J⁰⁰=κ(|e|²+|b|²)/2`
using that inertial frame's electric and magnetic components.
Same exclusion for an isolated conserved field, with or without a
conserved skew term. This proves no localized periodic **A**, not that
a separate material current has positive excess stress.

Even restricting the Maxwell action to the spacetime wedge
`A=−α t_p d₄λ∧d₄β` does not evade this. This is an extra identification
of the mixed slots. Free label variation gives `j·dλ=j·dβ=0`,
`j^ν=∂_μ A^μν`, so `A_μν j^ν=0` and `d₄A=0` ensure `∂M=0` even if
`j≠0`. Area-preserving label transformations generated by `g(λ,β)`
give currents proportional to `A^μν ∂_ν g` (a pure surface charge when
`j=0`). Under spacetime profile scaling `(ct,x)→(ct,x)/s`, e and b
scale as `s⁻²`, the charge density as `s⁻³`, and `x×J⁰ⁱ` as `s⁻³`.
This family preserves those integrated charges and angular momentum,
yet the energy scales as `1/s` only. It changes the period; the virial
argument needs no such change.

**Trapping without periodicity.** In the uncorrected flat PP current,
`tr₃ J−J⁰⁰=P_c D(3/q−1)≥0` in every inertial frame. For Maxwell the
difference is zero. Thus neither can keep a positive conserved excess
energy E uniformly localized forever if local momentum integrals stay
bounded and symmetric stress tails are uniformly small in `L¹`. For
large **fixed** B, the cutoff momentum moment
`∫χ x_i J⁰ⁱ/c` must then grow at rate at least `E/2`, contradicting
boundedness: its derivative is the stress trace integral up to the
small tail. For symmetric Maxwell alone with finite second moment and
vanishing boundary terms this sharpens to `d²∫|x|²J⁰⁰/dt²=2c²E`.
Radiation escaping to infinity violates the localization hypothesis.

### Keeping the first connection recoil

The flat proof cannot simply discard `ΓJ`. Take the [connection audit's
PP-S or PP-eta torsion and metric or half completion](AMT-CONNECTION.md#two-completions-and-the-free-case).
Consider a regular fixed-scale small-amplitude branch around uniform rest:
`D=δ²D₂+…`, `u⃗=O(δ)`, `A=δA₁+δ²A₂+…`, with stationary or common-period
coefficients and localized integrable quadratic terms. Use PP's stress
deviation, raised with η or inverse S. Their difference starts at third
order. At first order `∂_μ A₁^μν=0`, `T₁^r_μν=∂^r A₁μν`. Hence
`Γ₁^μ_μb` is zero (one or half times the torsion trace), while

    Γ₁^j_μb A₁^μb = T₁^j_μb A₁^μb / 2 = ∂_j(A₁:A₁)/4.

At second order the spatial equations divided by `P_c` are therefore

    ∂_μ A₂^μj + ∂_j [(1+8C₁/P_c) W] = 0,
    W = D₂ + (|b₁|²−|e₁|²)/2 ≥ (1−α³/2)D₂ + |b₁|²/2.

The same radial test eliminates the contribution of **any** skew
correction `A₂`; `W` must vanish for `C₁≥0` (in fact for any constant
`C₁≠−P_c/8`). No nonzero leading load or wedge on this branch. This uses
[PP's raised covariant gradient](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1798),
not [L6's unraised derivative](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4603).
It does not cover strong fields, singular scale changes with amplitude,
an unspecified symmetric connection or additional symmetric stresses.

## Other apparent sources of a length

* **Symmetric bending.** [PP 760–814](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L760)
  does contain a second-derivative square. At fixed static scalar profile
  and fixed `r_c`, the gradient and biharmonic costs scale as `s` and
  `r_c²/s`. But multiplying the homogeneous equation by the decaying
  perturbation φ and integrating gives
  `∫(|∇φ|²+r_c²|Δφ|²)=0`. Its Fourier symbol is `−k²−r_c²k⁴`.
  [L6 2129–2135](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2129)
  assumes the sourced variation. No free shear-texture coupling follows
  from that shear-free reduction. [CM 236–266](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L236)
  inserts a boundary radius; even its separate `−a/R²+b/R⁴` has its
  stationary point at `R²=2b/a`, not `b/a`. Equality of operator
  magnitudes is not stationarity of a 3D energy.
* **Spin contact.** [PP 1827–1833](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1827)
  gives a **difference** of contractions, not `|∇Ω|²`.
  [L6 4674–4678](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4674)
  assumes the split. With metric compatibility and a static closed magnetic
  first-order field, `K_rij=∂_i A_rj` in output/derivative/transport order,
  by cyclic closure. The quadratic integral
  `∫(∂_i A_rj ∂_j A_ri − ∂_i A_ri ∂_j A_rj)` vanishes by parts.
* **Born–Infeld.** [L6 6360–6400](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L6360)
  normalizes the weak limit to **minus** PP's signed shear. Even testing
  the full magnetic square root alone, `−L_BI/P_c=√(1+q²|b|²)−1=w−1`.
  At fixed speeds the derivative of `s³(√(1+q²|b|²/s²)−1)` at one
  is `(w−1)(2w−1)/w>0` wherever `b≠0`. This is no free static balance.
* **Exterior functional.** [NG 637–651](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L637)
  uses `curl v_⊥`, not PP's Ω, and imposes circulations and charges at
  removed tubes. Even extending just that functional to all space, take
  `ξ_s=s ξ(y)` with v and Φ fixed in amplitude. Pressure and deviatoric
  terms scale as `s³`, the field squares as `s`. The integrated pressure
  term is nonnegative since `1−√(1−z)≥z/2`, `z=−div ξ+|v|²/(2c²)`
  and `∫div ξ=0` for zero displacement flux. No minimum along this
  free variation. The exterior boundary problem has different constraints.

**Decision.** A candidate must specify which current balances momentum
and which variables can vary. A constraint that only fixes the flux of
a trial shape does not pass. For a nonflat or coupled candidate write
`∂_μ J^μi=F^i` for the part being tested. With the same localization
its missing contribution must satisfy
`∫⟨x·F⟩=−∫⟨tr₃ J⟩`, including connection forces if present. That is a
testable target before testing stability. No cavity law or new stabilizer
has been used.

## Replay

```sh
tools/ilk-remote --lane amt-scale --no-merge tosh -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/amt_scale_check.py
```

2026-12-12, tosh, one thread: **8/8 OK**. Exact rational controls for
the pins, compact integrals, gauge and dilation, two independent trace
variations, boosted stresses, four-wedge charges, first-order connection
recoil and spin contraction. No trajectories or numerical tolerances.
