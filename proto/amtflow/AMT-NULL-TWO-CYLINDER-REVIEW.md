# AT248 · independent audit of infinite-cylinder residence

## Freeze

Audit [AT248](AMT-NULL-TWO-CYLINDER.md), working-tree blob
`c8b9c2d4e3d0c6b7bf4155235b4993a25b8d6092` at HEAD `7d2d72f`.
Reconstruct the graph Jacobian, pressure and reciprocal currents for
both actions. Reject a lost multiplier, derivative, constraint or
endpoint term. Derive the transverse bound including zero frequency,
dyadic overlap and the bath moment limit; check separately what it
forces about tails. Analytic only, under the [AT247](AMT-NULL-TWO-BAND.md)
hypotheses and [relativistic admission](../../.tasks/task-shatter-relativity.md).

## Verdict · pass for the moment bound, both actions

For global smooth solutions in the uniformly weak [AT236 chart](AMT-NULL-TWO-VIRIAL.md)
with positive finite conserved work, the stated cylinder inequality
follows. The bare divergence shortcut fails. No small total work,
common graph time or uniform bound on the potentials is needed.

### Current and multiplier

Write `q=1−2a`, `J=cq`. The forward time row is `(J,−2cg)`;
the inverse row is `(1/J,2g/q)`. Thus `B=√2(g+2ag/q)` and
`q²H²=q²−6a²+2|g|²=m⁻²`. Both q and J stay positive. The
spatial identity and fiber monotonicity give a global inverse on
the image of the slab. Testing against a pulled-back scalar gives

    T(π,j)=(π−2g·j/q,j/J),    div′ T(π,j)=(∂tπ+div j)/J.

This identity holds even for a current with a source. For pressure
the new density plus one is `m(1+a+2|g|²/q)`. Its graph pieces are
`kA/H=3ma` and `(1+|B|²)/H=m(q+2|g|²/q)`. The flux is
`−mg/J=−(k+A)B/H`, since `k+A=k/q`. Writing the graph energy
density as `H+A²/H−1` makes the cancellation explicit:
`H_τ=−AA_τ/H+B·∇A/H`. The energy flux `−AB/H` then leaves
`A L`, so the original pressure divergence is `J(k+A)L=L/√2`.

In the [fixed G chart](AMT-NULL-TWO-ESCAPE.md), let S be zero or
the positive-sign function **subtracted** in [AT235](AMT-NULL-TWO-SUBTRACTION.md).
With p,r the two covectors, the extra currents before T are

    N_p − h N_F r − S_p,       h N_F p − S_r.

Here `N_p` holds F fixed and `F=G−h p∧r`. The opposite wedge signs
come from antisymmetry; the gauge effort retains `N_F`. Both N and
S start at degree four. Thus each transformed remainder C is at
least cubic, with first state derivative `O(d²)`. For `f=q/k`,

    L=−f div′ C=−div′(f C)+C·∂′f.

The last term is not dropped. The graph flux corrections also start
at degree three. In V variables the time-density map to
`(π_i,g_i,D,b)` has diagonal derivative `(3,3,Id)` at rest
(rates first), hence uniformly bounded inverse nearby. The evolution
therefore controls `|∂t V|` by `C|∇x V|`. This closes every graph
derivative and the physical Maxwell curls of the cubic effort
corrections at cost `O(d²|∇x V|)`.

### End surfaces and modes

For bath window w, the two extra acoustic residuals are

    w′(A/J−2g·B/q),       w′(B/J−2g A/q).

Zero trace prevents surface measures on extension. The extra curl
is `w′(2g/q)×B=0`; the second residual above need not vanish.
The bath Maxwell window is spatially constant. All endpoint terms,
including spatial derivatives of w, cost `O(√𝓔)` in spacetime L²
by `dτ dy=J dt dx` and conservation on the two unit strips.
At nonzero frequency with direction n, sign σ selects `B=−σn A`
or `D⊥n, b=−σn×D`. These exhaust the constrained spaces, with
orthogonal signs and no L² atom at zero.

### Restriction and limits

Put `λ=ω−σr`, `G₀=λF`. At fixed axial frequency ξ and ω,
the transverse integral of `(s²+λ²)⁻¹` on `r≤M` is at most
`2πM ∫ℝ (s²+u²)⁻¹ du=2π²M/s` for `s>0`, since the radial
measure is `2πr dr` starting at `|ξ|`. Weighted Cauchy–Schwarz,
disk area and Plancherel in the unrestricted variables give
`C R² M(s‖F‖²+s⁻¹‖G₀‖²)` for squared residence on that support.
Minimize in s (limits for zero norms). Use `M=1/R` at low r.
Above it, `|λ|≥r/2` costs at most `4R²‖G₀‖²` globally.

On each remaining shell `K≤r<2K`, `K/2<|ω|<3K`, hence at
most three dyadic K contribute at a fixed ω. Disk restriction
preserves ω support. Temporal Plancherel on the whole extended
block therefore permits summing **squares** with factor three.
Using `M=2K`, the sum costs `C R²‖rF‖‖G₀‖` by sequence
Cauchy–Schwarz. Finite partial sums converge in L² before and
after disk restriction.

Set `ε=T^(−1/2)`, `Q=d²Ω_T+ε`. Returning each block separately
to the same bath disk, quadratic work comparison yields

    P_R(T) ≤ 2/T + C[R Q + R² Q² + R²(Ω_T+ε)Q].

For finite Ω take limsup first at fixed R,d; `d⁴≤d²` gives AT248.
If residence stays positive, `d R Ω` cannot tend to zero even
along a subsequence. The moment uses bath V throughout: integrate
`2K` up to each physical `|k|` before limsup. For illustration,
spectral weight δ at `|k|=1/(R d √δ)` alone pays the required
moment scale as δ vanishes. This is a limitation of the inference,
not an example solution. Axial motion leaves the cylinder invariant;
the estimate neither determines signal speeds nor proves trapping.
