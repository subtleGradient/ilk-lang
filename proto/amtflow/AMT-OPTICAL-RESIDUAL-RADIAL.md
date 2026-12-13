# Can any common radial clock cover the load and slow the skew waves?

## Freeze AT125

Replace the polynomial of [AT123](AMT-OPTICAL-RESIDUAL.md)
by smooth `H=h(φ,Z)` with unit cold speed, including a
scale potential. Keep measured displacement and the two-load
inequality. Compare both signs of the free radial curvature
jet of [AT124](AMT-OPTICAL-RESIDUAL-SIGN.md) with the necessary
speed at a pure slip release. Require compatible data and
characteristics, distinguish pointwise amplitude from derivative
domains, and identify the minimal nonradial escape. Analytic only.

## Result · the two requirements force incompatible cold slopes

In this family, covering the rotational velocity of all smooth
weak releases forces `h_ZZ(0,0)=0`. Keeping the loaded speed
bound at pure slip forces `h_ZZ(0,0)≤−2a`. This contradiction
already uses a fixed circle radius. Neither a scale potential
nor higher radial powers change it.

### 1. Domain, exchange and characteristics

Use `Z=(|d|²+|b|²+π²/κ+κ|∇φ|²)/2`, κ positive, from
[AT123](AMT-OPTICAL-RESIDUAL.md). Take a smooth local density
`h(φ,Z)` with `g=h_Z`, `g(0,0)=1`, `h_φ(0,0)=0`.
Require the velocity budget `φ≥a|r|²` for some smooth lift
with `curl r=b`, and the support bound `q=1−φ−a|d|²`
for the measured `e=d`. The equations are

    d_t=−curl(g b),       b_t=curl(g d),
    φ_t=g π/κ,            π_t=−h_φ+κ div(g ∇φ).

They conserve energy with the same flux `−g²(d×b+π∇φ)`
by the product rule. In normalized variables X of AT123
the principal Hessian is `g I+h_ZZ X⊗X`, positive near zero,
so the same local symmetric energy argument applies. The
question is whether every sufficiently small **pointwise**
state with the tested initial constraints can be admitted.
No uniform derivative bound is being imposed.

### 2. Rotation test

Repeat the [AT124 circle](AMT-OPTICAL-RESIDUAL-SIGN.md#3-a-closed-circle-where-the-clock-gradient-has-the-wrong-sign)
of radius one, initially `r=f e_θ`, `d=π=0`, `φ=a f²`,
and take `r_t=g d` for computing the circulation. At the
circle `f=F>0, f′=0, f″=K`, with the same local absence of
z dependence. Hence `φ=a F²`, `Z=F²/2`,

    g_ρ=h_ZZ F(K−F).

For `D=φ−a|r|²`, the operator `L` of AT124 gives the same
identity with `Z/κ` replaced by `−h_φ/κ`. Thus

    D_tt/g=−h_φ/κ+2a g F²−2a F³ h_ZZ (K−F).

All constitutive entries in this formula are evaluated at
`(a F²,F²/2)` independently of K. A negative result defeats
every lift by the same fixed-disk Stokes test: the circulation
is fixed by b and the axisymmetric φ bounds the mean square
speed. The initial circle saturates that bound and its first
rate. Both signs and arbitrary finite magnitudes of K are
available at fixed small F by narrowing the quadratic
perturbation while keeping its first derivative `O(F)`.
The interval of smooth existence need only be positive for
each individual datum.

Consequently `h_ZZ(a F²,F²/2)=0` for all sufficiently small
positive F. Continuity gives the required zero at cold rest.
There was no need to shrink a physical circle toward an
unresolved point, assume static equilibrium, or infer
incompatibility from a trial primitive alone.

### 3. Slip test

Start on a patch with constant nonzero small d and
`φ=π=r=b=0`. This satisfies the budget exactly and the
initial rate with `r_t=g d`. A solenoidal compact extension
of d is the curl of a cut-off linear potential. Take a
wave normal parallel to d. Transverse electric and magnetic
variations with no scalar increment satisfy both divergences,
the gradient constraint and are orthogonal to X. On this
subspace the Hessian acts by g and the physical curl modes
have speeds `±g`. They change measured tensor entries and
are not zero-speed constraint modes. Thus necessarily

    g(0,Z)≤1−2a Z,       Z=|d|²/2.

The cold right derivative is `h_ZZ(0,0)≤−2a`, inconsistent
with §2. This is a bound on fronts in the same material
rest coordinates as the load, boosted together with them,
not a requirement that every polarization saturate q.

### 4. What a different law must address

At minimum the slip-dependent slowing must be separable
from the tested magnetic dependence, or the relation between
the scalar and curl principal blocks must change. Simply
dropping all magnetic dependence of the clock in a proposed
nonradial law is not justified: equality of mixed Hessians
then matters for reciprocal work and the scalar branch
also needs the speed bound. A restriction on dynamically
accessible derivatives could avoid the large-K probe but
would need derivation and preservation. The counterexample
tests prepared smooth data, not generation of these profiles
by an admitted cold drive. Analytic deduction after `6e4c1a2`.
