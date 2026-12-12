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

## 4. Amendments to the preregistration

**SA-1 (2026-12-12 08:41 EST, stage 2D, razors E1 and E3, before any evidence run).** Seen when written: the known-answer checks of `shatter/planar2d.py` ([check2d.py](shatter/check2d.py), receipt `shatter/receipts/check2d.json`) and the floor of an ideal hollow vortex ([floor2d.py](shatter/floor2d.py), `receipts/floor2d.json`). No evidence run of any kind.

- **Engine (N axes), chosen from the checks only:** MC limiter (minmod is the engine-dependence variant), HLL fluxes, SSP-RK2, CFL 0.4, step at most 0.25 t_r, density floor 1e-6. First pass at 128 cells, box 8 l (16 cells per flow length l).
- **Floor:** an ideal void keeps its circulation to 3 %, but its radius erodes numerically. With MC, after about 3 turns (the E3 window below) the radius is 0.75 of its start at 4 cells per radius, 0.89 at 8 and 0.91 at 16. A void of fewer than 4 cells' radius is therefore **unresolved**: it can neither pass nor kill E3.
- **Change to a check, after seeing it:** Rayleigh collapse now counts true vacuum (below 1 % of the cut-off density). The first measure gave 8 % without converging, because medium at zero pressure spills into the void and was counted differently from the 1D code's wall. With vacuum and a 512-cell grid added it agrees with the 1D code to four digits (Richardson already agreed at 256).
- **Books in 2D:** a shock-capturing scheme dissipates, and the unbooked loss of a smooth flow is 63, 20 and 4 % at 64, 128 and 256 cells. COLLIDER-PLAN's 1 % rule cannot hold. Instead a run is **void** if its books show a **gain** of more than 1 %. The loss is reported, and no decision below may change between 128 and 256 cells.
- **Ensemble, first pass:** every cell of COLLIDER-PLAN §2 that the plane can hold:
    - families G1, G2, G12, G3 (offset 0, ½, 1), G4 and G5 at M ∈ {0.1, 0.3, 0.6, 0.9, 1.2}; G6 with ΔP/P_c ∈ {±0.3, ±1, ±3};
    - scales l ∈ {0.01, 0.1, 1, 10, 100} c t_r; seed block 0, seed 0; variants A and B;
    - horizon 100 l/c, 200 samples.
- **A void:** a connected set of at least 4 cells at zero pressure (the medium has let go). Periodic.
- **E1, per run:**
    - **breaks:** a void appears before the horizon;
    - **blows up:** the state becomes non-finite;
    - **breaks everywhere:** the breaking test holds on at least half the cells for at least half the samples.
- **E1, per variant:**
    - **passes** if at least one generic run breaks without blowing up, and not every generic run breaks everywhere;
    - **killed** otherwise.
- **E3, per run:**
    - **calm:** after a void exists, the first sample at which fewer than 1e-3 of the cells outside the voids (and 2 cells around them) are under breaking load;
    - **τ_R:** R √(ρ₀/P_c), with R the largest void's equivalent radius at calm;
    - **outlived:** a void exists 10 τ_R after calm;
    - **did not outlive:** every void is gone by then;
    - **unresolved:** R is under 4 cells;
    - **undecided:** never calm.
- **E3, per variant:**
    - **passes** if at least one resolved run outlived;
    - **killed** if it had resolved calm runs, none outlived, and the same holds at seed block 1 and at 256 cells;
    - **undecided** otherwise.
- **2D readings of the bases:**
    - A: α_s from the pressure.
    - B: the whole speed against v_s. A plane has no distinguished swirl, so this is CA-5's reading (i).
- **Mirror and determinism:** each run re-runs one sampling interval from a stored state and must match bit for bit, else it is void.

**SA-2 (2026-12-12 12:36 EST, stage 2D, razors E1 and E3, after the independent review [REVIEW-ASTRA.md](REVIEW-ASTRA.md) and before any SA-2 evidence run).** It replaces SA-1's E3 rule and adds two declared factors; SA-1's engine, ensemble and other marks stand.

**Seen when written:**
- **SA-1's evidence runs** (seed 0) were started at 08:44 and stopped when the review arrived. The console showed a few progress lines, three with outcomes: A, G12 and G3 (offset ½) at l = 100, M 0.6 and 1.2, each "broke, calm, did not outlive". Their receipts are set aside unread in `shatter/receipts/superseded-e13-SA1/` on tosh and cake and count for nothing. **Seed 0 is retired.**
- **The audit** [audit2d.py](shatter/audit2d.py) (`receipts/audit2d.json`): planted check runs only.
- **The closure probe** [probe2d.py](shatter/probe2d.py) (`receipts/probe2d.json`): one generic opening, G4 at M = 1.2, l = 1, seed 0, under A and B and both cuts. Results:
    - **Where the void opens:** at its peak, the P = 0 set covers 40 of the box's 64 (c t_r)² and holds 13 of its 64 units of mass, with no true vacuum.
    - **Wall speed:** about 0.62c (0.45c for B with `cut = broken`).
    - **What opens it:** the breaking test fired by itself on every birth cell, except B with `cut = any`, where clipping alone opened 8 % of them.
    - **Books:** 93–98 % of the energy leaves unbooked by t = 30 l/c (shocks and numerics).

**Faults found, and what changes:**

1. **Replacement voids** (review): SA-1's E3 asked whether *a* void existed 10 τ_R after calm, so a void that closed and was replaced by another elsewhere passed.
    - **Now a void outlives only as a lineage:** the voids present at calm (components of at least 4 cells) are followed every step through overlapping cells (`planar2d.Lineage`; a wall moves at most 0.4 cells a step).
    - **The lineage outlives** if one of its components of at least 4 cells is left 10 τ_R after calm. It **dies** when no cell is left.
    - **Splits, mergers with voids it did not descend from, and reopening in place after a death** are recorded. A reopening is never a pass.
2. **Clipping** (review): the pressure cut-off acted in every cell, and a cell at P ≤ 0 was forced to count as broken, so a void could open with no breaking at all.
    - **SHATTER-PLAN §5 puts the cut only "where the medium has shattered"**, so SA-1's closure was our deviation from the plan.
    - **New declared factor `cut`:**
        - `broken` (the plan's): unbroken medium carries tension on the same law, and a let-go cell stays let go until recompressed past the cut-off density, with the released tension energy booked;
        - `any` (SA-1's), which reproduces the SA-1 code bit for bit.
    - **Both are run and judged separately.** Neither is chosen by outcome. [SHATTER-CLOSURE.md](SHATTER-CLOSURE.md) §4 has the derivation.
3. **What a void is** (the probe): SA-1's void, a connected set at P = 0, is mostly let-go medium, not an empty cavity (A3 relaxed). There are now **two readings**, each with its own E1 and E3, calm and lineage:
    - `P0`, as SA-1;
    - `vac`, let go and below 1 % of the cut-off density (the measure of the Rayleigh check).

**Other rules, prospective:**
- **Censored:** a reading whose window (calm + 10 τ_R) runs past the horizon is censored. That is neither a pass nor a kill.
- **Void runs:** a run is void if its books **peak** above a 1 % gain at any sample, or its bit-for-bit replay is missing or fails. Blow-ups are exempt: they are recorded as blow-ups.
- **Ineligible:** a variant with no eligible run is undecided, not killed.
- **Calm,** per reading: under 1e-3 of the cells outside that reading's voids (and 2 cells around them) are under breaking load.
- **Verdicts:** per (variant, cut, reading).
- **Seeds:**
    - **block 1 (seed 1)** is the first pass;
    - an E3 kill stands only if seed 2 and 256 cells agree;
    - seed 0 is not used again.
- **Ensemble, horizon, marks and engine:** as SA-1. Per seed: 2 variants × 2 cuts × 230 cells = 920 runs.
- **Unbooked loss:** reported beside each verdict with its parts:
    - shock and numerical loss is `books`;
    - relaxation and breaking is `lost`;
    - floor work is `floor_mass`.
- **The audit's open items** (matched refinements of one marginal and one negative case, cadence and limiter; the local energy at stake) are done after this pass on the cases it produces, and **can only make a verdict undecided, never flip it**.

**Status note (2026-12-12 13:19 EST; not an amendment, SA-1 and SA-2 are unchanged).**
- **SA-1 and SA-2 are diagnostic only.** Under Tom's no-fudge rule ([AGENTS.md](AGENTS.md)), every E1/E3 run under them used the density floor and the pressure cut-off. Their runs are stopped, and the receipts are kept where they were written ([SHATTER-STRICT.md](SHATTER-STRICT.md) §1).
- **`razors2d.py run` is gated.** Strict E1/E3 need a new amendment (SA-3) with fresh seeds, and with marks that can say "unresolved".
- **SA-2's "wall speed about 0.62c" is mislabelled.** It is the mean flow speed in the cells next to the P = 0 set: not a wall's swirl speed and not an interface's normal speed ([SHATTER-CLOSURE.md](SHATTER-CLOSURE.md) §1, §4).
- **SA-1's floor numbers are not purely numerical.** They come from a planted quartet that starts out of radial balance ([SHATTER-CLOSURE.md](SHATTER-CLOSURE.md) §1), so the 4-cell threshold they set is conservative.

