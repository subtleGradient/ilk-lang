# How many scale derivatives suffice without gradient orthogonality?

## Freeze AT15

Test the [planar counterexample](AMT-NONAXIAL-RATE.md) without
requiring sustained orthogonal gradients or choosing a specific
polarization axis in the plane. In the free, solenoidal,
zero-other-load class, seek a sharp cutoff in consecutive time
derivatives of the load for local agreement on compatible data.
Use the harmonic difference and test both zero and nonzero initial
wedge. Separate uniqueness from stable evolution and stored state.
Analytic only.

## Result · order three is sufficient and sometimes necessary

On an open planar disk, compatible data `(e,b,D,D_t,D_tt,D_ttt)`
determine the future load in the forward domain of dependence.
If the initial wedge is nonzero anywhere on that disk, order two
suffices. Both orders are sharp within this list of consecutive
derivatives. These are statements about equal data **as functions
on an open set**, not a pointwise state count.

This matters because the [source audit](AMT-ORTHOGONAL-SOURCE.md)
does not establish orthogonal Clebsch gradients as a dynamical
invariant. This result needs neither that constraint nor a
conversion from velocity to radius.

### 1. Equal jets force a commuting direction or harmonic data

Use [the planar stream conventions](AMT-NONAXIAL-RATE.md) in
dimensionless inertial bath coordinates. In particular `r_t=e`,
`div r=0`, `b=curl r`, `e_t=−curl b`,
`α³D=|e|²+|r|²`. The planar spatial gradients are in a fixed
plane, r and e tangent to it, all fields independent of the
normal coordinate. The bath tetrad, plane and time derivatives
transform together under joint boosts. All results concern the
leading Minkowski wave cone and the first nonzero load coefficient.

Compare two solutions on the disk at time zero. Equality of e,b
propagates in its cone by the free equations. Write
`r±=J grad(M±u)`, J a right-angle rotation. As in
[AT14](AMT-PLANAR-ZERO.md#1-two-possibilities-on-the-disk), after
spatially constant stream gauges, u is time independent and
harmonic there, and M solves `M_tt=ΔM`. Thus

    α³(D₊−D₋)=4 grad u·grad M.

If u is constant there is nothing to prove. Otherwise the zeros
of its gradient are isolated. Near any regular point take the
harmonic conjugate v and `s=|grad u|²`. Equality through first
order implies initial `M=F(v)`, `M_t=G(v)` locally. Since the
Laplacian is `s(∂uu+∂vv)`, the second and third contrasts on
the initial slice are

    α³ [D_tt]  = 4s s_u F″,     b_normal = s F″,
    α³ [D_ttt] = 4s s_u G″,     (b_normal)_t = s G″,

with brackets plus minus minus. If either wedge datum is nonzero
somewhere and the corresponding contrast vanishes, `s_u=0` on
an open patch. This is a geometric constraint on u alone:
`grad u·grad |grad u|²=0`. Harmonic analyticity extends that
identity over the connected disk even where the wedge vanishes.

There are only two geometries for this branch. Locally `log s`
is harmonic, so `s=C exp(a v)` with constants `C>0,a` on a
regular patch. In complex spatial coordinate z with holomorphic
`f=u+i v`, the derivative has `|f′|²=s`. Hence
`f′ exp(i a f/2)` is constant by its constant modulus. If a is
zero, u is affine. Otherwise `exp(i a f/2)` is affine in z,
and u is locally a constant plus a multiple of the angle about
one point. More explicitly `f′=K/(z−z₀)` for nonzero imaginary
K. The identity `(z−z₀)f′=K` extends throughout the disk by
analyticity, excluding a center inside and excluding critical
points. A harmonic conjugate exists throughout the disk by
simple connectivity. This step avoids assuming that a coordinate
chart on one small patch covers the cone.

In the affine case differentiation along a fixed direction,
and in the angular case the generator of rotations about z₀,
commutes with the spatial Laplacian. In either case it is a
nowhere-zero scalar multiple of `grad u·grad`. Applied to M it
has zero initial data and rate on the whole disk. Physical wave
uniqueness therefore gives zero contrast in the entire cone.

If both b and its rate vanish throughout the initial disk, the
two initial M data are harmonic and their affine interpolation
in time solves the wave equation there. Agreement through first
order then suffices. This completes all cases without analyticity
of the physical initial wave profiles or a Taylor series in time.

### 2. A delayed contrast with nonzero slip

The [reviewed quadratic example](AMT-NONAXIAL-RATE-REVIEW.md)
already shows order one can fail with nonzero wedge. For a sharp
zero-wedge control set

    u=(x²−y²)/2,    v=xy,    S=x²+y²,
    M=t v²/2 + t³ S/6 + t⁵/30.

Indeed `Δ(v²/2)=S`, `ΔS=4`, so `M_tt=ΔM=tS+2t³/3`. The
two streams `M±u` have identical slip and wedge histories and
`e·b=0`. On a box near `(2,1)` the velocities and initial slip
are nonzero. The local planar Clebsch construction by transverse
flow coordinates applies throughout a short time interval since
the stream gradients do not vanish. The initial wedge is zero
and its rate is S. Direct subtraction gives

    α³(D₊−D₋)=(4/3)t³(x²−y²).

Thus not even the whole initial second jet suffices in general.
No claim is made that the two local lifts result from the same
compact preparation or maintain gradient orthogonality.

### 3. Implications for state

These higher derivatives probe projections of one missing direction,
not three independent new physical fields. Write `H=α³D−|e|²`.
Then

    H_t/2 = r·e,
    H_tt/2−|e|² = r·e_t,
    H_ttt/2−3e·e_t = r·e_tt.

All e derivatives on the right follow from the free pair. At a
point where two probe vectors span the plane, two projections
already reconstruct r. At deficient rank the argument above
uses neighbouring data, not division by a small determinant.
On a full decaying slice the curl and divergence already fix r.
Do not store the list of jets on top of a recoverable state.
The proof supplies neither uniform conditioning of reconstruction
nor a closed hyperbolic system for arbitrary input jets, let alone
reciprocal stress, mechanical loading or localization. Analytic
deduction after `a83b03d`.
