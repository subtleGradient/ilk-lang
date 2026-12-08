# How the M05 Stage 2A radius depends on the scale grid

Binyamin, this is a note on one question we kept coming back to while building fast radius tools for
[Module 05](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py)
(upstream `03af72a`). When Stage 2A prints `rE Mod` for a core, how much of that number comes from the
three-point scale grid in `specs` (L1134–1143), and how much from the energy surface? This is our reading
and it may be wrong. Where we have misread what a grid is for, we'd like to know.

Everything below uses your equations, your nine printed winning architectures and your λ and neutron term.
We changed only the scale, the rotation grid, or both, and each number is labelled to say which. We
compared nothing with measured energies or radii, apart from the two cores in our development split noted in §4.

## In short

1. **Every curve has one interior minimum.** E_LOCV4(sc) for each winner, from 0.6× to 1.4× of your grid
   centre, has exactly one interior minimum on your final grid and on a converged grid. The runaway toward small
   scale that we saw at the older pin `01ada1f` is gone at `03af72a`, as our
   [final-M05 audit](m05-final-audit.md) already found. There are two exceptions, both on the (3,3,3) qualifier
   grid: ²⁰Ne (where the qualifier isn't used) and ²⁸Si (where it is). On that grid both curves keep falling all
   the way to 1.4×.
2. **Seven of the nine picks sit on an edge of the three-point grid.** ²⁰Ne and ³²S–⁵⁶Ni take the lower edge;
   ²⁸Si takes the upper edge. Only ¹⁶O and ²⁴Mg are interior. In those seven cases the printed radius is set by
   where the grid ends, so for them we read it as an input. It is not an output of the energy.
3. **The radius moves about 0.46–0.84 fm per fm of scale** (d ln r_E / d ln sc = 0.29–0.56). For the edge picks,
   one step of your grid (0.12–0.17 fm, or 0.07 fm for ⁵⁶Ni) therefore moves `rE Mod` by roughly 0.05–0.11 fm.
4. **The scale choice outweighs the projection grid.** Moving each core to its converged-grid energy minimum
   changes r_E by −0.01 to −0.27 fm. Replacing your final Euler grid with a converged one changes r_E by
   at most 0.042 fm, and by 0.009 fm at the median.
5. **Fast radius tiers, with their errors.**
   - Identity rotation: 0.3 ms, within 0.037 fm of the converged projection.
   - Your final grid, radius only: 5–25 ms, within 0.042 fm.
   - (16,16,16): 0.1–0.7 s, within 0.003 fm.
   - (32,32,32): 0.7–5.3 s, within 0.0017 fm.

   All errors are worst cases over 297 configurations.

   The orientation-spread error bar we proposed for these tiers does not hold up (§5). A combined bar
   that we chose after seeing the data is under a preregistered test on fresh configurations (§5).

## 1. What we ran

| run | where | what | wall | peak memory |
|---|---|---|---|---|
| scale sweep ([`scale_sweep.py`](../../anytime/scale_sweep.py)) | cake (M4, load ≈ 28 on 10 CPUs from other lanes), 4 workers × 1 thread | 9 winners × (41 sweep scales + your 3) × 3 grids; C kernel [`m05core`](../../../proto/m05core.ilk/README.md) | 485 s | 155 MiB per worker |
| radius ladder ([`scale_ladder.py`](../../anytime/scale_ladder.py)) | tosh (i7-7700K, loaded), 3 workers × 1 thread | 297 configurations × 6 tiers × (1 + 4 orientations); NumPy radius-only | 3138 s | 229 MiB per worker |
| fresh ladder (§5, preregistered) | tosh, 3 workers | 144 new configurations | see §5 | |

- **Sweep scales.** sc = f × (centre of your grid), with f = 0.60, 0.62, …, 1.40. Your three points are added
  exactly.
- **Grids.** Each scale is evaluated on three grids:
  - qualifier: O_h(48), or euler(3,3,3) for N_α = 5, 6, 7, 9;
  - final: (6,5,6) or (6,6,6);
  - converged: euler(32,32,32), or (40,40,40) for ⁵²Fe and ⁵⁶Ni. The [audit](m05-final-audit.md) found these
    converged to ≤ 0.1 MeV.
- **Summaries.** Raw output is in [`scale-work/`](../../anytime/scale-work/). The summary is
  [`summary.json`](../../anytime/scale-work/summary.json), from [`scale_report.py`](../../anytime/scale_report.py).
- **Your pick rule.** We replay your rule exactly on your three points. For N_α ≤ 5 it is the final-grid
  argmin. Otherwise it is the qualifier argmin, then the final grid at that scale (L1150–1177).
- **Fidelity (F3).** At the picked scale, our r² matches the recorded replay of your unmodified `main()` to
  ≤ 7 × 10⁻¹⁵ fm². E_LOCV4 matches to ≤ 2 × 10⁻⁹ MeV (same host,
  [m05final-replay.json](m05-final-audit-work/replay-cake/m05final-replay.json)). So the `UPSTREAM-EXACT` values
  below are your printed values.

## 2. Edge or interior

Provenance: the pick column is `UPSTREAM-EXACT`. The minimum columns are `OURS`, because the scale rule is
changed to a minimum over the 0.6–1.4× sweep (parabolic vertex, step 0.02× centre ≈ 0.03–0.06 fm). All
energies are E_LOCV4 in MeV; scales are in fm.

| core | winner | your grid | rule grid | E on rule grid at your 3 points | pick | rule-grid min | final-grid min | converged min |
|---|---|---|---|---|---|---|---|---|
| ¹⁶O | T_d | 1.45 / 1.60 / 1.75 | final | −131.75 / **−132.42** / −131.24 | 1.60 interior | 1.58 | 1.58 | 1.58 |
| ²⁰Ne | C_3v stretched pin | 1.70 / 1.82 / 1.95 | final | **−162.80** / −159.94 / −156.05 | 1.70 **lower edge** | 1.52 | 1.52 | 1.44 |
| ²⁴Mg | D_2h bitetrahedron | 1.85 / 1.98 / 2.15 | qual (3,3,3) | −191.41 / **−192.69** / −191.64 | 1.98 interior | 2.01 | 2.01 | 1.92 |
| ²⁸Si | D_5h bipyramid | 2.00 / 2.18 / 2.35 | qual (3,3,3) | −198.34 / −211.54 / **−221.21** | 2.35 **upper edge** | none (falls to 3.05) | 2.08 | 1.95 |
| ³²S | D_2d bisdisphenoid | 2.05 / 2.18 / 2.35 | qual O_h | **−252.70** / −247.82 / −238.09 | 2.05 **lower edge** | 1.89 | 2.00 | 1.92 |
| ³⁶Ar | D_3h tricapped prism | 2.18 / 2.32 / 2.48 | qual (3,3,3) | **−350.46** / −345.38 / −337.39 | 2.18 **lower edge** | 2.02 | 1.91 | 1.80 |
| ⁴⁰Ca | D_4d bicapped antiprism | 2.32 / 2.45 / 2.60 | qual O_h | **−323.45** / −315.27 / −302.63 | 2.32 **lower edge** | 2.08 | 2.20 | 2.09 |
| ⁵²Fe | I_h 1α+12α | 2.55 / 2.68 / 2.82 | qual O_h | **−468.69** / −449.92 / −425.71 | 2.55 **lower edge** | 2.18 | 2.31 | 2.21 |
| ⁵⁶Ni | O_h FCC cage | 2.68 / 2.75 / 2.85 | qual O_h | **−498.28** / −490.54 / −477.68 | 2.68 **lower edge** | 2.35 | 2.41 | 2.38 |

- **One minimum per curve.** Every final-grid and converged curve has exactly one local minimum in
  0.6–1.4×. The qualifier curves do too, except ²⁰Ne and ²⁸Si on (3,3,3), which fall monotonically up to 1.4×.
- **Where the rule's minimum falls.** For the seven edge picks, the rule grid's own minimum lies outside your
  three points. The final-grid and converged minima lie outside them too, except ²⁸Si's final-grid minimum at
  2.08. For the six lower-edge picks every minimum lies beyond the picked edge, which is what a clipped argmin
  looks like. ²⁸Si is the exception (next item).
- **²⁸Si is the odd one.** Its pick goes to the upper edge because the (3,3,3) qualifier keeps falling as the
  scale grows. Both the final grid and the converged grid put the minimum below your grid instead, at 2.08 and
  1.95. We read this as qualifier aliasing deciding the scale. Is that right, or is the (3,3,3) qualifier meant
  to carry physics here that we're missing?
- **Our converged minima agree with the audit's independent N = 24 scan** to within its ±0.025 fm step
  (for example ⁴⁰Ca 2.09 vs 2.07, ⁵⁶Ni 2.38 vs 2.38).

## 3. Curves: E_LOCV4 / r_E against scale

Converged grid (`UPSTREAM-CONVERGED` at f = 1.0; `OURS` elsewhere, since the scale is not on your grid). Each cell
is E_LOCV4 (MeV) / r_E (fm). The column is f = sc / centre of your grid:

| core | 0.6× | 0.7× | 0.8× | 0.9× | 1.0× | 1.1× | 1.2× | 1.3× | 1.4× |
|---|---|---|---|---|---|---|---|---|---|
| ¹⁶O | −119.8 / 2.338 | −124.9 / 2.380 | −129.0 / 2.431 | −131.6 / 2.490 | **−132.4** / 2.558 | −131.1 / 2.636 | −127.8 / 2.724 | −122.8 / 2.820 | −116.8 / 2.925 |
| ²⁰Ne | −151.8 / 2.603 | −159.5 / 2.705 | **−161.8** / 2.827 | −158.7 / 2.968 | −151.2 / 3.129 | −141.3 / 3.305 | −130.9 / 3.494 | −121.3 / 3.694 | −113.2 / 3.901 |
| ²⁴Mg | −156.0 / 2.601 | −170.0 / 2.669 | −180.4 / 2.749 | −186.2 / 2.844 | **−187.1** / 2.952 | −183.1 / 3.075 | −175.2 / 3.211 | −164.7 / 3.360 | −153.3 / 3.519 |
| ²⁸Si | −190.7 / 2.691 | −208.1 / 2.774 | −218.8 / 2.873 | **−222.1** / 2.987 | −218.3 / 3.118 | −208.6 / 3.264 | −195.0 / 3.425 | −179.6 / 3.599 | −164.5 / 3.783 |
| ³²S | −234.4 / 2.748 | −256.4 / 2.839 | −269.3 / 2.946 | **−272.4** / 3.071 | −266.4 / 3.213 | −253.2 / 3.371 | −235.6 / 3.544 | −216.1 / 3.730 | −196.9 / 3.926 |
| ³⁶Ar | −299.3 / 2.845 | −319.6 / 2.963 | **−323.5** / 3.104 | −312.5 / 3.267 | −291.5 / 3.449 | −265.8 / 3.649 | −239.1 / 3.863 | −213.8 / 4.091 | −191.4 / 4.328 |
| ⁴⁰Ca | −292.1 / 2.900 | −323.8 / 3.013 | −339.9 / 3.147 | **−340.6** / 3.301 | −328.4 / 3.474 | −306.8 / 3.666 | −279.7 / 3.874 | −250.9 / 4.096 | −223.4 / 4.329 |
| ⁵²Fe | −425.4 / 3.064 | −477.5 / 3.202 | **−499.8** / 3.366 | −492.8 / 3.555 | −461.6 / 3.767 | −414.2 / 4.001 | −360.0 / 4.252 | −306.9 / 4.517 | −261.1 / 4.793 |
| ⁵⁶Ni | −419.3 / 3.094 | −485.3 / 3.232 | −520.1 / 3.396 | **−524.1** / 3.584 | −502.8 / 3.795 | −464.2 / 4.025 | −416.4 / 4.272 | −366.0 / 4.533 | −317.9 / 4.804 |

The final-grid and qualifier-grid tables, in the same format, are generated from
[`sweep-cake.json`](../../anytime/scale-work/sweep-cake.json). The final grid tracks the converged one to within a
few MeV near the minima for the light cores, and sits 8–17 MeV below it for ⁴⁰Ca–⁵⁶Ni. It is much softer at
large scale: for ²⁰Ne–⁵⁶Ni it reads 19–84 MeV below the converged grid at 1.4×. The O_h(48) qualifier for ¹⁶O
sits about 18 MeV above the final grid, but your rule does not use it there.

## 4. Slope of the radius, and what it does to the printed value

Each slope is a local quadratic fit through the 5 sweep points nearest your pick. The r_E columns are in fm.

| core | pick (fm) | dr_E/dsc, final grid | d ln r_E / d ln sc | r_E at pick, final grid (`UPSTREAM-EXACT`) | r_E at pick, converged | r_E at converged minimum (`OURS`) | shift from moving to the minimum |
|---|---|---|---|---|---|---|---|
| ¹⁶O | 1.60 | 0.458 | 0.29 | 2.558 | 2.558 | 2.550 | −0.008 |
| ²⁰Ne | 1.70 | 0.838 | 0.47 | 3.011 | 3.021 | 2.815 | −0.206 |
| ²⁴Mg | 1.98 | 0.569 | 0.38 | 2.946 | 2.952 | 2.915 | −0.037 |
| ²⁸Si | 2.35 | 0.671 | 0.49 | 3.218 | 3.231 | 2.981 | −0.250 |
| ³²S | 2.05 | 0.631 | 0.41 | 3.120 | 3.126 | 3.047 | −0.079 |
| ³⁶Ar | 2.18 | 0.749 | 0.49 | 3.325 | 3.337 | 3.065 | −0.272 |
| ⁴⁰Ca | 2.32 | 0.691 | 0.48 | 3.366 | 3.380 | 3.229 | −0.151 |
| ⁵²Fe | 2.55 | 0.778 | 0.54 | 3.648 | 3.662 | 3.410 | −0.251 |
| ⁵⁶Ni | 2.68 | 0.779 | 0.56 | 3.734 | 3.739 | 3.513 | −0.226 |

- **d ln r / d ln sc is well below 1.** It grows with N_α, from 0.29 for ¹⁶O to 0.56 for ⁵⁶Ni. The Gaussian
  width, the Brink CM term and the λ-dilated nucleon size do not scale with sc. Their share shrinks as the
  cluster grows.
- **Shifting the grid edge one step** (0.12–0.17 fm, or 0.07 fm for ⁵⁶Ni) moves `rE Mod` by 0.05–0.11 fm for
  the edge picks. On the scale of agreement one would quote for charge radii, that is not small.
- **Development-split context (descriptive only, `OURS`; no fit).** In our data split, ²⁰Ne and ²⁴Mg are
  development rows (`nuclear/anytime/dev.csv`, fold 4). On the converged curve, their development radii fall at
  sc = 1.68 fm (²⁰Ne) and 2.15 fm (²⁴Mg). There E_LOCV4 is 4.6 and 3.4 MeV above that curve's minimum, at
  1.44 and 1.92 fm. At the energy minimum both radii are smaller than the development values. This agrees with
  the audit's finding that minimising the scale shrinks the radii. We used no other core's measured value.

## 5. The anytime radius ladder

**What changes between tiers.** Same configuration, same equations. Only the rotation quadrature changes, using
the radius-only contraction of [`amt_radius.py`](../../anytime/amt_radius.md), which reproduces your
`su4_proj_alphasq` radius to 2 × 10⁻¹⁵ fm.

**Error definition.** Error is |r_E(tier) − r_E(euler(48,48,48))| over the 297 configurations of the calibration
set (`OURS`, numerics only): the nine winners at f = 0.600, 0.625, …, 1.400.

**Timing.** tosh, 1 thread, NumPy, median over configurations, value only. The bar costs 5× the value.

| tier | quadrature | provenance | median t | max t | median err (fm) | p95 err | max err | F4 coverage, 2σ_orient |
|---|---|---|---|---|---|---|---|---|
| T0 | identity (intrinsic) | OURS (unprojected) | 0.30 ms | 4.3 ms | 0.0126 | 0.035 | 0.037 | 0 % |
| T1 | your qualifier | UPSTREAM grid, used here for radius | 1.5 ms | 6.6 ms | 0.0133 | 0.071 | 0.119 | 9 % |
| T2 | your final (6,5,6)/(6,6,6) | UPSTREAM-EXACT at your pick | 11 ms | 60 ms | 0.0086 | 0.033 | 0.042 | 60 % |
| T3 | euler(16,16,16) | UPSTREAM-CONVERGED | 0.23 s | 0.96 s | 1.4 × 10⁻⁴ | 0.0025 | 0.0030 | 56 % |
| T4 | euler(32,32,32) | UPSTREAM-CONVERGED | 1.9 s | 6.7 s | 1.0 × 10⁻⁸ | 5.8 × 10⁻⁴ | 0.0017 | 75 % |
| REF | euler(48,48,48) | UPSTREAM-CONVERGED | 6.4 s | 21 s | — | — | — | — |

**Per core.**
- ¹⁶O converges fastest. T2 is within 5 × 10⁻⁴ fm and T4 within 5 × 10⁻¹⁴ fm.
- ⁵²Fe and ⁵⁶Ni converge slowest. T4 is within 6 × 10⁻⁴ and 1.7 × 10⁻³ fm. The reference itself differs between
  two orientations by up to 1.3 × 10⁻⁴ fm for ⁵⁶Ni, so ⁵⁶Ni's T4 error is only good to about that level.

**What we take from it.**
- **Projection matters for the radius at the 0.01–0.04 fm level.** It is not negligible: the proposal's
  falsifier "T0 within 10⁻³ fm of T3" is not met.
- **Your final grid is not reliably better than no projection, for the radius.** T0 is closer to the reference
  than T2 in 128 of 297 configurations. For ⁵²Fe the median errors are 0.006 (T0) against 0.016 (T2).
- **For the radius, the projection grid matters less than the scale choice** (§4): at most 0.042 fm, against shifts of up to 0.27 fm.

**F4, as proposed, fails at every tier.**
- **The bar.** The spread of r_E over identity plus K = 4 random global orientations, as 2σ.
- **T0.** Its spread is zero by construction: the r² of one Slater determinant is rotation-invariant.
- **T1–T4.** The spread underestimates the error. A 95 % cover would need about 13σ at T1 and 2.4–2.6σ at
  T2–T4, not 2σ.
- **Verdict.** We withdraw the orientation spread as a stand-alone error bar.

**F5.**
- Deadlines (1 ms / 10 ms / 100 ms / 1 s / 10 s for T0–T4) hold for T1–T4 in 100 % of configurations, and for
  T0 in 91 %. The T0 misses are timer and load noise on a shared host, up to 4.3 ms.
- The orientation σ is non-increasing from T1 to T4 in only 53 % of configurations.
- So F5 fails as written.

**A combined bar** (chosen after seeing this data, so it is not evidence yet):
bar(T_k) = 2σ_orient(T_k) + |r(T_k) − r(T_{k−1})|. It uses only what the solver already has at tier k. On this
calibration set it covers 100 % (T2), 100 % (T3) and 99.7 % (T4). We preregistered a test on 144 fresh
configurations before running it ([prereg](m05-scale-sensitivity-prereg.md)).

**Fresh-set result: pass.** 144 new configurations (f = 0.6125, 0.6625, …, 1.3625), with new orientation seeds.
tosh, 3 workers, 1377 s ([`ladder-fresh-tosh.json`](../../anytime/scale-work/ladder-fresh-tosh.json)).

| tier | covered by 2σ_orient + \|ΔT\| | 2σ_orient alone | max err (fm) |
|---|---|---|---|
| T2 | **143 / 144 (99.3 %)** | 62 % | 0.040 |
| T3 | **144 / 144** | 63 % | 0.0030 |
| T4 | **144 / 144** | 71 % | 0.0016 |

The one T2 miss is ²⁴Mg at f = 1.2625: error 0.0168 fm against a bar of 0.0162 fm. The orientation spread alone
fails again, as on the first set. So the ladder is:

- T0 and T1: values with a calibrated envelope only (≤ 0.037 fm and ≤ 0.12 fm on this set).
- T2–T4: values with the combined bar.

The bar is tested only for these nine architectures over 0.6–1.4× of your grids.

**Speed comparison.** The C kernel from `m05core` computes energy and radius together. With symmetry
deduplication it took 1.45 s for ⁴⁰Ca on (32,32,32), on cake under load. The NumPy radius-only T4 took 2.7 s
on tosh. So for large grids the compiled full kernel is already the faster way to get the radius, and the
radius-only shortcut pays off only on the small, low-latency tiers.

*Later the same night:* the compiled radius-only column `rproj` was built and changes that conclusion. It beats
both at every tier, including (32,32,32) ([timings](m05-rproj.md)). The tier timings in the table above are
still the NumPy ones.

## 6. Questions for you (no pressure; these are where our reading could be wrong)

1. Were the three-point grids meant to bracket the energy minimum, or to sample a range set by other reasoning
   (for example, a target size)? In seven of nine cores the pick sits on an edge. Should we read the printed
   radius there as an input?
2. ²⁸Si's scale is chosen on (3,3,3), and that curve has no minimum below 1.4× of the grid centre. The final
   and converged grids put the minimum below your grid. Is the qualifier meant to decide the scale, or only the
   architecture?
3. At the energy minimum the radii come out 0.04–0.27 fm smaller than at the picks. Does the model expect that,
   with something like a missing surface or Coulomb term to come later? Or does it point at a
   scale-dependent ingredient that isn't in Stage 2A yet?

## Rule notes

- We used no measured energy or radius except the two development rows named in §4.
- While locating those rows, a `head` command displayed the first two rows of `dev.csv`, which are fold −1
  (closed). We did not use or record them; we note the slip here.
- The grid tuples were copied without the E_exp / r_exp fields that share their source line.


## Addendum, 2026-12-08: the same tables at upstream `22b2b43`

Everything above is at `03af72a` and stays as written. On 2026-12-08 Binyamin pushed `22b2b43`
([impact note](upstream-22b2b43-impact.md)). Its Stage 2A changes one thing that matters here: the tangential shell
projector P_tan becomes a unit step, which makes every core less bound (+1.6 MeV for ¹⁶O up to +32.4 MeV for ⁵⁶Ni at
the printed picks). The scale grids, the pick rule, the winners and the radius are unchanged. The radius function
does not read P_tan: at every scale the two sweeps share, r² agrees **exactly** (difference 0.0 on the final grid,
and on euler(32) for ¹⁶O–⁴⁰Ca). So all r_E values below come from the `03af72a` sweep.

Source: [`scale22-cake.json`](upstream-22b2b43-work/scale22-cake.json) from
[`scale22.py`](upstream-22b2b43-work/scale22.py). cake, 1 thread, 892 s, 90 MB. Same 41 sweep scales plus his
three points, on his final grid and euler(32,32,32). Provenance: `UPSTREAM-EXACT` at the picks (the final-grid
values reproduce his 22b2b43 printout), `OURS` elsewhere. **Not swept:** the qualifier grids. **Caveat:** ⁵²Fe and
⁵⁶Ni use euler(32) here but euler(40) above; the [audit](m05-final-audit.md) puts N = 32 within a few tenths of an
MeV for them.

### What changes in the reading

- **Still true:** each curve has exactly one interior minimum on both grids. The same seven picks sit on a grid
  edge, and the printed r_E is unchanged.
- **Every minimum moved outward,** by 0.02–0.12 fm. The unit P_tan stiffens compact configurations most.
- **More minima now fall inside his grid.** ²⁸Si's final-grid and converged minima (2.14, 2.01) are inside
  2.00–2.35, and ³²S's final-grid minimum (2.08) is just inside 2.05–2.35. The ²⁸Si pick is still 2.35, set by its (3,3,3)
  qualifier.
- **Smaller radius shifts:** moving from the pick to the converged minimum now changes r_E by 0.00 to −0.24 fm
  (was −0.01 to −0.27).
- **Grid gap at the picks:** his final grid still sits below euler(32) at the same scale. The gap is 0.0 MeV for ¹⁶O,
  6.4 for ²⁰Ne and 21.2 for ⁴⁰Ca. So his new paper's ²⁰Ne +0.04 % and ⁴⁰Ca −0.8 % against his E_exp column are grid
  effects. At the converged minimum they are −158.7 and −320.3 MeV.

### §2 at 22b2b43: edge or interior (energies are E_LOCV4 in MeV, scales in fm)

| core | pick (unchanged) | final-grid E at his 3 points | final-grid min 03af72a → 22b2b43 | converged min 03af72a → 22b2b43 | converged E at min |
|---|---|---|---|---|---|
| ¹⁶O | 1.60 interior | -129.90 / -130.79 / -129.84 | 1.58 → 1.60 | 1.58 → 1.60 | -130.8 |
| ²⁰Ne | 1.70 lower edge | -160.72 / -158.28 / -154.78 | 1.52 → 1.55 | 1.44 → 1.47 | -158.7 |
| ²⁴Mg | 1.98 interior | -184.12 / -186.22 / -186.29 | 2.01 → 2.07 | 1.91 → 1.96 | -181.9 |
| ²⁸Si | 2.35 upper edge | -219.07 / -220.26 / -218.12 | 2.08 → 2.14 | 1.95 → 2.01 | -213.2 |
| ³²S | 2.05 lower edge | -266.86 / -266.09 / -261.72 | 2.00 → 2.08 | 1.92 → 1.98 | -259.7 |
| ³⁶Ar | 2.18 lower edge | -309.01 / -303.74 / -295.42 | 1.91 → 2.00 | 1.79 → 1.85 | -305.7 |
| ⁴⁰Ca | 2.32 lower edge | -339.35 / -337.48 / -332.19 | 2.20 → 2.30 | 2.09 → 2.18 | -320.3 |
| ⁵²Fe | 2.55 lower edge | -486.34 / -477.65 / -464.03 | 2.31 → 2.39 | 2.21 → 2.28 | -471.7 |
| ⁵⁶Ni | 2.68 lower edge | -488.76 / -484.97 / -477.50 | 2.41 → 2.53 | 2.37 → 2.48 | -482.8 |

### §3 at 22b2b43: converged E_LOCV4 / r_E against scale (bold: lowest of the nine columns)

| core | 0.6× | 0.7× | 0.8× | 0.9× | 1.0× | 1.1× | 1.2× | 1.3× | 1.4× |
|---|---|---|---|---|---|---|---|---|---|
| ¹⁶O | -117.4 / 2.338 | -122.6 / 2.380 | -126.9 / 2.431 | -129.8 / 2.490 | **-130.8** / 2.558 | -129.7 / 2.636 | -126.6 / 2.724 | -121.9 / 2.820 | -116.1 / 2.925 |
| ²⁰Ne | -146.9 / 2.603 | -155.5 / 2.705 | **-158.7** / 2.827 | -156.3 / 2.968 | -149.4 / 3.129 | -140.1 / 3.305 | -130.1 / 3.494 | -120.8 / 3.694 | -112.8 / 3.901 |
| ²⁴Mg | -144.9 / 2.601 | -160.8 / 2.669 | -172.7 / 2.749 | -179.9 / 2.844 | **-181.9** / 2.952 | -179.0 / 3.075 | -172.1 / 3.211 | -162.4 / 3.360 | -151.6 / 3.519 |
| ²⁸Si | -175.5 / 2.691 | -195.2 / 2.774 | -207.9 / 2.873 | **-213.0** / 2.987 | -211.0 / 3.118 | -203.0 / 3.264 | -190.8 / 3.425 | -176.7 / 3.599 | -162.4 / 3.783 |
| ³²S | -212.8 / 2.748 | -238.1 / 2.839 | -253.9 / 2.946 | **-259.7** / 3.071 | -256.2 / 3.213 | -245.4 / 3.371 | -229.8 / 3.544 | -211.9 / 3.730 | -194.0 / 3.926 |
| ³⁶Ar | -273.5 / 2.845 | -298.0 / 2.963 | **-305.7** / 3.104 | -298.4 / 3.267 | -280.8 / 3.449 | -258.1 / 3.649 | -233.8 / 3.863 | -210.3 / 4.091 | -189.1 / 4.328 |
| ⁴⁰Ca | -255.5 / 2.900 | -293.2 / 3.013 | -314.5 / 3.147 | **-320.3** / 3.301 | -312.7 / 3.474 | -295.2 / 3.666 | -271.5 / 3.874 | -245.3 / 4.096 | -219.7 / 4.329 |
| ⁵²Fe | -377.6 / 3.064 | -438.0 / 3.202 | -468.1 / 3.366 | **-468.4** / 3.555 | -443.7 / 3.767 | -401.6 / 4.001 | -351.3 / 4.252 | -300.9 / 4.517 | -256.6 / 4.793 |
| ⁵⁶Ni | -336.2 / 3.094 | -418.7 / 3.232 | -467.1 / 3.396 | **-482.8** / 3.584 | -471.3 / 3.795 | -440.4 / 4.025 | -398.5 / 4.272 | -352.4 / 4.533 | -307.6 / 4.804 |

### §4 at 22b2b43: radius at the minimum

| core | pick (fm) | r_E at pick, converged | converged min, 22b2b43 (fm) | r_E there | shift pick → minimum, 03af72a → 22b2b43 |
|---|---|---|---|---|---|
| ¹⁶O | 1.60 | 2.558 | 1.599 | 2.558 | -0.008 → -0.000 |
| ²⁰Ne | 1.70 | 3.021 | 1.466 | 2.834 | -0.206 → -0.187 |
| ²⁴Mg | 1.98 | 2.952 | 1.961 | 2.941 | -0.037 → -0.011 |
| ²⁸Si | 2.35 | 3.231 | 2.006 | 3.012 | -0.250 → -0.219 |
| ³²S | 2.05 | 3.126 | 1.985 | 3.085 | -0.079 → -0.041 |
| ³⁶Ar | 2.18 | 3.337 | 1.851 | 3.100 | -0.272 → -0.237 |
| ⁴⁰Ca | 2.32 | 3.380 | 2.180 | 3.284 | -0.151 → -0.096 |
| ⁵²Fe | 2.55 | 3.662 | 2.280 | 3.459 | -0.251 → -0.203 |
| ⁵⁶Ni | 2.68 | 3.739 | 2.485 | 3.591 | -0.226 → -0.148 |
