# Nuclear geometry atlas

Open [index.html](index.html) directly in a WebGL-capable browser. It runs offline
from `file://`. Pick a nucleus and configuration, drag to orbit, and scroll or
pinch to zoom. **Centerlines** distinguishes the sampled curves from their
drawn walls. The **⁸Be → Two-alpha scission scan** configuration has a
separation slider and playback; **¹²C → Hoyle generator coordinates** has a
six-stage slider.

Quick views: [proton](renders/p.png) · [⁴He](renders/4He.png) ·
[¹²C](renders/12C-0.png) · [¹⁶O](renders/16O-axis-parallel.png) ·
[pion](renders/pion.png) · [electron ring sketch](renders/electron.png).

## Which geometry is this?

The source is B. T. Bair-Mosheh's continuum-mechanics model at upstream pin
`d2bda8d83b861568d0b79c8ab5d3c7d25769c766`. These pictures depict the model's
reference cavities, legacy static candidates, or generator coordinates. They
are not experimental images, charge-density surfaces, or solutions of the full
free-boundary problem (NG L634–657).

**The version distinction matters.** The V3.4 text assigns a cubic reference
pitch to both species in a compressed nuclear pocket (NG L740; M00 L48 and M03
L138–159 use a universal cubic filament). The older V3.3 static codes M01 and
M02 use a shallower proton, the earlier Part I coupling set, and a coarse
steric grid. The atlas shows the newer **in-medium proton reference** and
preserves the earlier codes' actual poses and pitches for cards tagged
**Legacy static arrangement**. Substituting a cubic proton into those poses
would change the contact problem. See the shared [assumptions A1–A7](../../theory/assumptions.md#a1).

There is no general mapping from `(Z,N)` to a unique pose or knot type.
The reference components in these static nuclei are `Z` proton trefoils and
`N` neutron trefoils, with the same handedness. Whole-nucleus linking is not
inferred. For some larger cases the text specifies which blocks are present
but gives no 3D arrangement; those cards list the blocks without inventing
coordinates.

### Source key

| Key | Pinned file |
|---|---|
| NG | [Nuclear Geometry.tex](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex) |
| CS | [Cheat Sheet – Condensed.tex](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex) |
| M00 | [trefoil_00_build_step12_bank.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_00_build_step12_bank.py) |
| M01 | [trefoil_01_part1_hadron_and_static_suite.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_01_part1_hadron_and_static_suite.py) |
| M02 | [trefoil_02_static_cuts_and_scission_paths.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_02_static_cuts_and_scission_paths.py) |
| M03 | [trefoil_03_part2_fewbody_quantum_a1_to_a5.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py) |
| M04 | [trefoil_04_part2_quantum_gcm_z3_to_z7.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py) |

The [asymmetric-metric-tensor paper](../../../repos/asymmetric-tensor/papers/asymmetric-metric-tensor.pdf)
is theoretical background; this export uses the nuclear monograph and
companion scripts for its numeric geometry.

### Shape ledger

**Reference curves.** The right-handed local frame in the export is
`(u₀, v₀, d̂₁₁₁)`, with the third axis along the original `[111]` cube
diagonal. Each nucleon centerline is
`(ρ sin 2φ, −ρ cos 2φ, b sin 3φ)`, `ρ = 3/5 + (2/5) cos 3φ`,
with `0 ≤ φ < 2π`. Scale the curve by `L / ∫|dr/dφ|dφ`.

| Shape | Stated and computed | Guessed / display choices |
|---|---|---|
| Free proton, free neutron | NG §1, `master_trefoil` and `first_deriv`, L175–196 and L223–235, give `b=√2/6` for p and `√2/3` for n. NG §2, `steric_ratio` and `relaxed_proton_scales`, L291–316, set `r_t=ℏc/(√3 M)`, `L_n=r_t,n/0.014954337`, `L_p=(M_n/M_p)L_n`. M01 L185–276 implements the same construction and finds the contact ratio by minimization. | Circular sweep at the stated radius, no exterior medium or deformed wall. |
| In-medium proton reference | NG L739–744 and M03 `build_inmedium_trefoil`, L138–159: `b=√2/3` and the proton length scale. Rendered alone to expose the pitch change. | Same circular sweep; no particular nuclear embedding. |
| Pion | NG §3 `two_lobe_meson`, L382–391, and M01 L370–378: `(sin t, ½ sin 2t, ¼ cos 3t)`, with the monograph's length `2L_n/3 ≈ 5.4056 fm`. This is a two-lobe **unknot**, `0₁`; “figure-eight” describes its appearance. | Circular stroke radius `0.025 fm`; no wall thickness is fixed by the centerline equation. |
| Electron (lepton reference) | CS L2894–2905 names a one-lobe torus; L1828 and L4403 give the reduced Compton scale `ℏc/M_e ≈ 386.16 fm`. | Assign that scale to the major radius of a circular torus and use a circular minor radius of `0.15` times the major radius. This is a topology sketch; the axis and minor/major ratio are drawing choices. |

**Legacy static poses.** M02 builds its seed p/n filaments at L32–50,
L118–139 and seeds at L142–248. The assemblies use rigid block rotations and
center translations (`inst`, `eval_assembly`, `run_opt`, L250–351).
M01 builds seeds at L1674–1747 and uses the analogous steric relaxation at
L1784–1877. The source line for each tournament variant is in the caption and
in the JSON. Source function names and the rows that select their seeds:

| Nucleus | What NG states | Parametrization used for the export |
|---|---|---|
| ²H | Triplet pn pair, quantum S–D halo, NG L983–990. | M02 `opt_dimer(True, False, True)`, L184–200; coaxial p/n, optimized separation and relative twist. |
| ³H, ³He | Triton and helion blocks, NG L998–1007. | M02 `sp_a3`, L204–219; polar pair and equatorial third trefoil. |
| ⁴He | Orthogonal ridges with antiparallel spin axes, NG `prop:c2v_disphenoid`, L842–855. | M02 `sp_4he`, L221–238; ridge lengths, vertical gap and neutron phase from the optimizer. |
| ⁶Li | α plus a transverse quasideuteron bridge, NG L990–993, L1198. | M02 `li6_alpha_d` through `li6_3d_axial_s3`, L361–389, rows L457–466; α+d, two trimers, and three versions of a three-dimer ring. The “vortex ring” variant is three constituent dimers, not a single toroidal cavity. |
| ⁷Li / ⁷Be | α + triton / helion, NG L1199. | M02 `a7_alpha_trimer`, `a7_tet_wheel`, `li7_open_chain`, L390–410; rows L467–476. |
| ⁸Be | Two-α resonance, NG L1204. | M01 L1878–1896 relaxes the relative orientation and separation of two α blocks. The M02 scan is a second, fixed-orientation calculation (see below). |
| ⁹Be | Two α blocks plus a neutron; a V-hinge in NG L1205. | M01 `build_9be_free`, L1898–1914; M02 L510–546 and L654–663 test waist bridge, triangle, trimer ring, wheel and open chain. |
| ¹⁰B | Two α blocks plus a quasideuteron, NG L1205. | M02 L548–582, L664–675 include the bridge, trimer triangles, and five-dimer bipyramids. |
| ¹¹Li | C₃ triton triangle plus an axial neutron pair and halo, NG L1374–1380. | M02 `li11_3t_polar_2n` and `li11_3t_outer_2n`, L412–428; rows L477–480. The halo tail is not drawn. |
| ¹²C | Three α ground-state assembly, NG L1210–1225. | M02 `c12_closed_3a` and `c12_6d_hex`, L430–450, rows L481–488; closed ring and comparison six-dimer ring. M01 `build_12c_ring`, L1916–1923, independently relaxes a C₃ ring. |
| ¹²C Hoyle, static hinge | NG L1227 describes a dilute three-α Jacobi resonance. | M02 `c12_hoyle_hinge`, L436–442, row L486–487, computes a single static bent-arm candidate; not a density for Hoyle. |
| ¹²C Hoyle, six basis stages | Same resonance; NG L1160 and L1227 distinguish the Jacobi treatment. | M04 L1270–1290 specifies exactly six GCM input coordinates (`d=2.45,3.85,5.40 fm`; `R=3.40,5.10 fm`), each with centers `(±d/2,−R/3,0)` and `(0,2R/3,0)`. M04 L3144–3204 solves a later coupled-K problem. Marker size `0.12 fm` is for visibility; no rigid α pose, probabilities or contours are inferred. |
| ¹⁴C, ¹⁴N | 3α with additional neutron pair or deuteron, NG L1228. | M02 L584–642, L676–687, the polar/equatorial and ring variants for C, and trans/cis/wheel candidates for N. These aren't the coupled NG eigenstates. |
| ¹⁶O | Four α sealed core, NG L1350–1351. | M01 `solve_16o_v4_orbit`, L1916–1958: tetrahedral rays `(±1,±1,±1)/√8` with an even number of minus signs, acted on by the stated V₄ half-turn rotations. Axis-parallel, protons-inward and neutrons-inward are distinct fits. |

For **all static poses**, the geometry guesses/choices are: show phase
`τ=0` of the script's common phase grid, use circular sweeps rather than
deformed walls, and omit the exterior field. The tube rings use 240 lengthwise
samples and 20 radial sides. The colors are species labels, and the camera
and lighting are illustrational. The camera fits each shape independently;
compare sizes using the ruler. The optimization uses sparse centerline
samples (M02: 18 per filament and three phases; M01 assemblies: 36 samples).
At finer display resolution some nominally “steric-clear” candidates show
real drawing overlaps: for the M02 ⁴He pose, the closest sampled
inter-filament centerline distance minus the sum of radii is about
`−0.078 fm` at `τ=0`. The atlas does not shrink the tubes or move the poses
to hide discrepancies.

**Scission:** M02 §13 Path 3 L808–854 gives two rigid α blocks at
`r_i(Rₐₐ) = local_i + Rₐₐ u_i` with opposite axial rays `u=±z/2` and one
block rotated by `π/2` around z. The scan already assumes the neutron from
⁹Be has been removed. The script finds the zero of the static interaction
by Brent's method. Playback speed, start (`r_e`) and end (the source root
bracket's upper bound `4.8 fm`) are display choices, not a clock or a
separation law. M02 Path 1 samples seven energy/angle points and Path 2
compares separately optimized structures; neither supplies a time
trajectory. Neither is animated here.

**Larger and composition-only cards:** NG L1382–1385 specifies a central α
and 12 kissing neighbors for ⁵²Fe. The equal-sphere **cuboctahedron** is a
guessed instance of that arrangement, with centers at unit distance from the
middle and radius ½ in normalized units, no inferred physical size. ⁵He
(NG table `unified_a2_a5_ledger`, L870–899; M03 L1079–1243), ⁶He (NG L1203,
L1404), ¹³C (L1228), ²⁸Si/⁴⁰Ca/⁴⁸Ca/⁵⁶Ni/²⁰⁸Pb (L1351), and ⁵⁶Fe
(`iron56_two_body_path`, L1382–1388) have inventory-only cards. Other
particle/hole analogies across the chart in NG L1402–1412 don't supply
new 3D coordinates.

## Export and reproduction

Python 3 with NumPy is sufficient for the generator. From the worktree root:

```sh
python3 nuclear/cards/viz/generate.py --list
python3 nuclear/cards/viz/generate.py --nuclide 8 8 > oxygen.json
python3 nuclear/cards/viz/generate.py --id 8Be-scission > scission.json
python3 nuclear/cards/viz/generate.py --catalog
```

The JSON schema contains named prototypes (`points`, unit `tangents`, sweep
radius, designed arc length and coordinate scaling factor), and per-card pose
matrices and centers. Points are sampled once around the closed curve; the
closing segment goes back to the first point. Apply the row-major pose matrix
as `global = rotation @ point + center`. `scan.rays` are ordered like
`poses`; apply the separation along each ray to the local center. The
`stages`, `centers`, and `inventory` cards carry only the data those views need.
`--nuclide` returns all supported variants. `--catalog` generates
[catalog.js](catalog.js) as a local script so the browser does not need `fetch`.

[static_01.json](static_01.json) and [static_02.json](static_02.json) are fitted
pose captures, made by [extract_static.py](extract_static.py) with NumPy and
SciPy. The extractor runs the pinned upstream solvers and captures their final
frame arguments and centers; it does not patch their model constants. Use
`OPENBLAS_NUM_THREADS=1 python3 nuclear/cards/viz/extract_static.py 01` and
repeat with `02` to refresh the captures, then run `--catalog`.

### Numeric cross-check

Compared values back against M01's printed sections 1, 3 and 9A and M02's
seed metadata and printed section 13 (rounded in the companion output).
Distances in the export column are computed from the emitted coordinates
including the scission row, which checks the emitted pose rule at the solver's
turnover.

| Quantity | Upstream | Export (fm) |
|---|---:|---:|
| Proton outer **centerline** radius, M01 §1 | `0.8130` | `0.81302809` |
| Neutron outer **centerline** radius, M01 §1 | `0.7059` | `0.70586524` |
| Proton / neutron tube radius, M01 §3 | `0.12142 / 0.12125` | `0.12142191 / 0.12125477` |
| ²H static center separation, M02 `seed_blocks.d_deut_fm` | `0.748234250793` | `0.748234250793`, centers at `z≈±0.374117125397` |
| ¹⁶O axis-parallel, all six α-center pair distances, M01 §9A | `2.44` | `2.4401696199` each |
| ⁸Be scan, α-center separation at the static interaction zero, M02 §13 | `3.85` | `3.8535928702` |

These are geometry reproduction checks, not validation of the nuclear model.

### Viewer dependency

[Three.js](https://threejs.org/) `0.160.1` (revision `160`), classic minified
build from [npm via jsDelivr](https://cdn.jsdelivr.net/npm/three@0.160.1/build/three.min.js).
[Vendored JavaScript](vendor/three.min.js) · [MIT license](vendor/three.LICENSE.txt).
Orbit, zoom, fitting and tube tessellation are implemented locally in
[viewer.js](viewer.js). The PNGs use the same viewer with
`?render=1&id=<configuration-id>` in headless Chromium.
