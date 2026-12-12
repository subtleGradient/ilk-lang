# Alternatives: results of the first three runs so far

UNRATIFIED, 2026-12-12. The pass marks are those of [ALT-PREREG.md](ALT-PREREG.md) (frozen `f97b45ae…`, amendments A1–A4); the departures and their distance are in [ALT-LEDGER.md](ALT-LEDGER.md). Receipts are in `alt/receipts/`; code is in `alt/`. No holdout quantity was computed.

**State when this was written:** cake has been offline since about 22:50 on 2026-12-11, and tosh since about 05:55 on 2026-12-12 (at the same moment as another of the user's machines). Still on tosh, unfetched: the bench's A4 re-validation on seed block 1 (378 runs recorded), the director's float64 fix checks, and the queued GPU jobs of runs 2 and 3 (waiting for the second slot behind about 22 h of the loop's exclusive M2b/N256 runs).

## The table

Killed / survived / undecided, per path and razor. For the bench (P1) the question is different: does the instrument return the known answer (SG) and catch the broken medium (B1 drag, B2 two speeds)?

| Path | Razor | Verdict | Evidence | Distance |
|---|---|---|---|---|
| P1 bench (SG) | RR1 persists | instrument **validated in part**: the medium-dissipation test separates (SG 0, B2 0, B1 0.91 of H0). The species-trend test (median 0.8–1.3 % against a 1 % mark) and books (1.3–3.7e-3 against 1e-3) sit at their noise floor; A4 fix pending on block 1 | `sg-bench.json`, block 0, 3 grids × 40 runs per medium | — |
| P1 | RR2 whole steps, alike | **validated**: SG ±1 only, rest-energy spread across seeds 1.3 %; B2 flagged (10 %) | same | — |
| P1 | RR3 mirror pairs | **in part**: mirrored starts swap exactly (10/10); kink and antikink median widths differ by 3 % in SG (noise, mark 2 %); A4 pending | same | — |
| P1 | RR4 charge books | yes-side only: net winding 0 in every frame, pair changes 100 %; no broken case was designed | same | — |
| P1 | RR5 contraction, dilation | **not validated**: SG passes at 0.3c (width 1.005, energy 1.002, breather period 1.003–1.004) and at 0.9c (1.006, 1.011), but reads 0.973/0.977 at 0.6c on the finer grids; B2 not caught at 0.3c and not measurable faster | same | — |
| P1 | RR6a no drag | **validated**: SG \|Δv\| median 1e-4; B1 0.022, every track over the mark | same | — |
| P1 | RR6b inside light clock | in part: SG 1.0003–1.0016 at 0.3c; B2 1.115 at one grid | same | — |
| P1 | RR7 one limiting speed | **validated at dt ≤ 0.01**: SG 1.0013 (1.011 at dt 0.02, the scheme's dispersion); B2 13.3 | `sg-waves.json` | — |
| P3 phase fluid (GP) | RR5 | **killed** | planted, two grids: a vortex core in a medium moving at 0.31–0.86c keeps its width (0.219 → 0.219 at 256², 0.234 at 512²), against 1/γ. Exact: GP is Galilean | 16 |
| P3 | RR6 | **killed** | sound fore and aft in a moving medium: c + v and c − v (1.348/0.728 at v 0.314; 1.902/0.170 at 0.864), at 256² and 512²: the inside two-way time changes by about γ² | 16 |
| P3 | RR7 | **killed** | standing waves give the Bogoliubov ω(k) to 1e-4; group speed 1.01c at kξ 0.16 rising to 5.1c at kξ 5; sound only, no transverse waves | 16 |
| P3 | RR8 spin ½ | killed on paper | a scalar phase returns at 2π | 16 |
| P3 | RR1–RR4, E1–E6 | undecided | evidence batches not run (GPU). Smoke only, not evidence: G4 M 0.9 ξ 0.1 made up to 222 vortices from a vortex-free start, net winding 0 | 16 |
| P4 director, his Lagrangian | first check | **the package's free dynamics is not the wave equation of his action**: small waves at √2 (ω²/k² = 2.0000000 measured), and the load and vorticity terms have no time components | `p4-check.json` | — |
| P4 | RR7 (small waves, one speed) | survives the first part: after the covariant fix (A4-6), ω/k_lattice = 1.0000 for both tangent polarisations along x, y and the diagonal (ω/k 0.997 at kh 0.27) | float64 fix-check run on cake, waves only: `alt/receipts/p4-fixchecks.json` at `c94e8f6` (its knot part was NaN before the wall fix; the file was dropped later) | 24.5 |
| P4 | RR1–RR6, E1, E3 | undecided | the knot-at-rest and boost checks gate the evidence runs and have not finished (hosts offline) | 24.5 |
| P4 | RR8 | on paper ✓ for odd charge (Finkelstein–Rubinstein), unverified | — | 24.5 |

**Survivors ranked by distance:** none yet. P3 is cut (RR5, RR6, RR7). P4 is open.

## Walls and the ingredients they point to

- **P3 (single-valued phase):** Galilean, with sound only and short waves faster than c. Ingredient: a second component whose own wave equation carries one speed: his Clebsch pair as a director (P4). That is ALTERNATIVES' corridor, now measured.
- **The package's dynamics (P4):** a kinetic term set beside a static energy gives a medium with a rest frame. Ingredient: the time components of his Û (ALT-LEDGER A4-6, reading HIS-R, +4 to the distance, 4 less than the package's own dynamics). It goes to Binyamin as a PROPOSED reading: "Û's indices run over spacetime, so the load is ∂_μn·∂^μn and the vorticity invariant includes Ω₀ᵢ". Not sent.
- **The RR5 instrument:** at 2 %, radiation in the hot region biases width and energy at 0.6c. A4 measures only kinks that have left it; it is re-validated on block 1, whose results are on tosh.
- **Hosts:** runs 2 and 3 need a GPU. cake went down most likely from our bench's B2 runaway, before A3: Verlet was unstable for B2's stiff term, and the crossing detector then exhausted memory. On tosh, 10 of our workers were OOM-killed and nothing else. tosh's GPU queue is exclusive for about 22 h.

## Next, when a host is back

1. Fetch block 1 (`sg-a4-*`), run `sg_bench.py table`, and decide RR1, RR3 and RR5's validation.
2. `director.py fixchecks`, `p4gate.py`, then the P4 evidence (64³, then 96³ for cells with charged textures).
3. Run 2's evidence batches for RR1–RR4 and E1–E6. They inform the zoo but cannot revive P3.
