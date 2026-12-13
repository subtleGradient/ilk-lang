# Independent check of the azimuthal radiation control

## Freeze ATR10 · 2026-12-13

Target [AT10](AMT-ORTHOGONAL-RADIATION.md), freeze `3afd40b`, draft
blob `3b3f168b68df0b4e5db1d187b070ae8dc22a0f31`. Exact analytic
checks only, in [AT7 units](AMT-COMPACT-LIFT.md) in the constant
inertial bath, with joint transport of tetrad, slice and data.
Under the [relativity gate](../../.tasks/task-shatter-relativity.md)
this tests a leading free sector only. No physical launch.

Reject for a wrong curl or flux sign, loss of polarization or compact
signal support, an axial distribution, a missed circulation ambiguity
in whole-space recovery, or unbounded integrated load. Check load
curvature against width changes. Require two smooth compact launches
with zero initial r giving identical seven entries on an open patch
at the same later time and unequal immediate rates. Check the backward
cones and the forward difference, including zero contrast controls.
Separate chart regularity from smoothness of the physical vectors.

## Verdict · freeze `e977589`

**Pass for the leading family.** The two launches even give identical
local wedge histories for a time interval around the comparison event.
The load agrees there only at the comparison time. The missing sign
is available from the full slice or the earlier history.

### Wave, axis and circulation

Set `a=ẑ`, `s=x²+y²`, `Jx=(−y,x,0)`. For an independent regularity
check solve the scalar wave in four transverse coordinates and z with
zero displacement and radial-in-the-four velocity `F(s,z)`, now using
s for their squared radius. The smooth radial solution G satisfies

    G_tt = 4s G_ss + 8 G_s + G_zz.

Restrict to two transverse coordinates. The product rule gives
`Δ(Jx G)=Jx G_tt`, so `r=Jx G` is the unique three-space wave with
the stated data. The extra coordinates are only a proof device.
Three-space wave propagation gives the unit cone and, for initial
support in a ball of radius R, support in `||x|−t|≤R` for `t>R`
by the spherical means formula. Differentiation preserves this bound.

Directly `div r=0` and

    e=Jx G_t,    b=(−x G_z,−y G_z,2G+2s G_s).

Hence `div e=div b=0`, `ḃ=curl e`, `ė=−curl b` and `e·b=0`.
But `∂t(e·r)` starts at `|e(0)|²`. The [PP determinant example](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L365)
at `02617fb` assumes the former perpendicularity; it does not derive
either one as an evolution equation.

Off axis `r♭=sG dθ`, with orthogonal gradients of `l=sG` and θ.
Use angle charts differing by multiples of `2π`, not the distributional
derivative of a cut angle. The Cartesian form `G(−y dx+x dy)` is
smooth even on axis. Its period `2πsG` equals the axial flux through
the disk since `b_z=2∂s(sG)`. Thus no line flux survives, and a
constant of radial integration would violate smoothness unless zero.
Independently, two compact divergence-free lifts of the same curl
differ by a harmonic vector of compact support, hence coincide.
Neither argument licenses instantaneous physical communication.

### Energy versus load

For `U=(|e|²+|b|²)/2`, `∂t U=div(e×b)`, so the outgoing current
is `−e×b` with magnitude at most U. For `v=e(0)` use the unitary
spatial Fourier transform, `k=|ξ|`. The [velocity ledger](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
with only these two velocity channels gives

    α³ ∫D dx = ∫ |v̂|² [cos²(kt) + sin²(kt)/k²] d³ξ.

The bracket is bounded by `1+k⁻²` off zero, integrable against the
smooth rapidly decreasing spectral weight in three dimensions. This
proves uniform boundedness independently of shell decay. For the
width control `v(x/L)` the second time derivative at zero of this
scaled integral is `2L(L²‖v‖₂²−‖∇v‖₂²)` by Parseval. Both signs
occur; zero curvature at one width does not establish conservation.

### Reachability and the local rate

Use AT10's cutoff χ equal to one across the annulus plus a radial
margin M greater than T, supported away from the axis. The launch
is exactly of the required form: `F_±(s,z)=χ(√s) f_±(z)/s` extends
by zero near zero. Both start with `r=b=0`. On the plateau write
`r=u(z,t)∇θ`. Since `Δ∇θ=0` there and `∂z∇θ=0`, u solves the
one-dimensional wave equation with initial velocity `f_±` and zero
displacement. Every backward ball from the annulus at `t<M` stays
in the plateau, since radial distance changes by at most path length.

Put `t=T+τ`, `|z|+|τ|<T/2`, `t<M`. The integration interval
`[z−t,z+t]` contains the full unit bump and lies inside the constant
h region. Thus half the integral is `th+(±2C−2Th)/2`, giving

    u_±=±C+hτ,    e_±=h∇θ,    b_±=0,
    α³ D_±=[h²+(±C+hτ)²]/ρ²,
    α³ (D₊−D₋)=4Chτ/ρ².

This is an exact forward difference, not just a formal jet. At τ=0
all spatial derivatives agree; the rate contrast vanishes if either
C or h vanishes. For nonzero Ch the launches differ inside the past
cone, and the disk fluxes at T differ by `4πC`. No complete-slice
ambiguity or failure of causal propagation follows. Here `∇l=0`,
so the radius substitution would divide by zero. The result concerns
the velocity ledger, not regular radius charts, nonlinear stress
balance or admission of a material law.
