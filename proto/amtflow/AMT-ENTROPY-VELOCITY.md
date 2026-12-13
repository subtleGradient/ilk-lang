# Is the mechanical velocity the sum of the PP velocities?

## Freeze AT48

Test the [PP spatial split](AMT-CHANNELS.md) on [AT47](AMT-ENTROPY-COMMUTATOR.md)
and its linearized free motion. Compare the curl of the total
velocity directly with induction and the wedge. Check both curl
signs, fully arbitrary potential rates and the effect of changing
tetrads at the central witness. Test whether finite-energy mechanical
and skew waves can simultaneously realize the velocity sum near
rest, distinguishing this bridge from relative internal velocities.

## Result · a real gauge curl is not yet the PP wedge

Identifying the mechanical bath velocity with the sum of PP
velocities fails at the central AT47 event. More generally that
identification removes every finite-energy transverse wave of the
linearized free comparison. The two problems have different causes:
one is kinematic, the other a mismatch of propagating modes.

### 1. An observable constraint without potentials

[PP 103–112](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L103)
writes a flat spatial one-form as `v=dh+V+λ dβ` and the wedge
as `dλ∧dβ`. Test the **extra** identification of that v with
the material three-velocity in a fixed bath. In dimensionless
`(ct,x)/ℓ` units and light speeds one, use [the matrix normalization](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
`e=αV`, `r=α λ grad β`, `b=curl r`. Then

    α curl v = curl e + b.

This identity is instantaneous and unaffected by any exact part
of r or its time rate. If the field slots in this same chart obey
`b_t=σ curl e`, `σ=±1`, it implies

    b_t+σ b=σ α curl v.

The time scale is `t_p`, not the memory time τ. With potential
total motion and zero initial b, both conventions keep b zero.
This is an incompatibility with a **specified** irrotational
motion, not a claim that potential forces always give such motion.
For example a curl of the material acceleration can change it.
The pinned [Lean wave assumption](AMT-CHANNELS.md#source-and-assumption-ledger)
alone does not impose either first-order orientation.

### 2. The AT47 event, including the changing rest frame

In [AT47](AMT-ENTROPY-COMMUTATOR.md#4-the-central-magnetic-coefficient)
the lab velocity remains a potential gradient; the gauge two-form
is closed and its lab fields satisfy induction exactly. At zero
position put `k=κ ε³ δ/(198τ)≠0` using the same dimensionless
units. There

    b_lab=k t¹² ẑ+O(t¹³),      curl E_lab=12 k t¹¹ ẑ+O(t¹²).

Thus the two contributions in the spatial identity cannot cancel,
even after any fixed nonzero conversion of each field or reversal
of a sign. Changing time and length units consistently only changes
the nonzero coefficients. The mechanical curl is identically zero.

This also survives using the material rest projections of K in
the spatial identity **at this event**. Take a rotation-free
boosted triad. The whole central worldline has v zero, so its
rest b equals lab b. Differentiating the boosted electric
projection in space at the center adds terms of order
`|∇v| |b_lab|=O(t¹³)`; spatial triad boost corrections start
quadratically in v. Directional rest derivatives there are
the lab spatial ones. If one differentiates projected potentials
instead of flat ones, the projected curl of a scalar gradient
is proportional to the antisymmetric projected velocity gradient
times its proper time derivative. That antisymmetric gradient
is zero at the center, since v vanishes there and its spatial
Jacobian is symmetric. The same observation applies to the
gradient in `λ Dβ` for regular potentials. No assertion about
global orthogonal slices in the varying medium is required.
Using lab displacement d instead of E also leaves the leading
central curl unchanged: the `J₁₀×a` correction is cubic in
position. Singular charts are not a repair of this smooth test.

### 3. A free linear obstruction independent of the witness

Linearize about the unforced cold rest state of AT47, working
with **signed first variations** and vanishing reference velocity
channels. Take the flat spatial split as above. The polarization
has no bilinear mixing there; the two free curls are Maxwell's
and the [AT36 mechanical tangent](AMT-ENTROPY-CURRENT.md#4-front-and-release-controls)
has transverse speed `c_T²=α/(m+1)` and relaxation rate `ν=1/τ`.
At this order frame corrections multiplying perturbations vanish.
For smooth data of finite spatial energy on all space with
square integrable first derivatives, on any open free interval,

    (∂tt−Δ)b=0,
    (∂tt+ν∂t−c_T² Δ)ω=0,      ω=curl v.

The second equation follows by curling momentum and using the
proper linear Maxwell stress rate; pressure drops out. The
velocity sum would make `αω=b+σ b_t` a free light wave as well.
At every nonzero spatial Fourier magnitude k the two equations
for ω imply

    ν ω_t=(1−c_T²) k² ω,       ω_tt=−k²ω.

The first would give a positive real squared exponent, the
second a negative one. Hence ω vanishes. This calculation may
be localized to compact frequency annuli to avoid any high
derivative assumption. The remaining `b_t=−σ b` is incompatible
with the light wave equation except for b zero. Solenoidal e
then has zero curl and vanishes in L². No spatially uniform
harmonic mode has finite energy on all space. The two sign
conventions give the same exclusion.

The purely longitudinal linear sector with e and b zero passes
this particular curl identity. Conversely an independent transverse
wave with v zero satisfies the decoupled equations but not the
velocity sum. The comparison concerns exact linearization of
the relativistic laws in the bath, not an extrapolation to finite
drift. A joint boost transforms the chosen bath as well.

### 4. Decision

The first-wave calculation establishes generation in a proposed
gauge sector only. It fails the direct velocity identification.
One could instead interpret the PP spatial sum as an internal
relative velocity distinct from material transport, as allowed
in [the earlier channel reading](AMT-CHANNELS.md#L60). That
requires its own load, momentum and emergence tests. Alternatively
a common velocity would need a coupled linear spectrum and nonlinear
feedback preserving the displayed curl constraint. Altering only
the hidden potential rate cannot do it. Analytic deduction after
`145f86c`.
