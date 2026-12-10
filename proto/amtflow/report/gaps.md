# Gaps

0 usable REAL runs; 3322 of 3322 planned runs missing.

## Products

- `tables/runs`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18
- `tables/ic_check`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18; real builder needs the IC check receipts of proto/amtflow/receipts/ (format to fix with the solver's check.py)
- `tables/ladder`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18, ladder_axes 10
- `tables/chaos`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): chaos 12
- `tables/pn`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18, chaos 12
- `tables/swap`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): swap 12
- `tables/mirror`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): mirror 2
- `tables/lifetimes`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18, lobes 18, topology 2
- `tables/lobes`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): lobes 18; real builder needs geometry numbers per lobe combination from the IC builder
- `tables/his_numbers`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18; real builder needs instrument measurements of wall speed, pipe speed, swirl at r_t, anapole ratio, spin area
- `tables/budget`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): none; real builder needs per-host budget reports (GPU hours, bytes free)
- `figdata/F1`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18, chaos 12
- `figdata/F2`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): chaos 12; real builder needs a builder from the D series (computed in build.py, not yet exported)
- `figdata/F3`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18; real builder needs a builder from tables/ladder
- `figdata/F4`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18; real builder needs a builder for p/n histograms at the F4 times (data is in the summaries)
- `figdata/F5`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18; real builder needs a builder for (Q, R) histograms at the F5 times (data is in the summaries)
- `figdata/F6`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18; real builder needs a builder for spectra at the F6 times (data is in the summaries)
- `figdata/F7`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): swap 12; real builder needs a builder from tables/swap
- `figdata/F8`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): lobes 18; real builder needs a builder from tables/lifetimes
- `figdata/F9`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): none; real builder needs the b_u sweep runs and a builder
- `figdata/F10`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): hero 2; real builder needs hero runs and a pointer builder
- `figdata/F11`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): hero 2; real builder needs hero runs and a pointer builder
- `figdata/F12`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18, chaos 12, p_med 6, mirror 2, swap 12
- `figdata/V1`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): hero 2; real builder needs hero runs and a manifest builder
- `figdata/V2`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): hero 2; real builder needs hero runs and a manifest builder
- `figdata/V3`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): hero 2; real builder needs hero runs and a manifest builder
- `figdata/V4`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): hero 2, lobes 18; real builder needs hero runs and a manifest builder
- `verdicts`: SYNTHETIC (synthetic 100%); missing runs (primary stratum): base 18, chaos 12, p_med 6, mirror 2, swap 12, seeds8 30, lobes 18

## Against reality (§8.1)

- R1 proton stability: tau_p > 1e34 yr: not_comparable; distance None; not comparable, because horizon 200 tau0 = 2.5e-22 s; we report only 'no loss of identity within T'
- R2 free-neutron lifetime: 878.4 +- 0.5 s: not_comparable; distance None; not comparable, because 7.0e26 tau0; an activated rate in his theory; only the ordinal proxy of PREREG §3 and the cavitation margin
- R3 magnetic moments: mu_p = +2.7928, mu_n = -1.9130 mu_N: synthetic; distance None; flow analogue 1/2 int x cross w dV along the axis; its sign cannot differ unless put in by hand
- R4 proton charge radius: 0.84075 fm: not_comparable; distance None; not comparable, because charge is a boundary condition of the exterior potential, not in the flow
- R5 neutron mean-square charge radius: -0.1155 fm^2: not_comparable; distance None; not comparable, because needs a charge density, which the flow model lacks
- R6 spin 1/2: hbar/2 each: synthetic; distance None; angular impulse ratio p/n and its conservation; the absolute value needs his density
- R7 mass difference: 1.2933 MeV: synthetic; distance None; kinetic-energy ratio E_n/E_p; MeV only with the stated normalisation
- R8 mirror partners: exact mirrors: synthetic; distance None; mirror control residual
- R9 Delta lifetime: 5.6e-24 s = 4.5 tau0: synthetic; distance None; uuu and ddd stand in for Delta++ and Delta- by our extrapolation
- R10 charged pion: 2.6e-8 s: not_comparable; distance None; not comparable, because 2e16 tau0; the 2-lobe figure-eight's t_life as a flow fact only

## Against the ideal (§8.2)

- I1 every deciding metric converged (GCI < 5 % at three grids): synthetic; None
- I2 his equations only: no OURS term: synthetic; None
- I3 the cavity as a free boundary with his traction conditions: not_comparable; None; not done; needs a free-boundary solver with his traction conditions (NG l.647-655)
- I4 compressible medium with c and v_s: not_comparable; None; not done at M0-M2; M3 carries v_s only
- I5 one unambiguous flow reading and one viscosity from him: not_comparable; None; open questions Q1-Q3 (GOVERNING.md §8, not yet written)
- I6 every IC from his geometry: not_comparable; None; count of ICs with OURS geometry: needs the IC builder's provenance
- I7 >= 16 seeds on every compared pair: synthetic; None
- I8 box-independent (1.5x box): synthetic; None
- I9 no SYNTHETIC record left: partial; 1.0
- I10 light nuclides as multi-knot flows: not_comparable; None; not queued tonight
- I11 every product reproducible from run.json and the commit: not_comparable; None; needs a re-run of one sweep run on the other host

## Next runs (top 60 of 3322)

1. `p.M0r2000.R1.A1.N144.s0` (30.0): base p/n pair, resolution ladder (PREREG §7.2)
2. `n.M0r2000.R1.A1.N144.s0` (30.0): base p/n pair, resolution ladder (PREREG §7.2)
3. `p.M0r2000.R1.A1.N144.s1` (21.0): sweep seeds {0,1,2} (§7.5)
4. `p.M0r2000.R1.A1.N144.s2` (21.0): sweep seeds {0,1,2} (§7.5)
5. `n.M0r2000.R1.A1.N144.s1` (21.0): sweep seeds {0,1,2} (§7.5)
6. `n.M0r2000.R1.A1.N144.s2` (21.0): sweep seeds {0,1,2} (§7.5)
7. `p.M2.R1.A1.N144.s0` (20.0): base p/n pair, resolution ladder (PREREG §7.2)
8. `n.M2.R1.A1.N144.s0` (20.0): base p/n pair, resolution ladder (PREREG §7.2)
9. `p.M0r2000.R1.A1.N192.s0` (15.1875): base p/n pair, resolution ladder (PREREG §7.2)
10. `n.M0r2000.R1.A1.N192.s0` (15.1875): base p/n pair, resolution ladder (PREREG §7.2)
11. `p.M0r2000.R2.A1.N144.s0` (15.0): base p/n pair, resolution ladder (PREREG §7.2)
12. `n.M0r2000.R2.A1.N144.s0` (15.0): base p/n pair, resolution ladder (PREREG §7.2)
13. `p.M2.R1.A1.N144.s1` (14.0): sweep seeds {0,1,2} (§7.5)
14. `p.M2.R1.A1.N144.s2` (14.0): sweep seeds {0,1,2} (§7.5)
15. `n.M2.R1.A1.N144.s1` (14.0): sweep seeds {0,1,2} (§7.5)
16. `n.M2.R1.A1.N144.s2` (14.0): sweep seeds {0,1,2} (§7.5)
17. `p.M0r2000.R1.A1.N192.s1` (11.8125): sweep seeds {0,1,2} (§7.5)
18. `p.M0r2000.R1.A1.N192.s2` (11.8125): sweep seeds {0,1,2} (§7.5)
19. `n.M0r2000.R1.A1.N192.s1` (11.8125): sweep seeds {0,1,2} (§7.5)
20. `n.M0r2000.R1.A1.N192.s2` (11.8125): sweep seeds {0,1,2} (§7.5)
21. `p.M0r2000.R1.A1.N192.s0.chaos` (11.8125): chaos control at the two finest grids (§7.1)
22. `p.M0r2000.R1.A1.N192.s1.chaos` (11.8125): chaos control at the two finest grids (§7.1)
23. `p.M0r2000.R1.A1.N192.s2.chaos` (11.8125): chaos control at the two finest grids (§7.1)
24. `n.M0r2000.R1.A1.N192.s0.chaos` (11.8125): chaos control at the two finest grids (§7.1)
25. `n.M0r2000.R1.A1.N192.s1.chaos` (11.8125): chaos control at the two finest grids (§7.1)
26. `n.M0r2000.R1.A1.N192.s2.chaos` (11.8125): chaos control at the two finest grids (§7.1)
27. `p.M0r2000.R2.A1.N144.s1` (10.5): sweep seeds {0,1,2} (§7.5)
28. `p.M0r2000.R2.A1.N144.s2` (10.5): sweep seeds {0,1,2} (§7.5)
29. `n.M0r2000.R2.A1.N144.s1` (10.5): sweep seeds {0,1,2} (§7.5)
30. `n.M0r2000.R2.A1.N144.s2` (10.5): sweep seeds {0,1,2} (§7.5)
31. `p_med.M0r2000.R1.A1.N192.s0` (10.125): negative control p_med vs n (§7.3)
32. `p_med.M0r2000.R1.A1.N192.s1` (10.125): negative control p_med vs n (§7.3)
33. `p_med.M0r2000.R1.A1.N192.s2` (10.125): negative control p_med vs n (§7.3)
34. `p.M2.R1.A1.N192.s0` (10.125): base p/n pair, resolution ladder (PREREG §7.2)
35. `n.M2.R1.A1.N192.s0` (10.125): base p/n pair, resolution ladder (PREREG §7.2)
36. `p.M0r2000.R1.A1.N192.s0.mirror` (8.4375): mirror control (§7.4)
37. `n.M0r2000.R1.A1.N192.s0.mirror` (8.4375): mirror control (§7.4)
38. `p.M2.R1.A1.N192.s1` (7.875): sweep seeds {0,1,2} (§7.5)
39. `p.M2.R1.A1.N192.s2` (7.875): sweep seeds {0,1,2} (§7.5)
40. `n.M2.R1.A1.N192.s1` (7.875): sweep seeds {0,1,2} (§7.5)
41. `n.M2.R1.A1.N192.s2` (7.875): sweep seeds {0,1,2} (§7.5)
42. `p.M2.R1.A1.N192.s0.chaos` (7.875): chaos control at the two finest grids (§7.1)
43. `p.M2.R1.A1.N192.s1.chaos` (7.875): chaos control at the two finest grids (§7.1)
44. `p.M2.R1.A1.N192.s2.chaos` (7.875): chaos control at the two finest grids (§7.1)
45. `n.M2.R1.A1.N192.s0.chaos` (7.875): chaos control at the two finest grids (§7.1)
46. `n.M2.R1.A1.N192.s1.chaos` (7.875): chaos control at the two finest grids (§7.1)
47. `n.M2.R1.A1.N192.s2.chaos` (7.875): chaos control at the two finest grids (§7.1)
48. `p.M0r2000.R1.A1.N256.s0` (7.5938): base p/n pair, resolution ladder (PREREG §7.2)
49. `n.M0r2000.R1.A1.N256.s0` (7.5938): base p/n pair, resolution ladder (PREREG §7.2)
50. `p.M0r2000.R2.A1.N192.s0` (7.5938): base p/n pair, resolution ladder (PREREG §7.2)
51. `n.M0r2000.R2.A1.N192.s0` (7.5938): base p/n pair, resolution ladder (PREREG §7.2)
52. `n.M0r2000.R1.A1.N192.s0.X_b` (6.75): null swap X_b, n with p's factor (§7.3)
53. `p.M0r2000.R1.A1.N192.s0.X_b` (6.75): null swap X_b, p with n's factor (§7.3)
54. `n.M0r2000.R1.A1.N192.s0.X_b_R` (6.75): null swap X_b_R, n with p's factor (§7.3)
55. `p.M0r2000.R1.A1.N192.s0.X_b_R` (6.75): null swap X_b_R, p with n's factor (§7.3)
56. `n.M0r2000.R1.A1.N192.s0.X_scale` (6.75): null swap X_scale, n with p's factor (§7.3)
57. `p.M0r2000.R1.A1.N192.s0.X_scale` (6.75): null swap X_scale, p with n's factor (§7.3)
58. `n.M0r2000.R1.A1.N192.s0.X_M` (6.75): null swap X_M, n with p's factor (§7.3)
59. `p.M0r2000.R1.A1.N192.s0.X_M` (6.75): null swap X_M, p with n's factor (§7.3)
60. `n.M0r2000.R1.A1.N192.s0.X_tw` (6.75): null swap X_tw, n with p's factor (§7.3)

## Ambiguities in PREREG / REPORT-SHAPE and the readings taken

- A1: GOVERNING.md and PLAN.md do not exist yet -> IC list for H1b taken from names in PREREG (uuu, ddd, fig8; controls ring, flip); queue ranking uses PREREG §7 and REPORT-SHAPE only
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
- A29: when the seeds control (§7.5) is complete -> at least 3 seeds per kind (the broad-sweep set) at the two finest grids; H0 support separately needs 8
