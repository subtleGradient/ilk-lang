# Theory machines as ILK packages

Ports of the Python property machines in [machines.md](../theory/machines.md) into ILK packages, with
operation counts (gas) and wall time measured against the Python reference. Gate 3 of the
[calculator planning gates](../decision-records/calculator-planning-gates.md) applies throughout:
**a port that matches the Python establishes fidelity, not physical accuracy.**

## 1. `hlike`: hydrogenic-1s (machine #0), done, a control

Package: `proto/hlike.ilk/` (`spec.ilk`, `hooks.py`, `impl/c99/`). Reference:
[`hydrogenic_1s.py`](../theory/machines/hydrogenic_1s.py) `e_bind_ev`, loaded by path from `hooks.py`.

This is a control and not a physics result. The machine is the point-Dirac 1s formula times the reduced mass
factor, so agreement with experiment is expected by construction and the residuals measure only the omitted terms.

### Columns

| column | what | evidence (`\ev`) |
|---|---|---|
| `h1s` | one (Z, N) → `[status, lo, hi]` words of the binary64 eV value; `[1,0,0]` where Zα ≥ 1 | 128 edge (Z, N) incl. Z = 136, 137, 138, 150, plus 256 nuclides drawn from the 3,557 cards; **tol 0 (bit-exact)** |
| `h1s_gas` | the same, metered: add/sub, mul, div, cmp, int, libm | the 128 edge cases; words bit-exact and counts exact |
| `h1s_grid` | every 1 ≤ Z ≤ zm, 0 ≤ N < nm (the timing workload) | zm ∈ {1, 118, 140} × nm ∈ {1, 178}; tol 0 |

`zm=118, nm=178` covers every card's (Z, N). `zm=140` also covers Z ≥ 138, where the law is undefined.

### Outcomes (2026-12-07)

| check | result |
|---|---|
| `python3 ilk/ilk.py align proto/hlike.ilk` | aligned: 3 columns, c99 base complete |
| `ilk check` on **tosh** (linux-x86_64, gcc 16.2.1, toolchain `0a81476bc686`) | **PASS** all 3 cells: 384 / 128 / 6 cases, worst excess 0 (bit-exact). About 0.1 s per cell |
| `ilk check` on **cake** (darwin-arm64, Apple clang 21.0.0, toolchain `006bc434c892`) | **PASS** all 3 cells: 384 / 128 / 6 cases, worst excess 0. ≤ 0.1 s per cell |
| negative control (tosh, not merged into the ledger) | Writing `mu_m * (m_e * 1.0e6) * (…)` instead of the reference's left-to-right `mu_m * m_e * 1.0e6 * (…)` fails all three cells. At Z=1, N=0 the low word is 1877491352 where the reference gives 1877491351: one ulp. A tol-0 check catches reassociation. |
| gold | not checked (no NumPy venv on gold; it isn't needed for this control). The Python bench ran there because it is light |

Records: `proto/ledger.json`, `hlike:{h1s,h1s_gas,h1s_grid}/c99@{linux-x86_64,darwin-arm64}`, and `bud` keys
`hlike:h1s_grid zm=118 nm=178 @…`. `hooks.py` declares the machine and its card JSON as `law_sources`, so if
either file is regenerated, the cell hashes change and the cells need a new `check`.

### Gas (operation counts; exact, checked by `h1s_gas`)

| case | add/sub | mul | div | cmp | int | sqrt |
|---|---:|---:|---:|---:|---:|---:|
| per (Z, N), Zα < 1 | 4 | 7 | 2 | 1 | 0 | 1 |
| per (Z, N), Zα ≥ 1 (undefined) | 0 | 1 | 0 | 1 | 0 | 0 |
| `h1s_grid` 118×178 (21,004 evals, all defined) | 84,016 | 147,028 | 42,008 | 21,004 | 0 | 21,004 |

The Python reference performs the same binary64 operations in the same order, which is why the results agree bit
for bit. Its interpreter overhead was not metered; the wall time below shows its cost.

### Wall time: C cell vs Python reference, same workload (118×178 grid, 21,004 evaluations)

C: `ilk bud proto/hlike.ilk` (one ctypes call over the whole grid, 3 warm-up runs, median of 15). Python:
[`hlike_bench.py`](hlike_bench.py) (`e_bind_ev` in a loop, 3 warm-up runs, median of 15).

| host | Python ref | C c99 cell | per eval (Py → C) | ratio |
|---|---:|---:|---:|---:|
| cake (M4, macOS 27, Python 3.14.10) | 2532.6 µs | 26.1 µs | 120.6 ns → 1.24 ns | ≈ 97× |
| tosh (i7-7700K, Python 3.12.16; **load ≈ 10.7 on 8 CPUs** from other lanes during the run) | 9125.3 µs | 77.0 µs | 434.5 ns → 3.67 ns | ≈ 119× |
| gold (M1 Air, Python 3.14.10; Python only) | 4405.4 µs | not measured | 209.7 ns → — | — |

The 3,557 card nuclides alone take 438.5 µs (cake), 1576.8 µs (tosh) and 752.6 µs (gold) in Python. The machine's
full run (CSV read, JSON write) takes under 0.1 s, so the port buys **no practical speed**. The speedup is a fact
about interpreters, not a reason to port.

### Numerics of the reference (which the port inherits bit for bit)

- All 3,557 published cards equal the machine's value at the 9 significant digits the machine prints (0 mismatches;
  `hlike_bench.py`, all three hosts).
- `1 − sqrt(1 − (Zα)²)` cancels at low Z. Against the cancellation-free form `(Zα)²/(1 + sqrt(1 − (Zα)²))`
  (`hooks.closed_nr`), the reference's largest relative difference is **7.59e-13** (Z=1, N=5). That is far below
  the printed 9 digits and far below any physics residual. A bit-exact port reproduces this rounding error rather
  than removing it; a more accurate C would fail the tol-0 contract. This is the fidelity-vs-accuracy split in
  miniature.

### Reduced mass (upstream #109, Q18)

In #109, Binyamin confirms that every one-electron ion uses the two-body reduced mass
μ_e = m_e·M_nuc/(m_e + M_nuc), i.e. μ_e/m_e = (1 + m_e/M_nuc)⁻¹, for all (Z, N). **The Python reference and the
port apply it identically.** The Python computes `mu_m = 1.0 / (1.0 + M_E / m_nuc)` and then
`E = mu_m * M_E * 1.0e6 * (1 − sqrt(1 − za*za))`. `_h1s.h` evaluates the same expression in the same order, and
the bit-exact PASS on both hosts over the whole grid confirms that. Algebraically, `mu_m * M_E` = μ_e. One reading
remains this project's own: M_nuc = Z·M_p + N·M_n from the monograph's five constants (gap-fill A21), with no
nuclear binding defect. #109 writes M_nuc(Z, N) without saying which mass. Changing it would change the reference
first; the port would follow.

### Not done / open

- **Finite nuclear size (optional follow-on, not in the port).** #109 (Q19) allows
  ΔE_FNS(nS) = (2/3)(Zα)⁴/n³ · μ_e c² · (r_E/λ_C,e)², λ_C,e = ħ/(μ_e c), using the theory's own r_E(Z, N). That
  needs r_E as an input for every nuclide (an `in` array or a second reference). It belongs in the Python machine
  first, as a labelled variant beside the point-nucleus control, then a new column. QED/Lamb and hyperfine stay
  outside the theory (#109) and are reported as theory error.
- No gold `check`, no CPU tier beyond c99, no `build` (nothing consumes the binaries).
- Python interpreter operations are not counted; "gas vs Python" here means the same binary64 operation counts
  plus measured wall time.

## 2. Which machine to port second

**Recommendation: the hyperradial solver core of `alpha-gas-0plus` (machine #2), with V(R) as an input array, not
built in. Port it only as a fidelity and convergence tool, after the gate-1 projector reading is recorded.**

Why this one:

1. **It is the live machine where compute is the bottleneck.** Its held-out batch took 78 min wall on tosh,
   five n in parallel. Almost all of that was dense complex diagonalization at K ≤ 20 (alpha-gas.md §3). Gate 2 and
   the M05 follow-up ask for box-size and mesh-spacing sweeps, and the gates keep the O/Ne/Mg results as regression
   tests. Each of those multiplies that solve. The stdlib machines (alpha-bond, cluster-rotor,
   odd-block-moment) run their whole roster in about 0.1 s or less. A port of any of them would repeat what `hlike`
   showed (bit-exact, ~100× on a workload that already takes milliseconds) and teach nothing new. block-bond v2
   is costly (annealing and L-BFGS per nuclide), but it fails all four preregistered criteria and its
   interaction is the part in question.
2. **It forces the first tolerance-based ILK contract.** An eigen-solve can't be held bit-exact against
   NumPy/SciPy. The `\ev` must state a rel/abs tolerance derived from the solver's convergence, which is exactly
   what gate 3 demands ("only after its inputs and error tolerance are explicit"). `hlike` could not exercise this.
3. **It has a frozen reference.** Prereg `990ec1a`; `alpha_gas.py` sha256 `ecba3459…` unchanged since then (per
   [alpha-gas.md](../theory/results/alpha-gas.md)).
4. **Taking the potential as an input keeps it model-neutral.** It can run the published V_BO, each projector
   reading, and a spectator-dependent variant with the solver held fixed. That is the (a)/(b)/(c) comparison the
   gates ask for, without baking a failed interaction into the kernel.

Caveats stated plainly: alpha-gas **fails** the held-out n-trend (²⁰Ne–²⁸Si sink below threshold). A faster
solver doesn't change that, and gate 3 says a faster implementation of a failed fit doesn't answer the
scientific question. The port is worth doing only as the instrument for those convergence and variant tests, not
as a result. The trinucleon form factor, being built by another worker, is the gate-3 first build and is not
considered here. If its folded-density integral turns out to be reused by other machines, it may become the better
second port; that decision belongs to its owner after its prereg comparison.
