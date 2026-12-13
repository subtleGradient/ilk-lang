# Do the spatially accessible optical lifts survive the first time derivative?

## Freeze AT27

Use [AT26](AMT-OPTICAL-LIFT.md)'s modulated cylindrical data,
including `d·r=0`, fixed shifted scale initially, velocity ledger,
and the full [AT24](AMT-OPTICAL-COMMON.md) canonical dynamics with
the primary parities. Test first-rate preservation of the lift
using an exact spatial jet, not phase speeds. Retain the time
derivative of the canonical curl shift. Seek a mismatch on the
coefficient of angular curvature of a radial amplitude. No
prescription of the unobserved curl-free rate or campaign.

## Result · the first-rate test fails before any cone comparison

For any positive radial magnetic susceptibility at the cylinder,
the canonical dynamics cannot carry the full tested family while
maintaining the norm ledger and slip perpendicular to rotational
velocity. Only one of those perpendicularities is differentiated.
The calculation compares two smooth spatial starts and does not
assume smooth dependence of any hidden rate on the initial data.

### 1. Data differing only in a higher spatial jet

Use the [AT26 spatial family](AMT-OPTICAL-LIFT.md#1-exact-spatial-family)
on a fixed cylindrical chart off axis in the bath. The symbol B
denotes the shifted canonical magnetic variable; the physical wedge
is `b=B−curl(P g)`, `g=2d/α³`. Use `d` as slip, `b=curl r` and
`Q=q+|d|²/α³=1−|r|²/α³` with no other loads. The perpendicularity
is `d·r=0`. Test all smooth data below with constant Q and `P=0`
initially, so `B=b` throughout the slice.

At a radius R in the patch set

    λ=μ(ρ−R) θ²/(2m),      r=m(cos λ θ̂ + sin λ ρ̂),
    d=U(cos λ ρ̂ − sin λ θ̂),     B=Z ẑ,
    ρZ=m[∂ρ(ρ cos λ)−∂θ sin λ],
    ∂ρ(ρ U cos λ)=∂θ(U sin λ),    U(R,θ)=C/R.

Here m,C are positive with an interior admissible scale as in
AT26. Both μ zero and small nonzero μ give exact local spatial
data. On the ray `θ=0`, the values are the unperturbed
`r=m θ̂`, `U=C/ρ`, `Z=m/ρ` for every μ. Moreover on this ray

    Z_θ=−μ(ρ−R)/ρ,       ∂ρ(ρ U_θ)= μ(ρ−R) U/m.

Thus at the event `ρ=R, θ=0` the values and first spatial
derivatives agree. The mixed derivative `U_ρθ` vanishes there
for either start, whereas `Z_ρθ=−μ/R`. These identities are
exact at finite μ. No rapidly oscillating limit is used.

### 2. The observed wedge rate is insensitive to this difference

By [AT24's combined symmetry](AMT-OPTICAL-COMMON.md#1-hamiltonian-and-discrete-symmetries),
`H_P=H_a=0` identically on the initial slice, `a=grad Q`.
Thus `Q_t=0`, `P_t=−H_Q`, and

    b_t=curl(H_d−P_t g),       d_t=−curl H_B.

In particular the **physical** wedge rate contains the shift
term even on this P-zero slice. The curl expression uses at most
first spatial derivatives, so its value at the event is identical
for both starts. This uses no assumption that `H_d=d`. If the
physical slip must also obey direct induction `b_t=curl d`,
that condition is additional, not a way to distinguish these jets.

At perpendicular d,B, parity and isotropy give
`H_B=h_y(U,Z) ẑ` with h the [two-length restriction](AMT-OPTICAL-TRIAD.md#1-three-invariant-two-dimensional-subspaces)
at fixed Q. Hence the angular component of `d_t` is `∂ρ h_y`.
Taking its θ derivative and subtracting the μ-zero result gives
at the event

    [∂θ(d_t)_θ]=−μ h_yy/R.

The `h_yx` term vanishes by the U jet, and all products of
first derivatives cancel. The subscript outside parentheses
denotes an orthonormal component, not differentiation.

### 3. The required hidden rate predicts a different wedge rate

Write `p=r_t` without imposing any gauge. The norm ledger and
`Q_t=0` force `p·r=0`. In the plane let
`n=cos λ ρ̂−sin λ θ̂`. Differentiating `d·r=0` then fixes

    p·n=−(d_t·r)/U.

An out-of-plane p remains free but drops out of the axial curl.
Along `θ=0` we have `p_θ=0` identically in ρ, so
`∂ρ(ρp_θ)=0`. At the event `λ_θ=U_θ=0`, and the preceding
equation fixes

    [∂θ p_ρ]=m μ h_yy/C,
    [(curl p)_z]=−m μ h_yy/(R C).

This is nonzero for `μ≠0` and `h_yy>0`, contradicting the
identical `b_t` from §2. Both component derivatives are taken
in cylindrical coordinates; the `ρp_θ` factor includes the
spatial frame variation. Nothing is inferred from a coordinate
rotation alone. The tetrad, ray and time derivatives transform
together under a joint boost.

### 4. A control at μ zero and the scope of the rejection

For the unmodulated cylinder the two vector constitutive
derivatives are radial electric and axial magnetic, depending
only on ρ. The shift term `P_t g` is radial too. Thus `b_t=0`,
and `d_t` is purely angular. Taking `p=−(mρ/C)(d_t)_θ ρ̂`
gives zero curl and both required differentiated constraints.
This is a velocity lift through first order: take the angle
rate `p_ρ/m` in the spatial family at λ zero, with `U_t=0`.
It is not a proof of persistence. It also shows why checking
only the symmetric cylinder would miss the failure.

This test retains the primary parities, the specified physical
identification, zero other loads, fixed initial shifted scale,
positive susceptibility and the ability to perturb the initial
orientation on the patch. It **does not** require orthogonal
Clebsch gradients, which may already forbid these spatial data.
Removing `d·r=0` releases the crucial radial rate; adding an
independent prescription for the unseen potential cannot repair
the contradiction while keeping all these assumptions. No
universal exclusion of tensor-only dynamics follows. Analytic
deduction after `5e5257d`.
