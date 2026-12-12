# His cavity wall, day one: rung 0, G1, and attacks 1 to 3

**Status (2026-12-12): quarantined from new physical conclusions** under Tom's no-fudge rule ([AGENTS.md](AGENTS.md)). The `Line` code reads α_s² < 0 as 0 (D9), uses 1e-12 floors and offsets, never checks that the medium's pressure stays ≥ 0, and stops at a < 0.01 a₀ with the label "closed". Every "closes the cavity" below means that stop, not a closure. Audit and scope: [SHATTER-STRICT.md](SHATTER-STRICT.md) §7. Nothing here is withdrawn.

2026-12-11, UNRATIFIED. Rules: [CAVITY-PREREG.md](CAVITY-PREREG.md) (sha256 `c06efc9c…`, frozen 07:35, before any of this ran) and amendments CA-1 to CA-4 in [CAVITY-LEDGER.md](CAVITY-LEDGER.md), which also numbers his statements (H1–H34). The map of readings is [READINGS.md](READINGS.md). Code and receipts: `proto/amtflow/cavity/`. Streams: `~/amtflow-data/cavity/streams` on tosh and cake.

## G1

**At his own speed limit nothing persists.** There are 20 readings that are his on every axis (wall swirl at v_s, empty or filled with a stream, held by spin, his curvature pressure or a stream; medium as his equation, his η_eff = α_s η, his α_s times the acceleration, or his Navier–Stokes). All lose half their swirl in 0.2 to 3.5 τ₀. So do the 46 other readings at that limit, at both grids, with ring-sized and trefoil-sized swirl as well as the infinite line, for both convected rates, and with relaxation switched off (attack 3). The frozen prediction was 0.35 a/v_s, that is 2.3 τ₀ at r_c and 1.3 τ₀ at r_t. Measured: 2.2–2.5 and 1.1–1.5.

**One thing survives, and it is not his as written.** Read Γ = h/M as a flow of material. The swirl is then 11.7 v_s at r_c, which his H4 says cannot happen. His own α_s formula makes the medium yield wherever the swirl exceeds v_s, out to 2.46 fm for the line. Under his η_eff = α_s η (law T), his Navier–Stokes (N) or our yield law (Y), the yielded sheath carries no stress, and the wall keeps all its circulation to 2000 τ₀. But:
- it needs α_s² < 0 read as α_s = 0 (our D9);
- it depends on how the sheath's outer edge is computed: with the third face rule the cavity closes;
- half and double the circulation survive equally, so his quantisation does no work there;
- the radius drifts, by 2 to 15 % at r_c and up to 2.5 times from r_t.

**Rung 0w:** dead. No declared mode has Q above 4.7 with his relaxation, or 5.1 without it.

**By §7 of the preregistration this is the second case.** Only readings marked HIS-R or OURS persist. Whether rung 2 goes ahead in the sheath reading is for the user and the orchestrator to decide.

## The table

Killed: fails its frozen pass mark. Survived: meets it with nothing put in by hand. Undecided: meets it only through an assumption of ours, a numerical rule, or something sealed by hand, or cannot be put to his equations.

| Family | Reading | Result | What a survivor leans on |
|---|---|---|---|
| A nothing takes it | swirl at v_s around an empty wall, held by spin, by the ambient pressure spin can hold, or by his curvature pressure; laws K, T, I, N, Y | killed: half-life 0.2–3.5 τ₀, line, ring and trefoil extents alike | — |
| A | the same, laws Q (μ_s × α_s², HIS-R) and S (OURS) | killed under the frozen face rule. Under one of the other two, 0.56–0.62 of the swirl stays to 2000 τ₀ | how the edge of a yielded layer is computed |
| A | swirl at v_s around a stream that fills the tube (H2) | killed (1.2–3.2 τ₀) | — |
| A | Γ = h/M around an empty wall, laws K and I | killed (K: 1.5–2.2 τ₀; I: the medium's tension closes the cavity in about 6 τ₀) | — |
| A | Γ = h/M around an empty wall, laws T, N, Y | **undecided**: G = 1.000 at 2000 τ₀ | swirl above his own limit (H4); α_s set to 0 where his formula gives α_s² < 0 (D9); a face rule (the third closes the cavity); radius drifts |
| A | Γ = h/M around a stream, laws T, N, Y, I | **undecided**: G = 1.000 at 2000 τ₀, radius fixed | as above, plus a stream that nothing can touch holds the wall by assumption |
| A | laws S and Q wherever they create energy (CA-2) | void | — |
| A | a gripping wall (H10) without a drive | killed: with no inertia inside, a gripping wall is a free wall | — |
| A | electric and magnetic traction on the wall (attack 4, on paper) | killed as written: his wall is an equipotential (NG l.650) and the exterior is irrotational, so the field traction is purely normal and gives no torque | the one escape is Φ_mot in NG l.650, which he never defines |
| B it comes back | wave circulating outside the wall (0w): uniform medium, his two α_s profiles, his wave inertia αρ_τ | killed: best Q 4.7 (5.1 without relaxation); dead needs Q < 10 | — |
| B | ripples of m, l ≈ 12 trapped by his 1 − r_c/r profile | survived, but not his reading: Q up to 840 | not counted |
| B | wave inside, empty interior (H1) | killed: nothing inside to carry a shear wave | — |
| B | wave inside, his medium continuous through r_c, or in slipping contact, or an incompressible stream inside | killed: Q ≤ 1.2, or no mode in his windows | — |
| B | wave inside, his medium inside, separated by a gap so that both faces are free | **undecided**: his own roots reappear, l = 0 at 3.13 ≈ π with Q ≈ 11 000, l = 1 at 4.487 ≈ 4.493 with Q ≈ 5000 (neutron and electron sizes alike) | the gap seals it by assumption; l = 0 carries no spin |
| B | wave inside, α_s → 0 on both sides of the wall (H3 with his swirl) | **undecided**: Q rises without limit as the floor on α_s goes to 0 (13 → 176) | a swirl at v_s at the wall, which rung 0b kills |
| C it is replaced | wall held at v_s (H10) | **undecided**: lasts by construction | a source he never names, which must supply the neutron's whole rest energy every 1.75 to 20 τ₀ for a tube of length L_n |
| D whole steps only | spin can change only by h/M | **undecided**: no equation of his enforces it | where anything survived, half and double the circulation survived too |
| E nothing was spinning | a frozen twist, held by a gripping or free wall, his relaxation | killed: half-life 5.2 τ₀ held (t_r ln 2), 0.5 τ₀ free. It carries no spin anyway | — |
| E | a hollow dislocation (H31, PP l.728–735), on paper | killed: the same equation relaxes its stress. The Burgers vector stays in the displacement, with no energy and no spin | — |
| E | a frozen twist with "solid inside r_e" (H32) instead of his relaxation equation | held: **undecided**. Free: killed (it leaves as a wave) | H32 against his own H20; no spin |
| no relaxation (attack 3, OURS) | rung 0b's cases, laws K, I, Y | at v_s killed (1.1–2.5 τ₀); Γ = h/M with Y, or I around a stream, last to 100 τ₀ as with relaxation | as the A rows: relaxation is not what kills |

## How sure

- **Kills at his limit: sure, within a 1D axisymmetric model.** The code matches exact solutions: a free wall in a Maxwell medium to 2e-4, Kelvin and Rayleigh, and a smooth core at his own numbers to 0.6 % of v_s. The kills agree across both grids, three swirl extents, two convected rates and seven laws, with or without relaxation, and with the half-lives predicted before the runs.
- **The survivors are fragile.** They depend on a face rule, and the yielded sheath (2.46 fm for the line) is larger than the knot (R_max 0.706 fm).
- **What 1D cannot see:** instability around the tube, compressibility outside (D1), and his 4π untangling (H30), which needs 3D. The wall law is ours (D2).

## What it means

**For his theory.** As written, a cavity at his speed limit with his medium outside loses its spin within about 4 × 10⁻²⁴ s, whatever the wall, the interior, or the way α_s acts. It needs a protection he has not written down. The only candidate found is a yielded sheath. That needs the swirl at the wall to be h/M of material, which he himself bounds by v_s (H4, H5), and inside that sheath the quantisation of Γ does nothing. He contradicts himself here: Γ = h/M as a material circulation (H6) against u_mat ≤ v_s (H4, H5). The day's result is that only the first can hold a spin.

**For rings.** The cut-off runs, with far fields the size of his ring and his trefoil, did exactly what the line did in every reading: same half-lives to 0.3 τ₀, same survivors. That supports the argument of the preregistration (§5): the spin is lost at the wall, not in the far field. It does not replace rung 2. If rung 2 goes ahead, the informative version is the sheath reading (laws T and N) with one at-limit control, because the sheath has to fit inside a loop smaller than itself.

## Attacks 4 and 5: scope, not started

- **4, field traction on the wall.** Done on paper above. Going further needs his definition of Φ_mot. With one, a 3D boundary-integral solver for Φ on the knotted wall takes about 3 days to build and minutes per shape (task-cavity-bim3d). Without it there is nothing to compute.
- **5, closed ring in his medium.** An axisymmetric (ρ, z) solver: swirl u_φ(ρ, z), Maxwell stress, and α_s as a compliance field instead of a sharp wall (reading C2, the one closest to the survivor). About 1 to 2 days to build, minutes of CPU per 100 τ₀ at 512 × 512. Checks: a large ring must reproduce rung 0b's line, and its speed Hicks's formula. A sharp wall in (ρ, z) is 2 to 3 days more and is needed only if the field version survives.

## Misquotes and misreadings corrected

- The plan, eight points (ledger, "Corrections to the plan"). Above all: he also says the wall grips (NG l.470–472); v_s and c are the material and phase speeds of one motion (CS l.2759); and α_s multiplies the acceleration (CS l.2703).
- [READINGS.md](READINGS.md): family statuses; slice 5 (the soft layer's size is not chosen, it needs a swirl over his limit); slice 7 (infinite inertia keeps the swirl but lets the cavity close); slice 8 (his own "solid inside r_e", H32, contradicts H20); slice 10 (h/M as material breaks H4); slice 15; costs of attacks 4 and 5.
- My own preregistration asked for kinetic energy within 1 % in the smooth-core control. A 1/r tail has unbounded energy, so the velocity within 2 fm was compared instead. That control was also missing from the runner and was run separately.
