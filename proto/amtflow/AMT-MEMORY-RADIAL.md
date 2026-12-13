# Do two tensor rates on the entire slice determine free acceleration?

## Freeze AT33

Strengthen [AT32](AMT-MEMORY-RELEASE.md) in spherical symmetry.
Seek compact smooth returns with identical pointwise acceleration
magnitudes but different signed radial accelerations, including
all nonlinear pressure and inertia terms of R1. Use disjoint
common and sign-changing acceleration profiles, shooting for regular
memory at the inner edge. Check exact timelike access, central
regularity, the velocity split, both tensor rates and what distinguishes
the histories next. Separate constitutive release from full AMT.

## Result · two rates fail even with the full spatial record at release

In this comparison the first two right time derivatives of every
tensor component can agree on all space while the next material
acceleration differs. The construction uses a common acceleration
in one shell and opposite accelerations in another. Simply reversing
the entire drive would not establish the required nonlinear equality.

### 1. A local constitutive map from the drive to release stress

In the same inertial bath and [R1 units](SC1-RELAX.md) as
[AT32](AMT-MEMORY-RELEASE.md), prescribe a radial motion of the
label at radius r, keeping its angular coordinates fixed:

    R(t,r)=r(1+g(t)u(r)),    z=r u′(r),    v_rad=r g′ u.

Here g is a fixed nonnegative nonzero smooth bump inside `(0,T)`.
The unknown small profile u is zero outside a fixed ball. This is
a controlled displacement, not an imposed circulation. At T the
motion returns exactly to identity. The principal stretches are
`f_r=1+g(u+z)`, `f_t=1+gu` (twice). The full inverse material
metric `h⁻¹` has entries `Γ² f_r²,f_t²,f_t²` where
`Γ=(1−r²g′²u²)^(−1/2)`. Thus

    s=(Γ f_r f_t²)⁻¹,     C=s^(2/3) h⁻¹.

Evolve the [proper metric and heat rates](AMT-MEMORY-PATH.md#3-follow-the-correct-particles-using-only-past-data)
from identity and zero with clock factor `1/Γ`. In the radial
basis they are diagonal and local in the parameters `(r²,u,z)`.
For small profiles on this finite interval define the smooth functions

    P(r²,u,z)=S_rr(T)−P_c,    N(r²,u,z)=S_θθ(T)−P_c,
    W(r²,u,z)=e(T)+S_rr(T).

They include heat and the full shape-dependent mean flux.
At T, `s=1`, `S=bI−α dev γ⁻¹`, `b=1/2+α(tr γ⁻¹−3)/2`.
In particular P depends on γ alone. At `u=z=0` both excesses
vanish and `W=m+1`. Their first variations at that state are

    δP=k δz,    δN=−k δz/2,    k=4α J/3>0,
    J=τ⁻¹∫₀ᵀ exp[−(T−t)/τ] g(t) dt.

Indeed `δC=2g δz diag(2,−1,−1)/3`; the velocity square has
zero derivative there. Relaxation averages this with the displayed
kernel and neither density nor the trace term varies at return.
The derivatives are used only to invert smooth maps. All subsequent
matching conditions are imposed on the exact functions.

### 2. Inward construction and the regular center

Prescribe the desired right radial acceleration A(r) on a fixed
annulus `a<r<b₀`, with compact support inside. Invert P for
`z=Z(r²,u,p)` where p denotes the desired radial excess, possible
uniformly near rest since `P_z=k` there. The [rest momentum balance](AMT-MEMORY-RELEASE.md#2-release-momentum-and-work)
is exactly the following two ODEs, integrated from `u=p=0` at b₀:

    u′=Z/r,     p′=−2(p−N)/r−W A.

Evaluate N,W at the inverted arguments. The divergence term is the
spherical divergence of the anisotropic stress; using e alone as
inertia would give a different shooting problem. On the closed
annulus small smooth finite-parameter drives give unique small
smooth profiles by ODE dependence. In the outer collar they vanish.
The one inner condition we impose is `p(a)=0`.

To see why this suffices, at return write
`γ=diag(exp(2l),exp(−l),exp(−l))`. Then `P=2α l+O(l²)` near
zero, directly from S, so `p=0` implies `l=0` and `N=0`.
With A zero, p remains zero under continuation inward. At
`r²=0,z=0` the path is isotropic for *any* small u: Γ is one
and C is I. Hence `Z(0,u,0)=0` and by smooth factorization
`Z(r²,u,0)=r² H(r²,u)` with smooth H. The remaining inner
equation is `du/d(r²)=H/2`, regular through zero. Since H
vanishes for u zero, small boundary values stay small on this
fixed interval. This gives a smooth radial extension, not a
singular integration through the axis. It agrees to all orders
at a by uniqueness on the force-free collar. The driven fields
are smooth in Cartesian coordinates there and at zero: the
radial versus tangential strain difference is smooth in r² and
vanishes at zero, cancelling the radial projector denominator.

### 3. Meet both inner conditions with exactly matching squares

Choose two disjoint open subintervals of the annulus. In each
choose compact smooth nonzero functions `f_i,h_i` with
`∫r³ f_i dr=0`, `∫r³ h_i dr=1` (for example take a derivative
of a bump divided by r³ for f and normalize a positive bump for h).
Set

    A_±=ε f₁+c₁ h₁ ± (ε f₂+c₂ h₂).

By disjoint supports `A_+²=A_−²` identically for all coefficients.
Shoot separately for the two profiles, using the **same** c₁,c₂.
At zero the linearized radial equation is

    (r³ δp)′=−(m+1) r³ δA.

Thus the Jacobian of `(p_+(a),p_−(a))` in `(c₁,c₂)` is
`(m+1)/a³` times `[[1,1],[1,−1]]`, invertible. The implicit
function theorem gives exact common coefficients `c_i(ε)=O(ε²)`
for every sufficiently small ε. They solve the regularity conditions,
not a fit to any physical target. For nonzero small ε the second
shell has opposite nonzero accelerations somewhere. The first shell
prevents the two boundary conditions from becoming dependent at
linear order. Outside the annulus A is zero in both histories.

All fields remain near the cold comparison for small ε, with
positive stretches, sublight speeds, proper clock, and the strict
rest acoustic margins of [R1](SC1-RELAX.md#4-linear-stress-modes-and-characteristics).
The supporting force, integrated work and switch are as in AT32.
The new histories can involve both signs of compression; they do
not obey an extra hard density or mean-pressure ceiling. The radial
ODE constructs controlled data, not instantaneous physical feedback
between shells during evolution.

### 4. What the tensor records

For this reading impose regular radial symmetry, a solenoidal
spatial slip and a spatial wedge equal to a curl in the bath
[velocity split](AMT-FRAME-RECOVERY.md#source-and-scope).
Each is a radial divergence-free vector after dualizing the wedge.
Its flux is constant in radius and zero by regularity at zero.
Thus both skew slots vanish. This argument uses proper rotations
only. It does not by itself exclude a curl-free rotational velocity.
Use the purely longitudinal branch `L=v`, no background or rotational
load, and the material axis, so `q=1−|v|²`. A smooth radial
velocity is a potential gradient. These assignments are hypotheses
on the comparison, not a derivation of uniquely selected channels.

At release the whole tensor is η and its first right rate zero.
For a smooth radial right continuation the second derivatives
are `M₀₀,tt=2A²`, `Mᵢⱼ,tt=2A²δᵢⱼ`, `M₀ᵢ,tt=0`, the same
on all space including all spatial derivatives. But
`M₀ᵢ,ttt=−12 A³ n_i` with n the radial unit vector away from
zero. The opposite shell distinguishes them. This is the exact
rest expansion of AT32; all jets refer to a specified bath
slice and transform together under a joint boost. For the null
control ε zero both states stay cold. The pair tests the necessary
free derivatives of the proposed stress law, not uniqueness of
an AMT evolution. The earlier [history reconstruction](AMT-MEMORY-PATH.md)
uses information excluded from this restart test.
Analytic deduction after `45ff431`.
