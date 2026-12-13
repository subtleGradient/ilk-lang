# Does the instantaneous tensor remember a returned shear?

## Freeze AT28

Test whether the [CM Maxwell response](AMT-LOSS.md) can be
reconstructed from the PP tensor after a longitudinal potential
drive with sign reversal, zero final deformation and no initially
planted memory. Compare response at a point, on an open region
and from a whole history. Require causal relativistic linear
tangents, a compact force construction, energy and stress signs
and the distinction between full symmetric shear and skew slots.
Test whether derivative reconstruction can reduce the apparent
five memory components in this restricted class. No physical run.

## Result · a signed traction survives the return

For the tested assignment of mechanical velocity to PP channels,
the tensor and all its local derivatives on a quiet patch can
miss the first variation of an observable shear stress. This is
a conflict between two simultaneous interpretations of the medium,
not a proof that AMT must acquire five more fields. In a compatible
linear medium the entire stress history can instead be carried
by a decaying displacement integral. What matters is whether the
signed information for that integral is actually available.

### 1. Exact tangent, specified channel bridge

Use the [CM time-domain Maxwell law](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L826)
for trace-free strain, not the loss tangent of a tensor entry.
For momentum and bulk response take the [SC-1 + R1 rest tangent](SC1-RELAX.md#4-linear-stress-modes-and-characteristics)
as **OURS**. With c one, proper bath time, `ν=1/τ>0`,
`w=m+1`, `m=1/2` or 1, `K=1`, `μ=α=1/137`, the equations for
the first signed-amplitude coefficients are

    ξ_t=v,     θ=div ξ,     E(v)=sym grad v−I div v/3,
    σ_t+νσ=2μ E(v),     w v_t=K grad θ+div σ+f.

Here σ is tensile-positive deviatoric stress, not a spatial
two-form. These are exact variations about rest, not a finite
speed approximation to a large motion. The time direction is
the rest four-velocity and the strain derivative is spatially
projected. Under a joint boost transform the entire pulse,
clock and stress; the two front speeds in this tetrad satisfy
`c_T²=μ/w`, `c_L²=(K+4μ/3)/w<1`. In particular no instantaneous
bulk projection or high-De approximation enters.

The [PP split](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
does not by itself map this signed displacement history to the
tensor. Test the following explicit bridge: a potential mechanical
velocity is longitudinal L, with zero background change, slip
and Clebsch velocity, and no independently excited skew during
such a drive. A fixed metric rest tetrad is the first comparison;
also allow a smooth metric congruence differing by first order
from the bath. This is a hypothesis to falsify, not the assertion
that the missing PP channels must physically vanish.

### 2. Compact load and reversal

Choose any nonzero constant symmetric trace-free matrix S.
Let `Φ` be a smooth compact cutoff of `x·Sx/2` equal to that
polynomial on a ball of radius R. Choose a nonnegative nonzero
smooth bump g strictly inside `(-T,0)`. Start at unstrained rest.
On the ball prescribe the **force coefficient** `w g″ grad Φ`.
There `ξ=g Sx` solves the momentum equation because `θ=0`
and the shear is uniform in space. Specifically

    v=g′ Sx,     σ=2μ h(t) S,
    h(t)=∫_{−T}ᵗ exp[−ν(t−s)] g′(s) ds
        =g(t)−ν∫_{−T}ᵗ exp[−ν(t−s)] g(s) ds.

Apply the displayed compact potential force everywhere and set
it to zero after the bump. The global linear initial value
solution is longitudinal: taking curl of momentum and using
`div E(v)=Δv/2+grad div v/6` gives a homogeneous damped wave
for curl v with zero data. No claim is made that the cutoff
region follows the affine displacement.

For a desired finite observation time H choose `R>T+H` in
light units. On `|x|<R−T−H` through H the solution must be
the affine one by finite propagation. In detail

    U=w|v|²/2+Kθ²/2+σ:σ/(4μ),
    ∂t U−div(Kθ v+σ v)=f·v−ν σ:σ/(2μ).

The normal flux is bounded by `c_L U`: in direction n pair
`Kθ v·n+σ:E(v⊗n)` with the weighted strain variables, where
here `E(v⊗n)=dev sym(v⊗n)`. The squared dual factor is
`K(v·n)²+2μ|dev sym(v⊗n)|²≤(K+4μ/3)|v|²`.
Integration on the backward cone proves the comparison. This
also accounts for the work: a uniform stress can receive energy
through boundary flux even where the local force vanishes. The
loss term is positive heat production at quadratic order under
R1, not deletion of stress energy.

At t zero both displacement and velocity have returned to zero
on an open spacetime neighbourhood, but

    σ(0)=−2μν S ∫_{−T}⁰ exp(νs) g(s) ds ≠0,
    σ(t)=exp(−νt) σ(0)       for 0≤t≤H there.

Reversing g reverses σ. Measure the difference of normal tractions
along any two principal axes with unequal eigenvalues, or the
tangential traction on a bisector normal. This is a local stress
observable even though its divergence is zero. The signed effect
vanishes for this return if ν is zero; there was no initially
stored strain, prescribed circulation or residual displacement.

### 3. Exactly which information is lost

The skew slots vanish in the tested bridge. The [instantaneous
ledger](AMT-CHANNELS.md#from-fields-to-a-sample-and-back) changes
only at second order through `|L|²`. Furthermore the congruence
enters the symmetric metric multiplied by `1/q−q`, zero at
rest. Thus the first variation of U vanishes on both histories
even if the metric frame moves smoothly at first order. The
same holds for every fixed finite spatial or temporal jet.
For the fixed-frame algebraic reader fed **the linear velocities**
the complete tensor histories even coincide under reversal,
since the two L fields are opposite. At the return, the linear
fields themselves vanish locally for a nonzero interval.

No differentiable function of the indicated tensor samples
can have these two different first-order traction responses.
This is not equality of every coefficient of two solutions of
an unknown nonlinear completion. A singular reconstruction from
higher-order signatures, an independent frame history, or actual
generation of a signed tensor channel changes the premise. If
all trace-free S are allowed, the possible returned stresses
span five dimensions at a point. That rank statement concerns
the observable, not the number of functions required per grid
point. An isotropic collection of scalar and vector **values**
and their time derivatives at isotropic rest has no linear
equivariant map onto that symmetric trace-free representation.
Spatial derivatives can change the representation.

### 4. A constructive compression of the linear memory

For constant μ and ν and zero initial shear, define a polar
vector A in the bath by `A_t+ν A=v`, `A(−T)=0`. Then

    σ=2μ dev sym grad A

identically by commuting the derivatives and using uniqueness
of the relaxation ODE. If `v=grad φ`, even a scalar time
integral `a_t+νa=φ` suffices with `A=grad a`; the spatial
constant in φ is immaterial. For the test `A=h Sx`, so A
itself is zero at the origin while its gradient carries all
five signed stress components. This explains how a point-value
count can overstate the required independent state.

If the signed velocity history already exists in the physical
data, reconstruct this integral on demand; do not archive both
it and its stress. But the tested PP tensor history does **not**
give the needed signed linear input. Replacing v by PP slip
would give zero in this example. Neither construction justifies
encoding nonlinear memory by compatible gradients at finite
strain, when transport and differentiation need not commute.
Analytic deduction after `9ad78fb`.
