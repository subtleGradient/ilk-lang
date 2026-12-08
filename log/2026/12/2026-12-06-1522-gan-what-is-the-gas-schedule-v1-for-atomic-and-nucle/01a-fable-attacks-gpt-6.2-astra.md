<!-- claude-agent/fable#high · attack · ses_db2f36789ffetc7YvSxsD6HKGr · 306 s -->

**Three objections block acting on this plan: its anti-lookup rule does not stop a disguised lookup, its gas-to-tolerance figure depends on who writes the search grid, and its ILK mapping meters nothing and gives no command for checking gas across hosts.**

All numbers below come from throwaway pure-Python `python3 -c` runs on this host; I have not confirmed which host that is. There is no NumPy here (`proto/.venv-ref` is absent), so I could not run `ilk align`/`check`. Nothing was run on cake or tosh.

## What the plan gets right

- **Predictions.** N=4095 is the first grid point that passes (relative errors 6.1e-5, 1.5e-5 and 7.6e-5 on 1s, 2s and the gap), and N=2047 fails. The 262,080 pivot visits are exact. An instrumented float class counted 524,096 add/sub, 262,016 divides and 262,080 compares, giving 1,834,240 solve gas.
- **Ritz challenger.** The matrix elements are correct (I re-derived them). Only m=10 passes; m=8 misses on 2s at 1.9e-4.
- **Citation.** arXiv:1107.3101v1, submitted 15 Jul 2011, gives 2 466 061 413 187 035(10) Hz for the hyperfine centroid (fetched from export.arxiv.org today).
- **ILK reading.** `SIG_PARAM` (`ilk/ilk.py:240`) has no f64 array type, and `run_cell` checks `abs + rel·|want|` (`:2033`).
- **Design choices.** Gating each level as well as the gap, charging one cold request, counting double-double by its constituent operations, and keeping library work off the exact leaderboard are all sound. Dropping Dirac for v1 is defensible.

## BLOCKING

### B1. The anti-lookup rule has no executable criterion, and a disguised lookup wins the plan's own workload

The Ritz basis `r·e^{-a r}` with `a = {1, 0.5, 0.49}` passes the frozen case at **389 gas**. It gets 1s exactly, 2s to 4.1e-5 and the gap to 1.4e-5, in one Jacobi sweep. The comparison:

| Method | Gas |
|---|---:|
| Embedded 3-function basis | 389 |
| Plan's finite-difference solve, N=4095 | 1,834,240 |
| Plan's 10-function Ritz | 2.1e5 in my harness, which hit the 30-sweep cap (see B2) |

The exponents are the answer: they are Z/n for the two requested states.

The plan's rule cannot classify this. "A general analytic formula is admissible; an answer literal disguised as a constant is not" does not say which side `a = Z/n` falls on. The post-freeze challenge with changed quantum numbers has no stated pass criterion, and `a = Z/n, Z/n − 0.01` survives it anyway.

The plan's own 0.13–3.7 range also brackets the known exponents and its size was chosen on a grid. That makes it a "fitted coefficient set" with no declared build debit, so by the plan's own sentence the third method has unknown construction cost and no rank.

The plan's own falsifier is "reject v1 if a hidden table wins". As written, v1 cannot tell whether that has just happened.

**Fix:** hydrogen cannot test anti-lookup, because the closed form is public. The case needs a hidden-parameter challenge. For example, a screened potential `−e^{−μr}/r` with μ drawn after the code hash is frozen, judged against an independent high-resolution reference. The same configuration must pass every challenge draw, and gas is reported over the set. Configuration constants may depend on case inputs only through source-visible formulas.

### B2. "Minimum accepted total on that grid" measures the grid author, not the method

The plan fixes the 64-bohr box and 32 bisections outside the search grid. Keeping the same step h=1/64 but using a 20-bohr box and 16 bisections passes all three gates (4.6e-5, 6.1e-5, 4.1e-5) at **286,336 gas**. That is 6.4 times below the plan's on-grid minimum, from two knobs the grid omits. This is a single pass with a thin margin (about 6e-5 against 1e-4), not a mapped optimum.

The Ritz stopping rule is a second unpriced knob. The plan says "30-sweep limit and residual check" but gives no threshold. In my harness the same m=10 matrices stopped after 6 sweeps in one variant (symmetrised, off-norm² below 1e-26). In the instrumented variant, which was not symmetrised, they ran to the 30-sweep cap at 207,251 gas. I did not isolate the cause; the point is that the unspecified rule moves gas by about five times.

Together these put the finite-difference-to-Ritz ratio anywhere from about 1.4 to about 40, where the low end is my estimate that a 6-sweep Ritz run costs roughly 45,000 gas. The plan's own revision trigger, "rankings reverse under modest repricing", is much smaller than this effect.

**Fix:**
- Every cost-bearing knob (box, bisection count, stopping threshold) is either in the preregistered grid or derived from the tolerance by a stated rule.
- Receipts are open to supersession: anyone may submit a cheaper passing configuration of the same method under the same case hash.
- Report gas at two or more tolerances, for example 1e-4 and 1e-6. A second-order grid method and an exponentially convergent basis method will not keep the same ratio, so a single-tolerance ranking says little.

### B3. The ILK mapping meters nothing, rejects counter columns on a wrong premise, and names no gas check

- **Wrong premise.** The plan keeps gas as a sidecar, "not floating column outputs". But `SIG_PARAM` accepts `i32` arrays. `run_cell` allocates i32 outputs (`:2006–2008`), widens them exactly and compares at `tol abs 0, rel 0`. Integer counter outputs are therefore checkable today, per tier and per platform, hashed into the ledger and merged home by `tools/ilk-remote`. The ceiling is 2³¹−1 per counter; the largest count here is 524,224.
- **No carrier or checker for the sidecar.** It has no file name, format, checker or ledger identity. `ilk-remote` fetches only `proto/ledger.json` unless given `--fetch PATH`. "Replay the two-method case serially via `tools/ilk-remote`" names no command. The task's done-when ("shows deterministic gas … across available tiers") therefore has no executable check in this plan.
- **The example column is not a metered kernel.** `radial_grid` has no data-dependent path, so ILK would certify only `r = (i+1)h`.
- **The real kernel fits ILK 0.2.** I believe a Sturm-count column can be written with no ILK change. Bisection midpoints on [-1,0] are dyadic, so the shift can be passed as an `int`:

```text
-- col sturm_count : out i32 cnt[1] · out i32 gas[8] · int N · int k
\law    cnt[:1] = sturm_ref(N, k)[0]
        gas[:8] = sturm_ref(N, k)[1]
\ev     rand 24: N ∈ {255, 1023, 4095}; k ∈ {...} · tol abs 0, rel 0
```

Here x = −k/2³² and `sturm_ref` is a `law_helpers` hook. I read this against `parse_sig`, `parse_ev` and `run_cell` but did not run it. I also did not confirm that `np` is a name in the law namespace, which the plan's own block needs.

That gives the determinism law as a `\law`, which was the orchestrator's prior and which the plan discarded without a valid reason.

## MINOR

1. **The empirical gate is unreachable on the plan's grid.** Against Parthey, the infinite-mass 1s–2s value is off by +5.35e-4 and the reduced-mass value by −9.3e-6. I used R∞c and mp/me from memory (CODATA 2022); the result is insensitive at this level. A numerical method accepted at 1e-4 is about eight times coarser than the reduced-mass theory's real residual. The grid's best point, N=8191, reaches only 1.9e-5. The "later physical comparison" needs a tolerance near 1e-6 and so N of roughly 36,000 by h² scaling. This supports the two-tolerance fix in B2.
2. **The determinism law is too weak for one path and unexamined for the other.**
   - The finite-difference/Sturm path uses only add, subtract, multiply, divide and compare. With contraction off, IEEE-754 makes it bit-identical on x86-64 SSE2 and AArch64. Requiring bit-equal eigenvalue brackets as a hex digest is a free and stronger falsifier than "within case tolerance".
   - The Ritz exponents come from `exp`/`log`, which no libm guarantees to round correctly. Last-bit differences across hosts can flip a convergence test and change the sweep count. I could not test this (one host, no NumPy). The fix is to emit the derived constants as hex in the receipt and compare them across hosts first, or to generate the exponents by multiplication from a frozen ratio.
3. **Jacobi needs a frozen zero-off-diagonal guard**, as the Sturm pivot has. Exact zeros occurred in my runs (16 times at m=10) and an unguarded rotation divides by zero.
4. **Charging computed padding lanes makes SIMD parity unreachable** for any padding vector tier, since every N on the grid is odd. Say outright that padding tiers get their own receipt.
5. **The first workload does not test whether gas is informative.** The closed form is about 10 gas against 1.8e6, and the only close comparison (finite difference against Ritz) is deferred by "start with methods 1–2". Method 1 is also graded against itself.
6. **"Material work shifted to unpriced conversions" has no threshold.** Record integer and conversion counts at price 0 so a reviewer can see it.

VERDICT: BLOCKING
