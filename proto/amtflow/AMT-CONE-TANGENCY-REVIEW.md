# Independent audit of flat PP support contacts

## Freeze · AT274

The [AT274 draft](AMT-CONE-TANGENCY.md) was visible before this freeze.
Check it analytically against the current and cone result at `3b0216c`.
Reject if either time orientation needs extra trace data, if a pressure
endpoint or oblique tilt defeats null selection, or if curvature and
tangency require different limiting directions. Reconstruct the layer
sign without assuming smooth fields; test it on a curved moving side
and under a change of inertial frame. Check the open-patch inference
without assuming a smooth boundary. No physical run or admission.

## Verdict · passes at `b2d9cdd`

The [contact theorem](AMT-CONE-TANGENCY.md) gives **one** essential
limiting direction satisfying both tests at each contact. It does not
constrain every sequence approaching the edge. Below is a direct
selection argument that avoids taking a limit of probability measures.

### Why timelike normals need the cone theorem

Use the [flat current](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation)
in units `c=P_c=1`. On load, set `μ=ρ+p`, `T=S/μ`. Then

    T = (1,w)⊗(1,w) + η (1−|w|²)/(1+q).

This matrix is positive semidefinite by congruence from the rest
diagonal `(e,p,p,p)` and `tr T=1+|w|²+2(1−|w|²)/(1+q)≤3`.
The formula extends to both q endpoints as a normalized limit only.
For a timelike covector `(−1,V)` even `w=V` gives contraction
`(1−|V|²)² q/(1+q)→0`. A small contraction alone cannot exclude it.

Instead put the contact at zero and orient time so the cold side is
`t<G(x)`, with `G(0)=0`, `|∇G|≤b<1`. Choose `λ>1` with `bλ<1`.
The slice `t=−h`, `|x|≤λh` has cold clearance at least `(1−bλ)h`.
For small h the whole cylinder through `t=(λ−1)h/2` fits locally.
Testing conservation with a scalar gradient drops skew, giving
`div div S=0`. Zeroing S before the slice retains this identity
because S vanishes throughout the collar (`ρ=0` implies `q=1`).
This is precisely the input to the [AT273 proof](AMT-CONE-DETERMINANT.md#1-find-one-point-with-enough-room-in-the-integral-budget),
without prescribing either mixed trace separately. Its strict cone
contains a neighborhood of zero. Reflection conjugates S by
`diag(−1,1,1,1)`, replacing w by `−w`; the other time orientation
therefore gives the same contradiction.

### Layer signs and joint selection

Put `g=f−f(P)−δ|X−P|²` as in AT274. Write `A=T(dg,dg)≥0`,
`B=T:D²g`, `dν=μ dX`. On a small ball `|B|≤Cδ` (here `Cδ`
denotes a constant depending on δ). For small s the active support
`g>−s` lies inside radius `√(s/δ)`, so all derivatives of an outer
cutoff miss it. Its mass `M(s)>0` follows from support and continuity.
The level `g=−s` is ν-null since `dg≠0` and ν is absolutely continuous.

Test with a mollified positive part of `g+s`. The second derivative
of the one-variable ramp is nonnegative, so the first derivative
term gives `∫ B dν≤0` on the layer by dominated convergence.
Independently the half squared positive part gives

    ∫ A dν = −∫ (g+s) B dν ≤ Cδ s M(s).

Here both integrals are on that layer; the mollified second derivatives
in this second test are bounded by one. Compact C² tests follow by
smooth approximation. Thus no level trace of the current is needed.
Replacing dg by `df(P)` retains the mean `Oδ(s)` bound by the
seminorm triangle inequality, `tr T≤3` and `|dg−df(P)|=Oδ(√s)`.

For `df(P)=(a,z)`, the frozen contraction is

    (a+z·w)² + (|z|²−a²)(1−|w|²)/(1+q).

For spacelike normals `1/(1+q)≥1/2` controls the mean boost deficit
even at arbitrary tilt. For null normals it reduces to
`a²(1−n·w)²`, `n=−az/|z|²`; hence mean `|w−n|²` is `Oδ(√s)`.
With spatial unit normal N and speed `V=−a/|z|`, the unit tangent
has `N·n=V` and transverse length `√(1−V²)` for either sign of V.

To select a **single** witness, the mean of `B+A/√s` is at most
`Cδ√s`. On a positive-mass subset it is at most `(Cδ+1)√s`.
There `A=Oδ(√s)` by the lower bound on B, while `B≤(Cδ+1)√s`.
Choose ν-Lebesgue points of w there and take a convergent subsequence
of `(w,q)` as s decreases to zero. The frozen contraction vanishes
in the limit, forcing a unit tangent n in both cases. Then
`T→k⊗k`, `k=(1,n)`, so `D²f(P)[k,k]≤2δ|k|²=4δ`.
These are essential limits since every neighborhood of each selected
velocity has positive ν mass near its Lebesgue point. The intersection
of closed essential ranges over shrinking balls is compact; taking
δ down to zero preserves tangency and gives the claimed nonpositive sign.

### Sign and boundary controls

For support inside `f=|x|−R(t)≤0`, `R>0`, the test reads

    D²f[k,k] = (1−R′²)/R − R″ ≤ 0.

A stationary enclosing sphere fails; a light-speed linear radius
saturates. For support outside the sphere the sign reverses because
the supporting function is `−f`. These are geometric tests, not
examples of PP solutions. Under a joint inertial boost Λ the new
unit-time tangent is `Λk/(Λk)⁰`; the Hessian contraction scales by
`1/((Λk)⁰)²`. Multiplying f by a smooth positive factor also preserves
the sign since the cross terms contain `df(k)=0`.

Finally, if the relative complement of support and support are both
nonempty, connectedness gives an interior boundary point. In a closed
ball about it contained in the domain, choose a cold center within
one quarter radius. Its nearest support point exists by compactness
and lies inside the ball. Negative squared distance supplies a nonzero
supporting differential, contradicting any local essential boost bound.
This argument needs an open cold patch, not merely a set of positive
measure, and says nothing about existence at unbounded boost.
