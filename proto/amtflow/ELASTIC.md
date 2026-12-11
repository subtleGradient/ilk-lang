# Your elastic medium, in motion

A note for Binyamin Tsadik Bair-Mosheh, 2026-12-11. We tried to run your Maxwell medium as a moving 3D fluid, with your constants and nothing else. It works. This note says what it does, what went wrong the first time (our doing, not yours), and where the paper could help us go further.

Sources: CM is *Cavitation Mechanics*, NG is *Nuclear Geometry*, PP is the *Asymmetric Tensor Preprint*, CS is the *Cheat Sheet*, all at upstream `02617fb`. Status: UNRATIFIED working notes.

## In short

1. **Your equations work as written.** With μ_s = ρ_τ v_s² and t_r = r_e/c (CM l.828, l.956), and no added viscosity or limiter, a neutron trefoil whose tube wall moves at your limit v_s runs cleanly. The stress stays physical everywhere, energy closes, and three grids agree on the energies to within 0.05 %.
2. **Our first attempt failed because of us.** We stored the stress in a form that loses its physical meaning on a coarse grid, and we had added a viscosity that switches itself off inside the core.
3. **You already chose the finite-strain law.** You name the Almansi strain (CM l.764, PP l.2288). That fixes the time derivative your Maxwell equation leaves open.
4. **What the medium does is the interesting part.** A smooth vortex tube inside it does not hold together. It radiates away as shear waves at v_s, and your own linear wave equation predicts how fast to within 0.6 %, with no adjustable number. Something has to separate the spinning core from the elastic medium around it. In your theory that is the cavity wall, which we do not yet have.

## The equations we ran

Incompressible, density ρ_τ = 1, c = 1, lengths in fm:

    ∂u/∂t + u·∇u = −∇p + ∇·σ,   ∇·u = 0
    σ + t_r σ̂ = 2 μ_s t_r D,     σ̂ = Dσ/Dt + σ·∇u + (∇u)ᵀ·σ     ((∇u)_ij = ∂u_i/∂x_j, D its symmetric part)

| Symbol | Value | Source |
|---|---|---|
| μ_s/ρ_τ = v_s² | α = 1/137.036 | CM l.153 |
| t_r = r_e/c | 2.81794 fm/c | CM l.956 |
| wall speed (amplitude A2) | v_s = 0.0854 c | NG l.472 |
| curve, tube radius | your b_u, L, r_t | NG l.191, l.306, l.312 |

The tube is a smooth Gaussian core of radius r_t (ours). The medium starts unstressed (ours).

**Why that derivative.** You print ∂σ/∂t and ∂ε/∂t. For small waves that is all one needs. Once the medium flows and turns, the stress has to be carried and rotated with it, and there are several ways to do that. Your text picks one: near the limit you use the Almansi strain, and the Almansi strain grows at exactly the rate D only when its rate is taken as σ̂ above (the "lower-convected" rate). With t_r → ∞ the law is then σ = 2μ_s ε_Almansi, Hooke's law with your finite strain. Our first attempt used the opposite convention ("upper-convected"), which is common in polymer physics and is not in your papers.

## What went wrong the first time

Our level M3 blew up, with the stress turning unphysical from about 1 τ₀ (τ₀ = 0.378 fm/c). We ran cases with known answers to see whether that came from the equations or from the computer.

| Test | Finding |
|---|---|
| steady and start-up shear, uniaxial stretching | exact solutions reproduced to 1e-13 |
| four-roll mill with the flow held fixed, Weissenberg number 2 | **Equations:** the stress really does grow without limit, as e^{3t}. **Numerics:** the stress also turned unphysical, over 60 %, 27 % and 0.5 % of the area on grids of 64, 128 and 256. Only the second is an error, and it disappears with the grid |
| two vortices in 2D at your constants | bounded. The flow pays for the stretching with its own finite energy |
| the same stress stored as a square root or a logarithm | positive at every grid in 2D. In 3D the logarithm (Fattal and Kupferman 2004) is the robust one |

So the endless stretching is real only for a flow that something keeps driving. A free vortex runs out of energy first. Your speed limit makes this quantitative: elastic energy cannot exceed the kinetic energy it came from, so the stored strain can only reach about (u/v_s)². At u = v_s that is of order one.

Two things in M3 were ours and did harm: storing the stress directly, and a solvent viscosity throttled to nearly zero in the core. The new level drops both. With the throttle kept, the square-root form also failed, at about 1.1 τ₀. We did not test the logarithm with the throttle.

## What works

**Level `M3e`: your Maxwell stress as the only force besides pressure.** No solvent, no limiter, no stress diffusion. The choice was frozen in [elastic/FREEZE.md](elastic/FREEZE.md) before any proton was run.

| Check, neutron at wall speed v_s, to 10 τ₀ | Result |
|---|---|
| energies at 96, 144, 192 cells | kinetic to 4 digits, elastic to 0.05 % |
| physical stress (positive, det C ≥ 1) | everywhere, at 144 and 192 cells |
| largest stress | 0.72 μ_s |
| energy balance | closes to 2e-5 or better in double precision, 4e-4 in single |
| half the time step | same energies to 4 digits |
| proton and in-medium proton, run afterwards | equally clean |

**How much the choice of derivative matters.** We ran five readings: yours with Almansi, the polymer convention, Hooke's deviatoric stress turned with the medium, the plain material derivative, and the bare ∂/∂t you print. Kinetic energies agree within 0.8 % up to 4 τ₀ and within ±2.5 % at 10 τ₀. Peak vorticity is more sensitive, up to 14 %. At your speed limit, the open question in the derivative barely changes the answer.

**Beyond the limit.** With Γ = h/M (NG l.469) the tube's swirl peaks at 13 v_s, and where strands meet the flow reaches 30 v_s, or 2.5 c. Your compliance α_s² = 1 − Ma² − M_s² is then far below zero, so this is outside your medium's range. The equations can still be integrated. With the logarithm and a constant small viscosity (ours, a tenth of ħ/2M), the neutron stays physical on 99.96 % of the volume to 2 τ₀ at 144 cells, with energy closed to 1e-5. In a ring at the same amplitude, the share of the volume that breaks the exact rule det C ≥ 1 falls from 1.6 % to 0.4 % to 0.03 % on finer grids. Peak stresses there are not converged; energies are.

## What the medium does with a knot

Within 10 τ₀ the neutron keeps 27 % of its kinetic energy and the proton 33 %. We asked whether that is turbulence, reconnection, or something simpler. Dropping every nonlinear term from your equations leaves

    ∂²u/∂t² + (1/t_r) ∂u/∂t = v_s² ∇²u

which can be solved exactly from the same starting flow.

| t/τ₀ | neutron, full run | neutron, waves only | proton, full run | proton, waves only |
|---|---|---|---|---|
| 2 | 0.857 | 0.857 | 0.868 | 0.869 |
| 4 | 0.630 | 0.632 | 0.668 | 0.669 |
| 6 | 0.464 | 0.464 | 0.528 | 0.527 |
| 8 | 0.349 | 0.348 | 0.420 | 0.421 |
| 10 | 0.267 | 0.266 | 0.328 | 0.330 |

(Kinetic energy over its starting value.)

- **The knot radiates.** A spinning tube bonded to an elastic medium twists it, and the twist leaves as shear waves at v_s. Crossing one tube radius takes 1.4 fm/c, or 3.8 τ₀.
- **The proton–neutron difference here is geometry.** The wave equation knows nothing about protons, and it gives the same split. It comes from both the size and the shape of the knot; see the next table.
- **The core lines stop reading as a trefoil** between 2.4 and 3.7 τ₀ for all three knots. By then the cores have spread into one another, so we would not call that a lifetime. The campaign runs below time it more finely.

**Size or shape?** Your proton differs from your neutron in two ways: its largest radius R_max is 15 % bigger, and its curve has half the pitch (b_u 0.236 against 0.471). We exchanged the two on the wave equation alone, with tube radius and circulation left as they were. Kinetic energy left at 10 τ₀:

| | neutron's size (R_max 0.706 fm) | proton's size (R_max 0.813 fm) |
|---|---|---|
| **neutron's shape** | 0.266 (the neutron) | 0.307 |
| **proton's shape** | 0.285 | 0.330 (the proton) |

About two thirds of the split is size and one third is shape. There is a second way to say it. Your two curves have almost the same arc length (8.11 and 8.12 fm), and a proton curve cut to exactly the neutron's length still gives 0.330. So at equal length of tube, the whole difference is how the tube is coiled. In a box 1.5 times wider every number rises by about 2 % and the conclusion stays the same. This test was made after the proton results were known, so it is exploratory.

This is not evidence against your nucleon. It says that a *smooth* core, bonded to the medium, cannot be it.

## Questions for you

1. **What decouples the spinning core from the medium?** Your static problem has a cavity wall with no traction, σ·n = 0 and v·n = 0 (NG l.651). A wall like that cannot drag the medium around, so it would stop this radiation. Is that its role? If so, the moving cavity wall is the next thing to simulate, and we would need its law of motion. *Update 2026-12-11:* we simulated it ([CAVITY-RESULTS.md](CAVITY-RESULTS.md)). A free wall does not stop the radiation: at your speed limit the swirl around it halves in 1 to 3.5 τ₀, as around the smooth core. The only thing that kept it was a layer of medium yielded by a swirl faster than v_s, which needs Γ = h/M to be a flow of material. Which do you mean?
2. **Which clock sets De?** You use t_obs = r/c, which makes the medium solid out to r_e = 2.82 fm (CM l.828, NG l.316). Matter that moves at v_s takes r/v_s, and then De = √α r_e/r reaches 1 at 0.24 fm, about two tube radii. Is the nucleon (0.7 to 0.8 fm) inside a solid, or only its core?
3. **Did you mean the Almansi rate?** We took σ̂ from your strain. If you meant something else, tell us which. At your speed limit it changes the energies by a few percent at most.
4. **Does the wall-speed limit apply to one tube or to the whole flow?** With each tube at v_s, the flow where strands meet reaches 1.5 v_s in the neutron and 1.7 v_s in the proton.
5. **How does α_s enter the elastic law?** We left μ_s constant. CM l.1031 throttles the viscosity by α_s, and NG l.1587 gives the wave speed as α_s c. Should μ_s soften near the limit too, or harden, as PP l.2288 ("strain-hardening") suggests?
6. **One dissipation or two?** Maxwell's law already carries a viscosity, μ_s t_r = α c r_e = 0.0206 fm·c. CM l.1042 gives ħ/2M = 0.105. Are these the same thing?

## What we changed, and what we did not need

| | Status |
|---|---|
| your μ_s, t_r, v_s, curves and radii | unchanged |
| time derivative | your Almansi strain decides it; a reading, not a change |
| Gaussian core, unstressed start, incompressible flow | ours, as in every level |
| square-root or logarithmic variable, smooth cut-off at the grid scale | numerics. The cut-off's energy loss is booked and shrinks with the grid |
| α_s as a ceiling on stress, FENE-P, Giesekus, stress diffusion | **not needed, not used** |

No third step was needed: we did not have to change your equations.

## The campaign runs

`M3e` joined the campaign as a secondary level through amendment A-006 in [PREREG-AMENDMENTS.md](PREREG-AMENDMENTS.md). The medium was frozen before any proton was run in it. The amendment was written after the first proton results, so the proton–neutron energy split stays exploratory. Twelve runs followed on 2026-12-11, to 10 τ₀, with the campaign's own instruments and core lines every 0.05 τ₀.

| | neutron | proton |
|---|---|---|
| kinetic energy left at 10 τ₀ (same at 96, 144, 192 cells to 5 digits) | 0.2669 | 0.3284 |
| core line stops reading as a trefoil, at 96, 144, 192 cells | 2.75, 2.50, 2.40 τ₀ | 3.50, 3.45, 3.40 τ₀ |
| the same, start disturbed by one part in a million (144) | 2.50 τ₀ | 3.45 τ₀ |
| the same, mirror image (144) | 2.50 τ₀ | 3.65 τ₀ |
| smallest det C at 144 and 192 cells (exact rule: at least 1) | 1.0000 | 1.0000 |

- **The flow is not chaotic here.** A disturbance of one part in a million stays at the level of round-off to the end. At this amplitude, the outcome follows from the starting knot.
- **The proton's line lasts about one τ₀ longer**, against a spread of 0.35 τ₀ between grids and mirror images. The cores have spread into one another by then, so the line fades more than it breaks. The tracker files this under "reconnect".
- **No verdict.** The campaign's rules call this level undecided, as expected with one seed per kind and two usable grids. Still missing are the part-by-part swaps, a 256 grid, two more seeds, and the twins at 192. Its mirror check also raises a flag: the two images' peak vorticities drift apart by up to 3 parts in 10⁷. That is the size of single-precision round-off, but the flag stands until the rule's owner decides.
- **The in-medium proton** (`p_med`) behaves like the neutron: energy left 0.2674, trefoil lost at 2.50 τ₀. Its curve is the neutron's, 0.14 % larger.

The old level `M3` stays withheld. Recordings of `n` and `p` at 192 cells hold your strain tensor on slices, at stations along the core and in the full volume, so it can be drawn. Your stress is 2μ_s times that strain.

## Reproduce

```sh
proto/amtflow/elastic/on tosh python elastic/test_ve.py                                  # exact solutions, energy exchange, three schemes
proto/amtflow/elastic/on tosh python elastic/cases.py mill                               # equations or numerics?
proto/amtflow/elastic/on tosh python elastic/knot.py n A2 alm/sqrt 96 10 TAG beta=0      # M3e on the CPU, about 11 minutes
proto/amtflow/elastic/on tosh python elastic/telegraph.py                                # the wave-only comparison
proto/amtflow/elastic/on tosh python elastic/sizeshape.py                                # size against shape
```

Code: [elastic/ve.py](elastic/ve.py) (the medium, its five readings and three schemes), [elastic/knot.py](elastic/knot.py) (3D runs), [elastic/cases.py](elastic/cases.py) (diagnosis). Receipts: `elastic/receipts/`. The campaign runs use [elastic/m3e.py](elastic/m3e.py) (your medium inside the campaign's unmodified `run.py`), [elastic/m3e_queue.py](elastic/m3e_queue.py) and [elastic/m3e_read.py](elastic/m3e_read.py); [elastic/m3e_check.py](elastic/m3e_check.py) checks them against the bench (energies agree to 2e-9 at 72 cells). The bench shares no code with the campaign's solver except read-only copies of the initial conditions and the core tracker.
