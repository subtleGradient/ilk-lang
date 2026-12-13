# Does a cold mechanical launch also lose the single-pair lift?

## Freeze AT68

Use disjoint copies of [AT57](AMT-DIRECTION-EMISSION.md) without
prescribed initial slip. Test global magnetic helicity, not a
pointwise invariant. Require separation of the two source regions,
cancellation or accounting of self terms, actual nonlinear control
and an exactly stationary material slice for the projected wedge.
Distinguish gradient forcing from supported motion. Analytic only.

## Result · a nonliftable wedge can be reached without any initial skew

Two mechanical sources starting from cold rest give nonzero
integrated magnetic helicity at eighth drive order. This is a
bath-slice statement for the gradient forces. A second realization
has the same leading coefficient on an exactly stationary material
slice, where it rules out **every** regular single-pair velocity
giving the measured spatial wedge. The proof uses the directional
comparison; it does not repair its earlier optical failures.

### 1. A compact potential with a growing spatial moment

Choose the [AT57 witness](AMT-DIRECTION-EMISSION.md) with
`M=∫ J₄ dt dx ≠ 0` and compact linear material history inside
a radius-R ball during `(0,T)`. Use the fourth-order bath
electric and magnetic entries and put

    A(t,x)=∫₀ᵗ E₄(s,x) ds,      curl A=b₄,     div A=0.

These follow from the cold data, induction and `E₄=d₄` with
zero displacement divergence. It follows that

    A_tt−ΔA=−curl J₄.

A is smooth, compact at each time and has bounded L² time
derivative after T by the emitted energy. Choose a unit n
perpendicular to M and a fixed small positive σ. Set
`W(t)=∫ exp(σ n·x) A(t,x) dx`. Integration by parts gives
`n·W=0` and

    W″−σ² W = σ n×∫ exp(σ n·x) J₄(t,x) dx.

For `t>T` the coefficient of `exp(σt)` is

    (1/2) n×∫ exp[σ(n·x−s)] J₄(s,x) ds dx.

It tends to `n×M/2` as σ decreases to zero by compactness.
Fix σ with nonzero coefficient. Thus `|W(t)|` grows exponentially
in t even though the physical energy is constant: the weight
samples the expanding support. Only the linear coefficient
solution is used on arbitrarily long intervals.

### 2. Cancel self helicity and force a cross term

Let Q be orthogonal, reversing n and rotating its perpendicular
plane by a quarter turn `v↦n×v`. Thus `det Q=−1`.
Transform the second scalar force profile by `x↦Qᵀ(x−z)`.
At this order its potential before translation is
`B(x)=Q A(Qᵀx)`. Indeed the Hessians in the mechanical response
transform by orthogonal conjugation, the axial commutator J₄
by `det(Q) Q`, and its curl by Q. This parity check matters:
the second magnetic field is axial and the potential is polar.
The self helicities therefore cancel exactly at fourth-field
order. For `|z|>2R` the linear material histories have disjoint
supports and no mixed source survives in J₄. The integrated
helicity coefficient of the two-copy wave is then twice

    C_t(z)=∫ A(t,x)·curl B(t,x−z) dx.

Define this correlation mathematically for *all* z, without
assuming superposition of sources at overlapping translations.
Its moment factors as in [AT67](AMT-ROTATION-HELICITY.md):

    ∫ exp(σ n·z) C_t(z) dz
      = W(t)·[σ n×Q W(t)] = −σ |W(t)|².

Here the negative-weight moment of B is `Q W` because `Qᵀn=−n`.
Meanwhile `sup_z |C_t(z)|≤‖A‖₂ ‖b₄‖₂=O(1+t)` by energy
conservation after T. The weighted integral on the fixed ball
`|z|≤2R` can grow at most linearly. Hence at sufficiently large
finite t some initially disjoint translation has `C_t(z)<0`.
Reversing the quarter turn gives the opposite sign by the same
argument. The bound also works with any prescribed fixed minimum
separation greater than `2R`. This is an existence proof, not
postselection on numerical output.

### 3. Actual histories and the spatial identification

First fix t and z from the coefficient test. Apply the two
gradient force profiles, with the actual velocity determining
power. They are compact and have zero total spatial force and
torque at each time. For the resulting exact solution set
`A_actual=∫₀ᵗ E_lab ds`, so `curl A_actual=b_lab` exactly
by the Bianchi identity. The [fixed-time remainder](AMT-DIRECTION-EMISSION.md#4-what-holds-for-the-coupled-solution)
gives L² errors of order `|ε|⁵` in both field entries and
their finite-time electric integral relative to the fourth-order
terms. Hence

    ∫ A_actual·b_lab dx = 2 ε⁸ C_t(z)+O_{t,z}(|ε|⁹).

This is nonzero for all sufficiently small nonzero ε. It
obstructs a bath-spatial lift but the actual material need not
be stationary everywhere on that slice.

For the second realization prescribe the sum of the **linear**
velocity profiles times ε, using [AT63's supporting-force construction](AMT-DIRECTION-STILL.md).
The same cold linear material histories give the same J₄,
so the same integral estimate holds. All velocities are now
exactly zero everywhere after T. The supporting spatial force
is the calculated stress divergence with no comoving power;
it need not be a gradient or vanish at observation. An
instantaneous unforced right restart uses identical slice data.

On the simultaneous rest slice the projected wedge is the
ordinary spatial exterior derivative of the rotational velocity.
For a constant nonzero magnetic conversion the helicity scales
by its square. Any global smooth one-form supplying that curl
has the same helicity by compactness of the electric integral
and integration by parts. A regular single-pair velocity has
identically zero helicity density, even using charts agreeing
on the velocity. This contradicts the nonzero integral without
any assumption about a temporal Clebsch rate, the electric
identification, the optical load or the sum of velocities.
Under joint boosts the slice and experiment transform together.

The exclusion concerns a direct identification in the proposed
model. It neither forces helicity in the source equations nor
excludes a different single-pair evolution that changes the wave
interaction. Earlier incompatible events still block admission.
Analytic deduction after `6333f6f`.
