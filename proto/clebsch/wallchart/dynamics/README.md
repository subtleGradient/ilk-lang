# Knot dynamics

Trefoil nucleons as spinning rigid bodies moving on Binyamin's Module 02 static energy. **UNRATIFIED, OURS** (lane/continuum, 2026-12-09). **SPEC draft 2:** his placements are not equilibria of his V (SPEC §9). Port SPEC §11, not the draft-1 exports.

Run everything on tosh or cake (AGENTS.md: no heavy work on gold).

- The model is [SPEC.md](SPEC.md), the contract for the browser (`/live/<nuclide>`) and for this batch code.
- The findings are in [RESULTS.md](RESULTS.md).
- [`dyn.py`](dyn.py) is the reference implementation: torch, batched over noise seeds, CPU, CUDA or MPS.

```sh
PY="uv run --no-project --with torch --with numpy --with scipy python proto/clebsch/wallchart/dynamics/dyn.py"
$PY forces --nuc 4He        # analytic F, tau vs autograd; V vs zoo.py exact      -> receipts/forces.json
$PY energy  [--nucs ...]    # NVE drift at h = 0.01, 0.02, 0.05, spin sync and off   -> receipts/energy.json
$PY modes   [--nucs ...]    # quench + rigid and gyroscopic normal modes             -> receipts/modes.json
$PY kick    [--nucs ...]    # twist or push knot 0, watch the others                 -> receipts/kick.json
$PY melt    [--nucs ...] [--seeds 64] [--temps ...] [--t 200]   # noise sweep        -> receipts/melt.json
$PY export  [--nucs ...]    # browser files                                          -> out/<nuc>/
uv run --no-project --with torch --with numpy --with scipy python proto/clebsch/wallchart/dynamics/equil.py --all-variants  # KKT audit -> receipts/equil.json
uv run --no-project --with torch --with numpy --with scipy python proto/clebsch/wallchart/dynamics/he4_ansatz.py            # 4He ansatz -> receipts/he4_ansatz.json
# tosh GPU (GTX 1080 = sm_61 needs torch 2.7.1+cu126), detached, as the flow worker does:
PYG='env DYN_DEVICE=cuda nice -n 10 uv run --no-project --index https://download.pytorch.org/whl/cu126 --index-strategy unsafe-best-match --with torch==2.7.1 --with numpy --with scipy python proto/clebsch/wallchart/dynamics/dyn.py'
tools/ilk-remote tosh --lane dyn --detach -- sh -c "$PYG all"
tools/ilk-remote fetch tosh JOB --fetch proto/clebsch/wallchart/dynamics/receipts/ --fetch proto/clebsch/wallchart/dynamics/out/
```

The default nuclides are ¹H, ²H, ³H, ³He, ⁴He, ⁶Li, ⁷Li, ⁸Be and ¹²C, using the paper's ★ variant from [`data/assemblies.json`](../data/assemblies.json).

| Environment variable | Default | Meaning |
|---|---|---|
| `DYN_DEVICE` | cuda if present, else cpu | torch device |
| `DYN_DTYPE` | float64 | dtype of the sweeps (melt). Quench, modes and the energy test always run float64 |
| `DYN_PAULI` | 0.0 (draft 2; draft 1 used 1.0) | κ of the OURS Pauli stand-in (SPEC 3.5); 0 = his V |
| `DYN_KWALL` | 2000 | OURS wall stiffness, MeV/fm² per station pair (SPEC 3.3) |
| `DYN_TAG` | "" | suffix for receipt names, e.g. `-kappa0` |

## Browser files: `out/<nuclide>/` (gitignored, regenerate with `export`)

### `dyn.json`

| Key | What |
|---|---|
| `constants` | every constant of SPEC 3 (HIS and OURS), `omega_s` (c/fm) and `h_default` (fm/c) |
| `kinds.n`, `kinds.p` | `M`, `I1`, `I3` (MeV fm²), `S` (MeV fm; `sync` spin), `rt`, `ds`, `L` (fm) and `b_u` |
| `templates.LOC`, `templates.TAN` | `[kind 0=n,1=p][tau 0..2][station 0..17][xyz]`: body-frame station positions (fm) and unit tangents, as in SPEC 3.1 |
| `knots[]` | `kind` (`p`/`n`), `name`, `x` (fm), `q` (w, x, y, z): the **equilibrium** (quench minimum, SPEC 6). Start here |
| `placement[]` | `x`, `q`: the paper's own placement, re-centred. Start here to watch it relax |
| `quench` | V at the placement and at the minimum (MeV), the residual force and torque, the rms shift (fm), the largest turn and spin-axis change (°), and the min gap / (rt_i + rt_j) at both |
| `modes_rigid[]` | spin off. `omega2`, `omega_c_per_fm` (negative = unstable), `hbar_omega_MeV`, `period_fm_c`, `class`, `f_trans`, `f_twist`, `f_tilt`, `breathing`, `gear`, `lockstep`, `vec` |
| `modes_gyro[]` | spin `sync`, the same fields. `vec` is the real part at the phase of the largest component |
| `mode_vec_layout` | `vec[knot] = [dx, dy, dz, dθx, dθy, dθz]`, mass-normalised; dθ is a world rotation vector. To animate a mode, use x = x_eq + a sin(ωt) dx and R = exp(a sin(ωt) [dθ]×) R_eq |
| `held` | **withdrawn in draft 2** (a tether to his placement; SPEC D2.2). Exports made before then still carry it. OURS, artistic (SPEC 3.7): the tethered equilibrium (`knots`, `quench`), its `modes_rigid`, `modes_gyro` and `k_x`, `k_r`. Empty for ¹H |
| `trajectories[]` | `name`, `file`, `frames`, `dt_frame_fm_c`, `T_MeV`, `gamma`, `gamma_gear`, `kick`, `layout` |

### `traj-<name>.bin`

float32 little-endian, `[frame][knot][x, y, z, qw, qx, qy, qz]`. Centres are re-centred on their mean in every frame (except `held-*`, which the tether pins), so the Brownian drift of the whole nucleus is removed; its global rotation is kept. The quaternion is the **slow** frame. Draw each knot with R · R_z(ω_s t), using the same t for every knot (the synchronous spin, SPEC 2). Each file holds 500 frames at 0.2 fm/c, 100 fm/c in all.

| name | What |
|---|---|
| `kick-twist` | T = 0, knot 0 spun 0.05 c/fm faster about its own axis; no friction |
| `kick-twist-gear` | the same with the OURS gear friction (`gamma_gear` = 200) |
| `noise-0.5` | Langevin, T = 0.5 MeV, γ = 0.05 c/fm |
| `noise-2.42` | Langevin at the paper's pocket-bath temperature E_ZP/2π = 2.42 MeV (tex l.1611) |
| `relax-from-paper` | T = 0, no friction, starting **at the paper's placement**: watch it fall into the quench minimum (energy conserved, so it keeps ringing) |
| `held-noise-0.5` | the tethered system (OURS, SPEC 3.7) at T = 0.5 MeV: his shape, jiggling |

The sizes are about 14 kB per knot per trajectory, so 12C's six trajectories take about 1 MB.

## Receipts (committed)

`receipts/*.json`. Each one records its device, dtype, torch version, wall stiffness, ω_s and time. A `-kappa0` or `-kappa2` suffix means that run used another Pauli κ.
