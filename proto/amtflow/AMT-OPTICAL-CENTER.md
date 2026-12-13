# Can hidden bulk velocities pay the scale budget at a symmetry center?

## Freeze AT22

Test the [AT21](AMT-OPTICAL-NODE.md) escape through additional
velocity channels using smooth compact symmetric data. Avoid
assuming parity if proper rotations suffice. Derive any necessary
gradient contribution at quadratic order and distinguish this from
a new propagation law. Require actual kinematic extension controls,
not just an argument about choosing the sign of a square root.

## Result · three half-turns fix every vector, but not the shear gradient

For a deterministic rotation-equivariant extension from symmetric
data, even additional signed bulk and rotational velocities cannot
repair the center if the optical scale equation there is unchanged.
This test does not require perpendicular velocities, a unique
Clebsch chart, or reflection symmetry. It instead requires that
the underlying velocity channels, not just their squares, respect
the data symmetry.

### 1. A compact start with no invariant direction

Use [AT21 units](AMT-OPTICAL-NODE.md) in the time-oriented bath
tetrad. In a ball at the origin take the leading electric entry
`e₁=S x`, S a nonzero symmetric trace-free three-by-three
matrix. Diagonalize S by a proper rotation. The three half-turns
about the resulting coordinate axes preserve the vector field:
`e₁(Rx)=R e₁(x)`. No nonzero vector, polar or axial, is fixed
by all of them. This statement concerns actual rotations of the
data in the chosen bath, not a coordinate boost. Under a joint
boost the stabilizer is conjugated along with the bath and the
central worldline.

For a smooth compact extension, choose a radial smooth cutoff ζ
equal to one on the ball. Set

    d=ε curl [−ζ x×(Sx)/3],      b=π=r=0,

since `curl(x×Sx)=−3 Sx`. This preserves the rotations and
`div d=0`. All other load velocities initially vanish. In the
[AT19 Hamiltonian family](AMT-OPTICAL-WORK.md#3-give-up-the-work-coefficient-instead)
set `e=a(q)d`, choose `q=1−|e|²/α³` implicitly on the smooth
branch at one (the q derivative of the residual is one at
zero d). For small ε this is compact relative to rest, `q≤1`
and positive. At release `e_t=0`, `q_t=0`; `div e` need not
vanish beyond leading order for nonconstant a. The choice `a=1`
also passes exact transverse slip at release. Higher-order
reconstruction is not needed for the coefficient contradiction.

### 2. The ledger holds the center fixed

Assume the initial state, any relevant histories, boundaries and
subsequent forcing respect the rotations, and that evolution is
unique for the physical fields. Every velocity vector remains
zero at the fixed center. This includes a background load *if*
it is the speed of a transforming vector; alternatively hold that
channel absent throughout. A separately fluctuating scalar pressure
reservoir is not excluded by the symmetry and would be a change
to this test. A moving material frame initially at rest also
cannot pick a spatial velocity at the center from these data alone.
Under the [instantaneous PP velocity ledger](AMT-CHANNELS.md#from-fields-to-a-sample-and-back),

    q(t,0)=1,              q_tt(0,0)=0.

But at release, with `a(1)=1`, `grad q=0` and `∂j e_i=ε S_ij`
at the center,

    Δq(0,0)=−2 ε² tr(SᵀS)/α³.

Any equation giving `q_tt=c_s² Δq` there with `c_s>0` contradicts
the ledger. This includes the separated canonical comparison at
cold equilibrium. The discrepancy is finite and exact at release.
No hidden sign choice in a square root pays it. An extra velocity
with *spontaneously chosen* direction at this event would require
breaking deterministic equivariance, supplying additional initial
data or losing regularity, none of which is derived here.

The initial wedge is zero and the radius formula is not used.
For the leading kinematic control, inside the shrinking plateau
`e₁=Sx` is a static solution of both free curls with zero b;
`r₁=0` supplies the spatial lift there and the ledger simply
gives a static scale depression away from the center. In the
`a=1` model this local static skew pair works even with the
prescribed static ledger q, since `curl e=0` and b vanishes.
This last control suppresses the **scale equation** being tested.
It shows the conflict locally without requiring global propagation
of a lift through the cutoff. The compact data themselves are
controls for the initial constraints, not random loading from rest.

### 3. A quantitative requirement on any proposed correction

Keep an independent scalar wave principal term of cold speed
`c_s`, no other nonzero sources at the center, and allow a smooth
isotropic correction quadratic in the first spatial derivatives
of e. On the symmetric trace-free test the only nonzero quadratic
invariant is the squared norm. In the equation for q, written
with the correction on the right, the necessary term on this
subspace is therefore

    +(2 c_s²/α³) |sym₀ grad e|².

Here `sym₀` means symmetric trace-free part. An ordinary vorticity
square, divergence square or algebraic skew energy is zero on
this test. Other terms, including velocity gradients of an
independent medium or a changed principal symbol, require a fresh
balance. The displayed coefficient is a diagnostic, not permission
to insert a source with no reciprocal work.

Indeed for the static leading control the term just cancels the
Laplacian of the algebraic slip load. It could come from acting
on `q+|e|²/α³` instead of q, which would be a change of variable
and does not by itself supply any physical coupling. Distinguish
that cancellation from a genuine new contribution to stress.
Analytic deduction after `bb94d24`.
