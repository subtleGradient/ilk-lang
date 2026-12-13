# What can source the first skew wave without adding a spatial direction?

## Freeze AT46

At zero field in [AT45](AMT-ENTROPY-EXCHANGE.md), classify local
algebraic action terms linear in the electromagnetic two-form
using the available material axis, entropy density and one symmetric
shape, allowing parity violation. Check a preferred bath as a separate
source of direction. Test the first nonzero mixing at cold rest
against the light cone, and separate actual wave launch from a
longitudinal polarization. No physical campaign.

## Result · one shape cannot start the wave; a bath can, at a cost

No smooth derivative-free scalar action of the stipulated material
variables can source the first field without an additional direction.
A supplied inertial bath changes this conclusion. Its lowest-order
mixing fails a cold signal test, but a higher-order polarization
can create a genuine nonzero curl from a compact potential force.
This is a local onset calculation, not a closed model of bath recoil.

### 1. No vector from one shape

At zero field the first variation of the local action in K is a
two-form coefficient. In the material rest tetrad it consists of
two spatial vectors, the coefficients of E and b. Entropy density
and scalars cannot orient either one. Diagonalize the symmetric
shape B by a proper rotation. The half-turns about any two distinct
principal axes preserve all these data but have no common nonzero
fixed vector. Thus both coefficients vanish, also for repeated
eigenvalues, even without reflection symmetry. Natural-metric
components in a chosen label basis cannot supply an observable
axis without further physical label structure.

This is pointwise for **all** n,B,u. Consequently the divergence
of the constitutive field at K identically zero also vanishes
on inhomogeneous histories. Under smooth uniqueness, zero initial
field and no incoming field or external current give zero forever.
This argument covers nonlinear local energies as well as [AT45](AMT-ENTROPY-EXCHANGE.md).
It does not cover derivatives of u or B, a second independent
shape, an explicit potential-current term or a spatial bath vector.

### 2. What an additional bath can and cannot do at linear order

Let U be an externally supplied constant unit future timelike
vector, transformed with the experiment, and use its rest frame.
At the common isotropic reference `u=U`, the only first-order
direction from material perturbations is the small relative
velocity v. A linear shape perturbation is symmetric and still
cannot make a vector. The only bilinear field-material terms are
therefore

    A v·E + B₀ v·b.

Use the uncoupled reference blocks of [AT36](AMT-ENTROPY-CURRENT.md)
and the vacuum Maxwell quadratic action, with no other principal
modifications. At phase speed λ along a unit normal l take material
displacement amplitude ξ and transverse potential amplitude p.
For a common real phase derivative, `v=−λξ`, `E_⊥=λp`,
`b=−l×p` with `K=d_ext potential` and AT45 orientation.
Gauss elimination affects only the longitudinal block; take ξ
transverse. At `λ=1` the field diagonal is zero and the mechanical
diagonal strictly positive. The off-diagonal form is

    ξ·(−A p+B₀ l×p).

For any nonzero coefficient pair this is nonzero on some amplitudes,
so the null pencil has a negative direction. With positive kinetic
matrix it becomes positive at large λ, forcing a speed above
baseline light by continuity as in [the onset criterion](AST-ONSET.md).
A nonpositive kinetic matrix already fails the proposed regularity
test. Both parities and both polarizations are accounted for.
This argument is for a light-saturating diagonal, not a model
with an independently lowered cold speed.

### 3. A signed higher-order curl witness

As a comparison add to AT45's Lagrangian

    ℒ_pol=κ (n−1)² K(u,U),     K(u,U)=K_μν u^μ U^ν=Γ v·E_lab,

where κ is a new nonzero coefficient, not inferred or fitted.
Use the future vectors as written, not a spatial drift inserted
again in the comoving clock. The term contributes the electric
polarization `P=κ (n−1)² Γ v` to lab displacement d and no
lab magnetic derivative at fixed material variables. The cold
bilinear mixing above vanishes. Vary the mechanical variables
as well: their new terms are linear in K and its derivatives in
the field equations, and the entropy conjugate includes the
density derivative of the polarization. We test only the first
nonzero right derivatives on a smooth start. A fully dynamical
U and an associated symmetric recoil current are not supplied.

Begin at unstrained cold rest with zero K and apply a compact
potential spatial force per bath volume `(m+1) a`, `a=grad φ`,
with finite right value, no comoving power. Initially inertia
is `m+1`; hence `v=t a+O(t²)`. From the shape equation
`B−I=O(t²)` and production is `O(t⁴)` since the proper
shape rate is driven by the velocity gradient. Entropy balance
in bath components `∂t(nΓ)+div(nΓ v)=production` yields

    n−1=−t² H/2+O(t³),       H=div a+|a|²,
    P=κ t⁵ H² a/4+O(t⁶).

The speed-square term comes from Γ and is required at finite
force. These are time jets at fixed smooth forcing, not a small
velocity replacement in the action. In particular the load here
is an entropy deviation, not PP's algebraic q.

At these orders the lab constitutive pair is vacuum plus P:
`d=E_lab+P+O(t⁴ |K|)`, `H_lab=b_lab+O(t⁴ |K|)`, since
`L−I=O(t⁴)` and the vacuum action is independent of u. The
source-free curls for d and b with zero data then give successively

    E_lab=−κ t⁵ H² a/4+O(t⁶),
    b_lab=−κ t⁶ curl(H² a)/24+O(t⁷),     d=O(t⁷).

Indeed the field jets below order five vanish recursively; the
fifth-order electric coefficient cancels the polarization, and
induction supplies the sixth-order magnetic coefficient. The
polarization reaction cannot change the initial acceleration
since K and its first derivatives start at zero. These statements
assume spatial differentiability of the jets. Divergences of d
and b are preserved. The lab electric field need not be solenoidal.

Choose φ equal to `x+y²/2+y³/6` near zero with a smooth compact
cutoff. At zero `a=x̂`, `H=2`, `grad H=ŷ`, hence
`curl(H² a)=−4 ẑ`. The signed lab magnetic coefficient is
`κ ẑ/6`, despite the purely potential initial acceleration.
The comoving correction at order six from `v×E_lab` vanishes
because their leading vectors are parallel. A one-dimensional
potential on a plateau gives zero curl there at this order;
reversing κ reverses the signal. No particle shape or rotation
is inserted. This is a constructed derivative witness, not
evidence of generic radiation, trapping or spontaneous matter.

### 4. Cost of the escape

The extra timelike bath is a physical direction separate from
the material axis. Treating it as given does not close exchange
with it. For instance the action derivative with respect to U
contains `κ(n−1)² K_μν u^μ`, generally not parallel to U;
its Lie variation cannot simply be discarded in the stress
identity of AT45. Also the [unpolarized margin](AMT-ENTROPY-MARGIN.md)
does not certify this modified pencil. Loaded feedback, the
relation of E versus d to PP slip, and source work must all be
tested before admitting a launch. Analytic deduction after `e14103b`.
