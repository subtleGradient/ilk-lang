# E3/v1 · a 3D launch from intact rest

Development instrument for the [ensemble task](../../.tasks/task-shatter-ensemble.md).
Stops at the impulse. No evolution, fracture test, discovery or promotion.
It implements the 2026-12-12 correction to the
[collider plan](COLLIDER-PLAN.md) at `1aab784`: the old nonzero starting
velocities, G6 pressure changes and unconditional supersonic launches are
incompatible with this rest and speed contract.

## Driver contract

From the [generator](shatter/ensemble3.py), for example:

```python
from ensemble3 import Recipe, launch, rest

r = Recipe("collision", scale=.1, amplitude=.05, seed=0, n=48)
state = rest(r.n)
receipt, velocity = launch(r, state, break_enabled=True)
```

Log **every** receipt before applying anything. A `ready` receipt gives a
new velocity; `rejected` and `unresolved` give `None` and zero delivered
work. `proposed` is the budget of the requested kick, including on a speed
failure. No retries under another seed. An unresolved grid may be refined
under the same recipe and linked as a replica. Preserve rest on failure.
Only the caller can install the velocity and cease external forcing.

Units: reference density, c and relaxation time are 1; P_ref = ½.
Periodic cube of side L = 6πℓ, ℓ = `scale`, cell centres at
L(i+½)/n. Arrays indexed x,y,z, components last. At t=0⁻ the **actual**
input must match the regular filling: pressure and density uniform, every
cell occupied, all three forward bonds intact including wraps, displacement,
velocity, symmetric strain and memory exactly zero. Each symmetric tensor
uses xx, xy, xz, yy, yz, zz. These are validation views, not extra history
fields. A missing channel fails. This excludes any empty cell, cut,
prestretch, ordinary vortex line, tube, knot or link: the entire ordinary
vorticity field is identically zero. This check does not assess stability
of an evolution law or infer any missing [AMT channel](../../.tasks/task-shatter-channels.md).
An adapter with other material or topology state must validate it too.

At t=0⁺ the kick is a gradient, so even its circulation around any closed
path on the torus vanishes. With θ = x/(3ℓ) use
v = ∇_θ Σ φ_m exp(i m·θ). The physical wave vector is m/(3ℓ).
`modes` returns Hermitian φ; `mode_id` hashes L and the sorted integer
indices and binary64 coefficients, **without** n. Resolution never enters
the draw, truncation or normalization. SHA-256 keys include version,
seed, stream and mode. Unit phases come from uniform disk draws, rejecting
outside-disk **coordinates**, never launch seeds.

* `potential`: G2, 0 < |m| ≤ 9, |φ_m| proportional to exp(−|m|²/9),
  following the [linear loading spectrum](RANDOM-LOAD.md) with a new phase
  stream. No zero mode.
* `collision`: E3's smooth periodic G4 variant. Choose a coordinate axis
  and translation by seed, and call that translated angle a. The potential
  is cos(a) + Σ_s (1+s sin(a)) ψ_s / 2, s=±1. The two independently keyed
  3D G2 potentials ψ_s each have gradient RMS ½ and omit modes purely along
  the chosen axis. Their envelopes favour opposite streams. Differentiate
  **after** multiplying. The transverse mean is exactly proportional to
  −sin(a): one closing and one opening plane, with neither face cut nor
  preferred fracture site. Both planes must be counted. The carrier sets
  the collision scale 3ℓ; the noise uses ℓ. No prescribed swirl or offset.

Normalize once by Parseval, √Σ |m|² |φ_m|², to the requested RMS.
`main` and `no-break` have identical forcing; the latter requires the
caller to attest `break_enabled=False` and enforce that law through
evolution. `weak` uses one tenth RMS, `no-drive` zero, `mirror` reflects
x→L−x with the polar vector transformed as well. These paired controls,
other amplitudes, scale changes and refinements are not independent draws.

Launch books use ordinary unit-mass-density kinematics: external work
= L³〈|v|²〉/2, linear impulse = L³〈v〉, angular impulse =
L³〈(x−L/2)×v〉 about the cube centre. Neither family supplies net
linear or angular impulse analytically (integrate each derivative over
its periodic axis); record sampled residuals rather than removing them.
These books do not replace the eventual law-specific energy or momentum.

Require n > 2R, R = 9 or 10 respectively. A sampled speed ≥1 rejects
the requested drive with its peak and site; never rescale. A lower peak
alone does not guarantee subluminal launch. Project v onto its direction
at the continuous maximum M. Along the line to the nearest centre the
resulting trigonometric sum has bandwidth ≤R and second derivative bounded
by R²M (Bernstein). Its first derivative vanishes at that maximum and
the distance in θ is ≤√3π/n. Hence sampled peak ≥ M(1−3π²R²/(2n²)).
Require the sampled peak strictly below the parenthesis for a nonzero
drive; otherwise return `unresolved`. This is a conservative sampling
test in float64, not interval arithmetic or a signal-speed proof.

## Seed ledger and checks

| Namespace | Block | Seed IDs | Custody |
|---|---:|---|---|
| E3/v1 | 0 | 0, 1, 2, 3, 4, 5, 6, 7 | development only; permanently retired from confirmation and holdout |
| E3/v1 | ≥1 | unissued | generator refuses |

`LEDGER` is the executable allowlist. Reserve whole blocks of eight,
never replace a failed member. The [new freeze](../../.tasks/task-shatter-freeze.md)
must precede any evidence authority. Later amendments need the next unused
block, bound to the frozen protocol before exposure. Holdouts only at
gates. A new generator must carry forward retirement of any reused streams.

Run the [launch check](shatter/ensemble3_check.py) from the repository
root on each host, changing `tosh` to `cake` for the second:

```sh
tools/ilk-remote --lane amt-ensemble --no-merge tosh -- nice -n 15 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python proto/amtflow/shatter/ensemble3_check.py
```

Add `--ledger NEW_PATH` to the Python command for exclusive-create JSONL
and `--fetch NEW_PATH` before the host to bring it back. `--expect SHA256`
checks the other host's manifest. This hashes ordered recipes, decisions,
defects and physical mode identities, excluding FFT-dependent budget
roundoff. Each grid independently recovers every physical coefficient,
including off-support zeros, within 10⁻¹³ RMS. Check same-host binary
repeat, work to 10⁻¹² relative, normalized impulse and angular impulse
to 10⁻¹², spectral curl, opposed means, mirror, weak, no-drive, no-break,
scale change, custody and deliberately invalid starts. No comparison of
independent draws to a desired outcome.

## Development receipts · 2026-12-12

Both single-thread CPU checks passed. Identical ordered manifest SHA-256:
`e2917f162750caf04ae2ccb80315ac675b5d4e07e1721778cfc6f5e12e6260c6`.
The ledgers below are launch diagnostics, not state histories.

| Ledger | Python / NumPy | Maximum absolute coefficient error |
|---|---|---:|
| [cake arm64](shatter/ensemble3_cake.jsonl) | 3.14.10 / 2.5.4 | 1.10×10⁻¹⁷ |
| [tosh x86_64](shatter/ensemble3_tosh.jsonl) | 3.12.16 / 2.5.5 | 1.74×10⁻¹⁷ |

Each host replayed the same 64 attempts. The first 50 comprise both
families × eight seeds × {48³, 64³} at ℓ=.1, RMS=.05, plus nine seed-0
probes per family. The last 14 are deliberately invalid inputs.

| Outcome per host | Accounting |
|---|---|
| 44 ready | 32 grid starts, 2 exact repeats, 8 controls, 2 scale changes to ℓ=1 |
| 15 rejected | 2 requested RMS 1.2 (peaks 3.176 and 2.864), 3 seed custody, 1 break-policy mismatch, 8 altered rest channels, 1 missing memory |
| 5 unresolved | 2 Nyquist at 18³, 2 inadequate speed bounds at 24³, 1 nonfinite velocity |

Seed 8 was refused before drawing any mode. No field was evolved; the
counts are fixture coverage, not estimates of launch or fracture rates.

**Stage note for Binyamin (draft).** We tested preparation of a filled,
unstrained medium and an external longitudinal impulse. We expected
no initial cavity or imposed rotation; both grids reproduced the same
curl-free kicks. This checks our initialization only. Before using the
impulse as a physical drive, what independent material channels, if any,
must change across it besides the laboratory velocity?
