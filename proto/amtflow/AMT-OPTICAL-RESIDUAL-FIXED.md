# Can a scalar deficit appear where symmetry forbids every velocity?

## Freeze AT130

Return to the four independent norms of [AT126](AMT-OPTICAL-RESIDUAL-SPLIT.md).
Use a compact solenoidal slip with local symmetric trace-free
gradient and a discrete proper rotation stabilizer. Require
unique equivariant prediction from the actual initial state,
allow any rotational primitive, and test the scalar response
at the fixed point against the PP equality. Check whether
release coverage itself forces the needed coefficient. State
the cost of symmetry breaking, background and frame escapes.
Analytic only.

## Result · any number of equivariant vector loads still fails

The four-norm canonical family cannot give the PP velocity
equality for all compact pure-slip starts by any unique
rotation-equivariant velocity reconstruction from those data.
This includes the [split](AMT-OPTICAL-RESIDUAL-SPLIT.md)
and [matched](AMT-OPTICAL-RESIDUAL-TUNED.md) examples. The
test needs neither a preferred rotational primitive nor
Clebsch charts, gradient orthogonality, locality of the
reconstruction, or even integrability of the longitudinal
velocity. The obstruction is at one physical event.

### 1. Coverage requires a positive local scalar source

Use [AT126](AMT-OPTICAL-RESIDUAL-SPLIT.md) with smooth
`H(φ,D,B,P,U)`, derivatives `A,M,C,G` all one at cold rest,
`H_φ=0` there. Recall

    D=|d|²/2, B=|b|²/2, P=π²/(2κ), U=κ|∇φ|²/2,
    φ_t=Cπ/κ,    π_t=−H_φ+κ div(G∇φ),
    d_t=−curl(M b),    b_t=curl(A d).

Take initially only d nonzero, smooth compact and solenoidal.
Then `φ_t=0` and

    φ_tt=−C H_φ/κ = λ D + O(D²),   λ=−H_φD(rest)/κ.

For a first probe set `d=ε e_θ` around one circle using
a compact azimuthal plateau off the axis. Every smooth
rotation with the measured curl has circulation rate equal
to that of `A d` by Stokes. Its initial value is zero from
the necessary [PP budget](AMT-CHANNELS.md#L77), `φ≥a|r|²`.
The mean of its squared rate around the circle is at least
`A² ε²` by Cauchy–Schwarz. Hence

    φ_tt/2 ≥ a A² ε²,       λ ≥ 4a

where the second inequality follows by division and passage
to zero amplitude. This only requires a filled spanning disk
and arbitrarily weak releases. If the coefficient is smaller,
coverage already fails without any symmetry assumption.

### 2. A node that annihilates every vector

For a second probe let S be any nonzero real diagonal
trace-free matrix, for example `diag(1,−1,0)`. Write x
for the spatial position vector. For a radial smooth compact
cutoff χ equal to one near zero, take

    d₀=curl[χ (Sx × x)/3].

The identity `curl(Sx × x)=3 Sx` gives exactly `d₀=Sx`
on the inner ball, with zero curl there. Scale S as small
as desired. The complete initial fields are invariant under
the three proper half-turns around coordinate axes, including
the cutoff region. These rotations have **no common nonzero
fixed vector**. The bath time axis and scalar parameters
preserve the symmetry. A deterministic equivariant evolution
therefore has d,b and ∇φ zero at the origin at all times
of smooth existence. The same applies to every other
predicted spatial velocity, even one reconstructed from the
entire spacetime history up to that time. Axial and polar
vectors transform identically under these rotations.

The [velocity equality](AMT-CHANNELS.md#L77) with zero
background now requires `φ(t,0)=0`. A spatially uniform
background cost cannot turn on either, since the exterior
is exactly cold by finite propagation. In particular this
test would still apply with many additional squared vector
speeds, so long as they are individually equivariant.

### 3. The actual scalar equation gives the opposite answer

At the origin initially `π_t=φ_tt=0`. Since d,b and ∇φ
stay zero there and the initial φ and φ_t vanish on the
whole slice, `π_tt=φ_ttt=0` there too. To differentiate
the divergence term, note that at the origin it is exactly
`G Δφ` because `∇φ=0`. At release both `Δφ` and `Δφ_t`
vanish. All arguments of `H_φ` at the origin have zero
first and second time derivatives, including `P=π²/(2κ)`.
Thus

    φ_tttt(0,0)=π_ttt(0,0)/κ=Δφ_tt(0,0)
               =λ tr(SᵀS)>0.

The last equality is exact: `D=|Sx|²/2` near the center
and its square has zero Hessian there. Smoothness gives
`φ(t,0)=λ tr(SᵀS)t⁴/24+o(t⁴)` for each fixed nonzero
S. Consequently the measured q decreases at an event
where all allowed velocity costs must vanish. The scalar
propagation term, not temporal mismatch on a homogeneous
branch, creates the deficit. An independent cold scalar
speed squared other than one would multiply the displayed
coefficient if only the cold gradient normalization changed.

### 4. What must change

The contradiction concerns the full class of releases and
a unique prediction, not arbitrary assignments of unobserved
fields to a single trace. A symmetry-breaking initial label
or independently chosen rate would be extra state. Selecting
a direction by a coordinate tie-break violates equivariance;
a random direction would demand an additional stochastic
law. A local scalar cost, for example compression energy
not expressible as a speed squared, changes the load rule.
Suppressing the scalar wave, changing its principal coupling
to gradients, or deriving a restriction on pure-slip starts
also changes a hypothesis. This is not a general exclusion
of the asymmetric tensor.

All statements use the supplied inertial material rest axis.
A joint boost transports the launch, detector worldline and
symmetry group; the fixed spatial subspace in the detector
rest plane remains zero. There is no comparison of different
simultaneity slices as if they were the same data. These
constructed probes establish neither mechanical reachability
from cold rest nor a positive physical admission. Analytic
deduction after `be31637`.
