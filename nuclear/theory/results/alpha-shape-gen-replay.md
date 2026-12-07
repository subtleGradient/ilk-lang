# Free α-centre search: exposed-core replay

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

## For Binyamin

The scale-collapse fix survives this ¹⁶O replay. Releasing all four α centres
finds a shallow distortion worth 0.157 MeV relative to the optimized regular
tetrahedron; it is small compared with the model's mass residual. The linked
coordinates allow a direct single-point check without rerunning the search.
