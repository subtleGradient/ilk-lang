# Can an arbitrarily long quiet tensor record miss a future response?

## Freeze AT34

Test the longitudinal [AT33 reader](AMT-MEMORY-RADIAL.md) under
the [R1 pressureless heat law](SC1-RELAX.md#L138). Seek exact
compact timelike returns with zero residual shape mismatch but
nonzero heat from initially cold material, using two time profiles
and solving for the second spatial displacement. Require free
stationarity without a holding force, identical tensor histories
through every subsequent quiet interval and a common force with
distinct predicted acceleration. Test whether matching total work
removes the ambiguity. Analytic only.

## Result · all quiet rates and total work can agree

The proposed R1 medium can retain different amounts of heat at a
given location after **all** elastic stress deviations have vanished.
This can happen starting from cold rest without directly injecting
heat. Two such preparations can cost equal net work. Every subsequent
unforced tensor sample agrees on the tested mechanical reader,
but a common force produces different accelerations. Increasing the
number of rates at restart cannot fix this example.

### 1. Return the shape exactly

Use [AT33's radial kinematics](AMT-MEMORY-RADIAL.md) and choose
two smooth nonnegative time bumps g and h with disjoint supports
strictly inside `(0,T)`, g first. Prescribe a controlled label radius

    R(t,r)=r[1+g(t)u(r)+h(t)v(r)],   z=r u′,    w=r v′.

Here u and v are displacement profiles, not the velocity. Choose
`u=ε f(r)` for a nonzero smooth bump in a shell `a<r<b`, `a>0`.
The profile v will be determined before starting the motion.
At each label use the actual speed `R_t`, `Γ=(1−R_t²)^(−1/2)`,
stretches `f_r=R_r`, `f_t=R/r`, and

    h_body⁻¹=diag(Γ² f_r²,f_t²,f_t²),   s=1/(Γ f_r f_t²),
    C=s^(2/3) h_body⁻¹,   D_proper=Γ ∂t|label.

Start with `γ=I,χ=0` and use the [proper R1 equations](SC1-RELAX.md#2-state-and-algebraic-rates).
At T let `p(r²,u,z,v,w)` be the excess radial momentum flux over
`P_c`. This smooth constitutive function vanishes at the cold
parameters, and

    p_w(0 profiles)=(4α/3τ)∫₀ᵀ exp[−(T−t)/τ] h(t)dt > 0.

This is the signed AT33 derivative, uniform in r on the ball.
At return `F=I`, `s=1`; pressureless heat does not enter p.
By radial symmetry and unit determinant, γ has only one shape
parameter. The nonzero derivative of p with respect to that
parameter at identity makes `p=0` equivalent to `γ=I` nearby.

Solve `p=0` exactly for `w=W(r²,u,z,v)` by the implicit function
theorem. Integrate `r v′=W` inward from `v(b)=0` on the shell.
The outer collar is zero. Small ε gives a unique small smooth
solution on this fixed annulus by smooth dependence. In the inner
region u and z vanish; `W(0,0,0,v)=0` for all small v because
the central deformation with w zero is isotropic at every time.
Hence `W(r²,0,0,v)=r² H(r²,v)` smoothly. Solve
`dv/d(r²)=H/2` to the center, regular since `H(r²,0)=0`.
Thus v is smooth in r² near zero and the full Cartesian map is
smooth. The second pulse need not be confined to the first shell,
but neither pulse extends outside b. This is a choice of drive, not
a nonlocal constitutive response.

These exact small motions have positive stretches, sublight speed
and stay in the regular neighbourhood of the [R1 rest tangent](SC1-RELAX.md#4-linear-stress-modes-and-characteristics).
The proper clock and relativistic radial stretch were retained
when solving p, even though Γ has zero first variation. No added
density or mean-pressure ceiling is assumed during preparation.

### 2. Strict heat from mechanical work alone

At a radius where `f′≠0`, take a positive maximum of g during
the first pulse. There `Γ=1` and `f_r−f_t=g ε r f′≠0`,
so C is not identity. If production at this label vanished
throughout, `dev(γ⁻¹ C)=0` throughout because the matrix is
similar to a positive symmetric matrix. Its determinant is one,
so `γ=C`, implying `D_proper γ=0` and hence `C=I`, a contradiction.
By continuity production is positive on an interval and

    χ(T,r)=∫₀ᵀ μ tr[(dev(γ⁻¹ C))²]/(2τ Γ s) dt > 0.

The second pulse cannot undo this integral. For the null control
ε zero, v is zero by uniqueness and no heat appears. The drive
is the compact four-force `∂μ T^{μν}`, orthogonal to material
four-velocity by the R1 balance. Its net bath work is exactly
`∫χ(T,x) d³x`, since the geometry and shape return, no material
is lost and there is no flux deviation at infinity. This need
not equal gross actuator effort.

### 3. A truly free quiet interval

The shape is already identity at the end of the second bump:
on the final idle interval the local ODE at `C=I` has unique
backward solution from identity. With material at rest thereafter,

    T⁰⁰=m+1/2+χ(x),    T⁰ⁱ=0,    Tⁱʲ=δᵢⱼ/2.

The gradients of χ exert no force under this particular law.
The current is conserved, heat and γ remain constant and the
supporting force vanishes. These fields are an exact smooth free
solution for an arbitrary quiet duration. On the [longitudinal
reader](AMT-MEMORY-RADIAL.md#4-what-the-tensor-records) every U
is η everywhere with all time rates zero. This uses no thermal
contribution to q or the skew channels. A thermal geometry or
heat transport law would change the comparison.

Repeat with two separate choices of shell about the same center,
the first ball ending strictly inside the second shell. For each
family net work is continuous in ε, zero at zero and positive at
a fixed small positive amplitude. Choose any common work strictly
between zero and the smaller of the two positive values. Continuity
gives two nonzero preparations at this work. At a radius in the
outer shell with nonzero outer f′, the inner preparation has
χ zero and the outer has χ positive. This argument does not
require the outer preparation to leave its interior cold.

### 4. Read out the difference

Apply the same compact radial spatial force density F in the bath,
nonzero at the selected radius, switched on with a finite right
value. Supply the time component `v_material·F` for no comoving
heat input. At onset the pressure gradient is zero, so the exact
[momentum identity](AMT-MEMORY-RELEASE.md#2-release-momentum-and-work)
requires

    ∂t v_material(0+) = F/(m+1+χ).

The warmer parcel accelerates less. Even the right second derivative
of `M₀₀` now differs, being twice the squared acceleration. A joint
boost transforms the drive, four-acceleration, recorded slices and
bath together; these are matched rest observations. This is a
necessary local response, not a claim of long smooth evolution.

Thus even the full quiet history plus one integrated energy number
does not suffice for restart with arbitrary new forcing. There is
no contradiction with [reconstruction from preparation](AMT-MEMORY-PATH.md):
that record contains both pulses. Replay from cold data can recover
χ; saving another derived history of χ is unnecessary. A restart
that discards the preparation must retain or regenerate enough
information to distinguish these states. This result depends on
the pressureless retained heat of **our** R1 comparison, not a
deduction of a new fundamental AMT field. Analytic deduction after
`88cdd07`.
