# Can the leading torsion recoil carry a free compact packet?

## Freeze AT4

Use [the four PP connection readings](AMT-SCALE.md#keeping-the-first-connection-recoil)
at first nonzero load order, ordinary raised PP stress deviation
only. Restore the time component and allow arbitrary transients.
Test whether a smooth compact causal coefficient packet can persist
after release, even if the local [empty-ball argument](AMT-EMPTY-BALL.md)
loses positivity. Keep the signed magnetic contribution to the time
slot. Seek a lifetime bound in units of initial support radius using
the transverse wave equations and the load bound. No numerical run.

## Result · a seven-radius test

The four specified connection choices cannot carry a nonzero
leading packet through `7R/c` under the hypotheses below. This
is a compatibility test of **coefficient equations**, not a
finite-amplitude lifetime prediction. No stationarity, periodicity
or choice of pulse polarization is required.

### 1. Restore the temporal recoil

In the initial bath frame set `c=1`. Assume a regular small-amplitude
family around uniform cold rest on this fixed interval, with fixed
spatial scales, metric-frame spatial velocity `O(δ)`,
`1−q=δ²D+o(δ²)` and dimensionless lower skew
`δA₁+δ²A₂+o(δ²)` with sufficient derivative control to take
coefficients. The symmetric deviation divided by `P_c` after
raising is `δ² diag(D,D,D,D)` to this order: the moving-frame
correction costs at least another δ. Assume the PP divergence
of this deviation plus the skew, no other stress, and leading
ordinary closure `dA₁=0` as in the weak defect-free Bianchi
condition. Use the matrix orientation consistently, not the
[conflicting printed curl signs](AMT-CONNECTION.md#orientation-time-slots-and-the-lean-hypothesis).
Require initial compact support in a radius R ball and support
within radius `R+t` thereafter for the coefficients. All data
are smooth. A joint boost transforms the bath, release slice and
ball too; R is not a moving longitudinal coordinate length.

For PP-S or PP-eta torsion and either metric or half completion,
the [connection expansion](AMT-SCALE.md#keeping-the-first-connection-recoil)
gives `∂_μ A₁^{μν}=0`. The first connection trace vanishes by
this divergence. The other contraction is

    Γ₁^ν_μλ A₁^{μλ} = (∂^ν A₁μλ) A₁^{μλ}/2 = ∂^ν Z,
    Z=A₁:A₁/4=(|b|²−|e|²)/2,

where e and b are the electric and magnetic entries of A₁.
Raising the deviation with inverse symmetric metric rather than
η changes nothing to this order. The time component of `∂^ν Z`
is `−∂t Z` because η has negative time signature. Thus

    ∂_μ A₂^{μν} + ∂_μ diag(D−Z,D+Z,D+Z,D+Z)^{μν}=0,
    ∂tt(D−Z)+Δ(D+Z)=0.

The second line uses skew cancellation. `D−Z` need not be
nonnegative. Instead the [instantaneous load](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
gives `D≥|e|²/α³` because e includes the slip factor α.
The proof is conditional on keeping that reading for packets.

### 2. Exact equipartition after one radius

The first skew obeys free Maxwell evolution by closure and
divergence. Write `W=(e,b)` and `L` for the corresponding signed
curl generator, skew-adjoint in the spatial L² product. On the
divergence-free subspace `L²=Δ`. The sign flip `K(e,b)=(−e,b)`
anticommutes with L. Hence

    2∫Z(t) = ⟨W(t),K W(t)⟩
            = ⟨K W(0), exp(2tL) W(0)⟩.

The auxiliary free evolution to 2t is always defined; it does not
extend the nonlinear solution. Its components solve ordinary
three-dimensional waves with data and rates supported in the
initial ball. The spherical means formula gives zero on that
ball for `2t>2R`: no sphere of radius 2t centered there intersects
the data. Thus `∫Z=0` for `t≥R` by continuity. This is an integrated
identity, not a null-field assumption at each event.

### 3. The second moment cannot fit in the cone

The temporal balance conserves `E=∫(D−Z)`. For `t≥R`,

    ∫D=E,    ∫|b|²=∫|e|²≤α³ E,    ∫|Z|≤α³ E.

E is positive for any nonzero leading packet extending this far:
if zero, the free field is identically zero by its conserved norm,
and the nonnegative load then integrates to zero at all times.
Define the signed moment `I=∫|x|²(D−Z)`. The second balance gives

    I″=−6∫(D+Z)=−6E,                        t≥R,
    −α³ E(R+t)² ≤ I(t) ≤ (1+α³) E(R+t)².

No initial slope estimate is needed. The parabola requires

    I(4R) = [I(R)+I(7R)]/2 + 27ER² ≥ (27−34α³)ER²,

while the upper bound there is `25(1+α³)ER²`. These contradict
for `59α³<2`, in particular for `α=1/137`. This proves the test.
The result even allows the second skew correction to be chosen
freely subject to its balance and support.

Changing the packet load rule, connection, symmetric stress,
initial tails, leading Bianchi equation or expansion regularity
can change the conclusion. A weak-wave comparison that supplies
Maxwell energy in place of the PP deviation must account for that
change and its mechanical reaction. The calculation supplies no
missing dynamics by itself. Analytic deduction after `2578ed5`.
