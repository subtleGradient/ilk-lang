# Knot dynamics: specification

**UNRATIFIED, draft 2 (2026-12-09; changelog below).** This is the contract for a browser (`/live/<nuclide>`, JS/WGSL) and a GPU batch ([`dyn.py`](dyn.py), torch) to implement the same model. Every choice that is not in Binyamin's paper or code is marked **OURS**. HIS means the paper (`repos/asymmetric-tensor/Nuclear Geometry/Nuclear Geometry.tex`, upstream 22b2b43, cited `tex l.N`) or Module 02 (`trefoil_02_static_cuts_and_scission_paths.py`, cited `M02 l.N`). The results are in [RESULTS.md](RESULTS.md) and the file formats in [README.md](README.md).

Units: fm, fm/c and MeV, with c = 1. A mass is in MeV, a momentum in MeV, an angular momentum in MeV·fm, a moment of inertia in MeV·fm², a force in MeV/fm, a torque in MeV and an angular velocity in c/fm. ħc = 197.3269804 MeV·fm.

## Draft 2 changelog (2026-12-09, after Binyamin's "⁴He is wrong")

| Change | Why |
|---|---|
| **D2.1** Default potential is **his** V: Module 02, κ = 0. The Pauli stand-in (3.5) becomes an OURS option, off by default | Draft 1's default (κ = 1) relaxed his ⁴He from V = −594.2 to −817.3 MeV. That clump is not his nucleus, and the stand-in is not his |
| **D2.2** The tether (3.7) is **withdrawn**. It must not be a default or an "interim" | It restrains knots to his placement: memorisation, not derivation, and the tripwire gate fails it |
| **D2.3** New §9: an equilibrium audit of all his placements, as a hard-contact KKT test | His placements are **not** equilibria of his V under his contact rule, under any reading (receipts/equil.json) |
| **D2.4** New mode `ansatz`: motion restricted to his own ansatz parameters. Done for ⁴He; the other seeds are planned | This is the only mechanics we found in which his placement stays put without anything of ours (receipts/he4_ansatz.json) |
| **D2.5** Draft 1's free dynamics stays as the mode `free (his V, no ansatz)`. It shows what his V does to his placement when the ansatz is lifted: it relaxes | It is honest, and it is a finding for Binyamin |

## 1. What the paper says about motion (the physics we take)

| # | Statement | Where | How we use it |
|---|---|---|---|
| H1 | A nucleus is "a dynamic, self-organizing hydrodynamic assembly of spinning cavitated rotors" | tex l.701 | the whole step |
| H2 | Each knot is "a rigid gyroscope rotating in space", with spin ħ/2 (S = M Γ/4π, Γ = h/M) | tex l.469–472 | each knot is a rigid body carrying an internal spin S along its axis e3 |
| H3 | Rotor constant T_rot = ħ²/(2 I_z) = 81.68 MeV, with I_z = M₀⟨ρ²⟩_n (the neutron's in-plane mean-square radius over arc length) | tex l.707, l.771; Module 00 l.146–147 | spin rate ħω_s = T_rot, so ω_s = 0.4139 c/fm (period 15.18 fm/c), and I_z ω_s = ħ/2 for the neutron |
| H4 | "Synchronous gear-meshing": rotors align into "open skew-bevel notches". Module 01 §6 rotates both knots of a pair synchronously by the same τ about their own axes and optimises one relative phase δ | tex l.707, l.722; M01 l.1423–1530 | all knots spin at one rate, with locked relative phases. Module 02's static V is already the average over that synchronous spin (τ ∈ {0, 2π/9, 4π/9}) |
| H5 | Rest mass is exterior added mass, half of it in exterior strain energy (the 50% virial rule) | tex l.472, l.744–746 | translational inertia = M_a; the moments of inertia come from the curve (H3). There is no extra hydrodynamic mass |
| H6 | Wall speed |u_wall| ≤ v_s = √α c = 0.0854c | tex l.472 | a check only. Rigid spin at ω_s gives 0.29c at the neutron's R_max (and 0.34c for the proton); the pipe speed of tex l.475 is 0.309c. All break H6 (see RESULTS) |
| H7 | The 90° p–n and 180° like-pair spin angles of the ⁴He disphenoid (tex l.850) | tex l.842–861 | a validation target: the equilibrium must keep them |
| H8 | Precession on the magic-angle cone, θ_m = 54.74° | tex l.703 | a quantum statement. We do not impose it; we report the classical precession that the gyroscope gives |
| H9 | Module 02 static V (eval_assembly) with the station contact rule | M02 l.258–306, l.90–104 | the restoring potential, exactly as in [zoo.py](../zoo.py) |

The paper gives **no** equation of motion, no damping rate, no contact friction, no time step and no temperature for the assemblies. The nearest temperature is the pocket zero-point bath, E_ZP = 15.21 MeV and k_B T_pkt = E_ZP/2π = 2.42 MeV (tex l.1607–1611). We offer it as a preset of the noise knob, not as physics.

## 2. State (per trefoil i)

| Field | Size | Meaning |
|---|---|---|
| `kind` | int | 0 = neutron, 1 = proton |
| `x` | 3 | centre (fm) |
| `p` | 3 | linear momentum (MeV) |
| `q` | 4 (w, x, y, z) | **slow** frame R (columns e1, e2, e3; e3 = spin axis), a proper rotation, the same convention as `frame` in `assemblies.json` |
| `L` | 3 | **total** angular momentum in the world frame (MeV·fm), internal spin included |

Derived quantities: e3 = R ẑ. The slow angular momentum is Λ = L − S_k e3, and the slow angular velocity is ω = I_w⁻¹ Λ, where I_w⁻¹ v = v/I₁ + (1/I₃ − 1/I₁)(e3·v) e3.

**Gyrostat (OURS reading of H2+H4).** Each knot is a symmetric rigid body (C₃ about e3, so I₁ = I₂) plus a fast internal spin with a fixed angular momentum S_k along e3. The fast spin is not integrated. It is the synchronous τ rotation that Module 02 already averages over, so the potential is a function of the slow frames only. The **drawn** frame is R · R_z(ω_s t + φ₀), the same t for every knot. That is HIS synchronous spin; φ₀ is a free display choice. Slow turns about e3, which are part of R, are the relative gear phases. When they stay put, the gears turn in lockstep.

Constants per kind, from the curve with mass M_a spread uniformly over arc length (the same rule as Module 00's ⟨ρ²⟩):

| | M (MeV) | I₃ (MeV fm²) | I₁ (MeV fm²) | S, default `sync` (MeV fm) | S, `half` |
|---|---|---|---|---|---|
| n (b_u = √2/3, L = 8.1083 fm) | 939.565420 | 238.514 | 169.403 | I₃ ω_s = 98.71 (= ħ/2) | ħ/2 = 98.66 |
| p (b_u = √2/6, L = 8.1195 fm) | 938.272088 | 329.871 | 182.782 | I₃ ω_s = 136.5 (0.69 ħ) | ħ/2 |

- `spin = sync` (default, OURS choice): one ω_s for all knots, as H4 needs. The proton's open throat (b_u = √2/6) has a 38 % larger I₃, so its spin is then 0.69 ħ, not ħ/2.
- `spin = half`: S = ħ/2 for every knot. Then a proton would spin at 0.299 c/fm and a neutron at 0.414 c/fm, and the drawn p and n phases drift apart, which is not synchronous.
- `spin = off`: S = 0, plain rigid bodies (for normal modes without gyroscopic coupling).
- **Question for Binyamin:** with the in-medium proton (b_u = √2/3, tex l.738), I₃,p ≈ I₃,n·(L_p/L_n)², and both choices agree to 0.3 %. So should a dynamic picture use the in-medium proton?

## 3. Potential

V = V_M02 (+ V_Pauli, OURS, off by default since draft 2) + V_wall (+ w_flow V_flow, optional and off by default). All of it is a sum over pairs i < j. Single-knot self terms are constant and dropped.

### 3.1 Station templates (HIS)

N_S = 18 stations at equal arc length per kind (M02 `build_arclength_tube`, l.121–142) and N_TAU = 3 phases τ_t = t·2π/9. Then `LOC[k][t][a] = R_z(τ_t) r⁰_a` and `TAN[k][t][a] = R_z(τ_t) t⁰_a`. Both are exported in each nuclide's `dyn.json` (README), so a port does not need to rebuild them.

World quantities: X_ia^t = x_i + R_i LOC[k_i][t][a] and T_ia^t = R_i TAN[k_i][t][a].

### 3.2 Pair kernel V_M02 (HIS, M02 l.258–306; identical to zoo.py `pair_v` with C2 switched off)

For every pair (i, j), every t, and every station pair (a, b):

```
Δ  = X_ia − X_jb            r² = |Δ|²
u  = r² + rt_i² + rt_j²      d = √u      g = RE² / (u + RE²)
fS = g e^{−d/R2PI} / d       fM = g e^{−d/RPI} / d
fac = ds_i ds_j / (4π N_TAU)        ds_k = L_k / N_S
cS  = −G_S + C_FB · max(0, −e3_i·e3_j)
v   = fac · [ cS fS − G_M (T_ia·T_jb) fM + G_B / u² ]
V_C = α ħc / √(|x_i − x_j|² + r_Ep²)        (pp pairs only, once per pair)
```

Constants (M02 l.32–54): G_S = 265.97, G_M = 506.16, G_B = 21.82, C_FB = 37.92, RE = αħc/M_e = 2.81794 fm, RPI = ħc/(κ (RE/3)²) with κ = α M_n³/(ħc)², R2PI = RPI/2, r_Ep = 0.8195 fm, α = 1/137.035999084, M_e = 0.51099895. rt_k = ħc/(√3 M_k); L_n = rt_n/0.014954337 and L_p = (M_n/M_p) L_n.

Derivatives (exact, for a port):

```
fS' = fS · ( −1/(u+RE²) − 1/(2 d R2PI) − 1/(2u) )        (d/du)
fM' = fM · ( −1/(u+RE²) − 1/(2 d RPI)  − 1/(2u) )
dv/du = fac · [ cS fS' − G_M (T_ia·T_jb) fM' − 2 G_B / u³ ]
force on station ia:   F_ia = −2 (dv/du) Δ ;  on jb: −F_ia
tangent "force":       ∂v/∂T_ia = −fac G_M fM T_jb   (and symmetric for jb)
```

### 3.3 Wall (OURS)

Module 02's contact rule is a hard constraint: no station pair closer than rt_i + rt_j, at any sampled τ (M02 l.90–104). Dynamics needs a force, so we use the soft one-sided spring

```
v_wall = (K_W / N_TAU) · ½ · max(0, ρ_ij − r)² ,   ρ_ij = rt_i + rt_j ,   K_W = 2000 MeV/fm² (default; see RESULTS for sensitivity)
dv_wall/du = −(K_W / N_TAU) · max(0, ρ_ij − r) / (2 r)
```

It is added inside the same station loop. At every quench minimum checked so far the wall is **inactive** (min gap ≥ 1.1 ρ_ij): G_B's regularised 1/u² term holds the tubes apart, so the equilibria and the normal modes come from his V alone. The wall matters only for hard kicks and high temperature.

### 3.4 Torques

For knot i, sum over all its stations and τ samples:

```
F_i  = Σ F_ia
τ_i  = Σ (X_ia − x_i) × F_ia  +  Σ T_ia × ( −∂v/∂T_ia )  +  τ_FB
τ_FB = C_FB · fac · ΣS · (e3_i × e3_j)   if e3_i·e3_j < 0   (ΣS = Σ_{t,a,b} fS; the sign comes from τ = −e × ∂V/∂e)
Coulomb: F_i −= dV_C/d|x_ij| · x̂_ij ; no torque.
```

[`dyn.py`](dyn.py) checks every term against torch autograd (receipt `receipts/forces.json`).

### 3.5 Pauli stand-in (OURS; draft 1 default κ = 1, **off by default since draft 2**)

```
cS ← cS + κ · G_S · (1 + e3_i·e3_j)/2     for like pairs (pp, nn) only
torque: τ_i = −(dcS/ds) · ΣS · (e3_i × e3_j),  dcS/ds = −C_FB [s < 0] + κ G_S/2 [like];  τ_j = +(dcS/ds) · ΣS · (e3_i × e3_j)
```

This is zoo.py's `PAULI` re-ranking term, used here as a force. Two identical nucleons in spatially symmetric contact must form a spin singlet, so the term removes G_S's contact attraction for the spin-parallel share of each like pair. The reason it is on: with κ = 0 (his bare V), gradient flow from his own ³He and ⁴He collapses them into coaxial spin-parallel stacks (RESULTS). Module 02 itself says static V favours what Module 04's antisymmetrisation rejects (M02 l.15–19). κ = 0 (his bare V) and κ = 2 are offered as toggles.

### 3.6 Optional flow coupling (OURS; batch only)

w_flow · SIGN · E_KE from [flow/flow.py](../flow/flow.py) (regularised Biot–Savart cross kinetic energy, Γ = h/M). Its sign was fitted to ⁴He (flow O3), and its scale is unrelated to V. It is off by default and not required in the browser.

### 3.7 Hold the paper's shape (OURS, artistic). **WITHDRAWN in draft 2 (D2.2): a restraint to his placement; do not use**

```
V_tether = k_x/2 Σ |x_i − x_i⁰|² + k_r/2 Σ (3 − tr(R_i⁰ᵀ R_i))
F_i = −k_x (x_i − x_i⁰) ;  τ_i = −k_r/2 · vee(M − Mᵀ),  M = R_i R_i⁰ᵀ,  vee(W) = (W₃₂, W₁₃, W₂₁)
defaults k_x = 3000 MeV/fm², k_r = 1000 MeV (200/50 let ¹²C drift 0.43 fm and turn 79°)
```

Free dynamics on V moves ⁴He and the heavier ★ shapes far from his placement (RESULTS). This toggle pins each knot softly to its placement, so his shapes can be watched jiggling and meshing. The tether pins the global position and orientation too. Modes computed with it mix his V with ours (`dyn.json` → `held`). Label it in the UI as OURS/artistic.

## 4. Non-conservative terms

### 4.1 Gear contact friction (OURS)

This term is optional; set `gamma_gear` to 0 to switch it off (the energy tests run with it off). It is a tangential drag between stations in near contact:

```
r_g = 2.0 ρ_ij ;   (equilibrium gaps are 1.1–1.6 ρ_ij: G_B's 1/u² term, not the wall, holds the tubes apart)  w = max(0, 1 − r / r_g) / N_TAU
v_rel = (v_i + ω_i × (X_ia − x_i)) − (v_j + ω_j × (X_jb − x_j))
v_t = v_rel − (v_rel·Δ̂) Δ̂
F_ia = −gamma_gear · w · v_t   (MeV per (c) → MeV/fm);  F_jb = −F_ia; torques as in 3.4
```

Forces come in equal and opposite pairs, so total momentum and angular momentum are kept. It makes touching knots drag each other, so a kicked knot sets its neighbours turning the opposite way, the way friction gears do. It uses slow velocities only. The fast synchronous spin is assumed to mesh (H4), so it does not slip.

### 4.2 Langevin bath (OURS; temperature T in MeV, rate γ in c/fm)

The O-step, applied to each knot over a time h:

```
c = e^{−γ h}
p ← c p + √((1 − c²) M T) ξ₃
Λ_b = Rᵀ (L − S e3) ;  Λ_b,k ← c Λ_b,k + √((1 − c²) I_k T) ξ   (k = 1, 2, 3 with I = (I₁, I₁, I₃))
L ← R Λ_b + S e3
```

At equilibrium this gives equipartition, ½T per degree of freedom (12 per knot minus nothing; the centre of mass is not pinned). Presets: T = 0, 0.1, 0.5, 1, 2.42 (the paper's pocket bath, l.1611) and 5 MeV.

### 4.3 Kick (user click)

Either a push Δp = M Δv n̂ (n̂ from the click: away from the camera through the picked point, or random), or a twist ΔL = I₃ Δω e3 (spin the knot faster or slower about its own axis). Defaults: Δv = 0.05c, Δω = 0.05 c/fm.

## 5. Integrator (BAOAB with an exact gyrostat drift)

One step of length h. Zero noise and zero γ give velocity Verlet, which is symplectic and time-reversible.

```
B: p += ½h F ;  L += ½h τ
A: x += ½h p/M ;  R ← Drift(R, L, ½h)
O: Langevin (4.2) for time h            (skip when γ = 0)
A: x += ½h p/M ;  R ← Drift(R, L, ½h)
   recompute F, τ (and the friction, from the current v and ω)
B: p += ½h F ;  L += ½h τ
```

`Drift` is the exact free flow of a symmetric gyrostat. L is constant during it, and so is e3·L:

```
Ω = L / I₁                                   (world)
c = (e3·L)(1/I₃ − 1/I₁) − S/I₃               (scalar, about the body z axis)
R(h) = Rot(Ω̂, |Ω| h) · R · R_z(c h)          (left: world rotation; right: body rotation)
```

Renormalise q after each step. Default h = 0.02 fm/c for A ≤ 6 and 0.01 fm/c above (RESULTS §2: |ΔH| ≤ 1e-2 MeV over 100 fm/c at A ≤ 6, h = 0.02; 0.1–0.65 MeV for ⁷Li–¹²C at h = 0.02; error ∝ h²). Friction is applied in the B steps with the velocities of that moment. It is first order and dissipative, so a symplectic scheme is not needed for it.

Energy (the conserved quantity when T = γ = gamma_gear = 0):

```
H = Σ p²/2M + Σ ½ Λ_b·diag(1/I₁, 1/I₁, 1/I₃)·Λ_b + V
```

The fast spin energy ½S²/I₃ is a constant and left out.

## 6. Normal modes

We linearise at the quench equilibrium: the nearest minimum of V from the placement, found by damped dynamics (spin off, T = 0, γ = 0.5 c/fm, which follows the gradient flow's basin, not a global search) and then an L-BFGS polish. The browser should start from these `knots` in `dyn.json`; `placement` holds his original placement, so that the relaxation from it can be shown. The coordinates are 6 per knot: δx, plus δθ (world rotation vector, R = exp([δθ]×) R_eq). The Hessian K comes from autograd. The mass matrix is M = diag(M, M, M, I_w), with I_w the world inertia at equilibrium.

- **Rigid-body modes (spin off):** solve K v = ω² M v. There are 6 zero modes (global translation and rotation). Negative ω² means the placement is not a minimum.
- **Gyroscopic modes (spin sync):** the equation M q̈ + G q̇ + K q = 0 with G = per-knot [S e3]× on the angular block. We solve it as a 12A first-order eigenproblem and report the positive frequencies.

Each mode is labelled by:

- `f_trans`, `f_twist`, `f_tilt`: the shares of its kinetic norm in translation, in rotation about each knot's own e3 (gear phase), and in rotation ⊥ e3 (axis wobble).
- `breathing` = |Σ_i M (x_i − x_cm)·δx_i| / (√(Σ M|x_i − x_cm|²) · √(Σ M|δx_i|²)): 1 for a pure radial breathing mode.
- `gear` (no-slip index, OURS): over touching station pairs (r < 2.0 ρ_ij), the mode's relative tangential surface velocity divided by the sum of the two surface speeds, then 1 − mean. It is 1 for gears rolling without slip and ~0 for a sliding twist.
- `lockstep` = the sign pattern of δθ·e3 across touching pairs: counter-rotating, co-rotating, or mixed.

## 7. Implementation notes for a port

- Pairs: all pairs, no cutoff, by default (A ≤ 60 is fine on a GPU: 1540 pairs × 3 × 324 station pairs). zoo.py's far-field point limit (C2) jumps at RC, which spoils energy conservation, so it is not used.
- Per step a WGSL port needs: one pass over (pair, t, a, b) that accumulates F and τ per knot (atomics or a pair-major reduction), then a per-knot pass for B/A/O. The station templates are uniforms (2 × 3 × 18 × (3 + 3) floats).
- float32 is enough for display. The batch reference runs float64 for the conservation tests and float32 for the sweeps.
- Conformance test for a port: with the same `dyn.json`, h, T = 0 and no friction, starting from `knots` with the kinetic state of your choice, H must stay within the drift quoted in RESULTS §2 over 10⁴ steps, and total P and L must be conserved to round-off.

## 8. Flow-derived colouring (renderer)

The goal is a colour that comes from each knot's flow, computed per tube vertex, and not from the kind label. Copper/silver by label stays available as an **optional toggle only**.

### 8.1 What differs between p and n in his flow picture

| Quantity | p | n | Same? | Where |
|---|---|---|---|---|
| Knot type, handedness (Lk_Frenet = Wr + Tw) | −6 | −6 | **same** (all frames proper, one chirality) | tex l.354, l.365–371 |
| Sense of the flow along the core (j_∥ > 0, the flow runs along +φ) | + | + | **same** | tex l.348–354, l.381 |
| Lobe phase flux Φ₀ (flow through a tube cross-section) | η_p = 1 | η_n = 1 | **same** | tex l.314 |
| Kelvin circulation Γ = h/M (the swirl around the core) | h/M_p | h/M_n | same sign, magnitudes 0.14 % apart | tex l.469 |
| Spin ħ/2 along e3 | + | + | **same** | tex l.470 |
| Pitch b_u, in vacuum (the code builds every nucleus this way) | √2/6 (109.47° lobes) | √2/3 (90° lobes) | **differs** | tex l.189, l.227–229 |
| Pitch b_u inside a nucleus (A ≥ 2 pocket) | √2/3 | √2/3 | **same** (proton squeezed onto the neutron core) | tex l.738 |
| Curvature κ along the core (unit contact) | 1.69–4.24, peak 4.24 at the inner throat | 1.27–2.53, throat 1.30 | **differs** (follows b_u) | tex l.263–275 atlas |
| Torsion, writhe | Tw −2.355, Wr −3.645 | Tw −2.099, Wr −3.901 | **differs** (follows b_u) | tex l.369–371 |
| **Sign σ_ϑ of the bound surface-vorticity current** (an input per kind in his code, M01 l.599–603) K_s = −σ_ϑ κ cos ϑ, magnetisation m = σ_ϑ (r_t/4r_c) κ B | **+1** | **−1** | **differs** | tex l.531–536. The values are read off the ledger, l.559–560: κ_anom(p) = +0.9069·W_B(p) = +1.9814 and κ_anom(n) = −0.9069·W_B(n) = −1.7683, with W_B from l.373. **We found no derivation of σ_ϑ.** It is the sign that makes μ_n negative |
| Cross-section ovalization η̄ (normal / binormal semi-axes r_t e^{±η̄}) | −√α (flattened along N) | +√α (stretched along N) | **differs** in sign | tex l.541, l.546 |
| Charge Q (exterior Gauss flux of the cavity) | +1, equipotential wall, induced flux 34.2× denser at the outer apex than at the throat | 0 (Φ = 0 on the wall) | **differs**. It is a constitutive boundary condition; "deriving \|Q\| = 1 … remains an open PDE problem" | tex l.511, l.520 |

So in the **flow proper** (core flow direction, flux, circulation sense, handedness), p and n are identical. They differ in **geometry**, b_u (and with it κ and torsion), but only in vacuum: in a nucleus, l.738 makes the shapes the same as well. They also differ in **one sign**, σ_ϑ, of the surface vorticity current, and in the ovalization and charge boundary conditions.

### 8.2 Where σ_ϑ comes from: a per-kind input, not a flow result

σ_ϑ is **hard-coded per kind** in his code. Module 01 calls `build_gordon_sachs_evaluator(..., q_ch=1.0, sgn_pol=+1.0)` for the proton and `(..., q_ch=0.0, sgn_pol=-1.0)` for the neutron (M01 l.599–603 and l.2241–2245), and `kap_n0 = -(π/2√3)·W_B(n)` (M01 l.2441). The tex uses σ_ϑ (l.531–543) without defining or deriving it. Its role is to make μ_n negative. **A colour built on σ_ϑ is therefore the kind label in disguise.** It is offered only as an option, called "his magnetic sign".

### 8.3 Per-vertex quantities (flow-derived defaults first)

A tube vertex sits at station s (or curve parameter φ) and angle ϑ around the core, measured from the principal normal N towards the binormal B (Frenet frame T, N, B of the centre line, so N points to the centre of curvature). It is at y = X(s) + r_t (cos ϑ N + sin ϑ B). All frames rotate with the **drawn** knot frame R_draw = R · R_z(ω_s t + φ₀) (SPEC 2). The flow runs along +T in both kinds (tex l.348–354).

Body-frame formulas (unit contact, so a port can evaluate them analytically or by finite differences on its own centre-line samples):

```
r(φ) = (ρ sin2φ, −ρ cos2φ, b sin3φ),  ρ = 3/5 + 2/5 cos3φ        (tex l.179–191; world = x + R_draw λ r)
T = r′/|r′|,  κ = |r′ × r″| / |r′|³,  B = (r′ × r″)/|r′ × r″|,  N = B × T,  τ = (r′ × r″)·r‴ / |r′ × r″|²
ρ̂ = (r_x, r_y, 0)/|(r_x, r_y)| (outward from the spin axis), ẑ = spin axis
```

**Default channels (flow only, no kind label anywhere):**

1. **HUE: inward or outward flow.** f_in(s) = T(s)·ρ̂(s) ∈ [−0.77, +0.77]. Negative: the flow plunges towards the spin axis (cool). Positive: it climbs outward (warm). With fixed range ±0.77 this is the user's "one colour twists inward, another twists outward". Both kinds give three inward and three outward bands per turn (±0.707 at φ = 30° and 90°), each covering 50 % of the arc length.
2. **SATURATION and accent: how tightly the flow path twists.** The local torsion τ(s) (unit contact) is negative almost everywhere in both kinds (left-handed twist, Tw = −2.10 n and −2.36 p; tex l.370). It turns slightly positive only near the outer apex. Saturation = 0.35 + 0.65·min(1, |τ|/9), and a thin bright rim where τ > 0. This is a b-dependent difference, and real in the code's geometry: at the inner throat the proton's flow twists at τ = −9.0 and the neutron's at −5.5, with curvature 4.24 against 1.30.
3. **LIGHTNESS: surface speed.** v(y) = v_i + (ω_i + ω_s e3) × (y − x_i), plus optionally u_BS(y), the regularised Biot–Savart velocity of every knot's filament at y (flow.py `velocity`; OURS O1, 1.7c caveat). Lightness = 0.35 + 0.5·tanh(|v|/v_ref), with v_ref = ω_s R_max(n) = 0.29c.
4. **Moving stripes: direction of motion.** Phase Ψ = 2π[N_str·s/L + m·ϑ/2π − f·t]. The stripes advect along +T (the core flow), with helical sense m = +1 for both kinds: Γ about +T and the axial flux Φ₀ have the same sign in p and n (l.314, l.348, l.469), so the barber pole is the same for both. N_str = 6 and f = 0.5 /s are OURS display choices.

**Optional channels:**

5. **"His magnetic sign" (label-equivalent; see 8.2):** h(s) = σ_ϑ κ(s)(B·ẑ), the integrand of his W_B and μ_anom (l.373, l.536), diverging range ±2.1, together with the surface-current split k = −σ_ϑ κ cos ϑ (l.531). This hue flips with σ_ϑ, so protons come out warm and neutrons cool. The UI must say this is his per-kind sign, not a flow result.
6. **The same quantity without the sign:** h₀(s) = κ(s)(B·ẑ). It is a flow-geometry quantity. It is warm on 92 % of a proton and 88.5 % of a neutron. The proton's three throats are strongly cool (−2.09), the neutron's only faintly (−0.35).
7. **Charge glow (off by default; a per-kind boundary condition):** for Q = 1 knots only, a halo whose intensity rises from the throat to the outer apex in the ratio 1 : 34.2 (l.520). The profile in between is OURS. Neutrons get none (l.511).
8. **Kind label:** copper/silver, as a toggle.

### 8.4 What the colouring shows: an honest forecast, computed from the formulas above

- **With the flow-only defaults (1–4), protons and neutrons look almost the same.** Both show the same inward/outward banding, the same twist handedness and the same stripe sense. The only visible difference comes from b_u in the code's vacuum geometry: the proton's three inner throats are more tightly twisted (τ −9.0 against −5.5) and more curved (κ 4.24 against 1.30), so they show as saturated spots. The axial plunge at the throat is also slightly shallower in the proton (T·ẑ = −0.87 against −0.96).
- **Inside a nucleus, with the in-medium proton (l.738, b_u = √2/3), even that difference vanishes.** The two flows are then identical up to the 0.14 % Compton scale. That is a finding: in his theory as written, the proton/neutron difference is not in the flow. It lives in per-kind boundary conditions: charge Q (l.511), the surface-vorticity sign σ_ϑ (hard-coded, M01 l.599–603), and the ovalization sign η̄ = ∓√α (l.546).
- The σ-signed hue (option 5) separates them clearly, but only because σ_ϑ is set per kind.

**Question for Binyamin:** is there a flow quantity that distinguishes a proton from a neutron inside a nucleus, where both share b_u = √2/3 (l.738)? Can σ_ϑ, Q or the ovalization sign be derived from the flow, for example from the circulation's direction relative to the throat, or from the cavitation boundary condition, rather than set per kind?

Reference numbers for a port's check (unit contact):

| φ | n: κ, B·ẑ, τ, T·ρ̂, T·ẑ | p: κ, B·ẑ, τ, T·ρ̂, T·ẑ |
|---|---|---|
| 0° (outer apex) | 1.267, 0.8165, +0.360, 0, +0.577 | 1.689, 0.9428, +0.240, 0, +0.333 |
| 30° | 2.301, 0.7682, −0.821, −0.707, 0 | 1.915, 0.9231, −0.593, −0.707, 0 |
| 60° (inner throat) | 1.296, −0.2722, −5.518, 0, −0.962 | 4.242, −0.4924, −9.030, 0, −0.870 |
| 90° | 2.301, 0.7682, −0.821, +0.707, 0 | 1.915, 0.9231, −0.593, +0.707, 0 |
| integrals | W_B 1.94979, Tw −2.0995 | W_B 2.18482, Tw −2.3553 (tex l.370, l.373: same) |

## 9. Equilibrium audit: the rules his placements obey, and which ones draft 1 broke

| # | Rule | Source | Draft 1 | Draft 2 |
|---|---|---|---|---|
| R1 | Curve, b_u, L, r_t per kind | tex l.179–191, l.306; M02 l.36–48 | kept | kept |
| R2 | Static V: pair kernel, G_S, G_M, G_B, C_FB, synchronous τ average (N_TAU = 3) | M02 l.50–54, l.258–306 | kept (equal to 1e-13) | kept |
| R3 | Contact is a **hard** non-penetration constraint on station pairs at the sampled τ | M02 l.90–104, l.282–285 | soft wall (OURS) | hard in the audit; the wall stays in dynamics as a numerical guard only |
| R4 | Seeds are **rigid blocks** inside assemblies; intra-block pairs are excluded from the contact scale | M02 l.253–306 (`inst`, `eval_assembly`) | broken (every nucleon free) | `blocks` reading in the audit |
| R5 | Seed ansätze: **fixed spin axes** (⁴He ±s_p = ±(−1,1,0)/√2, ±s_n = ±(1,1,0)/√2; ³H/³He ±ẑ; d coaxial), C₂ᵥ / C₁ symmetric positions, phase offsets fixed at π/3 | M02 l.187–241; tex l.850 (prop:c2v_disphenoid) | broken: axes free, so V tilts them by 80–130° | kept in `ansatz` mode |
| R6 | Parameter clips: e_x, e_z = exp(clip(u, ±2.5)); y_r = 0.5 + exp(clip(u, ±3)) | M02 l.209, l.231 | n/a | kept. In ⁴He the clip on u_z is **active** |
| R7 | Optimiser: Nelder–Mead with maxiter 110–120 (seeds) and 45 (assemblies). Not converged | M02 l.217–240, l.345–353 | n/a | documented. ⁴He converged in his own parametrisation moves only 0.007 fm |
| R8 | Assemblies: blocks on rays from the centroid, one uniform scale ξ = ξ_touch + u_ξ², a few block rotations | M02 l.253–306, §11–12 | broken | not yet (next) |
| R9 | Module 02 is "pre-quantum": no antisymmetrisation, no kinetic ZPE | M02 l.9–19 | added the Pauli stand-in | default κ = 0 |
| R10 | The ground state and the architecture ranking are quantum (Modules 03/04: Correlated Gaussians on Module 00's **orientation-averaged** magic-cone bank). There are no trefoil frames there | tex l.866–869; M04 header; M00 l.232–300 | absent | absent: the frames are not classical coordinates of his ground state |
| R11 | Synchronous spin: common τ, with the relative phase δ optimised | M01 l.1423–1530 | kept (gyrostat) | kept |
| R12 | Equation of motion exists only at field level, ∂_μU^{μν} = 0. There is **no assembly equation of motion and no stability statement** for placements | Lean v6.1 Theorems 25–26 (l.1333–1345); none in tex | gyrostat (OURS) | same, labelled |
| R13 | ⁴He: vector and anapole moments cancel; d_pp > d_nn > d_pn | tex l.850–861 | broken by the relaxation | kept in `ansatz` mode |

**The KKT test** (`equil.py`, receipts/equil.json). At each of his placements we form the generalised force on each body under his V (κ = 0, no wall). We then ask whether non-negative contact reactions at the station pairs that touch (≤ 1.0005 or 1.02 × (r_ti + r_tj)) can cancel it. We use both a frictionless law and a meshing law (tangential reaction unbounded), and both bodies = nucleons and bodies = his rigid blocks.

- **²H** is an exact equilibrium (F = τ = 0).
- **Every other placement fails.** The unbalanced forces are 40–470 MeV/fm and the torques 15–360 MeV. His contact scale leaves only 0–3 touching station pairs, which cannot balance 6 × (bodies) generalised forces. The residual stays at 50–100 % of |Q| for the M02 and M01 shapes, even with meshing contacts and rigid blocks. The Module 05 cores overlap (gap 0.04–0.65): they are α centres from Gaussian packets drawn with M02 blocks (OURS drawing).
- **⁴He** (`he4_ansatz.py`): the reconstruction from the capture is exact (1e-16 fm). His Nelder–Mead stopped at maxiter = 120 with ∂V/∂u_xn ≈ 20 MeV, and u_z sits **at its clip bound −2.5**, so the two ridges are ±0.049 fm apart and the disphenoid is nearly planar. Converged in his own parametrisation, it moves 0.007 fm (V −594.22 → −594.71 MeV), and the clip on u_z stays active. In the full space it still has |F| up to 47 MeV/fm and **spin-axis tilting torques of 20–70 MeV**, against 6–8 MeV about the own axes. His spin axes are held by the ansatz (R5), not by V.

**Verdict.** In his code, his placements are constrained optima of a pre-quantum control energy. The constraints are fixed spin axes, symmetric ansätze, rigid blocks on rays, a contact scale and parameter clips. They are not equilibria of any mechanics built from V and his contact rule alone. A dynamics in which they stay put has to keep his constraints (`ansatz` mode). Lifting the constraints shows his V relaxing them (`free` mode). Neither tells us what holds a nucleus in his theory. That is the first question for him.

## 10. `ansatz` mode: motion inside his own parametrisation (⁴He done)

- **Coordinates:** his (u_xn, dl, u_ξ), with u_z held at its active clip bound −2.5. The map from these to knot centres and frames is his `sp_4he` + `exact_steric_contact_scale` (M02 l.229–241, l.90–104).
- **Potential:** his V. **Kinetics:** the induced rigid-body motion of the four knots (masses M_a, inertia I₁, I₃ as in §2). The synchronous spin is drawn as in §2.
- **Equilibrium:** his own optimum, converged in his own parametrisation: max centre shift 0.007 fm from the published placement, gradient ≤ 1e-4 MeV in the free directions.
- **Modes** (receipts/he4_ansatz.json, `ansatz_modes`): ħω = **248, 428 and 506 MeV**, all stable. `vec[knot] = [dx, dy, dz, dθx, dθy, dθz]`, mass-normalised, in the same layout as `dyn.json`. Global rigid translation and rotation and the synchronous spin come on top.
- **Next:** ²H (d dimer: u_x, dl), ³H/³He (5 parameters, M02 l.207–222), then the assembly parametrisations of §11–12 (block rays and scale, a few angles). Each needs his ansatz reproduced from his code, not invented.

## 11. What /live should port now (draft 2)

1. **Default scene:** his exact placement (`placement` in `dyn.json` or `assemblies.json`) with the synchronous spin drawn, R·R_z(ω_s t). **No tether.**
2. **Jiggle, ⁴He:** superpose the three `ansatz_modes`, x = x_eq + Σ_k a_k sin(ω_k t + φ_k) vec_k (rotations likewise, via exp([a dθ]×)). Use a_k = √(T)/ω_k (mass-normalised, classical equipartition) with the noise knob T and random φ_k. Label it "his ansatz (M02), his V".
3. **Other nuclides:** spin plus static until their ansatz modes exist. **Do not** run free dynamics from his placement and call it his nucleus.
4. **Optional mode "free: his V without his constraints":** draft 1's integrator with κ = 0 (`DYN_PAULI=0`), started at `placement`. It relaxes away, and the UI must say so. The Pauli stand-in and the tether are OURS toggles, off.
5. **Colour:** §8's flow-only defaults. σ-hue only as the labelled option.

## 12. Questions for Binyamin (equilibrium)

1. **What defines a nucleus's equilibrium in your theory?** Is it Module 02's static V inside your block and ansatz families, or the quantum ground state of Modules 03/04 (where trefoil orientations are averaged over the magic cone)? Are the Module 02 placements meant to be minima of V in the full configuration space? At present they are not: forces of 40–470 MeV/fm remain.
2. **⁴He seed.** Nelder–Mead stops at maxiter 120 with ∂V/∂u_xn ≈ 20 MeV, and u_z sits on its clip bound −2.5, which puts the ridges ±0.05 fm apart (almost planar). Is that intended? Without the clip, would the optimum flatten further?
3. **What holds the spin axes?** The static V puts 20–70 MeV of tilting torque on the disphenoid's fixed axes (tex l.850). Is it the spin state (Pauli and singlet pairing), gyroscopic stiffness, or a continuum term not in V?
4. **Contact.** Should the contact rule carry load, as a hard wall with reaction forces? If so, should blocks also be in force and torque balance? Your contact scale leaves 0–3 touching station pairs, too few to balance them.
5. **Module 05 cores.** We draw the α centres with Module 02's ⁴He blocks, and the tubes overlap (gap 0.04–0.65 r_sum). What geometry is meant at the knot level?
