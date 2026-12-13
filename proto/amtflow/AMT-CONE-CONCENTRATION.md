# How much energy must concentrate to enter a cold ball faster than light?

## Freeze AT261

Return to [AT146](AMT-CONE-HOLE.md) on a finite
slab with locally integrable flat PP current, cold
launch ball, zero momentum divergence there and
`p≤Cρ` but no q margin. Allow arbitrary boosts
and skew. Derive quantitative joint pressure and
velocity concentration conditions for any incursion
by testing the outermost loaded part of a strict
cap. Seek an exact light domain under weaker integral
conditions, and distinguish an unresolved possible
singular history from a counterexample. Analytic only.

## Result · light-speed vacuum protection with unbounded pressure

For the [flat PP current](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation)
and [AT146 launch traces](AMT-CONE-HOLE.md), keep
`p≤Cρ` locally. A sufficient replacement for the
positive q margin is local exponential integrability
of pressure through launch: on each compact patch
`exp(a p/P_c)` is integrable for **some** `a>0`
depending on the patch. Neither ρ nor p has to be
bounded. Any violation under the relative bound alone
would require both a particular distribution of
pressure tails and concentration of the material
velocity about the cap normal. This is a support
theorem, not an existence or uniqueness result.

### 1. A timelike cap measures velocity mismatch as well as rest energy

Use `e=P_c(1−q)`, `p=e/q`, `ρ=(e+p)γ²−p`,
`w=u_sp/u⁰`, signature `−+++`. Take any strict
[AT146 cap](AMT-CONE-HOLE.md#2-a-cap-wholly-inside-the-launch-patch)
with defining function f, compact back to the cold
ball on the initial slice. On its nonnegative set
put `df=(−h,z)`, `h≥σ>1`, `|z|≤1`,
`D=h²−|z|²`, `v=z/h`. For `N=S(df,df)` exact
completion gives

    N=eD+(ρ+p)[h²|w−v|²−|w×z|²]
      ≥ D[e+ρ |w−v|²].

Indeed `w×z=(w−v)×z`. There is no bound on γ
in this estimate. Set `D₀=σ²−1`, `b=(1−1/σ)/2`.
If `|w−v|≥b` the mismatch pays for `b²ρ`;
otherwise `|w|≤1−b` and

    e/ρ=q(1−|w|²)/(q+|w|²) ≥ q b/2

on the loaded region. Therefore, with
`c₀=D₀ min(b²,b/2)`,

    N ≥ c₀ q ρ,          q=1/(1+p/P_c).

This bound uses the exact equation of state, not a
choice of minimum q.

### 2. Cut the putative intrusion at its highest loaded level

Suppose there is positive spacetime energy inside
the cap. Write H for the essential supremum of f
on `{ρ>0,f>0}` and `d=H−f`. For `0<s<H` define

    M(s)=∫_{d<s} ρ,         W(s)=∫_{d<s} N

inside the cap, with spacetime volume understood.
Both start at zero, are absolutely continuous and
`M(s)>0` for every positive s. Use time as the
level coordinate since `h≥σ`. The [AT145 ramp](AMT-CONE-EDGE.md#2-exact-layer-balance)
now reaches the initial slice: the boundary terms
are zero by cold energy and zero divergence of
initial momentum, even though the energy flux trace
need not vanish. Smoothing `(s−d)₊` in s inside
`(0,H)` and using the launch Hessian identity gives

    W′(s)=∫_{d<s} (−S:∂² f) ≤ K M(s),
    K=(2+3C) sup ‖∂² f‖.

Here S is positive semidefinite in the Euclidean
matrix sense, `tr_E S=2ρ+3p−e`, and the skew part
has cancelled. All constants are finite on the
chosen cap. No trace at the exposed level is needed.

In particular `W(s)≤K s M(s)`. Under the normalized
energy measure `ρ dx dt/M(s)` in this layer,

    mean(q) ≤ K s/c₀,      mean(|w−v|²) ≤ K s/D₀.

For example at least half the energy simultaneously
has `p/P_c≥c₀/(4Ks)−1` and
`|w−v|≤√(4Ks/D₀)` by two Markov bounds. At large
pressure the required velocity is therefore close
to a **bounded**, cap-dependent sublight drift,
not a generic large boost. This conclusion alone
would not rule out very small layer masses.

### 3. Exponential moments prevent even a flat onset

Write `P=p/P_c`. At almost every level with
`m=M′(s)>0`, take the probability measure weighted
by ρ on that level, including the coarea Jacobian.
Let `Z(s)` denote the level integral of `ρ exp(aP)`
with that Jacobian. First suppose Z is integrable
in s. Jensen applied to the convex reciprocal and
then to the exponential gives

    c₀ m/(1+mean(P)) ≤ W′(s) ≤ K M(s),
    mean(P) ≤ a⁻¹ log(Z(s)/m).

Use fixed dimensionless pressure and spacetime
units for the following logarithms (equivalently
normalize M by one fixed mass and s by one fixed
length). Where `m≥M`, the logarithm is bounded
by `log⁺ Z + log(1/M)` for `M<1`. Where `m<M`
simply use `M′/M<1`. Thus near s zero,

    M′/M ≤ C₁ [1+log(1/M)+log⁺ Z(s)].

This is incompatible with `M(0)=0` and M positive
immediately. In fact `Y=1+log(1/M)` satisfies
`Y′≥−C₁(Y+log⁺ Z)`; integrate the inequality for
`exp(C₁ s)Y` backwards from a small positive level.
It gives a finite upper bound down to zero since
`log⁺ Z` is integrable. This step rules out onset
even with M vanishing to every algebraic order.

The weighted exponential hypothesis can be weakened
to the stated **unweighted** one. In §1 split at
`|w−v|=b`. The bad-mismatch part of each level
has mass at most `K M/(D₀ b²)` by the N bound.
On the complementary part `ρ≤(e+p)/(1−(1−b)²)`
so `ρ exp(aP/2)` is integrable if `exp(aP)` is.
If at least half m is bad-mismatch then `m≤C₂ M`;
otherwise apply the same Jensen argument on the
complement of mass at least m/2, replacing Z by
its complementary integral at exponent a/2 and
allowing the resulting factors of two. This gives
the identical logarithmic differential inequality.
Only the pressure tail at bounded speeds is needed.

Thus no strict cap inside the patch has positive
energy. Covering the open region and using the
[AT146 slice argument](AMT-CONE-HOLE-REVIEW.md#launch-and-slices)
gives zero energy on every interior slice of
`|x−x₀|+t<R`. The hypotheses concern actual local
integrability on the joint experiment, not a solver
floor. Pressure is a rest scalar; the relative bound
is specified in the chosen bath. The conclusion
does not settle the bare relative bound, singular
surface storage, or the connected equations.
Analytic deduction after `fa9acb2`.
