# AT100 independent review · power and rest-space escape

## Analytic freeze

Review [AT100](AMT-ROTATION-POWER.md) (working blob
`3319571f99346a220b93aa5c41165693e2cf3bf7`) against
[AT65 §1–2](AMT-ROTATION-RECOIL.md#1-covariant-completion-and-conjugate-variables)
and [AT98 §1–2](AMT-ROTATION-DEPOSIT.md#1-coupling-work-and-the-changed-gauss-equation).
Use exact identities in flat η, smooth compatible histories, positive
regular g and homogeneous reference data on the whole initial lab slice.
Reject the field estimate for an unpaired derivative, independent source
of power or uncontrolled incoming flux. Check the normal equation and
both parts of potential compatibility. Try to trap a lifted ray before
it encounters zero data, separately on a finite slab and a uniformly
sublight future-global history. Distinguish subsystem counterexamples
from solutions of the coupled law. No simulation or admission test.

## Verdict · pass, with a local proof of field uniqueness

The zero-K conclusion holds throughout smooth evolution. The zero-deposit
conclusion holds on the stated initial interval and under the global
escape hypotheses. The two conclusions have different proofs. In
particular, [AT98's support estimate](AMT-ROTATION-DEPOSIT.md#2-why-the-new-current-does-not-widen-the-front)
is weak-state evidence. One need not extrapolate it to large loads
to prove field uniqueness.

### Moving observer

Write `H=g b`, `E=g d`. Variation of the magnetic term gives
`D^{ij}=ε_ijk H_k`, while `D^{0i}=−d_i`. Thus the derivative part
of the spatial divergence is `−D₀d−curlₑ H`; the `0ij` cyclic
derivative of K is `ε_ijk(−D₀b+curlₑ E)_k`. With
`∇_{e_a}e_b=ω^c_ab e_c`, the first divergence also contains
`ω^a_ac D^{ci}+ω^i_ac D^{ac}`. The cyclic derivative adds terms
`−K([e_a,e_b],e_c)` and cyclic permutations. These include acceleration
and spatial frame rotation, but never a bare potential or charge.
The spatial current is `−g r` even for nonzero lab deposit flux.

Consequently, with AT100's e,

    D₀e = (D₀ log g)e + H·curlₑ E − E·curlₑ H − g² d·r + O(e).

The curl pair is `D_i(E×H)^i` by the product rule alone; no commutation
of tetrad derivatives is needed.
Converting component derivatives to spacetime divergence adds only
frame traces times the current. On compact regular sets g is bounded
away from zero and at most one by AT65's algebraic equation. Hence
the connection products are bounded by a constant times e, and
`|E×H|≤g e`. This is an auxiliary estimate along a solution, not
the total stress balance. Orthogonality to b instead of r would leave
the work term uncontrolled.

For any event integrate J on shrinking lab balls centered at its spatial
position, radius `t_event−t`. Future causality gives the boundary term
`−∫(J⁰+J_space·n)≤0` in the time derivative of the integral of J⁰.
On this compact cone `J⁰≥Γ(1−|v|)e` controls e uniformly. With zero
work, Gronwall from the zero base and continuity at the tip give K zero.
This needs neither compact forcing nor a uniform bound over infinite
time. It assumes a smooth solution on the cone; it proves no existence
or coupled signal bound.

### Compatibility and extent of the history

Now D vanishes identically, so the full current equation gives
`r=0`, `w=−g k h`. The latter needs the normal row. With `R=−w u♭`,
`dR(u,X)=−Xw−w η(∇_u u,X)` for rest-spatial X. Also
`dR(X,Y)=−w d(u♭)(X,Y)` for two such vectors: wherever w survives
the material vorticity must vanish. Full closure follows from compatible
initial data since `dR+K` has zero contraction with u and zero exterior
derivative, hence zero Lie derivative. The mixed equation transports
zeros by a finite exponential along any finite smooth rest-space path.

Choose a radial outward unit n (arbitrary at the origin). Then
`|x(s)|=|x₀|+s` and `η(u,(t′,n))=Γ(−t′+v·n)`. On a global history,
unless the ray hits zero time, the excess over the support radius is
at least `|x₀|−R₀−t₀+(1−v_*)s`. Smoothness ensures continuation
over each finite segment. Once outside, h and hence w vanish. For
`k≠0`, returning to the start gives h zero everywhere and
`Q=Θ_eff div(h u)=0`. This uses the stated support hypothesis for h;
the local K proof alone does not supply it.

On `[0,T]`, smooth initial rest gives `|v|≤Ct` on the compact region
needed before exit. Thus `t(s)≤t₀ exp(Cs)` until first exit. Taking
`L>R₀+T` and `t₀<T exp(−CL)` suffices exactly as claimed.

**Future-boundary control.** Choose a smooth radial f equal to zero
near the origin and `2T` outside a large ball, with `|∇f|≤1/2`.
Set `v=χ(t)∇f` with χ smoothly rising from zero to one before `T/2`.
For `σ=t−f`, take `R=P(σ)dσ` with smooth P zero for `σ≤T/2` and
nonzero above. Then K is zero, and wherever R is nonzero,
`dσ=−u♭/Γ`, so `w=P/Γ`, `r=0`. For small P solve
`g=1−a(w/g)²` near one and set `h=−w/(g k)`. Both current rows
and compatibility hold, with compact spatial support of the departures
from rest. From the center at late time the lifted ray keeps σ fixed,
reaching T before the exterior. This tests only the field and constraint
argument: h was assigned, not derived from shear production or momentum
balance. It gives no coupled launch or survivor.
