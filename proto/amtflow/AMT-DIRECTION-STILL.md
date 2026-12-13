# Does the projected Clebsch wedge evade the long-wave test?

## Freeze AT63

Use [AT62](AMT-DIRECTION-LONG.md) with calculated spatial forcing
from cold rest. Seek a stationary observation patch without any
assumption on temporal Clebsch rates. Require an exact compatible
solution, reaction force including power, support and an actual
magnetic coefficient on the patch. Distinguish supported material
from a force-free detector and check whether release is necessary
for a principal cone test. No campaign.

## Result · the unknown temporal rate drops out on a prepared slice

For every fixed action in the [AT62 class](AMT-DIRECTION-LONG.md)
the long-wave obstruction survives the projected Clebsch reading
on a controlled history. Only one simultaneous rest slice is
needed. The forcing is more general than the gradient launch of
AT62. It includes the reaction required to keep the receiver at
rest. The test does not assert this happens in free propagation.

### 1. Realize a prescribed motion without prescribing the field

Keep the dilated potentials `X_L` of AT62. In bath coordinates
prescribe the three-velocity `v=ε grad_x ∂t X_L` from the cold
past through an observation time after the drive. For fixed L
the motion is smooth, compact and timelike for small ε. Integrate
the flow for the labels; the spatial map remains invertible.
No gauge variable, heat or natural metric is prescribed. In the
exterior of the launch ball the labels are exactly stationary.
The velocity everywhere is exactly zero once `t>LT`.

For clarity the [transported effort equations](AMT-REFERENCE-PREPARE.md#2-remove-the-apparent-loss-of-a-derivative)
extend beyond a quadratic action. With known motion let X denote
the six lab fluxes and z the material variables, including known
kinematics. Put

    Y=∂_X ℋ_lab(X,z)+(−v×b,v×d),      S=∂_X Y.

Here ℋ is the electric Legendre transform at fixed material
state. The added linear map is symmetric. At cold rest S is
identity, so the smooth map is locally invertible with positive
symmetric S. The exact differentiated effort equation is

    S⁻¹ D₀Y = (−curl Y₂,curl Y₁) + P_v X
               + S⁻¹ (∂_z Y)_X D₀z,

where `D₀=∂t+v·∇`, `P_v X` acts as `(X·∇)v−X div v` on each
flux, and z includes v in the chain rule. The proper rates and
the prescribed motion give `D₀z` without field derivatives.
This follows directly from the two curl equations; the propagated
divergences have zero data. The curl matrices in this paired
system are symmetric. The remaining unknowns are transported
with the same material derivative. Thus the prescribed problem
has a symmetric hyperbolic extension with finite propagation
on a compact regular state range. The fixed-interval estimates
of [AT57](AMT-DIRECTION-EMISSION.md#4-what-holds-for-the-coupled-solution)
apply at each fixed L: the smooth coefficients, initial cold
state and motion tend to the rest problem as ε tends to zero.
No uniform lifespan as L grows is used.

The first material variations coincide with those of AT62 since
the prescribed first velocity is exactly its linear solution.
The fourth field coefficient uses only those variations; consequently
the scaled magnetic entry is still `ε⁴ a b_a+O_L(|ε|⁵)` where
`a=τ/L`. In the fixed exterior the density of labels stays one,
A stays identity, and the elastic and entropy coefficients vanish
through order four: the field cannot enter their rest tangent,
and all lower material rates vanish there. This argument uses
the corrected energy derivatives, not a zero-field substitution.

### 2. Work and the actual speed test

Calculate the lab spatial components of `div T_total` on this
solution and prescribe them as a fixed spacetime forcing profile
in the **full** equations. The time component is `v·force_sp`
for the actual evolving velocity, by the gauge equations and
conjugate entropy and shape rates. This realizes the trajectory
by uniqueness, as in [AT54](AMT-DIRECTION-LOCAL.md#4-compatibility-and-actual-local-solutions).
The force is smooth and spatially compact on each finite interval
by finite support; construct slightly beyond observation and
smoothly cut off the profile later if needed. Its net work is
the integrated stress-energy change from the cold state. Its
power at the stationary receiver is identically zero, although
its spatial reaction need not vanish. No gradient or zero-torque
claim is made for the full force.

The profile is not a feedback constraint on perturbations.
Neither the prescribed spatial source nor its algebraic power
changes the principal pencil. Therefore the necessary optical
budget in [AT62 §3](AMT-DIRECTION-LONG.md#3-necessary-optical-budget)
applies to the full system on this trajectory, not to the
prescribed-motion subsystem alone.

### 3. A single spatial test with no clock-rate hypothesis

Choose a fixed scaled time s after separation with `b₀(s)` nonzero
and a compact smooth spatial vector test Φ in a small exterior
ball with `∫ b₀(s)·Φ d³y ≠ 0`. Existence follows from the
nonzero free wave in AT62. On this entire ball at `t=Ls`, u is
the constant bath normal. Thus for [the projected PP pair](AMT-CHANNELS.md#L62)

    D_i β=∂i β,     (d_space R)_ij=∂i λ ∂j β−∂j λ ∂i β

exactly. No bound on either time derivative is needed. Even
chartwise potentials suffice if the physical one-form R agrees
on overlaps and has no singular defect. A discontinuous choice
of R would not supply the proposed smooth physical velocity.

Test its normalized curl against Φ. As in AT62, the optical
budget bounds `‖r/(ε⁴a)‖∞` in the small-amplitude limit by a
constant independent of L. Spatial integration by parts gives

    L |γ| |∫ b_a(s)·Φ d³y| ≤ C₀ ∫ |curl_y Φ| d³y.

The left diverges for the fixed nonzero conversion γ. Choose
one finite L violating this limiting inequality, then ε small
enough at that L. The contradiction applies to all smooth lifts,
including ones with arbitrarily large temporal rates.

The same instantaneous test applies to the data as initial
conditions for the unforced right Cauchy problem: the material
axis and its spatial derivatives on the slice are unchanged,
even if acceleration jumps at release. This is a one-sided
release, not a proof of a globally smooth switch-off before
observation. No release is needed for the supported falsifier.
If a proposed reading breaks earlier, physical admission ends
there. The remaining alternatives must change the storage,
propagation or identification hypotheses, or explain why these
controlled histories are excluded. Analytic deduction after
`19f99de`.
