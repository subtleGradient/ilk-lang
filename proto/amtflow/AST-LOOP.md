# What does a measured swirl force into the asymmetric tensor?

**Conditional kinematic test, not a law.** Use the [pinned PP ledger and
its stated interpretation](AMT-CHANNELS.md) on a flat spatial slice in
a specified physical frame. Suppose the velocity one-form **in that
ledger** is `v=L+V+R`. It is an extra hypothesis to identify this v with
material velocity. In particular neither angular momentum per unit
radius nor proper velocity is automatically v.

## Circulation costs load even if the split is unknown

On a closed loop of background length ℓ suppose L is the gradient of a
single-valued potential. Denote the signed mean tangential speed by
`b=∮v/ℓ` and the arclength average by brackets. PP weights V and R
equally, unlike L. With `α>0` and scalar background load speed `v₀`,

    b² ≤ ⟨|V+R|²⟩ ≤ 2⟨|V|²+|R|²⟩
       = 2α [c²(1−⟨q⟩) − ⟨v₀²+|L|²⟩].

The first step is Cauchy–Schwarz and `∮L=0`. Thus at `q>0` the mean
speed is strictly below `√(2α)c`, about `0.121c` at `α=1/137`.
If only one of V and R carries circulation, apply Cauchy–Schwarz
to that term alone: the bound is `√α c`, about `0.0854c`.
With harmonic circulation in L use `b−∮L/ℓ` on the left instead.
These are necessary ledger bounds, **not** universal speed limits for
swirling matter, and not a proof that the split attaining equality
can evolve. They say nothing about an isolated fast point on a loop.

For uniform tangential motion on a circle of radius r, `b=rω` under
the identification above. At `b=0.1c` a pure transverse assignment
already gives negative q with no other loads. Even the most favorable
two-channel bound gives `⟨q⟩≤1−137/200=0.315`. No reassignment between
these two channels makes a near-c uniform material orbit fit this
reading. A different metric for lengths and times requires rederiving
the ledger in its physical frame, not swapping one speed in this test.

## The angular velocity does not pick the tensor

On a cylindrical annulus take the one-form `v=ω r² dφ` with constant
angular velocity ω. Locally, for `0≤a≤1`, write

    L=0,   V=(1−a)v,   β=φ,   λ=aω r²,   R=λ dβ.
    Ω=dR=2aω r dr∧dφ,
    q=1−[(1−a)²+a²](ωr/c)²/α          (v₀=0).

V is solenoidal and the Clebsch gradients are orthogonal. The angle
is a local chart; this is not a global single-valued real β on the
annulus. The one-forms themselves agree across angle charts. At
small enough radius all choices have positive q. Exchanging a and
`1−a` preserves the speed, ordinary curl and q but changes the
mixed time–space slots (V) and spatial skew slots (Ω) except at
`a=1/2` for nonzero ω. With the same rotation, varying a can also change q.

**No angle chart is needed for the ambiguity.** On a solid cylinder
including its axis, set `v=ω(x dy−y dx)`, `L=0`, `v₀=0`. Compare

    V=v,         R=0,       Ω=0
    V=−ωy dx,    R=ωx dy,   Ω=ω dx∧dy   (λ=ωx, β=y).

Both V fields are divergence-free. In the second row V and R are
pointwise perpendicular, so both rows give exactly the same
`q=1−ω²(x²+y²)/(αc²)` throughout. Both have `dv=2ω dx∧dy`.
The second split breaks axial symmetry in the individual channels.
This example only assumes the local constraints; it does not match
separate boundary fluxes or impose symmetry on the hidden data.
If one requires `L=0` and smooth single-valued real β, the sharper
single-channel bound actually holds for a uniform orbit even with
both channels present: β has an extremum around the circle, so
`R(tangent)=0` there and V alone must carry the full tangential speed.

The rotation therefore constrains the load **if** it is the ledger
velocity, but does not say which components respond. Reversing ω at
fixed a reverses both skew readings while leaving q unchanged. A
candidate theory must predict the split, the torque and its work,
and the change of physical distances measured around and across the
orbit. Increasing a skew entry alone is not a derivation of storage.
