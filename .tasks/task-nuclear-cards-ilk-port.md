---
id: task-nuclear-cards-ilk-port
level: low
status: done
blocked_by: []
---

# Port working theory machines into ILK with gas and time

Done when its results file (or [`nuclear/ilk-machines/README.md`](../nuclear/ilk-machines/README.md) for the port) reports outcomes with
evidence, including failures, and any prediction's prereg commit precedes its comparison.

## Evidence

Scope taken: one package, `proto/hlike.ilk` (machine #0 hydrogenic-1s), as a fidelity control. No prediction
was made, so no prereg applies. Report: [ILK machines README](../nuclear/ilk-machines/README.md).

- `python3 ilk/ilk.py align proto/hlike.ilk`: aligned (3 columns: `h1s`, `h1s_gas`, `h1s_grid`; c99 complete).
- `ilk check` PASS, bit-exact (tol 0), 384/128/6 cases, on tosh (linux-x86_64) and cake (darwin-arm64).
  Ledger records `hlike:*`. Gold was not checked.
- Negative control: a one-line reassociation mutant fails all three cells by 1 ulp (tosh, not merged).
- Gas per defined evaluation: 4 add/sub, 7 mul, 2 div, 1 cmp, 1 sqrt (exact, checked).
- Wall time on the 21,004-evaluation grid: Python 2532.6 µs vs C 26.1 µs on cake (~97×); 9125.3 µs vs 77.0 µs
  on tosh (~119×, host loaded). The port buys no practical speed: the machine already runs in under 0.1 s.
- Reduced mass (upstream #109, Q18) is applied identically in the reference and the port. FNS (Q19) is noted as an
  optional follow-on, not implemented.
- Second-port recommendation: alpha-gas hyperradial solver with V(R) as an input, as a convergence and fidelity
  tool only (README §2).
