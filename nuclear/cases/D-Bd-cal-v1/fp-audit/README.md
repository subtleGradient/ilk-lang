# D-Bd-cal-v1 / v1b floating-point build audit — withhold seal

**Neither scheduled host qualifies for `strict_binary64: true`.** Cake's selected band reduction calls rotation code containing fused multiply-adds. Tosh's selected NumPy BLAS has fused double-precision kernels for the matrix-vector products in T. These are findings about the actual builds and dispatch, not a claim that a particular physical input executed a traced instruction. No solver or assembly was invoked for this audit. Unknowns elsewhere in those builds cannot improve the verdict. There is no honest seal for the existing pair by supplying a better receipt, without changing the numerical build or implementation.

## What must be certified

The [contract](../contract.md) adopts the [FINAL, especially lines 19 and 27](../../../../log/2026/12/2026-12-06-astrapair-gan-deuteron-pilot/FINAL.md): round-to-nearest binary64 without fast math or contraction, independent solve, directed MPFR verification, and actual order-19,198 preflight on both hosts. The [seal check](../evidence.py) compares each submitted digest with that host's P `identity.stdout`, requires literal true and nonempty evidence, and separately checks release and preflight. It does not verify the truth of the attestation.

* [Forward](../forward.py): P, T and C all call `eig_banded(..., lower=True, eigvals_only=True, select="i", select_range=(0,0))`. Installed `scipy/linalg/_decomp.py` selects `sbevx` for real band input with index selection, hence double `dsbevx`, not `dsbevd`. P does **not** exercise T's NumPy or C's Fortran physical assembly.
* [Pinned extraction](../sources.py) keeps the actual [M03 radial function and assembly](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py): lines 228–229 and 274–302 use `np.exp(...) @ coeffs` (960×28) and `g5 @ ...` (five coefficients, both nodes and midpoint evaluations). C also uses the pinned Fortran `av18pw`. An audit of SciPy alone would miss the T assembly libraries and transcendental implementations.
* [Build stage](../stages.py) explicitly sets `-fno-fast-math -ffp-contract=off` for the local C++ verifier and AV18 Fortran, not for installed NumPy, SciPy, BLAS, LAPACK or math libraries. [Rounding check](../forward.py), [one-thread settings](../replay.sh), numerical tolerances, and even a successful synthetic enclosure say nothing about contraction inside a called kernel.

## Evidence from the scheduled lanes

[v1b schedule](../runs/v1b/schedule.json); identity SHA-256 below is over the **file bytes including newline**, read on each scheduled host. In the commands, `L=~/ilk-lanes/dbd-$P`, `D=nuclear/cases/D-Bd-cal-v1`, `I=$L/$D/runs/v1b/$P/identity.stdout`. Used `ssh lila@cake` and `ssh tosh`, reading the existing `.ilk-remote/bin/ilk-python`, not a login-shell Python. Python metadata reads used `-B` and one BLAS thread. No build or lane setup command was used.

### cake — band driver build is not noncontracting

* P `d54e9258199f41a0b224d8f1373610a1`; `shasum -a 256 "$I"`: `ef6ba7d9a036902d9fbb75ad29d6e80364b5ed2d9b94dfbca6ec503aa7e80bb6`. macOS `27.0.1`, build `26A434`, arm64; wrapper uses `/nix/store/i5rmk5565kny01vrhrykdzm68j5pgbyz-python3-3.14.10-env/bin/python3`. NumPy 2.5.4, SciPy 1.18.1. [Nixpkgs pin](../../../../flake.lock): `0239e8531fa85b5e6c75eb4bac462c20a9aae230`, `sha256-yWdn0ZJynCd2MH6Phnh4CBRNBgvkEQt07eGAvPh0yQ8=`.
* `otool -L` and `nm -u` on `scipy.linalg._flapack.__file__` show `/nix/store/b9xs5vhqix5mf4np4zd0ry55dwdnsybs-openblas-0.3.33/lib/libopenblas.0.dylib` and `_dsbevx_`. Identity hashes: `_flapack` `ea010503220aff1e2f21d19dcbbf0b900ca38c449dee31602baf31b1c2b50534`, OpenBLAS `1f313eafa7cf5cb136ed8b29f9e57f7ec4349368c4fce24fbf46cdc782b5ee9f`.
* `objdump --disassemble-symbols=_dsbevx_ "$blas"` and likewise `_dsbtrd_`, `_dlar2v_` on that dylib give the following call chain. `dlar2v` applies the two-sided rotations in the band reduction. This is not an instruction found by scanning an unrelated GEMM kernel:

  ```text
  10a7c3c: bl    0x10af360 <_dsbtrd_>
  10afbc0: bl    0x107bc20 <_dlar2v_>
  107bc6c: fmadd d18, d21, d1, d18
  107bc78: fmsub d23, d20, d1, d23
  ```

* T's **NumPy** is a separate provider: `numpy.__config__.CONFIG['Build Dependencies']['blas']['name']` is `'accelerate'`. `otool -L` on `numpy._core._multiarray_umath.__file__` shows Accelerate; `nm -u` shows `_cblas_dgemv$NEWLAPACK`. Identity's Accelerate/vecLib shared-cache image hashes are null; NumPy extension hash `a55ea07a81a63e92333ec332639e37ec41e99ae6472f5d8c6eb9aa073dd2fbda`. No noncontracting Accelerate build provenance obtained.
* Independent blocker: v1b `compiler.stderr`: `fatal error: 'mpfr.h' file not found`. Identity C++: `Apple clang version 21.0.0 (clang-2100.3.34.2)`; `gfortran: null`. Off-PATH `/nix/store/zy51mpwg8z2xflsn18a2n5s3fh1cc267-gfortran-16.2.0/bin/gfortran --version` returns `GNU Fortran (GCC) 16.2.0`. Visible `/nix/store/scd8wybixid48wgj4wmry0m8n2lckh3l-mpfr-4.2.2` lists only `lib`; store globs for MPFR/GMP include files returned no match. A Fortran compiler exists, but exposing it changes the recorded tool identity and does not supply the missing header or fix contraction.

### tosh — T assembly BLAS build is not noncontracting

* P `6fa4c00b35d842228ea60664d35843d5`; `sha256sum "$I"`: `a995d1f5b95e522e12d2f9c542df13b670563f2b771b86beccf9a40c2ad03647`. Linux x86_64, `/home/tom/ilk-lanes/.venv-ref/bin/python`, CPython 3.12, NumPy 2.5.5, SciPy 1.18.1. The two loaded wheel BLAS libraries are different. From `lib/python3.12/site-packages`:

  | Consumer | DSO | Identity SHA-256 | Installed library metadata |
  |---|---|---|---|
  | NumPy matmul | `numpy.libs/libscipy_openblas64_-4b78795a.so` | `ad494a874a8241624183202c0313c67605d648c3b3d6807d899bd6b350347472` | `0.3.34.237.2 USE64BITINT` |
  | SciPy band driver | `scipy.libs/libscipy_openblas-5f890258.so` | `2a5b4c1a6311873c59132b2ceaaf3c26258a17350b7cd27ea8782a47e3322981` | `0.3.31.dev` |

* With `OPENBLAS_NUM_THREADS=1`, import `scipy.linalg._flapack`, read paths containing `openblas` from `/proc/self/maps`, open each with `ctypes.CDLL(path)`. Metadata calls `scipy_openblas_get_corename64_()` and `scipy_openblas_get_corename()` with `restype=c_char_p` both returned `b'Haswell'`. Both config queries reported `DYNAMIC_ARCH NO_AFFINITY Haswell MAX_THREADS=64`. NumPy build configuration's `SkylakeX` string is **not** the runtime dispatch result.
* `objdump -d --disassemble=DOUBLE_matmul numpy/_core/_multiarray_umath*.so` shows `11a007: call 2bdc0 <scipy_cblas_dgemv64_@plt>` in the double matrix-vector path. Extension SHA-256 `1650f5b6a42b0022f9821b475725469237dbc77595f1d5c7ae7bbc0288002095`. The Haswell non-transpose **and** transpose functions in the NumPy DSO call local 4×4 kernels with fused double operations. Targeted commands: `objdump -d --disassemble=dgemv_n_HASWELL "$blas"` (also `dgemv_t_HASWELL`); then `objdump -d --start-address=0x8bcbc0 --stop-address=0x8bcc90 "$blas"` (also `0x8bd960` to `0x8bda60`):

  ```text
  8bd03a: call 8bcbc0 <dgemv_kernel_4x4>
  8bcc22: vfmadd231pd %ymm2,%ymm14,%ymm4
  8bdf13: call 8bd960 <dgemv_kernel_4x4>
  8bd992: vfmadd231pd (%r8,%rax,8),%ymm12,%ymm4
  ```

* `ldd scipy/linalg/_flapack*.so` binds the other (LP64) DSO; its `scipy_dsbevx_` calls `scipy_dsbtrd_@plt` at `fb3382`. No claim of strictness for this separate solver or NumPy's `exp`. `pacman -Q gcc-fortran blas lapack openblas mpfr gmp` reports the first four packages absent, `mpfr 4.2.2-1`, `gmp 6.3.0-3`; `/usr/include/{mpfr,gmp}.h` exist. Identity C++: `c++ (GCC) 16.2.1 20260810`, `gfortran: null`. A `libgfortran.so` runtime cannot compile AV18.

## Constructive route for a new registration

There **is** isolated strict-flag C++ code: [`independent_lowest` and `inertia<double>`](../verify.cpp) consume band words and compute a second energy. The MPFR channel assembler computes bounds. Neither produces the frozen T binary64 forward assembly or serves as the current primary solver. Relabeling the checker as the forward would also lose solver independence. There is no switch in [the forward entry point](../forward.py) to select an already audited reference path. A thread limit, forcing a different CPU dispatch name, or changing the client's compiler flags cannot certify or recompile loaded libraries.

To retain the physics and existing source-level driver, prepare **new** pinned environments with reference BLAS/LAPACK compiled without fast math or contraction (including their callees, no fused assembly kernels); link both NumPy and SciPy explicitly to those providers. Cover NumPy ufunc dispatch and the actual transcendental paths as well, particularly `exp` in both assemblies. On cake provide matching MPFR/GMP development files and expose the existing Fortran toolchain; on tosh provide the missing Fortran compiler for C. Alternatively, develop a separate audited scalar binary64 assembly and primary band solver under strict flags, preserving M03/AV18 formulas, bank, grids, precision and endpoint rules, and keep the verifier independent. That alternative is a new implementation, not evidence for v1b.

For either route, retain source/recipe digests and effective flags, verify linkage and dispatched hot functions on both hosts, register the changed identity/implementation, and repeat the full synthetic preflight before seeking a seal. No installation, change of operator, or run modification was made here.
