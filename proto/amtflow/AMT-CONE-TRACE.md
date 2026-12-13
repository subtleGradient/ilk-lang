# Can a moving frame keep flat PP energy inside the light cone?

## Freeze AT2

For the [flat PP translation current](AMT-LOCALIZE.md) with arbitrary
moving timelike metric frame and `0<q≤1`, test global causal propagation
of compact positive excess after release. Seek a time-integrated trace
bound excluding a fixed positive share at bounded frame rapidity even
without stationarity, periodicity, or bounded skew momentum. Keep the
two mixed slots distinct; reject any use of the dominant energy condition
on the full current. Check what escapes at near-light frame speeds and
whether a finite lifetime bound follows. Analytic only.

## Result · finite trace budget even with unrestricted skew momentum

If this particular current propagates causally forever, its **entire
spacetime integral of excess trace is finite**. In particular it
cannot retain any positive energy share indefinitely at bounded
frame rapidity. Moreover the energy inside any strictly sublight
expanding ball decays at least as fast as inverse time. Neither
conclusion assumes recurrence or a bound on the momentum density.

### 1. Hypotheses and the mixed-slot cancellation

Use the [pinned PP flat reduction](AMT-CHANNELS.md#force-energy-and-moving-faces)
as a candidate **whole** translation current in Minkowski space,
light speed one, signature `−+++`. Assume first-index conservation
after release and support inside `|x|≤s=R+t`, `R>0`. This is an
outer support condition, not an assumption that motion inside is
lightlike. Require locally integrable currents and finite initial
moments with the stated traces. Distributional conservation suffices
on each finite interval; no uncounted surface storage. Write

    J = S + A,   A antisymmetric,
    S = (e+p) u⊗u + p η,    e=P_c(1−q),    p=e/q,
    ρ=J⁰⁰=(e+p)γ²−p,      m_i=S⁰ⁱ,        γ=u⁰,
    τ=tr₃J−ρ=3p−e,        Θ(t)=∫τ dx.

Here S denotes the symmetric **deviation current**, not the original
metric. No frame is inferred at q=1, where S vanishes. These formulas
allow arbitrary spatial and temporal variation of u. At `0<q≤1`,
`ρ≥e≥0`, `τ≥0`. The exact mixed-slot identity is

    |m|² = (ρ+p)(ρ−e) ≤ ρ(ρ+τ/3),

since `p−e≤τ/3`. This does not bound either individual mixed slot.
In particular [the earlier warning](AMT-LOCALIZE.md#1-lab-identities-for-moving-candidates-l1)
about non-dominance remains essential.

Set `E=∫ρ>0`, `I=∫|x|²ρ`, `M=∫x_i J⁰ⁱ`, `F(t)=∫₀ᵗ Θ(r)dr`.
Testing conservation with constant, linear and quadratic spatial
weights (cut off outside the finite cone) gives

    E'=0,   M'=E+Θ,   I'=2∫x_i Jⁱ⁰,
    I'+2M=4∫x·m ≤ 4√[I(E+Θ/3)] ≤ 2I/s+2s(E+Θ/3).

The plus sign cancels skew exactly. Setting `I'=2M` instead would
incorrectly assume symmetry. Define the initial margin `C=RE−M(0)`
and the nonnegative cone deficit `X=s² E−I`. Then

    (X/s²)' ≥ 2(F−C)/s² − (2/3)Θ/s.

All integrated quantities here refer to the chosen inertial slice;
the derivation repeats in any jointly transformed frame satisfying
the same release and support hypotheses.

### 2. Recovering a finite budget rather than a logarithmic one

Integrate from t to T with `S_T=R+T`. Interchanging the order in
the F term gives exactly the bound

    X(T)/S_T² − X(t)/s² ≥ 2(F(t)−C)(1/s−1/S_T)
            + ∫ₜᵀ [4/(3(R+r))−2/S_T] Θ(r) dr.

The last kernel has **negative** values near T. To control that end,
note `τ/ρ` need not be bounded for small q at rest. Instead first
bound F from the unsquared moment relation. Integrate `I'+2M`
over `[0,T]`, use `I≥0`, `I≤S_T²E`, and Cauchy–Schwarz in time:

    2∫₀ᵀ F(r) dr ≤ I(0)+2|M(0)|T
                     +4 S_T √[E T (ET+F(T)/3)].

This alone does not control a rapidly growing endpoint. The following
argument handles that issue explicitly.

Suppose `F(t)=B≥1024 Es` and `B≥2|C|`. Through the next
`L=128 Es²/B≤s/8`, momentum satisfies `2M≥B`. If F has not
doubled, integrating the mixed-slot identity on that interval yields

    BL ≤ Es² + 4(s+L) √[E L (EL+B/3)].

But `EL≤B/6`, so the right side is at most
`(1+4·(9/8)·8)Es²`, strictly less than `128 Es²`. Hence F
doubles within L. Restart at the first doubling: the two thresholds
still hold and the next L is at most `(9/8)²/2` times the old one.
Infinite doublings in a finite time contradict local integrability
of a global solution. Thus `F(t)≤max(1024 Es,2|C|)` globally.
This also gives a finite-time stop bound upon crossing the thresholds.

Now set t=0 in the integrated deficit inequality. The left side
is bounded above by E, and `2F(T)/S_T` is bounded by the doubling
test. Therefore `∫₀^∞ Θ(r)/(R+r) dr` converges. Splitting at any
fixed large time then bounding the remaining `F(T)/S_T` contribution
by that weighted tail proves `F(T)/S_T→0`.

In particular `(X/s²)'` has integrable lower bound, so the bounded
quantity `X/s²` has a limit. To identify it one must use the
strict gap in the arithmetic–geometric mean estimate in §1.
The discarded nonnegative term in the derivative bound is at least

    (2/s)(√(E+Θ/3)−√(I/s²))².

Its integral is finite by the same integrated inequality. If
`X/s²` had positive limit this would dominate a positive constant
times `1/s`, impossible. Thus `X/s²→0`. Take `T→∞` now at any
fixed t to obtain

    X(t)/(2s) + F(t) + (2s/3) ∫ₜ^∞ Θ(r)/(R+r) dr ≤ C.

In particular the total spacetime trace cannot exceed `RE−M(0)`.
Negative initial margin, or zero margin with positive initial
deficit, already precludes a global evolution satisfying the tests.

### 3. Predictions and limits

For any `0≤b<1` the energy inside `|x|≤bs` is at most
`2C/[(1−b²)s]`. This includes a bounded core moving at any fixed
sublight velocity after increasing b slightly. At `γ≤G` one has
`ρ≤(e+p)G²≤τG²`; the spacetime integral of that part of the energy
is at most `G² C`. A global nonzero solution must therefore escape
both in radius and, in this integrated sense, in **metric-frame**
rapidity. This does not identify pattern velocity with u.

There is a finite-horizon version for a uniform frame bound. For
`γ≤G` we have `Θ≥E/G²` but no automatic upper bound. If in addition
`q≥q_min>0`, then `Θ≤3E/q_min`. The t=0 inequality implies

    (4E/(3G²)) log(S_T/R) ≤ E + 2|C|/R + 6E/q_min.

Any larger horizon is excluded even without assuming extendibility.
These constants are proof bounds, not estimates of observed lifetimes.

The result strengthens the [stationary and periodic exclusion](AMT-SCALE.md#virial-independent-of-allowed-variations)
for compact causal releases with this exact current. It neither
constructs a luminal escape nor forbids a persistent feature carrying
zero excess energy. It does not apply to a connection exchanging
momentum with the current, extra stress, noncompact initial tails
outside the cone, or a different physical causal geometry without
a new support and conservation argument. In particular it is not
a no-go for every tensor-only action. Analytic deduction after
`a0bc0e1`.
