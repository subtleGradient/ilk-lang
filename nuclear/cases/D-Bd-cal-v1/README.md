# D-Bd-cal-v1 worker (UNRATIFIED)

This implements the [frozen contract](contract.md) and [three-round FINAL](../../../log/2026/12/2026-12-06-astrapair-gan-deuteron-pilot/FINAL.md) for the **stable triplet deuteron ground state only**. Neither Hamiltonian predicts an unexposed binding energy. No physical result or gas comparison accompanies this implementation.

## Inputs and independent checks

* **T.** `sources.py` checks `cb149d3` M03 blob `8b1e24477d65410d187899463fd581ae05f34f0a`, including all 385 decoded little-endian words (`3badc1f24c8b44eeef5b2770a6fdb28dffbc44be23ab2913b80d5f23531d6301`). It takes source lines for the constants, unpacker, radial function, and triplet assembly, and hashes the extraction diff. The full suite is never imported. M00 lines 396–417 root `solve_deut(g)+2.22457` on the discrete operator. The M00 export is not the input. The [upstream source license](../../../repos/asymmetric-tensor/LICENSE) applies to the extraction.
* **C.** Fetch [ANL’s 4 April 2007 source](https://www.phy.anl.gov/theory/research/av18/av18pot.f) into ephemeral scratch: exactly 19,939 bytes, SHA-256 `5afca12695a8899b58f88144b209ce0cacc624b58dc674d7579ecce9f2cc9675`. Neither the Fortran nor its generated interval expressions are redistributed. The flags, compiler identity, binary hash and linkage are logged. The runner tests all eight `consts(1,...)` outputs against binary64 before calling the coupled `av18pw` with EM. The three diagnostic meshes and scored `(48 fm,.005 fm)` mesh use zero boundary values. Changes above 0.2 keV are flagged, never used as continuum bounds. The [original AV18 paper](https://arxiv.org/html/nucl-th/9408016v1) documents its historical binding-energy fit.
* **Verification.** SciPy requests only the lowest eigenvalue, using three lower-band rows. The verifier independently forms MPFR intervals for T’s pocket, both boundary midpoints, centrifugal term, potential and mixing. C’s interval code selects the pinned radial assignments valid at every frozen radius. At `s=1,t=0`, the strong operator projection reduces algebraically to the `p10,pt0,pls0,pl210,pls20` coefficients: `T12=0` and `t1z+t2z=0`. The np EM branches contribute `vem(5,8,11,14)`. The verifier assembles S, D and both neighbor couplings from those terms; it does not bound a kinetic stencil around unchecked Fortran potential samples.
* The maximum row sum includes each off-diagonal error in **both** affected rows. A Gershgorin-initialized binary64 band bisection checks the forward driver independently. MPFR-256 interval band elimination tests nonsingularity and inertia at fixed shifts `E±4e-9 MeV`; symmetric reversal is tried if forward elimination has an uncertain pivot. Only completed, on-budget assembly and `(0,1)` endpoint checks establish a local enclosure. A failed pivot, dependency or cross-host parity check leaves the corresponding claim unresolved. The MPFR code and spectral isolation have not been validated on either physical matrix.
* **M.** Requires intact terminal receipts for the scheduled T forward attempts on **both** hosts, with **neither** yielding a local enclosure. An enclosure with a miss, nonbinding, ambiguous sign, or no second-host parity vetoes fallback. Missing receipts cannot activate M. The input loader reads only four CODATA mass/conversion tables from the pinned edition after checking this trigger. It uses nuclear masses in u, equivalently relative masses times the atomic mass unit. Exact decimal rationals expand individual rest energies in eV and subtract, independently checking the binary64 mass-defect route in keV. The arithmetic check is ≤0.001 eV. The stored first-order margin omits only `2u_ref`, added by the grader.
* The [reference provenance notes](../../data/README.md#2-the-neutron-mass-is-the-deuteron-binding-energy-measurement) identify **one** observation group. Kessler: “2.38817007(42)×10⁻³ u”; Dewey Table VIII: “2224566.10(44)” eV, recalibrated lattice spacing. AME2020 prose prints “2224.55610(44) keV” and “2224.55624(44) keV”, versus Table I’s `2224.56624(44)` keV input and `2224.5662(4)` keV adjusted result. The CODATA neutron mass reuses the capture measurement. No averaging or edition selection. Only the post-freeze grader parses `ref.codata22.EBd` from `63bcc0c`.

## Local, synthetic-only checks

Run from repository root, with an existing NumPy/SciPy Python for the tiny driver test:

```sh
D=nuclear/cases/D-Bd-cal-v1
python3 -B "$D/sources.py" --av
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B "$D/test_synthetic.py"
```

The local driver test uses order 10; the required **order 19,198** preflight belongs on cake and tosh. Both use the actual driver, independent solver, assembly check and verifier. The fixture has both nonzero off-bands within 3×3 blocks, with simple lowest eigenvalue −1. It tests band layout at production size, not the conditioning of a nuclear matrix.

## Later dispatch, after authorization

First register the source version externally. Initialize a new plan, with exactly one attempt per host and method. Do not edit this batch, replace receipts or issue a selective retry. These commands are for later execution; no host preflight, physical calculation, freeze or grading was performed during implementation.

```sh
D=nuclear/cases/D-Bd-cal-v1
B="$D/runs/v1a"
python3 -B "$D/control.py" init "$B"
for h in cake tosh; do python3 -B "$D/control.py" launch "$B" "$h" P; done
```

Inspect `identity.stdout`, the preflight `*.end.json` records (including peak RSS and the induced watchdog kill), compiler/linker errors and interval output. An order-19,198 enclosure must cover −1 on **each** host. Dependencies: Python ≥3.11, existing NumPy/SciPy, C++17 and MPFR/GMP development libraries; C additionally needs curl/HTTPS access and gfortran. No worker installs software. `ilk-remote` has its own lane provisioning; use prepared hosts.

Seal only after the atomic-pilot blocker is released and binary64/no-fast-math/no-contraction properties of the numerical builds have been independently audited. `seal` takes a nonempty blocker release receipt and a JSON object keyed `cake`, `tosh`; each host entry has `identity_sha256` (its preflight `identity.stdout` file digest), `strict_binary64: true`, and `evidence` identifying the actual build audit. A library hash, one thread or passing fixture alone does **not** establish compiler arithmetic semantics. Unknown properties are a blocker, not grounds for asserting `true`. Keep the seal with the externally registered schedule; filesystem hashes by themselves do not prove chronology.

```sh
python3 -B "$D/control.py" seal "$B" /path/to/atomic-release /path/to/fp-audit.json
for h in cake tosh; do
  for m in T C; do python3 -B "$D/control.py" launch "$B" "$h" "$m"; done
done
if python3 -B "$D/control.py" fallback "$B"; then
  for h in cake tosh; do python3 -B "$D/control.py" launch "$B" "$h" M; done
fi
# Only after freeze and completed/fetched attempts:
python3 -B "$D/grade.py" "$B" T
python3 -B "$D/grade.py" "$B" C
# grade.py "$B" M only for the authorized fallback
```

`launch` exclusively reserves `~/ilk-lanes/dbd-$attempt` via SSH, records transport separately, then uses:

```sh
tools/ilk-remote --lane "dbd-$attempt" --no-merge --fetch "$B/$attempt" "$h" -- \
  "$D/replay.sh" "$m" "$attempt" "$B/$attempt"
```

The result path must be unused; its parent and plan already exist. The supervisor flushes separate stage start/end, stdout and stderr files. Threads are fixed at one. Computational stages have a 120 s ceiling (the four unmetered repeats share one stage); an independent 600 s watchdog covers the worker and its registered process groups. Cold/warm timings exclude the verification and receipts. On incomplete delivery, keep the lane and partial artifacts. To recover a fetch, pull only the attempt directory from the retained lane (use `lila@cake` for cake); do **not** rerun `ilk-remote` with its deleting sync. Run `control.py validate "$B" "$h" "$m"` after recovery. A missing terminal manifest is incomplete evidence, never a miss.

Forward and diagnostic streams retain signed hexadecimal/round-trip energies and canonical little-endian band hashes. For T/C, setup and opaque BLAS/LAPACK costs are incomplete: total gas, cap certification and resource ranking remain unknown. M’s four source-level arithmetic operations exclude conversions, reference grading and rational verification under the [meter policy](../../working-decisions.md#meter-calibration-only). T/C accuracy, calibration ancestry and resource delivery are separate findings.
