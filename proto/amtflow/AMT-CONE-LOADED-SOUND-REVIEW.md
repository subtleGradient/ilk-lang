# AT281 · independent loaded-sound audit

## Freeze

Target: [AT281](AMT-CONE-LOADED-SOUND.md), working blob
`185a45b3c9bdd9ab817e11037703c0a3fa8ddd65` at HEAD `9ace158`.
Analytic falsifier under [relativistic admission](../../.tasks/task-shatter-relativity.md);
the [source distinctions](RELATIVITY.md) apply. No solver or physical admission.

Reconstruct the flat current and projected constraint from
[AT279](AMT-CONE-PARCEL.md) and [AT280](AMT-CONE-SOLENOIDAL.md).
Require exact identities throughout `0<q<1`. Check both skew signs,
nonzero slip and wedge boosts, oblique versus axial normals, absent
longitudinal data, cold rank and both inverse cones. Independently
test the nonlinear profile by constant flux through its moving planes,
support against exterior data, and local potential reconstruction.
Reject any nonzero residual, non-strict loaded cone comparison or
unsupported inference of mode existence. Separate missing closure from
failure of these necessary tests.

## Verdict · the conditional obstruction and finite wave both pass

The tested flat balances **fail causal loaded sound** if they retain
longitudinal response along the wedge axis. Neither a complete evolution
symbol nor the existence of such a mode in every completion follows.
The nonlinear control actually has arbitrary time dependence on a
baseline spacelike slicing. This gives an independent conservation check.

### Signed symbol

Use `η=diag(−1,1,1,1)`, `S=d uu+pη` for the symmetric **current**,
`d=1/q−q`, `p=1/q−1`, with skew `α(u∧V−Ω)`. At material rest
`δu⁰=0`, `δV⁰=V·w`, `δΩ⁰ⁱ=−Ωⁱʲw_j` by differentiating orthogonality.
Writing B for the spatial wedge variation gives the blocks

    δJ = [ E             (d w+F)ᵀ ]
         [ d w−F         E I/q²+G ]
    F = α(δV+Ωw),      G = α(w∧V−B).

In `∂·V−a·V` the time derivative of `δV⁰` cancels `V·∂t w`
at principal order. Hence `k·δV=0`, not `k·F=0` in general:
`Ω¹²=b`, `k` along x and `w` along y give a contribution
`α b k_x w_y` before imposing evolution. Left multiplication by
`(−ν,kᵀ)` gives

    d k·w = ν E + k·F,
    ν(d w+F) = k E/q² + Gᵀ k.

Thus `kᵀGᵀk=0` removes even the slip boost, and
`(|k|²/q²−ν²)E=2ν k·F`. For nonzero k in `ker Ω` (all k
when Ω vanishes), the pair `(E,d ŵ)` with `ŵ=k·w/|k|`
obeys the speed matrix with rows `(0,1)` and `(q⁻²,0)`.
Any physical eigenvector projects either to zero or to a sound
eigenvector. A complete causal eigenbasis therefore spans only data
with both entries zero. This argument needs no division by ν and
does not count transverse modes. At q one the map from ŵ loses
rank; the formal axial rows force E zero for nonzero k but no
longer determine ŵ. There is no regular cold inference.

The [rest tensor](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
has inverse `diag(−1/q,q,q,q)`. On either root the baseline and
reciprocal squared normal lengths divided by `|k|²` are respectively
`1−q⁻²` and `q−q⁻³`, strictly negative. Joint boosts preserve both
signs. The excess speeds over 1 and q are `(1−q)/q` and
`(1−q²)/q`; neither gap is uniform up to the cold endpoint.

### Nonlinear flux in a second inertial frame

Boost by rapidity `atanh q₀` along x. Write `n=√(1−q²)` and
`n₀=√(1−q₀²)`. Then `ξ=−n₀ t′/q₀`, and in the longitudinal block

    u′=(1,−q)/n,        N′=(−q,1)/n,
    S′⁰⁰=d/n²−p=1,     S′⁰ˣ=−qd/n²=−1.

For slip `v N` with constant signed v, `u′∧N′` has tx component
one. The yz wedge is unchanged. Thus the entire moving-plane flux
`J′⁰μ=(1,−1+αv,0,0)` is constant and all spatial derivatives
vanish. This proves all four balances for arbitrary Q. Also
`n u′⁰=1` checks parcel conservation. A nontrivial pulse and
constant load can agree on a whole earlier primed slice, even in a
neighborhood, then differ. That slice is characteristic for this
sound branch, despite being spacelike for both optical tests.

In the original frame choose an actual changed ξ arbitrarily close
to the right support endpoint zero. For `t>−ξ/(1/q₀−1)` the
backward baseline ball has minimum initial x strictly positive.
The reciprocal causal directions are a subset by the rest comparison
and joint covariance. This is a planar domain violation for the
tested fields, not compact three-dimensional preparation.

### Explicit lift without a potential existence assumption

On each rest sheet `N′,∂y,∂z` are orthonormal commuting tangents,
so constant v gives zero intrinsic divergence. Take `v₀=0`,
`λ=ω y`, `β=z`. Put `A(t′)=1−q−v²/α` and choose v small enough
that `inf A>0`. For `0<C<inf A` on `ω²y²<α C`, set

    h = −∫ (n/q) √(A−C) dt′ + ∫ √(C−ω²y²/α) dy.

Indeed `N′h=√(A−C)` and `|D h|²=A−ω²y²/α`, exactly paying
for `R=ω y dz` in the [spatial ledger](AMT-CHANNELS.md#from-fields-to-a-sample-and-back).
For zero wedge take C zero and omit the second integral; v can also
vanish. Integration constants can match h on the unperturbed side.
This alternative lift requires no global boundary prescription.
Potential rates, a connection, and independent shear dynamics remain
untested. The [AT280 edge](AMT-CONE-SOLENOIDAL.md) supplies no
evidence that those missing laws restore causal sound.
