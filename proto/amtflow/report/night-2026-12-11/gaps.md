# Gaps

165 usable REAL runs; 331 of 486 planned runs missing.

## Products

- `tables/runs`: PARTIAL (synthetic 16%); missing runs (primary stratum): base 7
- `tables/ic_check`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 7; real builder needs the IC check receipts of proto/amtflow/receipts/ (format to fix with the solver's check.py)
- `tables/ladder`: PARTIAL (synthetic 37%); missing runs (primary stratum): base 7, ladder_axes 14; M0r2000.R1.A1: ladder 71%, chaos margin 10, M0r2000.R2.A1: ladder 0%, chaos margin 6.9e+05, M0r500.R1.A1: ladder 0%, chaos margin 5.4e+05, M2b.R1.A1: ladder 0%, chaos margin 7.8, M3e.R1.A2: ladder 0%, chaos margin inf
- `tables/chaos`: PARTIAL (synthetic 50%); missing runs (primary stratum): chaos 6
- `tables/pn`: PARTIAL (synthetic 43%); missing runs (primary stratum): base 7, chaos 6; M0r2000.R1.A1: ladder 71%, chaos margin 10, M0r2000.R2.A1: ladder 0%, chaos margin 6.9e+05, M0r500.R1.A1: ladder 0%, chaos margin 5.4e+05, M2b.R1.A1: ladder 0%, chaos margin 7.8, M3e.R1.A2: ladder 0%, chaos margin inf
- `tables/swap`: PARTIAL (synthetic 71%); missing runs (primary stratum): none
- `tables/mirror`: PARTIAL (synthetic 55%); missing runs (primary stratum): mirror 6
- `tables/lifetimes`: PARTIAL (synthetic 67%); missing runs (primary stratum): base 7, lobes 5, topology 3
- `tables/lobes`: PARTIAL (synthetic 67%); missing runs (primary stratum): lobes 5; real builder needs geometry numbers per lobe combination from the IC builder
- `tables/his_numbers`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 7; real builder needs instrument measurements of wall speed, pipe speed, swirl at r_t, anapole ratio, spin area
- `tables/budget`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): none; real builder needs per-host budget reports (GPU hours, bytes free)
- `figdata/F1`: REAL (synthetic 0%); missing runs (primary stratum): base 7, chaos 6
- `figdata/F2`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): chaos 6; real builder needs a builder from the D series (computed in build.py, not yet exported)
- `figdata/F3`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 7; real builder needs a builder from tables/ladder
- `figdata/F4`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 7; real builder needs a builder for p/n histograms at the F4 times (data is in the summaries)
- `figdata/F5`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 7; real builder needs a builder for (Q, R) histograms at the F5 times (data is in the summaries)
- `figdata/F6`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 7; real builder needs a builder for spectra at the F6 times (data is in the summaries)
- `figdata/F7`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): none; real builder needs a builder from tables/swap
- `figdata/F8`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): lobes 5; real builder needs a builder from tables/lifetimes
- `figdata/F9`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): none; real builder needs the b_u sweep runs and a builder
- `figdata/F10`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): none; real builder needs hero runs and a pointer builder
- `figdata/F11`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): none; real builder needs hero runs and a pointer builder
- `figdata/F12`: REAL (synthetic 0%); missing runs (primary stratum): base 7, chaos 6, p_med 21, mirror 6
- `figdata/V1`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): none; real builder needs hero runs and a manifest builder
- `figdata/V2`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): none; real builder needs hero runs and a manifest builder
- `figdata/V3`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): none; real builder needs hero runs and a manifest builder
- `figdata/V4`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): lobes 5; real builder needs hero runs and a manifest builder
- `verdicts`: REAL (synthetic 0%); missing runs (primary stratum): base 7, chaos 6, p_med 21, mirror 6, seeds8 40, lobes 5; M0r2000.R1.A1: ladder 71%, chaos margin 10, M0r2000.R2.A1: ladder 0%, chaos margin 6.9e+05, M0r500.R1.A1: ladder 0%, chaos margin 5.4e+05, M2b.R1.A1: ladder 0%, chaos margin 7.8, M3e.R1.A2: ladder 0%, chaos margin inf

## Instrument checks

- mirror residual growing faster than chaos (PREREG §7.4; A31 definition in build.json): new definition {'True': 13, 'False': 13, 'None': 39}, old definition {'True': 43, 'False': 17, 'None': 5} (rows True/False/None)
- strata whose PREREG cells read instrument_check_failed for it: {'M0r2000.R1.A1': ['E@N192 (residual max 6e-07; no minimum size in the frozen rule)', 'Gc@N192 (residual max 1; no minimum size in the frozen rule)', 'dmin@N192 (residual max 1; no minimum size in the frozen rule)'], 'M0r2000.R2.A1': ['H@N144 (residual max 2e-06; no minimum size in the frozen rule)', 'Gc@N144 (residual max 1; no minimum size in the frozen rule)'], 'M0r500.R1.A1': ['wmax@N144 (residual max 2e-06; no minimum size in the frozen rule)', 'smax@N144 (residual max 2e-06; no minimum size in the frozen rule)', 'Gc@N144 (residual max 0.8; no minimum size in the frozen rule)', 'eps@N144 (residual max 6e-07; no minimum size in the frozen rule)'], 'M3e.R1.A2': ['wmax@N144 (residual max 7e-07; no minimum size in the frozen rule)']}
- float64 precision test (n/n_bar, p/p_bar at N 96): {'M0r2000.R1.A1': 'round-off', 'M0r500.R1.A1': 'round-off', 'M3e.R1.A2': 'incomplete'}
- scaled-box p_med explains the negative control: A-005 as written {'M0r2000.R1.A1': False, 'M0r2000.R2.A1': False, 'M0r500.R1.A1': None, 'M2b.R1.A1': None, 'M3e.R1.A2': None}; A-007 {'M0r2000.R1.A1': False, 'M0r2000.R2.A1': False, 'M0r500.R1.A1': None, 'M2b.R1.A1': None, 'M3e.R1.A2': None}
- unexplained, no verdict: {'M0r2000.R2.A1': "R2's scaled-box twin differs from n by 9e-3 at t = 0 even in its own units (elastic/receipts/scaledbox.json): part of the R2 initial condition does not scale with the knot. Unexplained; the stratum stays without a verdict"}

## Against reality (§8.1)

- R1 proton stability: tau_p > 1e34 yr: not_comparable; distance lost identity (a model-level failure); not comparable, because horizon 200 tau0 = 2.5e-22 s; we report only 'no loss of identity within T'
- R2 free-neutron lifetime: 878.4 +- 0.5 s: not_comparable; distance None; not comparable, because 7.0e26 tau0; an activated rate in his theory; only the ordinal proxy of PREREG §3 and the cavitation margin
- R3 magnetic moments: mu_p = +2.7928, mu_n = -1.9130 mu_N: partial; distance None; flow analogue 1/2 int x cross w dV along the axis; its sign cannot differ unless put in by hand (the quantity itself is not yet computed by the instruments or build.py)
- R4 proton charge radius: 0.84075 fm: not_comparable; distance None; not comparable, because charge is a boundary condition of the exterior potential, not in the flow
- R5 neutron mean-square charge radius: -0.1155 fm^2: not_comparable; distance None; not comparable, because needs a charge density, which the flow model lacks
- R6 spin 1/2: hbar/2 each: partial; distance None; angular impulse ratio p/n and its conservation; the absolute value needs his density (the quantity itself is not yet computed by the instruments or build.py)
- R7 mass difference: 1.2933 MeV: partial; distance None; kinetic-energy ratio E_n/E_p; MeV only with the stated normalisation (the quantity itself is not yet computed by the instruments or build.py)
- R8 mirror partners: exact mirrors: real; distance 1.3975566932332404; mirror control residual
- R9 Delta lifetime: 5.6e-24 s = 4.5 tau0: real; distance 3.401197376496988; uuu and ddd stand in for Delta++ and Delta- by our extrapolation
- R10 charged pion: 2.6e-8 s: not_comparable; distance None; not comparable, because 2e16 tau0; the 2-lobe figure-eight's t_life as a flow fact only

## Against the ideal (§8.2)

- I1 every deciding metric converged (GCI < 5 % at three grids): partial; 0.0
- I2 his equations only: no OURS term: partial; {'M0r2000.R1.A1': 3, 'M0r2000.R2.A1': 3, 'M0r500.R1.A1': 3, 'M2b.R1.A1': 2, 'M3e.R1.A2': 3}
- I3 the cavity as a free boundary with his traction conditions: not_comparable; None; not done; needs a free-boundary solver with his traction conditions (NG l.647-655)
- I4 compressible medium with c and v_s: not_comparable; None; not done at M0-M2; M3 carries v_s only
- I5 one unambiguous flow reading and one viscosity from him: not_comparable; None; open questions Q1-Q3 (GOVERNING.md §8, not yet written)
- I6 every IC from his geometry: not_comparable; None; count of ICs with OURS geometry: needs the IC builder's provenance
- I7 >= 16 seeds on every compared pair: partial; 1
- I8 box-independent (1.5x box): synthetic; None
- I9 no SYNTHETIC record left: partial; 0.7520615222449674
- I10 light nuclides as multi-knot flows: not_comparable; None; not queued tonight
- I11 every product reproducible from run.json and the commit: not_comparable; None; needs a re-run of one sweep run on the other host

## Next runs (top 60 of 331)

1. `p.M0r2000.R1.A1.N96.s0` (1000.0): smoke: the whole pipeline (PLAN Q0)
2. `p_bar.M0r2000.R1.A1.N96.s0` (500.0): mirror test (PLAN Q0)
3. `n.M0r2000.R1.A1.N96.s0` (333.3333): smoke: the whole pipeline (PLAN Q0)
4. `n_bar.M0r2000.R1.A1.N96.s0` (250.0): mirror test (PLAN Q0)
5. `n.M0r2000.R1.A1.N384.s1` (200.0): the finest grid (and the videos)
6. `p.M0r2000.R1.A1.N384.s1` (166.6667): the finest grid (and the videos)
7. `n.M0r2000.R1.A1.N256.s0.box6` (142.8571): box 1.5x
8. `p.M0r2000.R1.A1.N256.s0.box6` (125.0): box 1.5x
9. `n.M0r500.R1.A1.N96.s0` (111.1111): mirror precision test (Re 500)
10. `n_bar.M0r500.R1.A1.N96.s0` (100.0): mirror precision test (Re 500)
11. `n.M0r500.R1.A1.N96.s0.chaos` (90.9091): chaos twin (Re 500)
12. `n.M0r500.R1.A1.N96.s0.f64` (83.3333): mirror precision test (Re 500)
13. `n_bar.M0r500.R1.A1.N96.s0.f64` (76.9231): mirror precision test (Re 500)
14. `n.M0r500.R1.A1.N96.s0.f64+chaos` (71.4286): chaos twin (Re 500)
15. `p.M0r2000.R1.A1.N96.s0.chaos` (66.6667): float32 chaos twin at N 96
16. `p.M0r500.R1.A1.N96.s0` (62.5): mirror precision test (Re 500)
17. `p_bar.M0r500.R1.A1.N96.s0` (58.8235): mirror precision test (Re 500)
18. `p.M0r500.R1.A1.N96.s0.chaos` (55.5556): chaos twin (Re 500)
19. `p.M0r500.R1.A1.N96.s0.f64` (52.6316): mirror precision test (Re 500)
20. `p_bar.M0r500.R1.A1.N96.s0.f64` (50.0): mirror precision test (Re 500)
21. `p.M0r500.R1.A1.N96.s0.f64+chaos` (47.619): chaos twin (Re 500)
22. `p_med.M0r2000.R1.A1.N384.s1` (16.9492): the finest grid (and the videos)
23. `b_rope.M0r2000.R1.A1.N256.s1` (15.3846): lobe class at the second grid (PREREG §4)
24. `b_gk.M0r2000.R1.A1.N256.s1` (15.1515): lobe class at the second grid (PREREG §4)
25. `b_eb.M0r2000.R1.A1.N256.s1` (14.9254): lobe class at the second grid (PREREG §4)
26. `b_quad.M0r2000.R1.A1.N256.s1` (14.7059): lobe class at the second grid (PREREG §4)
27. `b_obl.M0r2000.R1.A1.N256.s1` (14.4928): lobe class at the second grid (PREREG §4)
28. `ring1.M0r2000.R1.A1.N256.s1` (14.2857): lobe class at the second grid (PREREG §4)
29. `ring3.M0r2000.R1.A1.N256.s1` (14.0845): lobe class at the second grid (PREREG §4)
30. `tref_x1.M0r2000.R1.A1.N256.s1` (13.8889): lobe class at the second grid (PREREG §4)
31. `p.M0r2000.R1.A1.N256.s1.chaos` (12.6582): chaos twin (PREREG §7.1)
32. `n.M0r2000.R1.A1.N256.s1.chaos` (12.5): chaos twin (PREREG §7.1)
33. `p.M0r2000.R1.A1.N256.s2` (12.3457): the pair (PREREG §7.5 seeds)
34. `n.M0r2000.R1.A1.N256.s2` (12.1951): the pair (PREREG §7.5 seeds)
35. `n_bar.M0r2000.R1.A1.N256.s0` (12.0482): mirror control (PREREG §7.4)
36. `p_bar.M0r2000.R1.A1.N256.s0` (11.9048): mirror control (PREREG §7.4)
37. `p.M0r2000.R1.A1.N256.s3` (11.7647): 8 seeds per kind
38. `n.M0r2000.R1.A1.N256.s3` (11.6279): 8 seeds per kind
39. `p_med.M0r2000.R1.A1.N256.s3` (11.4943): 8 seeds per kind
40. `p.M0r2000.R1.A1.N256.s4` (11.3636): 8 seeds per kind
41. `n.M0r2000.R1.A1.N256.s4` (11.236): 8 seeds per kind
42. `p_med.M0r2000.R1.A1.N256.s4` (11.1111): 8 seeds per kind
43. `p.M0r2000.R1.A1.N256.s5` (10.989): 8 seeds per kind
44. `n.M0r2000.R1.A1.N256.s5` (10.8696): 8 seeds per kind
45. `p_med.M0r2000.R1.A1.N256.s5` (10.7527): 8 seeds per kind
46. `p.M0r2000.R1.A1.N256.s6` (10.6383): 8 seeds per kind
47. `n.M0r2000.R1.A1.N256.s6` (10.5263): 8 seeds per kind
48. `p_med.M0r2000.R1.A1.N256.s6` (10.4167): 8 seeds per kind
49. `p.M0r2000.R1.A1.N256.s7` (10.3093): 8 seeds per kind
50. `n.M0r2000.R1.A1.N256.s7` (10.2041): 8 seeds per kind
51. `p_med.M0r2000.R1.A1.N256.s7` (10.101): 8 seeds per kind
52. `p_med.M0r500.R1.A1.N256.s0` (9.6154): the pair (PREREG §7.5 seeds)
53. `p.M0r500.R1.A1.N256.s1` (9.5238): the pair (PREREG §7.5 seeds)
54. `p.M0r500.R1.A1.N256.s1.chaos` (9.434): chaos twin (PREREG §7.1)
55. `n.M0r500.R1.A1.N256.s1` (9.3458): the pair (PREREG §7.5 seeds)
56. `n.M0r500.R1.A1.N256.s1.chaos` (9.2593): chaos twin (PREREG §7.1)
57. `p_med.M0r500.R1.A1.N256.s1` (9.1743): the pair (PREREG §7.5 seeds)
58. `p.M0r500.R1.A1.N256.s2` (9.0909): the pair (PREREG §7.5 seeds)
59. `n.M0r500.R1.A1.N256.s2` (9.009): the pair (PREREG §7.5 seeds)
60. `p_med.M0r500.R1.A1.N256.s2` (8.9286): the pair (PREREG §7.5 seeds)

## Ambiguities in PREREG / REPORT-SHAPE and the readings taken

- A1: (resolved) GOVERNING.md and PLAN.md landed in 53e8d34 -> IC list from GOVERNING §5; queue from PLAN §3 (report/plan.py); amendments A-001..A-003 applied
- A2: diag vectors (centroid, impulse, ang_impulse) in an inline scalars row -> keys _x/_y/_z
- A3: sh_w2 is a field of shape [24, 13], which is no grid -> field with a 2D pseudo-grid (r_shell, l)
- A4: `stream` polylines have no row of their own in §3 -> polylines `stream`, hero only, 512 x 256
- A5: spec_E is a scalars record of a vector E(k) -> keys k001..kKKK in a scalars series named spec_E
- A6: ncomp, adet are listed among primary scalars but are integers -> excluded from log-ratio tests; judged via events
- A7: LR = ln(m_p/m_n) is undefined for signed metrics (H, Wr, as_min) when signs differ or a value is 0 -> LR = ln(|m_p|/|m_n|) when signs agree; otherwise the metric cannot reject H0 (less favourable to a difference) and blocks H0 support (it is not shown to be the same): the stratum stays undecided
- A8: 'spread' of ln(m_a/m_a') over same-kind pairs -> the largest |ln(m_a/m_a')| over pairs (the wider floor)
- A9: after saturation (D_pp' or D_nn' > D_pn/2) 'only ensemble statistics count', but H0 gives no Hedges' g threshold -> post-saturation samples cannot count toward the 20 %-of-W rejection; g is reported only. H0 support is still judged on |LR| over all of W
- A10: the 90 % interval of LR for H0 support: pointwise or of the time mean -> bootstrap (2000, over seeds) of the time-mean LR over W; the pointwise bound |LR(t)| < ln 1.1 applies to the seed medians at every t
- A11: the Richardson size used for H0 rejection: at which time -> the time mean over W of the effect at each of three grids, extrapolated; three grids needed, else not_converged
- A12: H1a rejection does not say 'at both finest resolutions' -> taken literally: evaluated at the finest resolution (rejecting H1a is the reading less favourable to a difference); still needs converged metrics
- A13: H1c 'in at least 90 % of seed pairs' -> pairs matched by seed index; a pair counts when n's class is lower or t_p/t_n >= 1.5; a pair with n censored at the horizon cannot count
- A14: H1c 'same-kind spread of t_life' -> the larger of the p and n seed ranges
- A15: overall verdict rule only defines 'supported overall' -> supported if >= 1 controlled stratum supports and none rejects; rejected if >= 1 rejects and none supports; 'depends on the reading' if both; else undecided
- A16: relative L2 distance of D_sh -> |a - b| / max(|a|, |b|) (the smaller of the usual normalisations)
- A17: a negative-control failure 'invalidates the stratum' -> every hypothesis in that stratum: undecided, negative_control_failed
- A18: H1b class 'counts only if the same at the two finest resolutions' -> a combination whose class differs is not counted short-lived; p counts as short-lived if it is short at either (less favourable to H1b)
- A19: Jensen-Shannon distance base -> base 2 (range 0..1), sqrt of the divergence
- A20: verdicts on synthetic inputs -> verdict 'SYNTHETIC, no verdict'; the rule's output on the synthetic numbers is kept in `rule_output_on_synthetic` for pipeline tests only
- A21: task-amtflow-fallback-report is blocked by task-amtflow-plan (in progress) -> claimed on the orchestrator's instruction; built from PREREG (frozen) and REPORT-SHAPE as they stand
- A22: 'undecided' must carry a reason from a fixed list, none of which fits an H1b/H1a/H1c result between the support and rejection thresholds -> reason inside_floor, with the fractions or ratios in the row
- A23: the mechanism table is applied 'in this order' yet 'unclassified' covers 'more than one' -> several matching signatures give unclassified (fewer single causes: less favourable to H1b)
- A24: a non-monotone ladder triple whose spread is tiny -> flagged not_converged as §7.2 says literally, so it can neither support nor reject
- A25: W ends at the horizon, but run.json has no horizon key -> the last diag time common to the runs
- A26: the class of a run censored before T2 -> 'intermediate' if censored at >= 10 tau0 (a lower bound), unknown below that; an unknown class blocks H1b/H1c (reason censored)
- A27: H1c: the class of 'p' over several seeds -> the lower median of the seeds' classes
- A28: the negative control 'stays under the floor' -> |LR(p_med, n)| <= F(t) at every t in W, at both finest grids, for every primary scalar
- A30: §7.4 'residual above 1e-3 relative' for signed metrics -> |m - m'| / max(|m|, |m'|) with H and Wr sign-flipped (pseudo-scalars), 0 when both are 0; a residual that cannot be computed is 'unknown', never a failure (as_min = 0 at t = 0 had given ln(0/0) and falsely invalidated three strata, 2026-12-10 21:47)
- A31: §7.4 'or growing faster than the chaos control': how to compare a residual starting at float32 round-off (~1e-7, all wavenumbers) with a chaos twin seeded at 1e-6 (low wavenumbers) -> verdicts.GROWTH_DEF (v1, then v2 for curves without a common amplitude band; both counts in gaps.json). Where it fires at a verdict's grids, the stratum's cells read instrument_check_failed in every reading, as §7.4 freezes it; the queue keeps spending (orchestrator). The float64 precision test (n/n_bar, p/p_bar at N 96) is reported beside it and changes no cell
- A32: the scaled-box p_med run ids (variant box4.005514) were rejected by RUN_ID (no '.' allowed) -> accepted (fixed 2026-12-11); until then no scaled-box run counted anywhere
- A29: when the seeds control (§7.5) is complete -> at least 3 seeds per kind (the broad-sweep set) at the two finest grids; H0 support separately needs 8
