# Independent check of the sonic step (AT199)

## Freeze

Review the [AT199 draft](AMT-NULL-PHASE-FRONT.md) through its
“Analytic deduction after `bcd080a`” line. Check the exact clock
flux and domain, constrained polarization and signs from the
[periodic action](AMT-NULL-PHASE.md), then reconstruct the two
decaying inverses by exterior matching. Independently compute the
growth slope by shooting across the support, including the error
order for fixed nonzero jump. Reject a wrong tail, normalization,
uncancelled source or failure of the simple root. Check zero coupling
and distinguish moving growth from total work and preparation.
Exact analysis of the OURS comparison only; no physical run or
[relativistic admission](../../.tasks/task-shatter-relativity.md).

## Verdict · pass for a fixed smooth step

The slope is correct. The factor of one half comes from the acoustic
field accumulating the remaining jump **ahead** of each point. It
also appears without taking a limit of integral operators.

### Background and signs

Write `p=X′`, `c=1/√3`, `D=1−c²`. Then `Yχ=(1−cp)²−p²`
differs from one by at most `2c/32+D/1024<0.037`. The future
rate is positive, drift is bounded by `1/(32−c)<1/31`, and
`W=0`. The [matched clock](AMT-NULL-EXCEPTIONAL.md) gives
`2P′=1/√(3−2Yχ)=1/(1+2cp)` on this branch. Thus
`jχˣ−c jχ⁰=(−c−Dp)/(1+2cp)=−c` identically, including
the edges. The divergence is the derivative of this flux.
With `F=0` and two identical gradients `dt`, every interaction
source vanishes. The energy relative to rest vanishes outside
the step even when the two constant phases differ.

Let `y=δ(σ−φ)` and `T=λ−c∂s`. In the
[oriented equations](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction)
the linear gauge source comes from `dt∧p dx∧dy`; the coefficient
variation multiplies zero. Only the y-axis current `ik m y` survives.
The φ and σ sources are respectively `+m b_x` and `−m b_x`;
χ and the common variation decouple. The aligned clock time and
space coefficients are `2P′+4P″=3` and `2P′=1`. Substitution of
`E_y=−TA`, `b=(ikA,0,−A′)` gives zero divergences and `Tb=curl E`,
with the remaining rows

    (T²−∂s²+k²)A = ik m y,
    (3T²−∂s²+k²)y = −2ik m A.

Taking `y=−i√2 U` gives positive reciprocal entries `√2 k m`.
In particular the longitudinal second derivative cancels only in
the second row.

### Tail matching and a separate shooting test

For `λ=kb`, put `h=√(b²+D)`, `r±=(−cb±h)/D`,
`q=(1+3b²)/(6cb)`. The free gauge exponents are `k r+>0`
on the left and `k r−<0` on the right. Continuity and unit
source require `−D[G′]=1` (right minus left), giving
`G(0)=1/(2kh)`. The acoustic exponent `kq` is positive, so
the right tail must vanish. `−6ckb[J]=1` gives `J(0−)=1/(6ckb)`.
These reproduce both kernels, including the ordering `r>u` in
the double integral. No free solution decays at both ends.

On `I=[L,R]` normalize the right gauge tail to `A(R)=1` and
write `V=A′/k`. Zero right amplitude would give all-zero Cauchy
data. Shoot left from `V(R)=r−`, `U(R)=0` using

    A′ = k V,
    D V′ = k[(1+b²)A−2cb V]−√2 m U,
    U′ = kq U−√2 m A/(6cb).

The sole mismatch is `B=V(L)−r+ A(L)` since any left acoustic
amplitude decays. On this finite interval the iterated integral
series converges locally uniformly (nth term bounded by a constant
times `‖matrix‖∞ⁿ |I|ⁿ/n!`), analytic near `k=0,b>0`. At zero
the scaled system gives `A=1`, `U(s)=√2 ∫_s^R m/(6cb)`. Hence

    D B(0,b) = −2h + M²/(6cb),    M=∫_L^R m,
    D ∂b B(0,b) = −2b/h − M²/(6cb²) < 0.

For nonzero M the unique positive limiting root satisfies
`12c b₀ √(b₀²+D)=M²`. The real analytic branch therefore has
`λ=k b₀+O(k²)` with both exact exterior conditions. This is local
uniqueness near the slope, not a count of the full spectrum.
For `m=0` the mismatch never vanishes. A zero net jump kills
this positive limiting root but does not exclude other scalings.

For the stated monotone step `A=1+O(k)>0` uniformly on I. The
kernel exponent costs at most `k diam(I)(−r−+q)=k L(b)` in
the draft's notation. Evaluating at the extrema indeed gives
`0≤log ρ₀(b)≤k L(b)` and the stated mean-value error bound.
Neither estimate is uniform as the jump goes to zero.

### Work and scope

For the real transverse pair, per period average and unit invariant
width, the [quadratic balance](AMT-NULL-PHASE-TRAVEL.md#3-energy-source-and-scope)
gives at time zero

    2λ E₂ = c ∫ m ⟨b_field·∇y⟩ ds
          = −(ck/√2) ∫ m (AU)′ ds.

Indeed the real fields use `A cos(kz)` and `√2 U sin(kz)`;
translation drops out of the integrated energy. The shooting limit
makes the right side `k ∫ m² ds/(6b₀)+O(k²)>0`, an independent
sign check. This is exchange with a prepared moving background,
consistent with positive total work. Time is bath time at fixed
`s`, not proper time on the moving front. The tails decay for each
positive k but extend on scale `1/k`; the plane is infinite.
No transverse confinement, cold initiation or nonlinear persistence
follows.
