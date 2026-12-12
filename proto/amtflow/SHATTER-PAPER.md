# S0: paper checks for the shatter model

2026-12-11, UNRATIFIED. Task [task-shatter-paper](../../.tasks/task-shatter-paper.md), for [SHATTER-PLAN.md](SHATTER-PLAN.md) §7 step 1. Units c = ρ_τ = 1, lengths in fm. r_e = c t_r = 2.8179 fm. Neutron r_c = 0.21003 fm; electron r_c,e = 386.16 fm = r_e/α. Γ = h/M = 2π r_c c unless stated.

## 1. The compressible hollow vortex, exactly, under each pressure law (axis L8)

The flow is steady and circular: u = Γ/(2πr), irrotational outside a void of radius a. In a barotropic medium, Bernoulli reads h(ρ) + u²/2 = h(ρ₀), with h = ∫dP/ρ. The wall is where P = 0, so u_wall follows from the law alone, and a = Γ/(2π u_wall) = r_c c/u_wall.

| Law | P(ρ) or P(u) | Sound speed far away | u_wall | a/r_c | ρ_wall/ρ₀ | Mach at the wall |
|---|---|---|---|---|---|---|
| Bernoulli at fixed density, P = P_c − ½ρu² (PP l.155 with the swirl counted as dh) | incompressible | infinite (inconsistent with his K = ρc², CM l.153) | **c** | 1 | 1 | 0 |
| NG l.637–639: P = P_c√(1 − ΔP/P_c), ΔP = ½(P_c/c²)u² at fixed density | | | **√2 c** | 0.707 | 1 | 0 |
| constant sound speed: P = P_c + c²(ρ − ρ₀) | h = c² ln(ρ/ρ₀) | c | **1.177 c** (√(2 ln 2)) | 0.849 | 0.5 | 1.18 (supersonic) |
| constant bulk modulus K = ρ₀c² (his K, CM l.153): P = P_c + K ln(ρ/ρ₀) | h = K(1/ρ₀ − 1/ρ) | c | **1.139 c** (√(2(e^½ − 1))) | 0.878 | e^−½ = 0.607 | 0.887 |
| bulk modulus softening as α_s² (H15): K = α_s²K₀ | with α_s² = P/P_c and K₀ = 2P_c: ρ dP/dρ = 2P, so P = P_c(ρ/ρ₀)² and h = c²(ρ/ρ₀ − 1) | c | **√2 c** (h → −c² as ρ → 0) | 0.707 | 0 | ∞ (P and sound speed vanish together) |
| ambient P_c/ρc² ∈ {0.4, 0.5, 0.6}, first law | | | √(0.8, 1, 1.2) c = 0.894, 1, 1.095 c | 1.118, 1, 0.913 | 1 | 0 |

- **The plan's "linear-K gas law, 1.18c" is the constant-sound-speed law.** P linear in ρ means a constant sound speed, not a constant bulk modulus. His own bulk modulus K = 2P_c = ρ₀c² (CM l.153), held constant, gives **1.139c**. Corrected in the ledger.
- **Every law puts the wall at or above c**, for the irrotational, stress-free exterior assumed above. A co-rotating exterior can put it at c ([SHATTER-CLOSURE.md](SHATTER-CLOSURE.md) §1). The wall speed is c × (1 to √2), and the radius is r_c × (0.71 to 1.12). The density at the wall falls to between 0 and ½ρ₀ in the compressible laws. A compressible code is required, as the plan says.
- **The softening law has no edge.** Pressure and sound speed vanish together at the wall, so the void opens with no density jump at all.

## 2. The breaking-test table, redone

| Where the medium breaks around a line with Γ = h/M | neutron | electron | Check |
|---|---|---|---|
| state, all swirl as shear: u ≥ v_s | r ≤ r_c/√α = **2.458 fm** | **4520 fm** | plan: 2.46 and 4520, agrees |
| state, the irrotational swirl as dh: u ≥ c | r ≤ r_c: **at the wall only** | at the wall only | agrees |
| rate, t_r × shear rate ≥ 1, shear rate \|du/dr − u/r\| = 2u/r | r ≤ √(2 r_c r_e) = **1.088 fm** | 2 r_e/r_c,e = **2α at the wall: nowhere** | agrees. With the rotation rate u/r instead: 0.769 fm, and still nowhere for the electron |
| place, r ≤ r_e | the whole nucleon | the wall is at **137 r_e** | agrees |
| shattering at De = 1 (α_s = α) against cavitation (α_s = 0) | radii differ by a factor 1/√(1 − α²) = 1 + 2.7 × 10⁻⁵ | the same | the plan's "3 parts in 10⁵" agrees |

**One law must hold both particles.** The electron's wall is in the liquid by the place and rate forms (De = 2α), and in the solid or broken medium by the state form. So any form other than "state" cannot break the medium around an electron-sized cavity with Γ = h/M at all. That makes E7 (two scales, one law) a sharp test of axis L1.

## 3. The erosion bound for each option of axis L3

**Claim.** A steady swirl strains any medium that holds stress. Under his relaxation (H20) strain dissipates at the rate σ:σ/(2η). So only a region carrying **no** shear stress can hold a steady swirl without loss.

**Bound.** If a viscosity ν acts across a 1/r swirl, energy is lost in about Γ/(4π²ν) turns of the wall. With his Maxwell viscosity ν = v_s² t_r = α c r_e this is r_c/(2π α r_e) turns:

- **neutron:** 1.6 turns;
- **electron:** 1/(2πα²) ≈ **3000 turns**, about 2.4 × 10⁻¹⁷ s.

That agrees with the plan, and both are far below its persistence test (10⁵ turns).

| L3 option | Stress in broken medium | Steady state without loss? | Status |
|---|---|---|---|
| none (constant medium) | full | no: the bound above | **dead on paper** (and killed in rung 0b) |
| Y: no shear stress where α_s = 0, strain forgotten | none | yes, inside the broken region. The broken region's outer edge must not erode (§5) | open |
| T: η → α_s η, μ zero where α_s = 0 | none (instant relaxation) | yes, as Y | open |
| Q: μ, K × α_s² | → 0 continuously | yes at α_s = 0. But stiffness returns as α_s rises, so strain stored while soft is stressed again: it makes energy (CA-2) | open, books to be watched |
| I: inertia ρ/α_s | not removed | no: the stressed medium still pulls on the wall. In rung 0b the cavity closed in about 6 τ₀ | **dead on paper** for a free void (its books are also not closed) |
| H14: viscosity diverges at the limit | infinite | no: dissipation is largest exactly where the swirl shears most | **dead on paper** |
| N: Navier–Stokes, ν = α_s ħ/2M | → 0 | yes inside, as Y. But ħ/2M is built from the particle's mass, which axiom A1 forbids | open only with ν = α_s × (a medium constant), e.g. α_s v_s² t_r |

## 4. The planner's two unchecked claims

**Claim 1: a swirl-free ring has no spin and no sign.** **Confirmed.**
- **No spin.** In an axisymmetric flow without swirl, velocity and position both lie in meridional planes. So x × u points along e_φ, and its integral over φ vanishes. The impulse moment ⅓ρ∫x × (x × ω) dV vanishes the same way: ω = ω_φ e_φ is perpendicular to x, so x × (x × ω) = −\|x\|²ω, which also integrates to zero around the axis. The ring carries linear impulse along the axis and no angular momentum about its centre.
- **No sign.** A reflection in any plane through the axis maps the meridional velocity field onto itself. The ring is its own mirror image, and its helicity ∫u·ω is zero because u ⊥ ω.
- **Addition:** in an irrotational exterior, a torus cannot carry swirl around the axis either. A loop around the axis that misses the torus can be lifted over it and shrunk to a point, so its circulation is zero. Spin and handedness therefore need vorticity outside the void, that is, a broken region that holds swirl.

**Claim 2: the only length that can set a mass ratio is c t_r.** **Confirmed, with two refinements.**
- **The medium has one length.** Its constants are ρ_τ (mass/length³), c (length/time), t_r (time) and the pure number α; P_c, μ_s and v_s are built from them. So c t_r is its only length, times any function of α (for example v_s t_r = √α c t_r).
- **α can enter too.** A mass ratio between two species is a pure number. It can come only from α and from where the structures sit relative to c t_r, so it must be f(α).
- **If Γ is free, nothing sets a ratio.** Circulation is an initial condition, and Γ/c is a second length. Unless the medium itself selects Γ (Q1), sizes form a continuum and no ratio is set at all. That is the plan's expected wall E5.

## 5. The sheath, around closed loops (CA-5)

Velocity by Biot–Savart of his own curves, with Γ = h/M of each particle's mass and hollow tubes of radius r_t; α_s² from H3 ([cavity/sheath.py](cavity/sheath.py), receipt `cavity/receipts/sheath.json`). A long straight line yields to 2.458 fm (exact 2.4585), which checks the code.

| | between strands, min \|u\|/v_s | (i) all swirl as shear | (ii) along the strand as dh | (iii) all of it as dh (A4) | broken share of the ball of radius R_max, (i) / (iii) |
|---|---|---|---|---|---|
| ring, tube length L_n (R = 1.29 fm), across its hole | 6.1 | **dies** | **dies** | **lives**: a sheath 0.07 fm thick; 83 % of the hole unbroken | 100 % / 7 % |
| proton trefoil | 23 to 37 (up to 3.1 c) | **dies** | **dies** | **dies**: between strands the flow exceeds c | 100 % / 39 % |
| neutron trefoil | strands touch (his self-contact, NG l.306) | decides nothing | decides nothing | decides nothing | 100 % / 59 % |

Reading (iii) was added after (i) and (ii) were seen, because axiom A4 implies it.

**When the swirl counts against v_s,** as in rung 0b's survivor, the medium around a ring or knot of his size does not break into a sheath around each tube. It breaks into one blob that holds the whole structure, out to 1.4–2.2 fm.

**When it counts against c (A4),** a ring keeps a thin sheath around its tube with unbroken medium across its hole. The proton does not: its strands are close enough that their flows add past c between them. So under A4 a ring is possible, and a trefoil of his size is one broken blob.

What it means for the shatter model: nothing in the medium marks the strands apart. A knot's identity, if it has one, has to be carried by the void's own topology or by vorticity in the broken blob, never by a stressed medium between the strands.
