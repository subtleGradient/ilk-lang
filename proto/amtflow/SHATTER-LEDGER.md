# Shatter ledger: axioms, axis values and tweaks

2026-12-11, UNRATIFIED. For [SHATTER-PLAN.md](SHATTER-PLAN.md) and [COLLIDER-PLAN.md](COLLIDER-PLAN.md). His statements H1–H34 are numbered in [CAVITY-LEDGER.md](CAVITY-LEDGER.md). Every quote below was checked against the files at upstream `02617fb`. Status: **HIS**, **HIS-R** (his words, our reading), **OURS**, **PROPOSED** (a tweak to his theory with a derivation, run beside his version).

## 1. Axioms (the user's; fixed)

| | Axiom | His words, checked | Conflicts in his text |
|---|---|---|---|
| A1 | only his medium, a fluid | "v(x, t) = dh + v⊥ + λ_Ω dβ_Ω" (PP l.105); Maxwell medium (CM l.828) | Γ = h/M (H6), the bag pressure (H18) and ν = ħ/2M (H13) are built from a particle's mass. They are not used: each is replaced by its medium-only analogue or dropped |
| A2 | past De = 1 it shatters, and that cavitates | "An electron collision shatters the metric … when its kinetic state hits the glass transition (De = 1)" (CS l.1921); "triggering structural shattering" (CS l.1944); "The metric cavitates" (PP l.1082) | "freezing the metric into a solid" (CS l.1888); "The metric freezes at the glass transition (De = 1 ⟹ α_s = α)" (CS l.2025); the glass transition "stiffens the bridge" (NG l.705). **CONTRA**: at De = 1 he says both shatters and freezes |
| A3 | a cavity is a void; its surface slips | H1, H9 | H2 (a stream inside), H10 (the wall grips) |
| A4 | the flow at the void's surface is at c | P_c = ½ρ_τc², "the kinetic energy density of the metric is maximized to the acoustic phase limit (c)" (PP l.131); Γ = 2πr_c c (CS l.2878) | H4, H5, NG l.472: material speed ≤ v_s. The axiom takes H6 over H4 |

The paper checks for the axioms are in [SHATTER-PAPER.md](SHATTER-PAPER.md).

## 2. Axis values

One row per value the 1D code can take. Status as above. "Dead on paper": [SHATTER-PAPER.md](SHATTER-PAPER.md) §3; still run as a control, never as a candidate.

| Axis | Value | Source | Status |
|---|---|---|---|
| L1 breaking test | state: α_s ≤ α (De = α/α_s ≥ 1) | CS l.323, l.2025 | HIS (default) |
| L1 | state, cavitation only: α_s ≤ 0 | CM l.201 | HIS |
| L1 | rate: t_r × \|shear rate\| ≥ 1 | CM l.957 | HIS |
| L1 | place: r ≤ r_e from the structure's centre | CM l.957; NG l.316 | HIS-R (needs a centre: a probe-only option) |
| L1 | Tresca: largest shear stress ≥ k Π_shear, k ∈ {½, 1, 2} | CM l.169–179 | HIS-R |
| L1 | energy (αE/m_ec²) and boost (αγ) | CS box 15, l.1919 | not local: **not run**. Each needs a particle's energy or speed |
| L1 | threshold De* ∈ {0.5, 2} | — | OURS (tweak) |
| L2 what loads α_s | P_static/P_c read from the pressure itself | PP l.155 (α_s² = P_static/P_c) | HIS (default in the compressible code) |
| L2 | all swirl as shear: 1 − u_φ²/v_s² − u_r²/c² | CM l.199 | HIS |
| L2 | all as dh: 1 − u²/c² | PP l.155 with A4 | HIS-R |
| L2 | split by vorticity: rotational speed rω/2 against v_s, the rest against c | PP l.155 (λdβ against v_s) | HIS-R |
| L3 broken medium | Y: no shear stress, strain forgotten | PP l.1082 ("yields") | OURS |
| L3 | T: η → α_s η, μ → 0 where broken | CM l.1030 | HIS |
| L3 | Q: μ, K × α_s² | CM l.273 | HIS-R |
| L3 | I: inertia × 1/α_s | CS l.2703 | HIS; dead on paper |
| L3 | H14: viscosity diverges | CS l.2412 | HIS; dead on paper |
| L3 | N: Navier–Stokes with ν = α_s v_s² t_r | CM l.1030 with the medium's own viscosity in place of ħ/2M | **tweak** (A1) |
| L4 healing | at once | H26 | HIS-R (default) |
| L4 | after t_heal ∈ {0.1, 1, 10} t_r; never | — | OURS |
| L5 relaxation | t_r = r_e/c as an equation | CM l.828, l.956 | HIS (default) |
| L5 | × {¼, ½, 2, 4} | — | OURS |
| L5 | by place (no relaxation inside r_e) | NG l.316, l.738 | HIS (H32), **CONTRA** with H20 |
| L5 | none | — | OURS |
| L6 shear modulus | ρ_τv_s² | CM l.154 | HIS (default) |
| L6 | αP_c (= ½ of default) | NG l.632 | HIS (H22) |
| L6 | × 2 | — | OURS |
| L7 compressibility | constant bulk modulus K = ρ_τc² (CM l.153); P = P_c + K ln(ρ/ρ₀) | CM l.153 | HIS (default) |
| L7 | constant sound speed: P = P_c + c²(ρ − ρ₀) | — | OURS. **Correction to the plan**, which calls this the "linear-K gas law, 1.18c". Constant K is 1.139c |
| L7 | K × α_s² | CM l.273 | HIS-R |
| L7 | incompressible | — | control only |
| L8 pressure law | P_static = α_s²P_c, i.e. pressure from the bulk law above with a cut-off at 0 (the void) | PP l.155 | HIS (default) |
| L8 | NG's √(1 − ΔP/P_c) law | NG l.637–639 | HIS |
| L8 | ambient P_c/ρc² ∈ {0.4, 0.6} | — | OURS |
| L9 shear-wave inertia | ρ_τ for the swirl | CM l.167 (trapped medium) | HIS. In 1D the swirl is material, so αρ_τ is **not applicable** and is held at his value |
| L10 extra terms | none | — | default |
| L10 | curvature pressure ħc/4πR⁴ at the wall | CM l.254–265 | HIS, but ħ is a particle constant (A1): replaced by Γ, as P_curv = ρ_τ c Γ/(8π² R⁴) × coefficient {¼, 1} | **tweak** (A1) |
| L10 | field traction | NG l.654 | not run: Φ_mot undefined (H34) |
| L11 α | 1/137.036 | — | HIS |
| L11 | 1/100, 1/200 | — | control axis, never fitted |

## 3. Tweaks: one row each, written before its first run

| Id | Tweak | Why | He says instead | How the answer depends on it | Remove by |
|---|---|---|---|---|---|
| T1 | ν = α_s v_s² t_r in law N | A1 forbids ħ/2M, a particle's constant | ν_visc = ħ/2m (CM l.1039) | measured: law N against T and Y | his answer on what ν is in a medium without particles |
| T2 | curvature pressure with Γ in place of ħ/m | A1 | P_curv = ħc/4πR⁴ (CM l.259) | measured: L10 on against off | the same |
| T3 | the void as a pressure cut-off (P ≥ 0) | his P_static = α_s²P_c ≥ 0 has no state below zero | "the metric cavitates" (PP l.1082), no law | numerics axis N: density floor of a void | a law of his for the cavity |
| T4 | breaking test applied locally, cell by cell | a simulation needs a local test | five forms of De used as one | measured across L1 | his answer to "which De" |
| T5 | swirl inertia ρ_τ in 1D | L9 has no meaning for material swirl | αρ_τ for waves (H28) | none in 1D | — |
