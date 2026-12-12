# If stiffness softens with the reserve, can smooth flow open a vacuum?

2026-12-12 · [Work order](../../.tasks/task-opening-softening.md) · Paper only, **UNRATIFIED**, OURS. A conditional falsification of the Q reading in [OPENING-TRACTION.md §5](OPENING-TRACTION.md#5-reference-stiffness-versus-a-release-law). No solver campaign; the one numeric reference is an existing instrument receipt.

**Answer.** Take the Q reading: K_local = qK₀ is the true bulk modulus ρ dP/dρ of a medium carrying its own mass. Then P = P_c(ρ/ρ_τ)², a γ = 2 gas, and a gap is a vacuum: no material and P = 0, reached only as ρ → 0.
- **In planar 1D, smooth positive data cannot reach vacuum in finite time** while the solution stays classical. Continuity alone shows that a finite-time vacuum needs a non-integrable *expansion* rate. For this law the expansion rate is bounded above for all classical solutions (prior art below), and every finite-time singularity is compressive.
- **For a separating Riemann step** at reference density, a positive-width vacuum needs a velocity difference strictly above 4c (above 2c each side in the symmetric case). Equality gives a zero-density point.
- **No subluminal opening is possible next to medium at reference density.** Subluminal opening needs both sides depleted.
- **For our search:** under this reading, a smooth 1D planar run that opens a vacuum in finite time is an instrument error, not a result.

Units: ρ_τ = c = 1, P_c = ½, q = P/P_c. Planar 1D, normal flow, no shear, no fields, inviscid, barotropic. Multi-D is not treated. §1–§5 use Newtonian inertia ρ; §6 gives the relativistic-inertia version used by SC-1.

## 1. Three readings of "K_local = qK₀ with reference inertia"

[Cavitation Mechanics 1142–1152](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1142) gives K_local = qK₀, K₀ = 2P_c, and c_local = √q c "using reference inertia ρ_τ". With q = P/P_c this is a law only once one says **which modulus** K_local is.

The equations of motion do not choose. Eulerian ρ(u_t + uu_x) = −P_x and Lagrangian ρ_τ u_t = −P_X (with v = ∂x/∂X = ρ_τ/ρ) are the same physics in two coordinates: the inertia is the same mass, ρ dx = ρ_τ dX. **"Reference" or "transported" inertia changes nothing in the full nonlinear momentum equation.** What changes is the stiffness the closure assigns, and hence the characteristic speed a = √(dP/dρ) that the equations themselves impose:

| Reading | K_local is | Law | Eulerian sound speed a | CM's c_local = √(K_local/ρ_τ) is | Zero of P |
|---|---|---|---|---|---|
| **(i) Q, transported** | ρ dP/dρ (bulk modulus) | P = ½ρ² (γ = 2) | √ρ = q^{1/4} | not a characteristic speed except at ρ = 1 | ρ = 0 only |
| (ii) mixed (TRACTION §5) | ρ_τ dP/dρ | P = ½e^{2(ρ−1)} | e^{ρ−1} = √q | the Eulerian speed | **none**: P(0) = ½e⁻² > 0 |
| (iii) reference configuration | −dP/dv (linear-elastic about the reference) | P = ½e^{−2(1/ρ − 1)} | e^{1−1/ρ}/ρ ≤ 1 | the speed in reference (material) length per time | ρ = 0 only, essential (all derivatives vanish) |

- **(i)** is the Q reading of this task, and it is our code's `press = "Q"` at P_c = ½ ([core1d.py](shatter/core1d.py): P = P_c ρ^{1/P_c}). It is superluminal in compression: a > c for ρ > 1.
- **(ii)** cannot carry [Nuclear Geometry](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L642)'s traction-free face at all: P > 0 at every density, so no material state has zero traction. It is excluded as an opening law.
- **(iii)** is subluminal everywhere: max a = c at ρ = 1.

**At zero temperature, classical against AMT:**
- **A classical cold *condensed* medium** (liquid or solid at T = 0) has P = 0 at a finite density and tension below it. A gap opens by fracture or cavitation under tension, which needs a strength law. The K and S laws of [O1](OPENING.md) are of this type: finite-density shelf, ρ_b = 0.607 and 0.5.
- **Readings (i) and (iii) are gas-like instead.** They have no cohesion and no tension, and P → 0 only with the material itself. Classical zero-temperature analogues of (i) are shallow water (h for ρ, P = gh²/2, a dry bed as vacuum) and the Thomas–Fermi limit of a T = 0 condensate (P = gρ²/2, quantum pressure dropped). In both, a "gap" is an empty region, not a crack.
- **AMT differs from both.** P_static is a depletion of a reserve, with kinematic and gravitational loads (q = 1 − |v|²/c² in the shear-free flat specialisation, [TRACTION §3](OPENING-TRACTION.md#3-which-preprint-tensor-is-conserved)), not a thermal or cohesive pressure.
    - If q depends on |v|, the medium is **not barotropic.** Everything below then applies only to the density-only part of the law, and the kinematic route to q → 0 at finite density is **outside this note** and unresolved.
    - A barotropic shock at zero temperature dissipates mechanical energy with no temperature to receive it. Classically that energy becomes heat. AMT names no receiver, which is one more reason for no physical shock claims ([SHATTER-STRICT §9](SHATTER-STRICT.md#9-the-2d-numerical-fluxes-losses-under-refinement)).

## 2. Smooth positive data: continuity bounds the time to vacuum

Along a particle path X, continuity gives

    ρ(X, t) = ρ₀(X) exp(−∫₀ᵗ u_x(x(X,s), s) ds).            (1)

- **Bounded expansion means no finite-time vacuum.** If u_x ≤ M on [0, T], then ρ ≥ ρ₀ e^{−MT} > 0. Finite-time vacuum at a label needs ∫₀ᵀ u_x dt = +∞: an expansion rate that is not integrable in time, at least of order 1/(T − t) for ρ ~ (T − t)^β.
- **Equivalently,** the velocity must leave L¹(0, T; W^{1,∞}) through its *positive* gradient. This is a loss of regularity of an **expansive** kind.
- **A gap of positive width needs a jump in the flow map.** With mass coordinate m, the specific volume v = ∂x/∂m obeys v_t = u_m. A gap of width W between labels m*⁻ and m*⁺ is a jump of x(·, t) of size W, so v must acquire a Dirac mass. That requires ∫₀ᵀ [u](m*, t) dt = W > 0: an **expansive velocity jump** sustained in time.

**What the Q reading's equations allow** (Riemann invariants w, z = u ± H, with H(ρ) = ∫₀^ρ a/r dr = 2√ρ for (i)):
- **Classical solutions.** w and z are constant along their characteristics, so

      H(x, t) ≥ (inf w₀ − sup z₀)/2,    i.e.  a ≥ (inf w₀ − sup z₀)/4 for (i).   (2)

    If inf(u₀ + H₀) > sup(u₀ − H₀), the density is bounded below for all time.
- **Prior art for the general case** (checked against the abstract of [G. Chen, arXiv:1508.04337](https://arxiv.org/abs/1508.04337), Indiana Univ. Math. J. 2017; γ-law isentropic Euler, which includes γ = 2): for any classical solution with inf ρ₀ > 0, ρ ≥ C(1 + t)⁻¹, and **u_x is bounded above uniformly in time.** Gradient blow-up, when it happens, is u_x → −∞, a shock. With (1) this already excludes finite-time vacuum in the classical class. Chen's rate is optimal: smoothed data with far states beyond the vacuum threshold approach vacuum only as t → ∞, as their self-similar limit is the Riemann vacuum.
- **After a shock, this note settles no general lower bound.** Lax shocks between positive states are compressive, but (2) uses smooth characteristic transport. For example a right-moving Q shock from (ρ,u) = (4,√(45/8)) to (1,0) satisfies the jumps; w drops and z on the left exceeds z on the right. The classical argument does not propagate arbitrary lower bounds on w or upper bounds on z through shock interactions. A sharper theorem may exist (Liu and Smoller, 1980); it was not verified here.
- **Reading (iii)** has the same continuity criterion and the same structure of (2), with H = √q. The uniform bound on u_x is proven above for the γ-law only, so for (iii) the classical-solution statement rests on (1) and (2) alone.

**Loss of regularity that would be necessary**, for a finite-time vacuum from smooth positive data in planar 1D under (i):
- leaving the classical class with a non-integrable *positive* u_x, which γ-law classical solutions cannot do (Chen); or
- an expansive velocity jump, which is not Lax-admissible; or
- data already discontinuous (§3).

The classical argument does not classify general weak continuations.

## 3. The exact discontinuous release threshold

Two uniform positive states (ρ_L, u_L) and (ρ_R, u_R). The two-rarefaction solution contains vacuum iff the invariants cross:

    u_R − u_L ≥ H(ρ_L) + H(ρ_R).                          (3)

- **At equality,** the two fans touch at a point of zero density.
- **Below it,** the middle state has H* = (u_L + H_L − u_R + H_R)/2 only on the two-rarefaction branch, H* ≤ min(H_L,H_R).
- **Opening against O1:** for (i) and (iii) the vacuum faces have ρ = 0 and a = 0. There is no finite-density shelf as in O1's K and S laws, where release stops at ρ_b > 0 with a_b > 0.

Symmetric release from reference density (ρ = 1, u = ∓U), and unequal-density and subluminal cases:

| Law | H(1) | Symmetric threshold U | Opening face | Subluminal opening (\|u\| < c, so u_R − u_L < 2) |
|---|---|---|---|---|
| K, O1: ½ + ln ρ | 2(e^{1/4} − 1) = 0.568 | 0.568c | shelf ρ_b = 0.607, a_b = 1.284c | yes, at reference density |
| S, O1: ½ + ρ − 1 | ln 2 = 0.693 | 0.693c | shelf ρ_b = ½, a_b = c | yes |
| **(i) Q: ½ρ²** | **2** | **2c** | vacuum, a → 0 | only if √ρ_L + √ρ_R < 1, i.e. q_L^{1/4} + q_R^{1/4} < 1. Equal states: ρ < ¼, q < 1/16. **Never next to a reference-density state** (2√1 = 2 uses the whole budget) |
| (iii): ½e^{−2(1/ρ−1)} | 1 | c (luminal) | vacuum, a → 0 | only if √q_L + √q_R < 2: needs some depletion; e.g. q = 0.81 both, at relative speed 1.8c |
| (ii): ½e^{2(ρ−1)} | n/a | none | no traction-free state | none |

- **Unequal densities, example (i):** ρ_L = 1 against ρ_R = ¼ needs u_R − u_L ≥ 3.
- **Classical controls,** not particle speeds. Material speeds of the ensemble (G3 and G4 up to M = 1.2, relative 2.4c) do not meet (i)'s reference threshold of 4c even with discontinuous data.
- **Instrument check against existing receipts:** [surface1d.py](shatter/surface1d.py) control D releases (i) into an existing cavity and converges to the exact fan, front speed → 2c ([SHATTER-STRICT §8](SHATTER-STRICT.md#8-an-already-open-1d-free-surface-strict-instrument-tests)). That is an *already open* face, not an opening.

## 4. What this falsifies, and what it does not

**Falsified, under the stated conditions** (planar 1D; density-only Q reading (i); inviscid; no shear or fields): "smooth AMT flow from positive data opens a vacuum in finite time".
- **For classical solutions:** by (1) with Chen's upper bound.
- **For entropy solutions:** wherever the invariant-range condition (2) holds strictly.

**Not falsified:**
- multi-D (where (1) holds with div u, but no upper bound is cited here);
- the kinematic route q → 0 at finite density, which is non-barotropic;
- readings with cohesion or a finite-density zero (O1's K and S, with their own [obstruction](OPENING-OBSTRUCTION.md));
- entropy solutions where (2) fails;
- AMT itself, which has not chosen a reading.

## 5. Consequences for our search

1. **Under (i), opening is a vacuum event, never a cut.** A strict planar 1D or 2D run with `press = "Q"` from smooth starts should **never** stop at a cut-off: there is none, and ρ_cut = 0. Density decays at most algebraically. A run that reaches ρ = 0 or the representability stop (ρ < 1e-300) in finite time signals an instrument fault (resolution, a scheme that is not positivity-preserving, a bad start). It goes to the instrument log, never to E3.
2. **E3 ("a void outlives") cannot be asked of smooth 1D starts under (i).** Only planted, already-open cavities (instrument tests) or discontinuous starts beyond (3) have a vacuum at all. A discontinuous start is a choice of ours; COLLIDER-PLAN's genericity check would have to say whether it is generic.
3. **The ensemble cannot open next to reference-density medium under (i) by its own speeds.** Release thresholds are 2c a side, so only depleted regions (q < 1/16 for equal states) open subluminally. Under (iii) the threshold is c; under O1's K and S, 0.57c and 0.69c.
4. **The readings must be named before any opening criterion is used.** "Reference inertia" does not change the momentum equation, only the closure. Every run and note should record which of (i), (ii), (iii) it means. (ii) is out: it has no traction-free state.
5. **What would let (i) open spontaneously:** a non-barotropic depletion (q falling with |v| at finite density), multi-D focusing of expansion (not analysed), or a law with cohesion. Each is a new constitutive statement for Binyamin to make or reject, not something to tune.
6. **No solver change follows.** The strict path already stops rather than repairs, and the Q law has no cut-off to reach.

## 6. The same law with relativistic inertia: SC-1

The living solution's intact law, [SC-1](SC1-ENERGY.md), has the same pressure p = P_c s² (s = n/n₀), but relativistic inertia: the enthalpy w = e + p = s(m + s), not the rest density. Then:
- **Bulk sound speed:** a² = K/w = 2p/w = s/(m + s), which is 0.816c at rest for SC-1a (m = ½) and 0.707c for SC-1b (m = 1). It vanishes at vacuum as √(s/m). Shear (μ = 2αp) is set aside here; this is the shear-unloaded bulk part.
- **The continuity criterion carries over** with proper time: n = n₀ exp(−∫θ dτ), θ the expansion. Finite-time vacuum again needs a non-integrable expansion.
- **The invariant-range bound (2) carries over** for classical solutions. The Riemann invariants are rapidity φ ± H, with H(s) = ∫₀ˢ a dn/n = 2 asinh(√(s/m)).
- **Not established here:** a relativistic analogue of Chen's uniform upper bound on the expansion rate. So for SC-1 the finite-time statement rests on (1) and (2): proven where the invariant ranges do not cross, open otherwise.
- **Release threshold (3) in rapidity**, φ_R − φ_L ≥ H_L + H_R, with H(1) = 2.292 (SC-1a) or 1.763 (SC-1b):

| Symmetric release, speed per side | from rest density | from s = ¼ | from s = 0.1 |
|---|---|---|---|
| SC-1a (m = ½) | 0.980c | 0.866c | 0.700c |
| SC-1b (m = 1) | 0.943c | 0.745c | 0.553c |

With relativistic inertia an opening is always subluminal in principle, but from rest density it needs 94–98 % of c on each side. The Newtonian (i) values of §3 do not apply to SC-1. m = 0 (the stiff fluid, a = c) never opens.

## Smallest question for Binyamin

> When stiffness depletes as K_local = qK₀ with "reference inertia", is K_local the bulk modulus ρ dP/dρ of the material as it moves, or the stiffness −dP/dv about the undeformed reference? And does q depend on the flow speed at fixed density? The first answer sets whether a released face reaches vacuum at 2c or at c; the second decides whether a cavity can open at finite density at all.
