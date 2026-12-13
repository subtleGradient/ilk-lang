# Does transverse induction preserve a spatial Clebsch lift?

## Freeze AT9

On a regular patch of the leading PP wave pair, test local
integrability of the direction picked by perpendicular slip and
rotational velocity. Predict an obstruction visible in spatial
derivatives of the skew data alone. Seek compatible initial lifts
which lose it under free propagation, distinguishing zeroth-order
compatibility, compatible first rates and later failure. Require
matched curl signs, both gradient and velocity orthogonality at
the start, and a positive control. Local analytic probes only.

## Result · even compatible first rates can fail at second order in time

In the [AT7 convention](AMT-COMPACT-LIFT.md) take the fixed inertial
bath tetrad, dimensionless rest time and spatial coordinates.
The free pair is `ė=−curl b`, `ḃ=curl e`, both divergences zero.
All statements concern leading signed-amplitude coefficients. For
any spatial `r=l grad β`, `b=curl r` implies `r·b=0`. Impose
also `e·r=0`. On a regular patch where `P=e×b≠0` and r is
nonzero, r must be parallel to P. Thus

    P·curl P = 0.

Indeed `curl(aP)=grad a×P+a curl P`; take the dot product with P.
Even if r vanishes at some points, wherever the test is strictly
nonzero it forces r to vanish on an open set and hence b to
vanish there, a contradiction. P is the negative of the normalized
wave energy flux in this orientation. This is a rest-space derivative
test, transformed with the bath under a joint boost, not a curl of
the material velocity. It requires neither the scale split nor a
stored potential. Vanishing is necessary, not sufficient.

### A regular counterexample

On a box about `(x,y,z)=(1,1,0)` let `g=x`, `f=exp(−z/g)`.
Initially take

    e=(0,f,g),     b=(0,0,1),     l=−y,     β=x.

Both fields are solenoidal. `r=(−y,0,0)` has the required curl.
The two gradients are nonzero and perpendicular, and T holds.
The linear pair admits smooth local evolution by the wave equations.
Data can be studied on a smaller domain of dependence; global
extension carrying a lift is not assumed.

For a compatible first jet choose

    l_t=x−z,    β_t=y+f,
    r_t=(x−z−y f_x, −y, −y f_z).

Then `curl r_t=(−f_z,−1,f_x)=curl e`. Also `ė=0` and
`e·r_t=−y(f+g f_z)=0`. The time derivative of gradient
orthogonality is `1−1=0`. Thus even a selection law checking
the two orthogonalities and induction to first order could
accept this jet. No velocity radius degeneracy is needed.

### What fails

The wave evolution is independent of y locally, `e_x` (the
first vector component) stays zero by the wave equation with
zero data and rate, and `b_tt=0` initially. Use
`N=P/P₁=(1,v,w)` on the patch with `P₁>0`. To second order
in time the numerators of v and w come only from `b₁=−t f_z`
up to cubic error; the common denominator is
`f+t(f f_x+g)+O(t²)`. Consequently, with `H=f_x+g/f`,

    v=t−t²H+O(t³),       w=t f_z−t² H f_z+O(t³),
    N·curl N=−v_z−v w_x+w v_x
             =t²(H_z−f_zx)+O(t³)=t²/f+O(t³).

All remainders hold with one spatial derivative on a smaller
closed box by smoothness. Since `P·curl P=P₁² N·curl N`,
the leading coefficient is f, strictly positive. No smooth
lift obeying T can persist for even a short positive time,
regardless of the potential rate chosen. Reversing both curl
signs reverses time and leaves this even-order obstruction.

For a control replace g by one and f by `exp(−z)`. Then
`e=(0,f cosh t,1)`, `b=(f sinh t,0,1)` solve the pair and
`v=tanh t`, `w=−f sinh t`. The twist vanishes exactly.
An actual positive lift control is [the regular standing wave](AMT-PACKET-JETS.md#2-why-the-long-wave-limit-requires-care):
its P has fixed direction and its displayed potentials propagate
both constraints on the regular patch.

This example concerns the two explicit perpendicularities, not
an additional requirement `e·b=0` (initially `e·b=g`). It
excludes arbitrary free propagation of all such locally compatible
data, not propagation of a smaller invariant family. Neither
compact preparation nor a nonlinear stress law is supplied.
Analytic deduction after `c7b3038`.
