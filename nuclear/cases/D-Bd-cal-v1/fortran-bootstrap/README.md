# Confined AV18 compile/link probe

On either target, from a checkout containing this directory, run:

```sh
env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin /bin/bash \
  nuclear/cases/D-Bd-cal-v1/fortran-bootstrap/build.sh /tmp
```

The first line prints a private scratch directory. All downloads, extracted files,
object files, logs and the resulting `av18.so` belong there. No install,
profile edit or pacman refresh is needed. The artifact is **not** selected by
the [case build stage](../stages.py). Only an exit status of zero and `COMPLETE`
in that fresh directory indicate the checks below passed.

* **tosh:** Read-only queries found matching x86_64 `gcc`, `gcc-libs` and
  `libgfortran` version `16.2.1+r23+gd564253eb6c8-1`, but no installed or
  cached Fortran front end. [Package bootstrap](tosh.sh) pins the archive
  digest and checks the same digest/version in the existing sync database.
  `gpgv` checks its detached signature from that database against the pinned
  distribution ring and full packager fingerprint before extraction. Package
  turnover or a ring update requires review. The extracted driver must find
  its extracted `f951` and the system GCC's `libgcc.a`.
* **cake:** [Compiler paths](cake.sh) select the installed arm64 Nix 16.2.0
  driver, pinned development headers and matching MPFR/GMP runtimes.
  The bootstrap uses only those existing store paths.
* **Source and flags:** [Build](build.sh) verifies the ANL bytes before compiling
  them unchanged. It passes the seven case flags to both Fortran compilations,
  including the synthetic ABI probe. The final DSO link uses the system C
  driver, Linux `-shared` or Darwin `-dynamiclib`, with unresolved references
  forbidden. This is a new binary identity. `build.log` records commands,
  versions and hashes; `driver.log` and `abi-driver.log` contain actual verbose
  driver invocations. Check these logs for toolchain warnings.
* **Math:** [Audit](audit.py) inspects the actual object's undefined symbols.
  It requires `exp`, `log` and `__powidf2`; `sqrt` and `acos` wrappers are compiled only if
  imported. Unexpected imports stop the build. Constant folding and a hardware
  square root do not produce imports. Only the C shim and C test use
  `-fno-builtin`; Fortran intrinsic lowering is verified at the object boundary.
  The audit retains disassembly, rejects recognized fused instructions, and
  requires the linked math symbols to be local with corresponding MPFR imports.
  It checks MPFR/GMP linkage (`ldd` on Linux; Darwin install names via `otool`).
  The [shim](shim.c) uses MPFR round-to-nearest-even at binary64 precision
  and exponent range, including `mpfr_subnormalize` with the ternary result.
  It requires MPFR TLS and restores per-thread flags/range. It implements
  numerical return values, not libm errno, exception flags or NaN payloads.
  For `__powidf2(double,int)`, the exponent magnitude is computed in unsigned
  arithmetic (including `INT_MIN`). Squares and selected products run from
  low bit to high bit. Each is rounded to binary64, as is the final reciprocal
  for a negative exponent. This reproduces the libgcc operation order; it is
  **not** a once-rounded mathematical power. For example, `2**(-1024)` via
  this helper returns zero because the positive intermediate overflows.
* **Execution:** The C smoke test calls just the shim, including subnormal and
  underflow inputs. The only Fortran call is `dbd_abi_ok()` on the loaded DSO.
  No call to the physical potential. If a new object imports a `_gfortran_*`
  symbol, inspect it before extending the allowlist. Linux has the matching
  `/usr/lib/libgfortran.so`; cake's raw driver reported only the bare filename
  for `-print-file-name=libgfortran.dylib`, although
  `/nix/store/cr279i5ffdzfqnp5q9y85b5n062235gs-gfortran-16.2.0-lib/lib/libgfortran.5.dylib`
  exists. An explicit reviewed runtime link and dependency audit would then be
  needed. Do not enable dynamic lookup or substitute a wheel's runtime.

## Qualified build identities

| Host | Exact final `av18.so` SHA-256, reproduced in two fresh scratch directories |
|---|---|
| [tosh receipt](evidence/tosh-powi/receipt.json) | `c247d12eaaad02eb93c138d25405e154d5585174f4e2410fb603e97429669a70` |
| [cake receipt](evidence/cake-powi/receipt.json) | `af1fa1352c5112ab8661f6faa9899cf275c2eeaca82578b74d78859ee952831e` |

Both objects imported exactly `exp`, `log`, `__powidf2` and (Linux only)
`__stack_chk_fail`, after accounting for Mach-O's leading underscore. The
linked listings show calls to local math definitions. No libgfortran link
was required. Each build passed the synthetic C and Fortran ABI checks.
These results cover this toolchain and dependency identity. They are not
physical-output evidence, a bound on accumulated rounding error, or an
instruction-by-instruction certification of the linked MPFR/GMP libraries.

For an integration build, invoke the single-build command above, check the
exit status, and compare the library in the printed scratch directory to the
host's hash before using it. For a new build-only qualification, on the target
run the following with an **unused** receipt destination:

```sh
d=nuclear/cases/D-Bd-cal-v1/fortran-bootstrap
env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin /usr/bin/python3 \
  "$d/qualify.py" "$d/evidence/new-receipt"
```

The [qualification driver](qualify.py) deletes its temporary builds on exit.
Each build entry hashes the input source, objects, DSO, smoke-test executable
and exported evidence files. The evidence includes verbose driver logs,
compiler/linker/library identities, imports, linkage and compressed symbolized
disassembly with fixed filenames and no source listing. The Linux receipt also
retains the packager signature verification status. No source, object or shared
library is shipped in the receipts.
