# Can a globally zero initial wedge develop incompatible spatial geometry?

## Freeze AT119

Strengthen [AT118](AMT-WEDGE-SPATIAL.md) to an initial-value
control. Test periodic standing free waves from pure solenoidal
slip, maintaining slip perpendicular to vorticity at every
time. Require a smooth ordinary single-pair lift where the
spatial test is evaluated. Seek an intrinsic derivative
test without solving the line flow and distinguish localized
controls from global periodic data and a true cold start.
Analytic only.

## Result · free evolution loses the orthogonal option immediately

There is a smooth periodic solution of the linear curl pair
starting with B and the rotational velocity zero everywhere.
At every later time with nonzero magnetic amplitude, a fixed
open patch admits no orthogonal spatial pair. On that patch
one ordinary smooth pair gives **both** the rotational velocity
and the spatial area, even through the initial zero. Slip
stays perpendicular to vorticity everywhere. The failure
therefore does not require a pre-existing incompatible wedge
elsewhere on the initial slice.

### 1. Intrinsic derivative test

For a smooth nonzero divergence-free spatial B write
`D_ij=∂j B_i`, `S=D+Dᵀ`. In this note D is a matrix, not
a projected gradient. Define

    H₀=I,    H₁=−S,    H₂=D S+S Dᵀ−(B·∇)S.

Restrict these symmetric forms to the two-plane perpendicular
to B at the test point. If the three restrictions are
independent there is no orthogonal pair on any neighbourhood.
Indeed for first integrals a,b of B the covectors `p=∇a`,
`q=∇b` obey `(B·∇)p=−Dᵀ p`, likewise q. The first two
line derivatives of `p·q` are exactly `pᵀH₁q,pᵀH₂q`.
At an orthogonal lift all three contractions would vanish
with p,q independent on that plane, impossible as in
[AT118](AMT-WEDGE-SPATIAL.md#1-a-spatial-test-independent-of-the-velocity-primitive).
This test uses just the spatial two-jet of the measured
magnetic vector, not the time evolution of the chart.

### 2. An exact periodic perpendicular wave

On the `2π`-periodic three-torus in normalized bath coordinates
put `X=(x,y)`, `φ=cos x+2 cos y`, `J(v₁,v₂)=(−v₂,v₁)` and

    U=(sin z J∇_X φ,0),
    B_* = curl U = (−cos z ∇_X φ,−sin z φ).

These are divergence free and `U·B_*=0`. Since `−ΔU=2U`,
`curl B_*=2U`. For any nonzero amplitude ε set

    h(t)=ε sin(√2 t)/√2,
    r=h U,        E=h′ U,        B=h B_*.

Then `r_t=E`, `curl r=B`, `E_t=−curl B`, `B_t=curl E`,
`E·B=0`. This is the [matched matrix sign](AMT-CHANNELS.md#c1--first-order-orientation);
negating E changes both curl signs. The wave energy is finite
per periodic box and constant by integration by parts. The
frequency is the light dispersion at spatial wave number
√2, not a mass gap. With ε small the instantaneous two-load
budget stays positive, but this is not a nonlinear cone pass.
The fields are smooth products of trigonometric functions,
and the initial slip is deliberately nonzero.

Locally wherever U is nonzero its dual one-form satisfies
`U♭∧dU♭=0` by `U·B_*=0`. Frobenius gives `U♭=l dβ`
with l nonzero there. Taking `λ=h l` gives a regular
ordinary representation of r and its wedge for all t on
that chart. At time zero the spatial gradient of λ vanishes,
so the initial orthogonality is degenerate, exactly as a
zero-area start permits. The radius division is not used at
that time. No global real chart for nonzero U is assumed.

### 3. Evaluate without any choice of potentials

Use `x=π/3, y=arccos(−1/4), z=π/4`, so `φ=0`.
Set `g=|∇_X φ|`, `e=∇_X φ/g`, `l=J e`, `k=e_z`,
`c=cos z, s=sin z`. In the fixed orthonormal basis e,l,k
at this event write the horizontal Hessian as

    [ a   b ]
    [ b  −a ].

Indeed `g²=3/4+15/4=9/2` and the original diagonal is
`(−1/2,1/2)`, giving `a=1/3` and `b≠0` since neither
gradient component vanishes. At the point `B_*=−c g e` and
its derivative matrix is

    D=[ −c a  −c b   s g ]
      [ −c b   c a    0  ]
      [ −s g    0     0  ].

In the l,k plane H₁ is diagonal with entries `−2c a,0`,
independent of the identity. The horizontal–vertical block
of S is zero **identically**, by cancellation of the mixed
derivatives of the displayed B_*. Thus the corresponding
entry of `(B_*·∇)S` vanishes in this fixed basis.
The l,k entry of H₂ is `2 c s b g≠0` from `S_l e D_k e`.
This proves independence. For `B=h B_*` the last two rows
of the test scale by h and h², leaving independence at
every h nonzero. By continuity the same spatial neighbourhood
works at all these times. No alternative velocity, sign or
time-dependent chart can restore gradient orthogonality there.

### 4. Extent of the counterexample

For a finite detector interval in Euclidean space lift the
periodic fields to the cover. Set the initial B and r zero
everywhere and take initial E to be ε times the curl of
a compact cutoff of `B_*/2` equal to that potential on the
entire backward light footprint. The free curl equations
reproduce the control inside the detector by finite speed.
Slip–vorticity orthogonality in that construction is asserted
inside the detector only. A joint boost transports the chosen
slice and apparatus. These are constructed solutions testing
the [printed radius assumption](AMT-LIFT-RATE-REVIEW.md#what-the-sources-constrain);
they are neither a mechanical onset from rest nor evidence
against using the original rotational speed directly.
Analytic deduction after `40e5dc4`.
