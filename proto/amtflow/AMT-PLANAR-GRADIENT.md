# Does gradient orthogonality remove the planar rate ambiguity?

## Freeze AT13

In the planar stream class of [the nonaxial test](AMT-NONAXIAL-RATE.md)
compare equal local tensor entries and first rates while imposing
orthogonal Clebsch gradients G. Use conjugate harmonic coordinates
for the lift difference. Test G at the initial slice and through
evolution separately. Seek a sharp restriction or a surviving
counterexample, with nonzero wedge and signed acceleration checks.
Analytic only.

## Result · the second compatibility check changes the answer

On a regular planar patch with nonzero wedge and nonvanishing lift
difference, maintaining G through second time order forces the two
loads to agree locally for the ensuing free wave. Initial G and
even its first time derivative do **not** suffice. This is a
conditional uniqueness result for the observable given existence
of both lifts, not a generator of admissible data.

### 1. Normalize the two streams

Use the leading free curl pair and `ṙ=e`, `div r=0`, no other
loads, in the [same inertial bath](AMT-NONAXIAL-RATE.md).
Take z-independent planar streams `r±=J grad ψ±`, where J rotates
the plane by 90 degrees. Add time-only functions to make
`ψ_tt=Δψ` exactly. On the initial open patch, equal b and e
give, after choosing the remaining affine time gauges,

    ψ±=M±u,     Δu=0,      ∂t u=0.

The difference stays that same harmonic function in the local
domain of dependence by wave uniqueness. Assume `grad u≠0`;
take v a harmonic conjugate. Equal D and D_t imply
`grad u·grad M=grad u·grad M_t=0`, so initially `M=F(v)`,
`M_t=G₀(v)` locally. The physical plane Laplacian is
`s(∂uu+∂vv)` with `s=|grad u|²>0`, `log s` harmonic since the
coordinate map is conformal with nonzero derivative.

Where the lift is nonzero, G and `div r=0` imply `Δβ=0` and
the harmonic conjugate of β is a function of ψ with nonzero
derivative. Equivalently

    Δψ/|grad ψ|² = A(t,ψ).

Conversely integrate `f″/f′=−A` in ψ to make `f(ψ)` harmonic
and take its conjugate for β, with multiplier `1/f′` up to
orientation. This local criterion is independent of the conformal
factor s. Initially both ratios are `F″/(1+F′²)`, independent
of u. Since `ψ±=F±u`, A must be constant there, say κ, common
to both. Nonzero b means `κ≠0`. Multiply the streams and both
coordinates by κ, translating the conjugate coordinate as needed.
The wave equation is unchanged with the rescaled s. Denote the
resulting coordinates by u,w and set

    F=−log|cos w|,   p=F′=tan w,   d=F″=1+p²,   M_t=G(w).

Here G(w) denotes the initial mean stream rate, not the gradient
condition. The initial ratio is now one. The physical wave fixes
`M_tt=s d`.

### 2. Second-order restriction on the conformal factor

Let `R±=(M_uu+M_ww)/[(M_u±1)²+M_w²]`. Since initially R is
constant, compatibility at first order requires `R_t` to be a
function of `F±u`. Direct differentiation gives
`(G″−2pG′)/d`, independent of u, thus a common constant k.
Consequently `R_tt` too must be a function of `F±u`: all terms
from ψ derivatives of the initial A and of its first time
derivative vanish. The quotient rule gives

    R±,tt = A₀ ∓ 2s_u + Z(w),
    A₀=s_uu+s_ww+2p s_w+2d s,
    Z=−(2G′²+4k p G′)/d.

Indeed the numerator second derivative is `(∂uu+∂ww)(sd)`;
subtract `2(±∂u+p∂w)(sd)+2G′²+4k pG′` and divide by d.
Use `d′=2pd`, `d″−2p d′=2d²`. Applying `∂w∓p∂u` to the
respective equations and taking sum and difference yields

    ∂w(A₀+Z)+2p s_uu=0,      2s_uw+p ∂u A₀=0.

Set `T=s_u` and work first on intervals where p is nonzero.
The second identity gives `∂u A₀=−2T_w/p`; differentiate the
first in u and substitute. Together these require

    T_ww−(d/p)T_w−p² T_uu=0,
    T_uu+T_ww+2(p+1/p)T_w+2d T=0.

Eliminating `T_ww` gives `3T_w=−p(∂uu+2)T`. Differentiate in w
and substitute back in the first equation. The terms linear in
d cancel, leaving

    (∂uu−1)(∂uu−4)T=0.

Thus s is a function of w plus linear combinations with constant
coefficients of `exp(±u) cos w` and `exp(±2u) cos² w`. This
follows by solving the constant-coefficient equation in u and
then the first-order w equation for each mode, integrating once
in u. The missing constraint is conformality:

    s(s_uu+s_ww)−s_u²−s_w²=0.

In this finite exponential polynomial the coefficients at `±4u`
come only from squaring the respective extreme mode `exp(±2u)h(w)`.
They are `h h″−h′²`, nonzero for any nonzero constant multiple
of `cos² w`. Hence both modes vanish. The same argument at `±2u`
now kills the `exp(±u) cos w` modes. We conclude `s_u=0`, also
at isolated zeros of p by continuity.

### 3. Prediction and countercontrols

Since s depends only on w, the equation for `M_u` is the same
wave equation with zero initial data and rate. Thus `M_u=0`
locally as long as the backward cone stays in the patch.
This uses the physical light cone in conformal coordinates,
not unit coordinate speed in u,w. The load contrast is

    α³(D₊−D₋)=4s M_u,

so it vanishes identically there. The result uses no sign choice
for the hidden offset and no bound on higher spatial frequencies.
It does not assert that evolving G-compatible initial data by
free waves preserves G. The bath and plane transform together
under joint boosts; no loaded nonlinear cone is certified.

For a failed start take `u=log ρ,w=θ` on an open polar chart,
`s=exp(−2u)`, the normalized F above and `G=0`. Initial G and
its first compatibility condition hold, and `e·b=0` automatically
for the planar streams. But the contrast has second derivative
`4s s_u d≠0` initially. The second-order test rejects the pair.
For a positive control take Cartesian `s=1` and
`M=−log|cos(w+t)|` on a regular box. It solves the free wave,
both ratios are one throughout, the wedge is nonzero and the
two loads agree even with nonzero slip.

This removes the [unrestricted planar failure](AMT-NONAXIAL-RATE.md)
only under an additional maintained constraint and on the stated
regular patch. It says nothing yet about global matching, zero
wedge, arbitrary three-dimensional polarizations, or a constitutive
reason for enforcing G. Analytic deduction after `2d8db26`.
