<!-- openai/gpt-6.2-astra#high · revise · ses_db2eebc22ffeCnyqjkwIJ4gPe5 · 115 s -->

### Objection ledger

- **B1 — conceded on lookup; rebutted on analytic knowledge.** Public hydrogen alone cannot distinguish computation from memorization. A basis derived from \(Z/n\) is legitimate *model-informed* work, not evidence of a general eigensolver. Separate calibration from a blinded generalization test; give fitted artifacts an explicit debit.
- **B2 — conceded.** The reported 20-bohr, 16-bisection counterexample invalidates a method-wide minimum, not the 64-bohr receipt. Search box, spacing, and iteration count independently. Publish supersedable upper bounds at two tolerances.
- **B3 — conceded and fixed.** `run_cell` supports exact small `i32` outputs. Use a metered Sturm test column **and** a whole-case receipt; provide a fetch and comparison command.
- **Minor 1–6 — fixed.** Separate numerical and empirical gates; require bit-identical portable brackets; remove host-libm exponent generation; guard zero rotations; distinguish padded tiers; require two numerical competitors before claiming the meter discriminates; expose zero-price work. I have not independently reproduced the attack’s timings, fitted-basis costs or convergence results.

### Decision: `gas/1`

Gas prices **executed logical scalar numerical operations** in an identified algorithm. In owned code, increment checked counters on the executed path, or add actual trips × audited body vector for a uniform loop. Include rejected steps, convergence tests and retries. Iteration count alone is not a price.

| Primitive | Binary64 gas |
|---|---:|
| Add, subtract, multiply | 1 |
| Fused or unfused multiply-add | 2: one multiply and one add |
| Divide, square root | 4 |
| `exp`, `log`, `sin`, `cos`, general real `pow` | 32 each; retain name |
| Numerical comparison, min/max selection | 1 |
| Abs, negate, conversion, control/index arithmetic, branch | 0 |
| Memory traffic, allocation, I/O, synchronization | 0 |
| Iteration, callback, kernel entry | 0; report counts |

Count evaluated lanes, including computed padding. Store phase × kernel × operation × **working precision**, plus logical conversions, integer work by purpose, iterations and input bytes. Don’t count the accountant. Integer/bit manipulation implementing numerical arithmetic, conversion-based arithmetic and unlisted special functions are **unsupported**, not zero-cost substitutes.

Binary32 costs ½; binary64 costs 1 times the table. Expand owned double-double into actual binary64 primitives. For opaque arbitrary precision, record actual working bits including guards; price recognized arithmetic at \(\max(1,p/53)^2\) times binary64 in a **modelled** track. Unknown guard precision means unknown cost. These are conventions, not speed ratios.

Whitelisted elementary calls are indivisible primitives. For LAPACK, SciPy controllers or `mpmath`, exact-track credit requires audited version, algorithm, dimensions and sufficient path information to reconstruct executed counts. Otherwise separate counted callbacks from internal work, recording version, options and either a named size/iteration formula with estimated subtotal, or `unknown`. Never double-charge callbacks. Any estimated or unknown work precludes an exact-total ranking. Keep raw vectors for repricing.

### What qualifies for comparison

One cold request pays **setup + solve**. Setup derives constants, grids, nodes, tables and matrices; solve returns the requested units. Reading allowed data costs bytes/time but zero arithmetic. Debit reproducible construction of problem-specific cached or fitted artifacts, including fitting against answers; otherwise label `lookup/unranked`. Only a declared batch amortizes setup. Search expense is disclosed separately, not erased or charged on every subsequent solve.

Freeze workload, units, allowed inputs, reuse, tolerance, reference and checker hashes separately from submission/configuration hashes. For each tolerance report the **least gas observed among submitted passing configurations**, all trials and failures, not “the cost of the method.” New preregistered configurations can supersede that upper bound. Compare theories only against the *same external gate*.

Public Coulomb results are calibration only. Require a source/input manifest, no solver access to references, and classification as analytic, model-informed basis, generic discretization or lookup. For a **general solver** claim, freeze code/configuration before revealing eight distinct seeded screening parameters \(\mu=k/2^{20}\), \(0.005\le\mu\le0.03\), for \(V=-e^{-\mu r}/r\) in atomic units. Same configuration must pass both levels and gap on **every** draw; score sum of eight independent cold requests. Commit seed hash first, publish seed afterward; superseding challengers need fresh common draws for head-to-head claims. Use independent high-precision radial shooting references cross-checked with box/precision refinement and a second discretization to within tolerance/10; unresolved reference means no score. This tests generalization, not intent: no finite challenge proves absence of lookup.

### First replay

Infinite-mass nonrelativistic point hydrogen, \(1s,2s,E_{2s}-E_{1s}\), Hartree. Require each relative error ≤\(10^{-4}\), separately \(10^{-6}\). Analytic reference \(-1/(2n^2)\) gives gap \(3/8\); the closed-form implementation costs order ten operations and is a harness control, not independent confirmation.

- **Grid:** Dirichlet endpoints, centered radial differences; search \(R=\{20,32,64\}\), \(h=2^{-j}\), \(j=4,\ldots,10\), \(N=R/h-1\), and 16, 24, 32 bisections per level on `[-1,0]`. Return bracket midpoint. In Sturm recurrence replace \(|p|<2^{-450}\) by \(-2^{-450}\) before sign count/division. At \(R=64,h=1/64,32\) steps there are exactly 262,080 pivot visits and 262,016 recurrence divides: order \(10^6\) solve gas, **not** a measured minimum.
- **Ritz:** use \(r e^{-a_i r}\), \(a_i=2^{-3}q^i\), generate by repeated multiplication, \(q=2,\sqrt2,\sqrt{\sqrt2}\), sizes 4, 6, 8, 10, 12. Charge generation. With \(s=a_i+a_j\), \(S=2/s^3,\ H=a_i a_j/s^3-1/s^2\). Cholesky-reduce, symmetrize, use lexicographic cyclic Jacobi, skip exactly zero off-diagonals. Stop after a sweep at \(\|\mathrm{off}(A)\|_F\le t\|A\|_F/100\) for target \(t\); reject nonpositive pivots, nonfinite values, 30-sweep exhaustion without convergence, or generalized residuals exceeding \(t/100\) relative to \(\|Hv\|+|E|\|Sv\|\). Expect \(m(m+1)/2\) entry pairs and \(O(m^3)\) operations per sweep. No assumed pass. Both numerical methods must pass before publishing a ratio.

Reduced mass and Dirac physics get distinct case identities. The empirical checker separately compares the hyperfine centroid in Hz to [Parthey et al., v1, 15 July 2011](https://arxiv.org/abs/1107.3101v1), **2,466,061,413,187,035(10) Hz**, with frozen conversion constants, uncertainty and preregistered empirical tolerance. A numerical pass is not a spectroscopy pass.

### ILK boundary and replay

Proposed `proto/hatom.ilk/spec.ilk` test column inside a sentence:

```text
-- col sturm_probe : out i32 cnt[1] · out i32 ops[6] · int N · int k
\in     count radial eigenvalues at shift -k/256 in the 64-bohr box; expose recurrence work
\law    cnt[:1] = probe(N,k)[0]
        ops[:6] = probe(N,k)[1]
\ev     rand 12: N ∈ {255,1023,4095}; k ∈ {16,32,64,128} · tol abs 0, rel 0
\bud    N=255 k=32 · N=4095 k=128
\cap    writes cnt ops · no globals · pre: positive N and 0 < k < 256
```

`impl/c99/sturm_probe.c` constructs the fixture and calls the **same** recurrence used in solve; `ops` covers recurrence only (add/sub, mul, div, compare, guarded pivots, visits). Full receipts also charge fixture-equivalent setup once. `hooks.py:law_helpers(np)` supplies independent binary64 `probe`. `ilk/ilk.py:1917–2035` supports the domains and exact i32 comparison; no f64 array ABI is needed. Ordinary `\ev` checks `abs + rel·|want|` around one expected value. No native arbitrary interval, acceptable set, statistical distribution, experimental uncertainty or physics label; custom golden hooks can run code, but the separate case checker owns those decisions. `\cap` documents scope; `\bud` times warm cells, not cold physics requests.

Proposed commands **after implementation**, not executed:

```sh
python3 ilk/ilk.py align proto/hatom.ilk
mkdir -p receipts
for h in cake tosh; do
  tools/ilk-remote "$h" --fetch "receipts/$h.json" -- sh tools/hatom-replay "$h"
done
python3 tools/hatom-compare.py receipts/{cake,tosh}.json
```

`hatom-replay` runs `ilk check proto/hatom.ilk --fresh`, `ilk bud proto/hatom.ilk`, then the case driver with NumPy (cake: `nix develop -c`; tosh: shared venv). JSON includes source/build/case/schedule IDs, configuration, vectors, derived constants and brackets in hex, decision digest, acceptance and timing. Compare exact vectors, paths and portable grid brackets across Python/C99 and hosts under round-to-nearest binary64, fixed order, no contraction/fast-math. Verify timed and metered decisions match. Record first divergence; padding, different sweeps or algorithms get distinct receipts, not parity. Unexplained divergence gets no portable score. Missing host is missing evidence; never dispatch automatically to gold.

Time unmetered: one fresh process through answer, split startup/setup/solve; one warm-up then 20 reset solves, synchronize through result availability, report median/min beside gas, host/OS, backend, compiler/flags, precision, threads (default one), cache and batching policy.

Reject exact scoring on overflow, parity failure, unpaid fitted data or instrumentation-dependent decisions. If either numerical method stays opaque, blinded lookup wins, or halving/doubling a price class reverses the winner, publish vectors and the limitation rather than a universal ranking. No host replay or nuclear validation is claimed.

VERDICT: REVISED
