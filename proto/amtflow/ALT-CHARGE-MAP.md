# Which charge would a distant observer measure?

UNRATIFIED, 2026-12-12. Paper only, no holdout numbers. [task-alt-charge-map](../../.tasks/task-alt-charge-map.md); prompted by [REVIEW-ASTRA.md](REVIEW-ASTRA.md) §"Surface charge is not Hopf number", whose argument this file checks and extends. Sources at upstream `02617fb`.

## His definition

- **[Cavitation Mechanics](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L808) l.808–812.** "Representing the exterior shear state on any enclosing sphere S²_R by the unit Clebsch spinor director m̂ … defines the transverse electric shear 2-form F_ij = (e_τ/4π) m̂·(∂ᵢm̂ × ∂ⱼm̂). Integrating across S²_R locks electric charge to the integer Brouwer-Hopf degree deg(m̂) ∈ π₂(S²)":
  Q_em = (1/4π) ∬_{S²_R} m̂·(∂_θm̂ × ∂_φm̂) dθ dφ = 2(Lk − Lk₀) ∈ ℤ.
  It also says ∇·E^eff ≡ 0 "everywhere outside cavitated cores".
- **[Nuclear Geometry](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L497) l.497–511.** Gauss's theorem on Ω_ext = ℝ³ ∖ ∪ₐ 𝒯ₐ (the tubes removed). Each charge is the flux through a cavity boundary ∂𝒯ₐ. "Deriving |Q| = 1 directly from the nonlinear 3D boundary equations of Û_{μν} remains an open PDE problem."

So his electric charge is a **surface degree, π₂**, defined on a domain with holes. It is not the Hopf number (π₃), which is what P4's instrument measures.

## The observables, kept apart

| Observable | Domain it needs | Conservation | Parity (x → −x) | Conjugation candidate | Sources | Leading far field |
|---|---|---|---|---|---|---|
| **Surface degree d** (his Q_em) | sphere around a hole: the director undefined or singular inside | F = n*ω is closed (dF = 0) wherever n is smooth, so d is the same on every sphere enclosing the same holes; it changes only through a singularity | d → −d | the antipodal map n → −n (degree −1): d → −d | holes, cavitated cores, hedgehog points | n → ±r̂-like; gradient energy density ≥ 2\|d\|/r² (below); F² density ∝ d²/r⁴ |
| **Hopf number H** (P4's instrument) | the whole ball with fixed boundary value (ℝ³ ∪ ∞ = S³) | conserved under smooth evolution below the wall | H → −H (improper domain map) | n → −n: H → (−1)²H = H (not reversed) | none in a smooth field; changes only through a hedgehog pair, which the wall forbids | localized; dipolar tails (Ward) |
| **Phase circulation** (P3) | plane minus points (2D), or space minus lines | κ∮∇θ is quantized and conserved | flips sign | ψ → ψ* | vortex cores | v ∝ 1/r; log energy |
| **Helicity** ∫u·ω (P2) | fluid volume | ideal barotropic flow only; continuous values | pseudoscalar | none | — | — |
| **Gauss flux of E^eff** (his NG) | ℝ³ minus cavities | ∇·E^eff = 0 outside them | follows d | follows d | cavity boundaries | 1/r² if E^eff ∝ F |
| **Spin** | — | angular momentum and its flux | axial | — | — | — |

**The theorem behind the first two rows** (as in the review; I rederived it). For a unit field n smooth on a ball B, dF = 0, so ∫_{∂B} F = ∫_B dF = 0. Every smooth P4 configuration has degree zero on **every** sphere, around each lump and around their sum alike. The Hopf number is a different integer. His "deg = 2(Lk − Lk₀)" therefore cannot hold for a smooth director: it needs the director to be undefined somewhere inside.

**The energy of a nonzero degree with P4's gradient term.** On a sphere of radius r, the angular Dirichlet energy of a degree-d map is at least 8π\|d\| (twice the area Jacobian ≤ the sum of the two squared derivatives). P4's energy density has quadratic part s = Σ\|Dᵢn\|², with coefficient 1 in package units. So E ≥ ∫ 8π\|d\| dr = **8π\|d\| (R − r₀)**: it grows linearly with the outer radius. P4's cavitation wall adds one thing. For n = r̂, s = 2/r², so ζs ≥ 1 for r ≤ √(2ζ) (0.32 at ζ = 0.05). **The wall forces a cavitated core of radius √(2ζ) around any unit surface degree**, much as his text has it, and gives no law for what happens on or inside it.

## Predicted readings

| Configuration | Hopf H | Degree on small spheres | Degree on a large sphere | Q_em (his) | Energy |
|---|---|---|---|---|---|
| smooth unit Hopf map (P4's knot) | 1 | 0 | 0 | **0** | finite (the knot's) |
| punctured radial director n = r̂ on B_R ∖ B_{r₀} | undefined (n is not constant at infinity, and the domain is not S³) | 1 | 1 | **+1** | ≥ 8π(R − r₀): diverges with R; the core r₀ ≥ √(2ζ) is past P4's wall |
| neutral pair: hedgehog at x₁, antihedgehog at x₂, constant at infinity | not defined with punctures (linking of regular preimages can be read only relative to the cores) | +1 and −1 | 0 | +1 and −1, total 0 | ≈ 8π\|x₁ − x₂\| + cores: **linear confinement, not Coulomb** |

A smooth neutral pair (no punctures) has degree 0 on every sphere: in a smooth field, small-sphere degrees vanish. In P4 a hedgehog pair needs a core past the wall, so **below the wall P4 can never create or hold an electric charge**. Q_em ≡ 0 for every evolution that stays resolved.

## What each path can actually test

| Path | Q_em defined? | RR2 (unit charge) | RR3 / RR4 (conjugates, conservation) | RR7 (light) | RR8 (spin ½) | RR9 (1/r²) |
|---|---|---|---|---|---|---|
| P2 shatter (voids) | no: it has holes but no director | untestable in his charge (helicity sign is not his charge) | in his charge, untestable | sound/shear waves only | no | untestable |
| P3 phase fluid | no (π₁ in 2D) | untestable in his charge; circulation steps are a different integer | for circulation only | killed (sound only) | killed on paper | untestable |
| **P4 director, as run** | yes, and **identically 0** below the wall | **killed on paper in his charge**: no charged state exists below the wall; with a core past it, the continuation is unresolved (no law) | in Hopf number only (H is conserved, P flips it, C = n → −n does not). Not his electric charge | needs a vector response transverse to **k** (REVIEW-ASTRA RR7); not shown | conditional (Finkelstein–Rubinstein for odd H) | no charges, so no Coulomb law; Hopfions interact dipolarly |
| P4 + a cavitated core with a boundary law | yes | testable once the core law exists | testable | as P4 | as P4 | **fails** with P4's quadratic far-field term: the energy is linear in separation. Needs the S-load term not to see transverse director gradients in the far field, so that F² ∝ 1/r⁴ alone carries the field |
| P5 rotation field | π₂(SO(3)) = 0: no surface degree for a smooth field | as P4 | π₃(SO(3)) = ℤ (Skyrme-like) is also neutral | — | — | — |
| P8 gauge field | a separate field carries Gauss flux | testable | testable | yes | — | testable |

**Consequences for the razors.** RR2 and RR4 must be stated in **his** charge, Q_em, the surface degree. In Hopf number they test a different, neutral quantity (baryon-number-like at best). P4's E1/E3 textures are neutral species. P4 as run is cut by RR2 in his charge: no unit-charged species can exist below its wall. That is an analytic result about the medium, not a generic-run kill. The ingredient it points to is a cavitated core with a boundary law, plus a far field in which only the F² (his A:A) term survives. Otherwise, a separate gauge field (P8).

## One question for Binyamin (source-specific)

> At CM l.808–812 and NG l.497–511: is the director m̂ defined inside the cavitated cores 𝒯ₐ?
> - **If not:** which boundary condition on ∂𝒯ₐ, and which evolution equation, set and preserve its degree there? And what removes the far-field cost of the S-load term, which for degree d is at least 8π|d| per unit radius and so gives an energy linear in R, leaving only the A:A (F²) term to give a Coulomb 1/r?
> - **If so:** a smooth m̂ has degree zero on every sphere, so which other field carries the nonzero Gauss flux?
>
> In either case, how does Q = 2(Lk − Lk₀) follow, given that the sphere degree (π₂) and the linking or Hopf number (π₃) are independent invariants?

Not sent; for the orchestrator to show the user first.
