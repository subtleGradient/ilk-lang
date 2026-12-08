# Free α-centre search: exposed-core replay

The [frozen global-search rule](alpha-shape-gen-search-rule.md) supersedes the
initial eight-start pooling criterion below. A checked local energy alone is
an upper bound. Verification under this rule is separate from the historical
local-grid runs.

| α count | Completed starts | Search host | Sum of search wall time | Mean per start | Frozen-rule status |
|---:|---:|---|---:|---:|---|
| 4 | 8 | cake Python (1), tosh C (7) | 382.0 s | 283.1 s Python; 14.1 s C | [restart-confirmed](alpha-shape-gen-checkpoint-initial.json), 8/8; no second basin observed |
| 5 | 8 | cake C | 538.6 s | 67.3 s | [restart-confirmed](alpha-shape-gen-checkpoint-initial.json), 8/8; no second basin observed |
| 6 | 8 | tosh C | 4,948.3 s | 618.5 s | [restart-confirmed](alpha-shape-gen-magnesium-confirmation.json), 8/8; no second basin observed |
| 7 | 8 | cake C | 5,888.8 s | 736.1 s | [best observed once](alpha-shape-gen-checkpoint-initial.json); 4.24834 MeV to next basin; extend |
| 8 | 1 | tosh C | 5,998.5 s | 5,998.5 s | [exploratory seed zero only](alpha-shape-gen-sulfur-start0.jsonl) |
| 9 | 4 | cake C | 20,538.6 s | 5,134.6 s | [seeds 1–3](alpha-shape-gen-argon-seeds1-3.jsonl) give a lower basin than [seed zero](alpha-shape-gen-argon-start0.jsonl); below the eight-start checkpoint |

Times are elapsed per sequential search worker (C with two threads). The
qualification runs and independent controls are itemized separately below.
The first post-freeze endpoint checks for α counts 4, 5 and 7 took another
29.3 s on cake (133.4 MiB); every endpoint passed the tighter integration test.

³²S seed zero reached −285.35822 MeV on orders 28/40, 12.85553 MeV below the
audit mesh. Peak RSS was 129.7 MiB. This **single** trial supplies only an
upper bound and an exposed comparison for v2; it does not establish a basin
hit rate, a second-basin gap, or a validated model result.

³⁶Ar seed zero was above the tournament winner: −316.29877 MeV, or
+7.67673 MeV against the audit's scale-minimized mesh. It passed the local
grid test at orders 28/40. Each of three independently displaced starts
instead reached about −336.861 MeV. The best (start 3, orders 28/40) is
−336.86193 MeV, **20.56316 MeV below seed zero** and 12.88643 MeV below the
audit mesh. These starts took 19,265.5 s / 97.4 MiB. With four total starts
there is no frozen checkpoint; −336.86193 is an exploratory upper bound
and a benchmark for v2, not a validated mass.

**¹⁶O: a free shape lies below the best regular tetrahedron.** On M05 at `03af72a`,
one compact lattice start gives \(E_\mathrm{LOCV4}=-132.600564\) MeV and
\(r_\mathrm{ch}=2.560972\) fm at Euler order 28. The continuously scale-minimized
regular tetrahedron gives −132.443971 MeV on the same grid, at 1.58136 fm.
The difference, **−0.156593 MeV**, survives both a change of grid and a rigid
rotation. This establishes a lower configuration; it does not establish a global minimum.
The [final audit](m05-final-audit.md) found stationarity against a single axial
stretch. That test did not probe this deformation.

## How the generator works

The [driver](../machines/alpha_shape_gen.py) uses the [audit kernel
driver](../machines/m05final_tournament.py) and its [hash-checked
loader](../machines/m05final_common.py). The only scored objective is the author's
projected \(E_\mathrm{LOCV4}\); \(r_\mathrm{ch}\) is his `rE` at the same points.
The packet width stays at 1.43 fm. No measured mass, radius, named polyhedron or
per-nucleus scale goes into the search.

- Take the nearest \(n\) FCC sites to an offset. The nearest-neighbour distance
  starts at twice the packet width. Restart zero uses the tetrahedral void;
  other starts use a reproducible random offset, scale and independent
  displacement for every centre. The integer \(n\) sets the **actual** point
  count, including at counts absent from the tournament.
- BFGS varies all \(3(n-1)\) Cartesian coordinates in an orthonormal,
  centre-of-mass-free basis. Scale is included. No distance, point group, or
  shape is held fixed. The finite-difference step is 0.001 fm; the infinity-norm
  gradient tolerance is 0.05 MeV/fm.
- Reoptimize on increasing `euler_grid_o3(N,N,N)` orders. Require two successful
  fits agreeing to 0.1 MeV and 0.001 fm, then a finer single-point evaluation
  agreeing within the same tolerances. An initial shape or coarse-grid fit is
  never reported as an accepted minimum.
- Only the [comparison script](../machines/alpha_shape_gen_replay.py) reads the
  author's exposed shapes. Its scale-free shape comparison requires one
  permutation that matches *every* pair distance to 2% of the RMS separation.

## ¹⁶O replay, restart zero

| Euler order | Free E (MeV) | Charge radius (fm) | Fit evaluations |
|---:|---:|---:|---:|
| 6 | −132.963172 | 2.572896 | 250 |
| 10 | −132.613840 | 2.562531 | 120 |
| 14 | −132.600797 | 2.560971 | 30 |
| 20 | −132.600564 | 2.560972 | 10 |
| 28 | −132.600564 | 2.560972 | single-point check |

Three edges are 2.241–2.248 fm and three 2.946–2.960 fm, consistent with a
triangular base and a displaced apex; the shape does not match the regular
tetrahedron. Rotating the whole shape about a generic axis and reversing the
point order changes the order-28 result by less than \(3\times10^{-12}\) MeV.
The energy on the printed tetrahedron's 0.05-fm scale mesh is −132.42964 MeV;
continuous scale minimization alone gains only 0.01433 MeV.

[Free fit and coordinates](alpha-shape-gen-oxygen.jsonl), cake, one worker,
283.1 s wall / 179.9 MiB peak RSS. [Independent scale and orientation
controls](alpha-shape-gen-oxygen-control.json), cake, 21.7 s / 153.0 MiB.
Both runs used upstream Python unchanged.

The [seven displaced restarts](alpha-shape-gen-oxygen-restarts.jsonl) also
converged, in 98.9 s on tosh (97.9 MiB). Together **8/8** converge to
−132.6008 to −132.6002 MeV with radii 2.5608–2.5613 fm. None matches the
regular tetrahedron. The spread of 0.0006 MeV is much smaller than the
0.157 MeV gained by releasing the shape.

## ²⁰Ne replay

[All eight starts](alpha-shape-gen-neon-restarts.jsonl) reached checked
energies in [−165.76218, −165.76185] MeV. The lowest (restart 6, fit order
20, checked at 28) gives \(r_\mathrm{ch}=2.87657\) fm. It is **3.94751 MeV
below** the best entry of the audit's scale mesh, the stretched pin at
−161.81467 MeV. No free result matches that pin under relabelling and scale.
This comparison is against the published audit mesh; the continuous-scale
control above applies to ¹⁶O only. Cake, two C threads, 538.6 s / 102.9 MiB.

## ²⁴Mg replay

[All eight starts](alpha-shape-gen-magnesium-restarts.jsonl) give checked
energies between −200.64609 and −200.64524 MeV. The lowest (restart 5,
fit order 20, checked at 28) has \(r_\mathrm{ch}=2.98138\) fm. It is
**13.33521 MeV below** the audit mesh winner, the bitetrahedron
(−187.31087 MeV). No accepted shape matches that geometry. Two restarts
needed order 28 fits followed by order 40 checks; both reached the same
energy within 0.001 MeV. Tosh, two C threads, 4,948.3 s / 130.5 MiB.

## ²⁸Si replay

[All eight starts](alpha-shape-gen-silicon-restarts.jsonl) fall below the
audit's capped octahedron (−228.80505 MeV), but **only one finds the lowest
energy**. Restart 7, fit order 28 and checked at 40, gives −245.42218 MeV and
\(r_\mathrm{ch}=3.07160\) fm, **16.61713 MeV below** the audit winner.
Its shortest α–α separation is 2.358 fm. Five starts agree near −241.174 MeV;
the other two give −240.985 and −240.939 MeV. All eight passed the numerical
convergence checks. The 4.248 MeV gap between the two lowest groups is
therefore a restart dependence, not the estimated Euler-grid error. Under the
current pooling rule the best result lacks independent confirmation and would
not qualify for scoring. Cake, two C threads, 5,888.8 s / 134.2 MiB.

## Cost on the nine exposed cores

[Python timing fixture](alpha-shape-gen-pilot.jsonl): at Euler order 6, one
lattice cut and one randomly displaced cut per exposed core, tosh, 532.9 s /
849.1 MiB. These 18 initial energies are **not** minimized energies.
[Native rotation counts](alpha-shape-gen-workboard.jsonl): cake, 12.7 s /
1561.3 MiB. The counts are read immediately before the upstream Hamiltonian
loop; no representative was sampled or dropped.

The compiled [`m05core`](../../../proto/m05core.ilk/m05core.py) at `219889c` was
checked *before* using it for optimization. Compared with the 18 starts plus
the four ¹⁶O free-shape fits (Euler orders 6, 10, 14, 20), the representative
counts matched exactly in all 22 cases. Worst relative differences over norm,
both energy columns and radius: \(8.39\times10^{-11}\) on
[tosh](alpha-shape-gen-fast-tosh.json), \(7.54\times10^{-10}\) on
[cake](alpha-shape-gen-fast-cake.json). Receipts record the library and binding
hashes. Both used two native threads; cake used GCC 16.2 because this revision
did not compile with Apple Clang.

| Core | Displaced start: representatives at order 28 | Order 6, Python tosh (s) | Order 6, C cake (s) |
|---|---:|---:|---:|
| ¹⁶O | 20,658 | 0.752 | 0.012 |
| ²⁰Ne | 20,528 | 1.141 | 0.025 |
| ²⁴Mg | 19,728 | 4.014 | 0.041 |
| ²⁸Si | 15,177 | 6.172 | 0.061 |
| ³²S | 11,317 | 10.586 | 0.082 |
| ³⁶Ar | 9,825 | 23.375 | 0.176 |
| ⁴⁰Ca | 18,886 | 64.799 | 0.385 |
| ⁵²Fe | 1,389 | 76.926 | 0.368 |
| ⁵⁶Ni | 1,809 | 179.512 | 0.767 |

For the displaced ⁵⁶Ni start the [native board](alpha-shape-gen-nickel-work.jsonl)
has 8,456 representatives at order 48, versus just 70 at order 6. At the
measured order-6 rate that implies about **93 seconds per energy and one hour
per 39-component forward-difference gradient** on two cake threads. This is
an extrapolation at one geometry, not a measured search time.

## For Binyamin

The scale-collapse fix survives this ¹⁶O replay. Releasing all four α centres
finds a shallow distortion worth 0.157 MeV relative to the optimized regular
tetrahedron; it is small compared with the model's mass residual. The linked
coordinates allow a direct single-point check without rerunning the search.
