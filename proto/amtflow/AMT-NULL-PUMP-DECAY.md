# Can reciprocal mechanical emission still scatter completely?

## Freeze AT183

Extend [AT180](AMT-NULL-DECAY.md) to the full
[AT181 pump](AMT-NULL-PUMP.md) including algebraic sources,
nonlinear Gauss and repeated acoustic speeds. Test common
shift improvement and coercivity of integrated relative
work, time-integrable low-order sources, free asymptotic
constraints and decay of every bounded moving detector.
Do not infer this from finite-window expansion. Analytic only.

## Result · the pump emits but does not trap small localized data

The [AT180 small-data theorem](AMT-NULL-DECAY.md) extends to
the full [AT181 comparison](AMT-NULL-PUMP.md). Its new
bilinear sources vanish on the sum of the outgoing radial
spaces even though the speeds differ.

### 1. Statement and common shift work

In the uniform bath take U to consist of the three
`j_i⁰−1,∇φ_i` and D,b in metric-dependent Legendre
variables, rescaled as in AT180. For fixed κ and launch
radius L, smooth compact compatible data with sufficiently
small `ε=‖U(0)‖_H²⁰` give a global smooth forward history:

    ‖U(t)‖∞+‖∇U(t)‖∞ ≤ C ε/(1+t),
    ‖U(t)−exp(−t A·∇)U_∞‖₂ ≤ C ε² (1+t)^(−3/8).

Here A denotes the new free direct sum. Constants may
depend on κ,L and the constitutive chart. The history
remains within the causal neighborhood, including the
relative drift bounds, and the limiting fields satisfy
the linear constraints.

For the [AT182 work qualification](AMT-NULL-RADIATION.md#3-return-to-one-finite-nonlinear-detector)
write `X=χ−φ`, `Y=σ−φ` with exterior constants removed.
Define K by `ι_K d⁴x=X F∧dY`. Then

    ∂μ K^μ d⁴x=F∧dX∧dY=Σ S_i d⁴x,       K⁰=−X b·∇Y.

Subtract the **improved** common shift current
`Σ j_i−κ K` from total energy current and remove the
uniform background. The resulting density is

    H_rel=H_tan+κ K⁰

where `H_tan` is the metric-dependent Legendre energy
minus its tangent plane at rest. Indeed the three temporal
momentum slopes are one and the other slopes vanish.
Its improved integral is conserved by compact propagation.
`H_tan` is comparable to `|U|²` near rest, and

    |∫ K⁰| ≤ ‖X‖₆ ‖b‖₃ ‖∇Y‖₂ ≤ C ‖U‖_H¹ ‖U‖₂²

by homogeneous Sobolev and interpolation. Thus the
integrated work is coercive under the small norm proved
below, not conversely. No pointwise positivity of the
improvement is claimed. Changing X by a constant does
not change the integral since `div b=0`.

### 2. Changes in the commuted estimates

Use [AT180's notation and bootstrap](AMT-NULL-DECAY.md#3-commutations-and-the-low-order-pointwise-bound),
including the indices 20,15,10 and simultaneous rotations.
The principal system is the original block and two
additional scalar copies. Its derivative quadratic terms
are separate within each clock. The additional algebraic
source `Q(U,U)+O(|U|³)` has precisely these quadratic
contractions up to signs and constant normalizations,
writing `g_i=∇φ_i`:

    g_i × g_j        in the electric rate,
    b · (g_i−g_j)    in the temporal clock rates.

Indeed the spatial J uses one background time derivative
and two spatial gradients. Each S uses one background
time derivative, the spatial two-form and one spatial
gradient. The charge `J⁰=g₁·(g₂×g₃)` is cubic.
Translations and simultaneous rotations distribute
through the displayed contractions. Scaling produces
additional lower commutations of the same forms since
algebraic terms lack a derivative.

At top order the symmetric energy growth rate remains
`C M`: the new quadratic product costs one pointwise
factor, and coefficient time derivatives are now
`O(|∇U|+|U|²)`. Under `(1+t) M≤K₀ ε`, the estimate
`t‖L₀ Z^I U‖₂≤C K₀ ε E_{m+1}` still holds for
`|I|≤m≤19` by the AT180 index count. The new divergence
error in the interior elliptic estimate costs at most
`C t M² E_m` after multiplication by t since commuted
charge remains cubic. This is bounded by `C(K₀ ε)² E_m`.
No projection to zero electric divergence is made.

The interior gradient, exterior radial and pointwise
estimates therefore persist. In particular the exterior
radial derivative improvement applies off the outgoing
space in **each** block: the remaining radial speeds
are nonpositive and `|t λ−r|≥r` there. This includes
the Maxwell zero speeds. Directional projections commute
with simultaneous rotations.

### 3. Integrability and closure

For `t≥1` take two commuted factors V,W through order 15.
In the exterior `r≥ηt` every outgoing acoustic gradient
is parallel to ω and outgoing Maxwell b is perpendicular
to ω. Each quadratic contraction therefore has a
nonoutgoing factor, bounded pointwise by
`C E₂₀ t^(−3/2)` by the improved radial estimate through
two further rotations. The other factor costs `E₂₀`
in L².

In the interior cut V,W off through `r≤2ηt`, identically
on `r≤ηt`. Each cutoff field has L⁶ norm `≤C E₂₀/t`
by the interior gradient bound and Sobolev, including
the cutoff derivative. Interpolation with L² gives
L⁴ norm `≤C E₂₀ t^(−3/4)`. Hence the same L² product
bound `C E₂₀² t^(−3/2)` holds globally. Higher algebraic
products cost `C M² E₂₀`.

Apply the [AT180 normal correction](AMT-NULL-DECAY.md#4-top-norm-and-the-missing-vector-cancellation)
within each individual acoustic block. Invert the
radial matrix minus c only in that block perpendicular
to its own outgoing direction, never across the repeated
c eigenspace. The additional algebraic sources in the
transport derivatives of the correction cost `C M² E₂₀`
because the correction supplies another factor. Thus
the corrected low-order L² forcing is bounded by

    C [E₂₀² t^(−3/2)+(E₂₀²+E₂₀³)t^(−2)].

The [AT180 closure](AMT-NULL-DECAY.md#5-close-and-scatter)
with top exponent at most `1/16` gives uniform
`E₁₅≤C ε`, the claimed decay and the scattering tail.
The free group leaves the longitudinal electric component
unchanged, so `div D_∞=lim div D(t)` in H⁻¹ by scattering.
The limit vanishes since `‖J⁰‖₂≤C M² E₁₅`. All other
constraints are linear.

On any radius r detector the integral of `H_tan` is
at most `C r³ ε²/(1+t)²`. The absolute improvement
there is bounded by `C r^(5/2) ε³/(1+t)²` using
`‖X‖₆≤C ε` and pointwise bounds on both b and ∇Y.
This excludes even sporadic fixed-radius concentrations
of a fixed positive size at late times, irrespective
of detector motion. It does not yet prove nonzero
asymptotic skew for the [finite detector](AMT-NULL-RADIATION.md)
drive. The complete bath and detector transform together
under joint boosts. This comparison still requires extra
clocks and lacks a PP velocity lift. Analytic deduction
after `637d25c`.
