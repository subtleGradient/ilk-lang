# Can organization stay localized without a hole?

2026-12-12 · **Paper audit, ours, unratified** · [Work order](../../.tasks/task-shatter-localize.md) ·
[Exact controls](shatter/amt_localize_check.py) · Builds on [scale selection](AMT-SCALE.md) and
[contractibility](AMT-TOPOLOGY.md)

**Answer.** Under the flat PP current, uniform motion does not help a
localized state. A state that is stationary or periodic in **any**
frame moving slower than light must have a negative integrated scalar
trace. The PP trace is never negative. That excludes all subluminal
traveling and traveling-breather states, not only the static and periodic
ones in [AMT-SCALE](AMT-SCALE.md). The remaining PP routes are luminal
packets and long-lived transients that are not exact solutions. Neither
is a survivor in our sense.

The proposed material law SC-1 + R1 does have localized states that last.
The trace deficit there comes from rarefaction and stored heat. **The only
exact survivor we found is a heat spot**: a pressure-balanced region of
comoving heat. R1 has no conduction, so the heat spot never decays. Any
disturbance that shears the material leaves heat spots behind. An energy
detector will flag them, although they have no stress, no order and no
restoring force. Rotational disturbances either leave as shear waves or
diffuse away. A rotational lump lasts at most about `L²/(π²ν)`. Neither
law selects a size.

Conventions: signature `−+++`, `c=1`. Currents are conserved on the
**first** index, `∂_μJ^{μν}=0`. So `J⁰⁰` is energy density, `J^{0i}`
momentum density and `J^{i0}` energy flux. They need not be symmetric.
The scalar trace `τ = η_{μν}J^{μν} = −J⁰⁰ + tr₃J` is a Lorentz scalar.

## Inventory

| | Flat PP current ([C2](AMT-CHANNELS.md#c2--the-symmetric-current-cannot-carry-the-changing-load), [scale](AMT-SCALE.md)) | Modular Lean hyperelastic term | SC-1 cold ([tangent](SC1-TANGENT.md)) | SC-1 + R1 ([relax](SC1-RELAX.md)) |
|---|---|---|---|---|
| Transport law | Assumed `∂J=0`. Not derived from the action. Linear limit `□U=0` | No conservation law stated | Elastic Euler–Lagrange equations; symmetric `T` | Adds Maxwell memory with time `τ`, plus a comoving heat scalar `χ` |
| Conserved charges | Energy-momentum (if conserved). [No tensor winding](AMT-TOPOLOGY.md). Flux is not frozen in ([scale](AMT-SCALE.md#what-could-forbid-the-amplitude-direction)) | — | Labels `s u`, energy-momentum. Kelvin circulation **fails** because shear stress is not potential | The same, minus every circulation law. Heat makes inertia non-barotropic |
| Radiation channels | Luminal | — | Longitudinal waves at `0.820c` (1a) or `0.711c` (1b). Transverse waves at `0.0697c` or `0.0604c` | Same longitudinal waves. Transverse waves propagate only for `k > 1/(2c_Tτ)` (§4). The entropy mode does not move |
| Lengths | `ℓ = c t_p` | the same | **None.** Solutions remain solutions under `(x,t) → λ(x,t)` | `cτ = r_e` ([CM 826](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L826)), `c_Tτ ≈ 0.07 r_e` |
| Trace `τ` relative to rest | `P_c(1−q)(3−q)/q ≥ 0` | adds `χ_h[q²+3/q²−4+2|e|²−2|b|²]`, which can have **either sign** | `(s−1)(s+1−m) + 2αs²Φ` | the same `− χ s` |

## 1. Moving states have a trace budget (L1)

Take any localized conserved current of the rigid form `J(t,x)=F(x−vt)`.
A comoving-periodic current works the same way after averaging over a
period. Require decay faster than `|x|⁻³` so the boundary terms vanish.
Then `∂_j(J^{jν} − v^jJ^{0ν}) = 0`. Testing that against `x_k` gives

    ∫J^{k0} = v^k E,    ∫tr₃J = v·P,    ∫τ = v·P − E.

This holds **without** symmetry of `J`. If the current is Lorentz covariant
and its background is invariant (`U=η` at infinity for PP), `(E,P)` is a
four-vector. In the comoving frame the state is stationary with energy `E′`.
Hidden momentum `P′ ≠ 0` cancels, and

    ∫τ d³x = −E′/γ,        symmetric J:  ∫τ = −E/γ².

**Consequence for PP.** For `|v|<1`, `∫τ ≤ 0`, but PP's `τ ≥ 0` pointwise.
Hence `D ≡ 0`. Uniformly moving and moving-breather textures are excluded
for every subluminal speed and every amplitude. This uses no
fixed-flux or dilation variation. It extends AMT-SCALE beyond stationary and
periodic states. The luminal case `|v|=1` requires `P_∥ ≥ E`. PP allows
that, because its momentum row is **not** dominated by energy: at
`q=1/4, v=1/2`, `J^{0x}/J⁰⁰ = 5/4`, and `|e|/D = α²/|V|` in the slip channel.
So exact luminal lumps are not excluded. They have no rest frame and no
restoring response, and they are packets by definition. The linear limit
`□U=0` has none of finite energy.

**What remains open for PP.** The same dominance failure prevents us from
turning the trace sign into a decay rate for transients that are not
exact solutions. A long-lived PP transient is therefore **unbounded** by
this note. The [trapping argument](AMT-SCALE.md#virial-independent-of-allowed-variations)
needs bounded momentum moments, which nothing yet guarantees.

**Weakest source-internal escape.** The [modular hyperelastic stress](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L57)
`χ_h(UηU−η)` contributes `χ_h[4f(D) + 2|e|² − 2|b|²]` to `τ`. That is
negative where the wedge field dominates. Example: `q=0.99`,
`χ_h=1/4`, `|b|²=4` gives `τ<0`. For a survivor at rest the variant needs

    ∫ χ_h (2|b|² − 2|e|² − 4f) d³x = E′ + ∫ P_c D(3/q−1) d³x,

averaged over a period. This variant is reachable from the sources, but
no conservation law is stated for it. Until one is derived, it gives no
prediction. **Prediction if it is ever closed:** a survivor's core is
dominated by its magnetic wedge (`|b|² > 2f + |e|²` on an energy-weighted
average). A load-dominated lump disperses.

## 2. The SC-1 trace and where its deficit comes from (L2)

From `T = ΠΨ − eη` with `e = (m+χ)s + p + μΦ`, `p=s²/2`, `μ=αs²`,
the deviation from the cold, relaxed state at rest is exactly

    τ − τ₀ = (s−1)(s+1−m) + 2αs²Φ − χs,        τ₀ = 1−m.

This holds in every frame (checked with a boosted, sheared, unrelaxed state).
Compression and shear raise the trace. **Rarefaction (`s<1`) and heat
(`χ>0`) are the only ways to lower it.** The material's rest mass enters
only through `−m(s−1)`. That term cancels for a neutral rearrangement
in a symmetric state at rest.

## 3. The exact survivor: an isobaric heat spot (L3)

R1 gives heat inertia but no pressure and no conduction
([R1 costs](SC1-RELAX.md#1-inputs-and-choices)). Consider `s=1`, at rest,
with relaxed memory (`γ=C`) and an arbitrary compact `χ(x) ≥ 0`.
Then `T − T_cold = χ u⊗u`. Every stress and momentum entry is independent
of `χ`, and `Q=0`. So this is an exact static solution of the full
balance laws for **any** shape and amplitude. Its trace ratio is
`−τ/J⁰⁰ = 1` exactly, the rest-mass value. That satisfies L1 with `v=0`.

**Reachability.** R1 dissipates at `Q = σ′:σ′/(2μτ) > 0` wherever the
deviatoric stress is nonzero. A localized compression in 3D, even a
spherical one, has deviatoric strain. So every generic neutral disturbance
deposits heat where it sheared the material. Under held strain,
`s(χ−χ₀) = μ(Φ₀−Φ)` exactly ([R1 §2](SC1-RELAX.md#2-state-and-algebraic-rates)).
**Compensation:** none is needed. Heating at fixed `s` leaves the pressure
unchanged. No material is exported and no momentum is stored. The rest
of the disturbance leaves as longitudinal and transverse waves.

Blind predictions for any forward run under SC-1 + R1:

* **Size:** the support of past dissipation. No selected size.
* **Motion:** comoving with the material. Its speed relative to the medium is exactly zero.
* **Decay:** none. Any measured decay comes from the solver or from an omitted conduction law. A conduction law would make it diffusive, with lifetime ∝ size²/κ.
* **Signed perturbations:** no restoring force. A displacement is another equilibrium. Compressing or rarefying it leaves `χ` per label unchanged. Waves slow inside because inertia rises by `χ` (`c² ∝ 1/w`), so a heat spot acts as a converging lens for both wave branches, whichever sign the probe has.
* **Distinguishing from organization:** zero stress, zero momentum, `−τ/J⁰⁰=1` and no tensor signature. An AMT-tensor detector sees nothing, while an excess-energy detector sees a lump. **Panel A must subtract `∫sχ` (or report it separately), or it will report heat as matter.**

If a thermal pressure is added later, the heat spot becomes a hot,
rarefied region in pressure balance. It is still static. It exports
`∫(1−s)` labels as an outgoing compression shell at `c_L`. Only conduction
removes it.

## 4. Rotational disturbances: radiate or diffuse (L4)

Linearize R1 at rest. The transverse modes obey Maxwell viscoelasticity,
`ω² + iω/τ − k²c_T² = 0`, with `ν = c_T²τ`:

* For `k > k* = 1/(2c_Tτ)` they travel as shear waves at phase speed `√(c_T² − 1/(4k²τ²))`. Their amplitude decays at exactly `1/(2τ)`.
* For `k ≤ k*` they do not propagate. The slow decay rate lies in `[νk², 2νk²]`. **Lifetime of a rotational component of wavenumber k ≤ 1/(νk²)**, and ≥ `1/(2νk²)`.

With `τ = r_e/c`: `c_Tτ = 0.0697 r_e` (1a) or `0.0604 r_e` (1b).
The crossover wavelength `4πc_Tτ` is `0.877 r_e` or `0.759 r_e`, and
`ν = 0.00487` or `0.00365 r_e c`. Below the crossover, rotation leaves as a
packet. Above it, rotation stays put and diffuses. Lifetime **grows as L²**,
so larger is longer-lived, which is the opposite of size selection. Both
senses of rotation decay identically at linear order. The dissipated
energy ends as a heat spot (§3).

**Neutral reachability and compensating momentum.** Kelvin's theorem fails
here, so rotation is reachable from rest. Sources are a non-potential
drive, the shear stress itself, or heat gradients. An impulsive compact
non-potential force of impulse `I` splits by Helmholtz projection. The
direction average of `k̂k̂ᵀ` is `I/3`. **One third of the impulse leaves
as a dipolar longitudinal shell at `c_L`.** Two thirds is rotational and
stays: in a sphere it is the near field plus a `|x|⁻³` dipole tail. That
tail breaks the decay hypothesis of L1. This is why a moving vortex does
not obey L1's budget: its momentum converges only conditionally. Total
momentum is conserved and spreads diffusively. Its kinetic energy falls
as `(νt)^(−3/2)` and becomes heat.

**Nonlinear regime (classical, conditional).** Take Reynolds number
`Γ/ν ≫ 1`, Mach number ≪ 1, and core size well above `c_Tτ` so the
material behaves as a fluid. A thin ring obeys `dE/dI = U` and
`dU/dI = (7/4 − ln(8R/a))/(8π²ρR³)` at fixed `Γ` and core volume
`a²R`. The right side is negative once `ln(8R/a) > 7/4` (exact jet check). **Push it forward and it grows and slows.**
A packet's speed is unchanged by a push. A massive lump would speed up.
The ring still loses its core to `a² ≈ a₀² + 4νt` and is a long-lived
transient, not a species. SC-1 has no length, so R, a and Γ form a
continuous family.

## Blind predictions

Frozen before any run. Measure trace, flux and centroid velocity from
`J` in a window W. Measure `χ` separately.

| Candidate | Size | Motion | Decay | Signed push or probe | Trace signature | Not an outgoing packet because |
|---|---|---|---|---|---|---|
| PP texture, `v<1` | — | — | **excluded** (L1) | — | would need `∫τ = −E′/γ < 0` | — |
| PP luminal lump | free | `|v|=1` | not bounded | speed unchanged | `P_∥ ≥ E` | it is one |
| Heat spot (R1) | dissipation footprint | comoving, 0 relative to medium | none (no conduction) | neutral; slows waves either sign | `−τ/J⁰⁰ = 1`, zero stress and momentum | stays inside W indefinitely. Not organization |
| Rotational lump `L ≫ 4πc_Tτ` | free, continuous | drifts with the impulse it keeps | `≤ L²/(π²ν)` | forward push: larger and slower (ring) | `|x|⁻³` tail, L1 inapplicable | it does not propagate and its energy goes into heat, not to infinity |
| Rotation `L ≲ 4πc_Tτ` | — | `≤ c_T` | amplitude `e^{−t/2τ}` | — | — | it is one |

**Survivor criterion.** Set an operational test now. A survivor is a
window where `∫_W J^{k0} = v^k E_W` with `|v|<1`, and where `∫_W τ` matches
`v·P_W − E_W` within flux through `∂W`. Its energy must stay localized
after `∫sχ` is subtracted and must return after both signs of probe.
A packet fails the first condition (`|v|=1`) or has a positive `∫τ`
with growing `E σ²`. For symmetric currents
`d²(Eσ²)/dt² = 2(∫τ + M²/E)` with `M² = E²−P²`, which is zero for a
steady state and positive for a spreading one.

## What would reopen this

* For PP: a conservation law with a negative-trace term, as in the modular variant, or a stated non-flat connection force `F` satisfying `∫⟨x·F⟩ = −∫⟨tr₃J⟩` ([decision](AMT-SCALE.md#other-apparent-sources-of-a-length)). Or a bound on momentum moments that makes long PP transients decidable.
* For SC-1: any intrinsic length besides `r_e`. A conduction law, which removes heat spots. A cohesive tension, which gives negative pressure at `s<1` and so a trace resource with a length. Or a strain-gradient term in the memory, which would break the [algebraic-rate H-M](SC1-TANGENT.md#derivation) assumption that §4 uses.
* For both: an exchange law between them ([U3](SOLUTION.md)). Neither alone has both a length and a trace deficit. PP has the length `ℓ` and no deficit. SC-1 has the deficit and no length except the relaxation length `r_e`.

## Replay

```sh
tools/ilk-remote --lane amt-localize --no-merge tosh -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/amt_localize_check.py
```

2026-12-12, tosh, one thread: **8/8 OK** in 0.07 s. Exact rationals:
traveling identity with asymmetric `k` and boosts (with a planted
symmetric-shortcut control), PP and modular trace inventory, PP momentum-row
non-dominance, SC-1 trace in a boosted sheared state, heat-spot statics and
χ-jet, Maxwell transverse roots and bounds, the Helmholtz one-third, and
thin-ring jets. No trajectories.
