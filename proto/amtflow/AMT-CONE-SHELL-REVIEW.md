# Independent audit of AT140 relative shell concentration

## Analytic freeze

Test [AT140](AMT-CONE-SHELL.md) against the hypotheses inherited
through [AT139](AMT-CONE-INTERIOR.md). Require identification of
the launch and exceptional-time traces, cancellation of the free
slope without a global skew pairing, and a proof excluding affine
mass drift. Recompute the two kernels and bound energy and pressure
separately, including the far cutoff and the order of limits. Check
shell boundaries and the distinction between radial concentration
and causal or dynamical claims. Fail any step requiring extra data
or an unjustified uniform limit. Analytic only.

## Verdict · passes at `ff9401a`

The relative-shell limit holds for every canonical trace in the
late-time limit. One qualification about “allow nonintegrable
outgoing launch momentum” appears below: absence of an input
bound does not imply such radial data admit a global solution.

### Launch and the free slope

Use the [flat PP stress and slab bounds](AMT-CONE-RESIDENCE.md#1-statement-and-scope)
on the forward half-line and the [whole-current boundary law](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
at O. For compact smooth ψ, put `D=∫∂ᵢψ Jⁱ⁰`,
`H=∫∂ᵢψ J⁰ⁱ`, `H₀=∫∇ψ·dj₀`. Testing the energy equation
with ψ and the spatial equations with its gradient gives

    A(t)=ρ₀(ψ)+∫₀ᵗ D,       H(t)=H₀+∫₀ᵗ C,
    D+H=2B,                 C=∫∇²ψ:S_sp.

These are absolutely continuous representatives for A and H:
the local integrability includes zero, and the boundary terms
fix both constants. Spatial skew drops out of C. In particular
the free slope is `−H₀`, not the initial energy flux. The
[AT138 measures](AMT-CONE-PEAKS.md#1-a-peak-costs-spacetime-energy-even-when-the-skew-is-large)
give this same A by continuity, including exceptional positive
times; their masses are at most E. No continuity of total mass
has yet been assumed.

Integrating `D=2B−H` gives

    A(t)=A(0)−tH₀+2∫₀ᵗ B(s)ds−∫₀ᵗ (t−s)C(s)ds.

Subtract the endpoint chord on `[0,L]`, `L>0`. The B kernel
before the factor two is `1−T/L` before T and `−T/L` after,
of absolute integral `2T(1−T/L)`. The C kernel is
`s(1−T/L)` before T and `T(1−s/L)` after, nonnegative with
maximum `T(1−T/L)`. Both corrections vanish at either endpoint.
The cancellation precedes **every** spatial limit.

For an expanding compact cutoff at N the corrections cost at
most `c(1/N+T/N²)∫₀ᴸ∫(ρ+p)`. At fixed L this vanishes.
Bounded convergence on each finite trace gives
`M(T)−M(0)=(T/L)(M(L)−M(0))` for total mass M. Let L grow
at fixed T: `0≤M(L)≤E` kills the slope. This step needs neither
the incoming budget nor the pressure estimate over infinite time.

### Tightness and order of limits

Take a smooth exterior profile in `[0,1]` as in AT140. For
`N>2L` the added outer cutoff has disjoint derivative support,
so its errors vanish by the same fixed-slab estimate. Equivalently
subtract the compact complementary profile from constant mass.
Write `a/L,b/L²` for gradient and Hessian nuclear norm bounds.
On `L≤r≤2L`, use `|m|≤ρ+p/2`, `‖S_sp‖op≤ρ+p`. With
`P(L)=∫_{t≥0,r≥L} p/r`, the costs are

    later endpoint       E₀ T/L
    twice B              4a E₀(T/L)(1−T/L) + 2a P(L)
    C                    b E₀ T/L + 2b(T/L) P(L).

The initial term is at most `ρ₀({r≥L})`. In particular the B
energy cost uses kernel cancellation in the sense of its small
absolute integral, not a sign assumption on m. The stationary
[AT137 pressure budget](AMT-CONE-LAUNCH.md#3-keep-the-pressure-term)
makes `P(L)→0`; slab integrability alone would not justify this.
The [solenoidal subtraction](AMT-CONE-PEAKS.md#3-which-initial-current-matters)
is valid before cutoff removal because H₀ tests a compact gradient.

At fixed `K>2`, `L=KT/2` leaves exterior limsup at most
`2(1+4a+b)E₀/K`. The [AT139 all-time bounds](AMT-CONE-INTERIOR.md#3-logarithmic-time-control-to-all-late-times)
cover both closed regions `r/T≤1−δ` and `1+δ≤r/T≤K`;
the fixed shift b in AT139 is negligible at fixed positive gap.
Only now send K to infinity. This covers atoms at both excluded
edges. For a bounded continuous test of the ratio, the remaining
error is bounded in limsup by E₀ times its oscillation near one,
which vanishes with δ. No angular limit, fixed width, support
speed, existence or evolution law follows in this launch frame.

### Scope nuance · outgoing radial variation

In fact the residual launch measure j after allowed subtraction
has finite **positive radial** variation too. To see this, take a
smooth radial ψ vanishing outside `2L` with radial derivative g
in `[0,1]`, zero near zero, increasing to one by ε, one through L,
then decreasing with `|g′|≤c/L` on `[L,2L]`. Thus `|ψ|≤2L`.
In the uncorrected formula at `t=L`,

    ∫g n·dj = (A(0)−A(L))/L + (2/L)∫₀ᴸ B
              − ∫₀ᴸ (1−s/L) C(s)ds,     n=(x−O)/r.

The first two terms are bounded above by `c(E+P(0))` since
`1/L≤2/r` on the support of g. The Hessian has eigenvalues
`g′,g/r,g/r`; only the outer annulus can contribute negatively
to C because `S_sp≥0`. Its cost obeys the same bound. Adding
the incoming variation therefore bounds the positive radial
variation on `[ε,L]` uniformly. Exhaust `r>0` (n is zero at O).
This concerns the normal trace of the **whole** current modulo
the subtraction, not total vector variation or a separate skew
trace. AT140 does not need this consequence for interpolation.
