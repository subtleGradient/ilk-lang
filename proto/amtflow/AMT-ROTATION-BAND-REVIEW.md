# Independent review of AT85: finite temporal spectrum

## Review freeze

Analytic only. Target: [AT85](AMT-ROTATION-BAND.md), Git blob
`e3e08d2e63e64f4e32ee4e5f5c2058df00be3ab5` (draft after `57e0291`).
Take the [AT65 action](AMT-ROTATION-RECOIL.md) with `a>0`,
`2/3<g≤1`, unforced cold stationary material, transverse d, smooth
fields on all of three-space and `g→1` at infinity. Only r has a
finite frequency expansion in rest time.

Check whether the discriminant argument allows a nonconstant unit
or loses a branch, whether stationarity follows on every part of
the zero-response set, and whether resonances, plateaus or nodes
invalidate the reduction to [AT84](AMT-ROTATION-HARMONIC.md).
Require local work balance and a compact regular component carrying
the selected mode. No physical admission or numerical experiment.

## Verdict: pass under the frozen hypotheses

### Nonzero response

At cold rest the axis variation is proportional to
`(1/g−g) b·(v×E)` and only the temporal label derivative varies
the velocity to first order. Thus `P=(1/g−g)E×b` is stationary,
not necessarily zero. At fixed `P≠0`, the projection defining h
gives `h=g/(1−g²)>0`. With `U=g+a|d|²` and `V=a|E|²`, substitution
of `g²=1−g/h` into the cubic gives

    (h²+1+Uh)g = h+(U−V)h².

The left multiplier is strictly positive. U is Laurent via
`1−a(|r|²+|b|²)`, even before d is known to be band limited.
The finite frequency group has no torsion; using a basis of that
group makes evaluation injective by independence of distinct
exponentials. In particular the quotient represents g in the
fraction field, without assuming that all formal denominators
are invertible on the full phase torus.

Direct check: `D²−4h²=1+4h[g−h(1−g²)]=1`. A prime in a reduced
denominator of D would give negative valuation to its square,
impossible for `1+4h²`. Independently, g already satisfies a monic
cubic over this integrally closed Laurent ring, so rational g itself
is Laurent. Either route makes `D+2h` a unit with inverse `D−2h`.
Its monomial evaluates to `c exp(iνt)`; strict positivity on an
interval forces `ν=0`. The inverse is constant too, fixing h by
subtraction and g by `(D−1)/(2h)`. No square-root branch was chosen.

### Zero response

Write `F=g b`. From `d_t=−curl F−g r`, `b_t=curl E` and `r_t=E`,

    H_t = E·d_t + F·b_t + g r·r_t
        = F·curl E − E·curl F = div(E×F),
    H   = (1−g²)/(4a).

On the spatial interior of `P=0`, `E×F=0` for every time, including
events with `g=1` where the constitutive sum of squares vanishes.
Hence `H_t=0` there and positivity fixes g. Every remaining zero
is approached by points of nonzero response. For any two times
the continuous difference of their g profiles vanishes along that
sequence, hence at its limit. This also handles a zero set with
empty interior; no pointwise inference about flux divergence is needed.

### Mode selection and geometry

Stationary g makes the curl equation linear in r with fixed spatial
coefficients. For the static coefficient the cutoff estimate twice
gives `C R⁻⁴ ∫_{ball 4R}|Z₀|² = O(R⁻¹)` by boundedness, killing it.
For each positive frequency the two divergence equations give
`Z·∇g=div Z=0`. If the field is nontrivial, decay and the constitutive
identity force a nonempty open regular set below one. All positive
modes cannot vanish throughout it: then r, d and b would vanish
there, forcing `g=1`.

Use coefficients of `exp(iωt)` and combine equal frequencies first.
For the largest positive ω active on that open set, the `2ω`
coefficient of P there is exactly `iω(1/g−g) Z×curl Z`: higher
coefficients vanish on an open set along with their curls, and any
pair involving a lower frequency sums to less than `2ω`. Thus off
nodes `curl Z=λZ`. If `Z·Z≠0` locally, dotting the mode equation
with Z gives `(gλ)²=ω²−g²` and then `∇(gλ)×Z=0`. Differentiation
forces `∇g` parallel to Z, contradicting tangency and `Z·Z≠0`.
This argument never divides by λ.

The nonzero patch maps onto an interval locally by submersion.
Sard gives a globally regular value there, below one, with compact
level by decay. On the component meeting the patch, write `Z=A+iB`.
The equal-length orthogonal tangent pair has closed dual forms
because both curls are tangent off nodes. Local Hodge duality gives
co-closure. Both equations extend across nodes by continuity and
trivially on their interior. The nontrivial harmonic form has isolated
zeros by the local Cauchy–Riemann equations.

Finally the normalized pair extends as a frame **off nodes in the
ambient regular set**, so normal derivatives in AT84 are legitimate.
With `N=A×B/|A|²`, the symmetric part of the two curl rows evaluated
on `(N,e_j)` gives the normal derivative matrix along the surface
`(−Im λ−∂_N log |A|) I` after normalization. The frame rotation is
skew. Thus the trace-free curvature vanishes on a dense set and
everywhere by continuity in the level normal. Compact total umbilicity
forces a sphere, contradicting the nonzero harmonic form. Lower modes
need no polarization constraint, and no continuation through a plateau
is required. An infinite spectrum need not have a highest active mode.
