# AT283 independent audit: does the compact edge force immediate PP exit?

## Freeze

Read [AT283](AMT-INVERSE-EDGE.md) working blob
`9d160e88f5a1584df225b016b473715a0334509c` before freezing.
Analytic check of the [AT282](AMT-INVERSE-STRESS.md) scalar comparison
under [relativistic admission](../../.tasks/task-shatter-relativity.md).
No physical run or full-medium admission.

1. Derive the fold locally from the launch trace. Look for defects on
   accumulating sign changes and positive-measure zero sets.
2. Recompute the angular transport, forcing margin and characteristic
   traces without radial symmetry. Check both ends of the contradiction.
3. State the exact space-time quantifiers, test stronger readings and
   distinguish loss of the PP restriction from scalar breakdown.

## Verdict · passes for full collars

Fix the bath origin and let `R=max{|x|: x in supp φ_t(0)}`.
For each smooth forward solution with the stated data, for **every**
`w,T>0` there **exists** an event in its domain with

    0<t<T,    ||x|−R|<w,    X(t,x)<0.

It suffices that the solution be smooth up to launch on some forward
collar of the whole sphere. The event may depend on both bounds.
Equivalently, some point of the launch sphere is approached by such
events, by compactness. This gives no prescribed angle, side of the
sphere, or violation on each time slice. For example, put the rate in
a small ball far from the origin. An opposite cap is initially cold
with an open buffer and stays cold briefly by local uniqueness and
finite propagation (the [AT282 cone](AMT-INVERSE-STRESS.md#2-a-scalar-realization-and-its-exact-continuation-boundary)
lies inside the baseline cone). “Touch” in §3 must mean **enclose and
touch**: an arbitrary contact does not supply the cold exterior trace.

### 1. No defect measure

Suppose the indicated cylinder contains no violation. Shrink it so
`r>0` and `X<1`; the launch gradient vanishes on the sphere, and
`R>0` since the nonzero rate set is open. Write `u=φ_t`, `v=∇φ`,
`s=sign u` with `sign 0=0`. Then `|v|≤|u|`. On a compact convex
local patch, `sv` has the same Lipschitz bound as v: for opposite
signs split the straight segment at any intermediate zero, where v
vanishes. This needs no count of sign components.

Almost everywhere `∂t(sv)=s∇u=∇|u|`: off the zero set use commuting
partials; on it use that a Lipschitz function has zero derivative
almost everywhere on a level set (differentiate at density points).
Integrating in time gives `∇Ψ=sv` weakly because the launch trace is
zero. Together with `Ψ_t=|u|` these continuous representatives give
`Ψ∈C¹,¹` locally, so path inequalities hold even along exceptional rays.
The Lipschitz current `a(|u|,−sv)` equals the signed original current
off the zero set and vanishes on it. The same level-set argument
annuls its divergence there almost everywhere. Lipschitz regularity
rules out a singular part; multiplying a distribution by a discontinuous
sign was never required.

### 2. Averaging and the incoming triangle

Dividing the divergence identity by a gives the wave source
`F=−|u| ∂t log a + sv·∇log a`. For `a=(1−X)^(-1/2)`,
`d log a=dX/[2(1−X)]` vanishes at launch on the sphere because X
is quadratic in the vanishing gradient. Uniformly shrink to width W
and duration D so `r(|∂t log a|+|∇log a|)≤1`. This also works for
smooth positive `a(X)` there; it needs no condition `a′(0)=0`.

Set `M=∫Ψ dΩ/(4π)`. This fixed measure commutes with t and r
derivatives. Testing the spherical Laplacian against one kills it
weakly, leaving `M_tt−M_rr=2M_r/r+⟨F⟩`. Thus for
`H=M_t+M_r`, `G=M_t−M_r`, both nonnegative,

    (∂t−∂r)H ≤ (H−G)/r + (H+G)/(2r).
    d/dt [(ρ−t)^(3/2) H(t,ρ−t)] ≤ −(ρ−t)^(1/2) G(t,ρ−t)/2.

For almost every `R<ρ<R+W` integrate from zero while `t<D` and
`ρ−t>R−W`. The change `(t,r)→(t,ρ=r+t)` has unit Jacobian and
the traces are Lipschitz. Since `H(0,ρ)=0`, both the weighted H and
the integral of weighted G must vanish. Continuity extends both
zeros to the open wedge. Hence `M_t=0`, forcing `|u|=0` at **all**
angles there. On its exterior part the entire vertical past to launch
is available, so Ψ is zero there too.

Take a nonzero launch point at depth `0<δ<min(W,D)/4`. At that point
`Ψ(τ)>0` for some `0<τ<δ`. Travel radially outward for `2δ` at speed
one. The endpoint has `r=R+δ`, `t<3δ` and `R<r+t<R+4δ<R+W`.
Only the endpoint needs the exterior conclusion; the whole path needs
just the collar, where `Ψ_t+Ψ_r≥0`. This is the contradiction.

The proof uses neither a lower bound on the rate nor a global work
estimate. Even granting null gradients, no positive interval stays in
the tested PP domain. At `X<0`, `q>1` is real and the scalar principal
tensor remains Lorentzian. The argument establishes neither scalar
breakdown nor a physical continuation law for the missing channels.
