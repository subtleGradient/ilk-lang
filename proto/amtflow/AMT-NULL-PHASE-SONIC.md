# Does the moving phase still amplify at exactly the sound speed?

## Freeze AT198

Use [AT196](AMT-NULL-PHASE-TRAVEL.md) at `v=1/√3`
and nearby subsonic speeds. Test transverse long waves
with periodic longitudinal dependence. Keep the full
acoustic kernel, constrained Maxwell modes and actual
time evolution. Seek a quantitative growth bound or
exclusion, including the subsonic scale of any transition
and an independent sufficient stability region. Do not
infer amplification from negative stiffness alone.
Analytic only.

## Result · growth begins below sound, and survives at sound

In the positive-work range `0<a≤1/4`, for `0≤v<1/√3`
the traveling phase has an exponentially growing real
Bloch mode **iff `1−3v²<a²`**. At sound itself there
is also growth for all sufficiently small positive a.
The latter proof treats infinitely many degenerate
sound harmonics together. This is linear instability
of a prepared state in the changed comparison.

### 1. Positive moving work on the slow side

Keep the [AT196 background](AMT-NULL-PHASE-TRAVEL.md)
and its small g condition with the new v. Use the
coordinate `ξ−vτ` and the same transverse frequency l.
Rescale the acoustic variable to `y/√2` as in
[AT194](AMT-NULL-PHASE-BAND.md) and rotate its complex
phase by a constant to make both couplings real.
The kinetic matrix is `diag(1,3)`. Expanding the
laboratory time derivatives gives a skew-adjoint
first-time-derivative term `−2v diag(1,3) ∂ξ` in
moving coordinates. Thus kinetic plus moving stiffness
is conserved on each real Bloch cell. With

    D=1−v²,    d=1−3v²,

the stiffness has diagonal `−D∂ξ²+l², −d∂ξ²+l²`
and off-diagonal `√2 a l cos ξ` up to a common sign.
For d positive lower the first coefficient to d and
diagonalize by sum and difference. The [AT194 inequality](AMT-NULL-PHASE-BAND.md#2-sharp-inequality-on-every-bloch-cell)
now bounds each form below by

    (√d ‖u′‖₂−l ‖u‖₂)² + 2(√d−a) l ‖u′‖₂ ‖u‖₂.

Nonnegative stiffness suffices because a growing
eigenmode would have strictly positive growing kinetic
energy. The zero transverse frequency and free modes
are as in AT194. This covers oblique waves and equality.

### 2. An exact scalar equation for a growing mode

Take longitudinal periodicity, l positive, moving
time dependence `exp(λτ)` with λ real nonnegative.
The even Fourier indices of A couple only to the odd
acoustic indices. Let C be multiplication by `√2 cos ξ`
between these spaces, norm at most √2. With j the
respective Fourier index the two diagonal symbols are

    P_j=D j²+l²+λ²−2i jvλ,
    Q_j=d j²+l²+3λ²−6i jvλ.

Eliminate **all** odd acoustic rows by their diagonal
inverse. The even operator is `P−L`, where
`L=a² l² C Q⁻¹ C`. For `d≥0`,

    ‖L‖ ≤ 2a² l²/(d+l²) =: m.

On nonzero even indices `Re P_j≥4D≥8/3`, so the
complement inverse has norm at most `1/(4D−m)`.
Normalize `A₀=1`. Its remaining equation is the real
continuous scalar equation

    F(λ)=l²+λ²−a² l² Re(1/Q₁)+e(λ)=0,
    |e(λ)|≤m²/(4D−m).

Indeed C sends the constant to equal coefficients
`1/√2` at ±1. The error is the return through the
nonzero even inverse, and conjugation with index
reversal preserves all rows. At d zero continuity
at λ zero needs only strong convergence: the Q inverses
are bounded by `1/l²` and converge entrywise, and
the complementary Neumann series converges uniformly
in norm of its tails. At a positive root the recovered
fields are smooth since the even inverse gains two
spatial derivatives and Q inverse is bounded in each
weighted sequence space. These are physical modes by
the transverse reconstruction in AT196. The argument
does not discard a gyroscopic term or infer instability
from the sign of a trial energy.

### 3. Two different long-wave limits

For fixed `0<d<a²`, set `λ=r l` and send l to zero.
Uniformly for bounded r the displayed error divided
by `l²` is `O(l²)` and

    F(r l)/l² = 1+r²−a²/d + O(l²).

The rational real part has this accuracy because
`Re(1/Q₁)=(d+l²+3λ²)/[(d+l²+3λ²)²+36v²λ²]`.
The constants here can depend on d. Bracketing the
simple positive zero gives a physical growth rate
`p l [√(a²/d−1)+O(l²)]`. In particular this proves
the converse for the entire strict subsonic interval.

At `d=0` instead take `l=a/2`, `λ=r a²`. Then
`m=2a²` and uniformly on bounded r intervals

    F(r a²)/a² = 1/4 − (1/16)/(1/16+12r²) + O(a²).

The error bound follows directly from §2 and the
same real-part formula. The leading term is negative
at zero and has a simple positive zero at `r=1/8`.
By continuity a root exists with physical rate
`p a² [1/8+O(a²)]`. The earlier fixed-d expansion
cannot be used at this endpoint.

This identifies a subsonic interval of width
`(1−√(1−a²))/√3` adjoining sound. Phase velocity
is neither the material speed nor the signal speed.
The parent relativistic cone and reciprocal energy
exchange of [AT196](AMT-NULL-PHASE-TRAVEL.md#3-energy-source-and-scope)
remain in force with the same jointly transformed
apparatus. No nonlinear persistence or natural
preparation follows. Analytic deduction after `5d70b68`.
