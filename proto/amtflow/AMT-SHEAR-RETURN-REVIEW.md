# AT28 review: what carries the sign of a returned shear?

## Independent analytic freeze · 2026-12-13

Review [AT28](AMT-SHEAR-RETURN.md) at working blob
`e8eef836f2f00c257b35985f90f1e15094211552` (result visible).
Use exact signed variations at unloaded rest. Check both masses,
all front normals and compact original forcing, including the cutoff.
Reject if a transverse mode is sourced, the exterior can change the
stated patch, or a sign or factor fails in traction, storage, flux
or heat. Check the elastic limit and the net work over the return.

Differentiate the [PP reader](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
including frame motion. Look for signed information in jets and history;
distinguish pointwise stress rank from compatible memory fields. Test
the derivative reconstruction against the evolution and initial data.
No numerical tolerances, campaign or physical admission.

## Verdict · confirmed under the specified bridge

The quiet patch has opposite first-order tractions for the two loads.
Its **local body-force work integrates to zero**. Stress work across
its boundary supplies both the residual energy and the heat. The PP
reader loses the sign even if given the entire linear pulse. This tests
a proposed identification of channels, not a joint PP–CM solution.

### Propagation from the actual force

[CM 826–829](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L826)
gives the factor two and relaxation sign. The deviatoric application,
bulk term and inertia here use the [R1 tangent](SC1-RELAX.md#4-linear-stress-modes-and-characteristics)
at `s=1, χ=0`. In the bath tetrad set `D=∂t`, with all gradients
orthogonal to the constant bath four-velocity. For a unit spatial
normal n, the principal part of `w D²v` has normal stiffness

    M v = K n(n·v) + 2μ [dev sym(v⊗n)] n
        = μ v + (K+μ/3) n(n·v).

Hence squared speeds are `1/(137w)` twice and `415/(411w)` once,
at most `830/1233 < 1`; modes with zero principal velocity amplitude
have zero speed by the strain and stress equations. The positive
quadratic energy below symmetrizes the propagating system including
its stationary modes. Displacement follows by time integration. The
cone lies inside the light cone also under joint boosts of bath,
data and source. This says nothing about finite strained backgrounds.

For `z=curl v`, applying `D+ν` to the curled momentum equation gives
`w(D²+νD)z=μ Δz` since the **whole** force is a gradient, including
the derivative of the cutoff. Both initial data vanish. Thus on full
space v is potential, even though the shell need not return to rest.
The gradient force also has zero net force and torque by integration
by parts. A local harmonic gradient alone would not fix the PP split.

Contract momentum with v, `Dθ=div v` with `Kθ` and the Maxwell
equation with `σ/(2μ)`. The interior stress powers cancel, giving

    e = (w|v|² + Kθ² + |σ|²/(2μ))/2,
    D e = div F + f·v − ν|σ|²/(2μ),    F = Kθ v + σ v.

Here `F·n` is inward work, not outward energy flux. Its square is
bounded by `(Kθ²+|σ|²/(2μ)) v·M v ≤ c_L² e²`. For the difference
from the affine solution, integrate over balls of radius
`R−c_L(t+T)` starting at `−T`. The moving boundary contributes
`F·n−c_L e ≤ 0`, the force difference vanishes, and initial energy
is zero. This proves equality there, including ξ by integration,
without assigning finite total energy to the affine comparison.
The smaller light-speed patch in AT28 is sufficient.

### Independent sign and work checks

Write `J(t)=∫_{−T}ᵗ exp[−ν(t−s)]g(s) ds`. The relaxed strain in
R1 is `Z=νJ S` since `DZ=ν(gS−Z)`. Thus `σ=2μ(g−νJ)S`, uniform
and divergence free, leaving precisely `w g″ Sx` to accelerate
the patch. For orthonormal eigenvectors i,j with `λ_i>λ_j`, the
traction on `(i+j)/√2` resolved along `(i−j)/√2` at return is
`−μνJ(0)(λ_i−λ_j)`. It reverses with the load, decays as `exp(−νt)`
until the comparison ends, and vanishes at `ν=0`. Isotropic pressure
cannot change this component.

At each interior x, `f·v=w|Sx|² D(g′²)/2`. In contrast, with
`h=g−νJ` and `g′=Dh+νh`, the net boundary work per unit volume
of any fixed subregion of the patch is

    ∫_{−T}⁰ div F dt = 2μ |S|² ∫_{−T}⁰ h g′ dt
                    = μ |S|² [h(0)² + 2ν ∫_{−T}⁰ h² dt] > 0.

These are the stored and dissipated terms respectively, both even
under reversal. After return the stored term feeds heat at twice
the stress decay rate. Over all space compact support removes the
boundary term, so global body-force work through return is positive;
the shell cannot be discarded. This is quadratic tangent accounting,
with the heat interpretation supplied by [R1](SC1-RELAX.md#3-a-conserved-current-not-just-a-heat-counter).

### Reader and state count

With `V=R=Ω=0`, zero background load and `L=εv`, the reader gives
`q=1−ε²|v|²`. At `q=1` the coefficient of `δ(u♭⊗u♭)` vanishes;
the remaining symmetric variation is `−δq(η+2u♭⊗u♭)=0`.
The skew variation is zero by hypothesis. This holds identically
in spacetime, hence for every fixed finite jet and for differentiable
history readers on a finite smooth observation window. In a fixed
frame even the algebraic samples coincide exactly for opposite linear
inputs on `q>0`. A moving frame need not give that stronger equality.
Nonzero background load, a separately observed signed drive or a
different skew law would require a fresh check.

At the origin the velocity history itself vanishes. Yet the map
`S ↦ σ(0)` is a nonzero multiple of the identity on trace-free
symmetric matrices. No isotropic linear point reader of scalars and
vectors, including their time derivatives, has this output: the
isotropic rank-two tensor is pure trace and the rank-three alternating
tensor has zero symmetric part. Spatial derivatives evade that test.
Indeed `σ−2μ dev sym grad A` obeys the homogeneous relaxation ODE
with zero initial data when `(D+ν)A=v` and A starts at zero. For
potential v the same argument gives `σ=2μ dev Hess a` with zero
initial a and `(D+ν)a=φ`; adding a time-only function to φ drops
out. The scalar requires a supplied or reconstructed potential, not
just the local value of v. Neither this identity nor pointwise rank
establishes a minimum nonlinear state count.
