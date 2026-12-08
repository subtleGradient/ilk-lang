# D-Bd-cal v2: strict scalar primary, independent verifier

New implementation registration under the [frozen comparison](../../../log/2026/12/2026-12-06-astrapair-gan-deuteron-pilot/FINAL.md) and [case contract](contract.md). This applies only to a fresh v2 schedule. The v1a–c receipts and SciPy implementation remain historical; `7f75bf7` is a pre-integration checkout. The [old floating-point audit](fp-audit/README.md) still applies to those builds.

**Change in measured work.** [P/T/C](strict-forward/run.py) use one scalar, three-band similarity reduction and index-zero selection. T decodes the original bank each trial, uses the [strict implementation](strict-forward/README.md)'s ordered scalar dots and reuses Gaussians; it does not execute NumPy/BLAS or promise its matrix hash. C uses the frozen grids and [outer assembly](forward.py), with explicit binary64 multiplies for the three squared quantities. NumPy supplies storage and indexing. The [qualified AV18 recipe](fortran-bootstrap/README.md#qualified-build-identities) supplies the frozen potential with local binary64 math wrappers, including rounded integer power. The [independent verifier](verify.cpp) still checks the original cold band by row bounds, endpoint inertia and a separate lowest-energy solve.

**What qualifies.** The identity stage builds the common verifier and primary before P. Every later lane rebuilds both and compares the entire stable common identity to its own host's P. Raw compile commands, linker dependencies, primary imports and disassembly are retained alongside the identity (actual mapped MPFR/GMP paths, versions, SHA-256, readable loaded DSO hashes, compiler, frontend, linker, headers). C builds a separate interval verifier with the generated AV18 projection. Before its first physical call C also requires a fresh successful confined bootstrap with matching DSO, component objects, source/recipe and seven toolchain/dependency hashes; the actually mapped MPFR/GMP must match those last two hashes. The reviewed NumPy images must match. No Fortran build, NumPy audit or C approval is needed for T or M.

The [cake](fortran-bootstrap/evidence/cake-powi/receipt.json) and [tosh](fortran-bootstrap/evidence/tosh-powi/receipt.json) two-build receipts at `7f75bf7` qualify `av18.so` SHA-256 `af1fa1352c5112ab8661f6faa9899cf275c2eeaca82578b74d78859ee952831e` and `c247d12eaaad02eb93c138d25405e154d5585174f4e2410fb603e97429669a70`, respectively. These are build, shim and ABI results only. Use the existing archives. The C worker runs **one** rebuild via `/bin/bash fortran-bootstrap/build.sh ABSOLUTE_SCRATCH` with only `PATH=/usr/bin:/bin:/usr/sbin:/sbin` in the environment, just as in qualification. Substituting the old ambient gfortran path, changing the receipt, or accepting an approximate binary match is not permitted.

## Operator commands

Run locally at repo root, after committing/registering the implementation; preserve the schedule externally before launching. Use an unused batch. Test and inspect the checked archives without a physical solve:

```sh
D=nuclear/cases/D-Bd-cal-v1
B=$D/runs/v2
python3 -B "$D/test_synthetic.py"
for h in cake tosh; do python3 -B "$D/audit_v2.py" "$h"; done
python3 -B "$D/control.py" init "$B"
for h in cake tosh; do python3 -B "$D/control.py" launch "$B" "$h" P; done
```

Both P attempts must complete order 19,198, enclose −1 with zero row error, pass the independent solve, and record real peak RSS and induced SIGKILL. Audit the *fetched* manifests and numerical evidence. For C's additional storage-library snapshot use the same lane interpreter, read-only, without resync or executing the potential:

```sh
A=$(mktemp -d)
for h in cake tosh; do
  python3 -B "$D/control.py" validate "$B" "$h" P
  p=$(jq -r --arg h "$h" '.attempts[$h].P' "$B/schedule.json")
  cat "$B/$p/identity.stderr" "$B/$p/primary.imports" "$B/$p/primary.linkage" "$B/$p/verifier.linkage"
  less "$B/$p/primary.disassembly"
  jq '.primary.runtime.arithmetic' "$B/$p/identity.stdout"
  target=$h; [ "$h" != cake ] || target=lila@cake
  ssh "$target" "cd ~/ilk-lanes/dbd-$p && OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 .ilk-remote/bin/ilk-python -B '$D/audit_v2.py' numpy" > "$A/$h.json"
done
python3 -B "$D/audit_v2.py" review "$B" T > "$A/T.json"
python3 -B "$D/audit_v2.py" review "$B" M > "$A/M.json"
python3 -B "$D/audit_v2.py" review "$B" C "$A" > "$A/C.json"
```

`review` creates **unapproved** records. For each method and host independently, inspect the actual paths and reached arithmetic. T needs the Python bank path, strict stencil, exp and scalar solver; C needs its storage/outer arithmetic, Fortran, shim, linked dependencies and scalar solver; M needs the four-operation Python binary64 path. Review the verifier and the common preflight for all. For example, on the recorded host use `otool -L`, `otool -tvV`, `nm -u` (cake) or `ldd`, `objdump -dr`, `nm -Du` (tosh) with the MPFR/GMP paths from `identity.stdout`; resolve called/dispatched implementations against the exact package build. Inspect the C archive's `1/driver.log`, `1/link-driver.log`, `1/image.undefined` and `gzip -dc .../1/av18.so.disassembly.gz`. Flags, the narrow opcode/import veto and numeric fixtures alone do not establish strictness. Darwin shared-cache images may not have independently readable bytes. Record supporting build provenance and analysis in each row's `evidence`; change `strict_binary64` to literal true **only for supported findings**. Missing evidence leaves that method blocked.

```sh
# RELEASE must name the actual atomic-pilot release receipt. Run each seal
# only when its two host reviews are complete; T need not wait for C.
python3 -B "$D/control.py" seal "$B" T "$RELEASE" "$A/T.json"
for h in cake tosh; do python3 -B "$D/control.py" launch "$B" "$h" T; done
python3 -B "$D/control.py" seal "$B" C "$RELEASE" "$A/C.json"
for h in cake tosh; do python3 -B "$D/control.py" launch "$B" "$h" C; done
if python3 -B "$D/control.py" fallback "$B"; then
  python3 -B "$D/control.py" seal "$B" M "$RELEASE" "$A/M.json" &&
    for h in cake tosh; do python3 -B "$D/control.py" launch "$B" "$h" M; done
fi
# Post-freeze only; replace T with C, or with M if triggered.
python3 -B "$D/grade.py" "$B" T
```

Each launch reserves a fresh lane, one CPU thread, a 120 s ceiling per stage (cold + three warm **share** one forward stage), 600 s per worker, with transport separately logged. Per-trial forward time includes assembly and solve; T's bank decode and C's ABI/constants/potential assembly recur on every trial. Hashing, cold-band output and independent verification follow the timer. No reuse of P timing for connected C. Preserve partial streams and terminal status; recover a failed fetch only from the retained lane, never with a deleting resync. Missing evidence is not a miss. Neither a single-host result nor a ground-state enclosure with unresolved sign authorizes M: both scheduled T receipts must show actual forward attempts and **neither** may have a local enclosure.

The cost ledger records partial counts per completed evaluation, keeping repeats and diagnostic grids separate. It distinguishes T Gaussian **requests** from adaptive MPFR calls; counts its two dot products per term and decoded bytes, C outer operations and potential calls, band-copy words and initial spectral bounds. Counts exclude unmetered work, including library internals, varying rotations/pivots, setup and unfinished trials. No T/C total, certified cap or gas ranking. M's four binary64 source operations apply only to its own completed mass calculation. See the [pricing policy](../../working-decisions.md#meter-calibration-only). Toolchain or package turnover, ambiguous arithmetic review, unstable rebuilds, memory/time failure, verifier failure or missing parity remain possible. No physical energy, certified delivery or score is established by this registration.
