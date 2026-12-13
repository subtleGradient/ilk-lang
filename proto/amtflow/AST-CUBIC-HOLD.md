# Fixed relaxation: can a prepared binding gap survive charge exchange?

## Freeze CP3

After [CP2](AST-CUBIC-RELEASE.md), keep one sufficiently long but
finite R1 time fixed independently of observation duration. Use
the bounded C3 law, `M=1`, smooth unforced evolution after a finite
mechanical preparation. Test whether subtracting heat **already
deposited** from the mechanical error controls all later exchange by
the much smaller recoverable error. Predict a conditional persistent
strict gap using [CT1](AST-CUBIC-TRAVEL.md) density regularity, without
closeness to a scalar minimizer. Track dependence on the relaxation
rate and compatibility of the conditional bounds at smooth release.
No assumption that regularity propagates. Analytic only.

## Result · fixed law, conditional on a material regularity interval

There is a time-independent estimate. Once the reference preparation
has a strict scalar gap, one can choose one finite τ, then one finite
holding time and one smooth taper, **all before choosing the observation
interval**. The full gap survives on every interval satisfying the
material hypotheses below. In exchange for removing CP2's dependence
of τ on the horizon, this result introduces a continuation condition.
It is not a proof of indefinite persistence.

### 1. Separate the two smallness scales

Write `ν=1/τ`, `0<ν≤1` in the normalized units. Fix an upper bound
on the nonnegative total lab excess B, possibly large. Use the CT1
notation and scalar energy E. Let

    h(t)=∫ nχ,        D(t)=B−E(t)−h(t),       n=sΓ.

Here h is accumulated heat per label integrated with the conserved
lab label measure, not an optional energy subtraction from the
binding test. Its derivative is exactly the integrated R1 production.
By [relative energy coercivity](AST-CUBIC-SCATTER.md#hypotheses-and-balances)
`D≍‖X‖₂²` on the small branch. Heat left inside D contributes
`nχ(Γ−1)` and is nonnegative.

On a smooth isolated unforced slab assume

    ‖(δ,v,Z)‖_{W^{1,∞}} + ‖∇Z‖₃ + ‖χ‖∞ ≤ ε₀,      χ≥0,
    [∇δ]_{C^{0,1/2}} ≤ c₀ ν.

Take initial `h(0)≤ε₀²` and `√D(0)≤c₁ν`. Here `ε₀,c₀,c₁`
are sufficiently small constants depending on the fixed energy
bound and law coefficients other than ν. In particular neither
stored heat nor its sup norm has to be smaller than ν times an
arbitrarily small constant. This distinction matters for a large
actuator.

### 2. Where the factor τ enters

Set `I(t)=∫₀ᵗ d²`, where d is the [compensated norm](AST-CUBIC-LOSS.md#statement).
Bootstrap `h≤2ε₀²` and `√D≤c₂ν` with `c₁≪c₂≤ε₀`.
Before converting shear into heat, the [two-compensator proof](AST-CUBIC-LOSS.md#compensation-without-differentiating-a-scalar-coefficient)
gives

    I(t) ≤ C [ D(0)+D(t)+∫₀ᵗ ‖Z‖₂² ].

The constant here can be taken independent of ν: the damping term
in the derivative of the compensator costs at most `Cν‖Z‖₂ d`,
and the algebraic memory remainder is multiplied by ν. The tangent
pressure and stretching coefficients do not vanish with ν. For the
heat times velocity flux, low velocity in L⁶ pairs with χ in L³,
controlled by its integral and supremum; high velocity uses the
supremum. Neither estimate differentiates heat. All small flux and
force errors are absorbed with ε₀ chosen for the given scalar energy
bound. Converting Z to the rest shear uses

    ‖Z‖₂² ≤ C h′/ν + C‖|v|²‖₂² ≤ C h′/ν + C ε₀² d².

Absorb the last term. This is the only inverse rate required:

    I(t) ≤ C [D(0)+D(t)+(h(t)−h(0))/ν].

The total energy minus **initial** heat is still exactly accounted
for: `D(t)+h(t)−h(0)=D(0)+E(0)−E(t)`. In particular

    I(t) ≤ (C/ν)[D(0)+∫₀ᵗ |E′|].

### 3. Exchange small enough to close

Use the [symmetric averaging estimate](AST-CUBIC-TRAVEL.md#2-a-sufficient-spatial-estimate-for-absolute-exchange)
with one refinement. For the high part b of δ, the low part has
gradient Hölder seminorm bounded by `Cd` by Bernstein. Hence

    ‖b‖∞² ≤ C(c₀ν+d)d,        ‖δ³‖₂ ≤ C(c₀ν+d)d².

Since `d≤C√D`, the exact scalar energy, impulse and torque equations
give

    ∫₀ᵗ (|E′|+|P′|+|Q′|) ≤ C_B (c₀+c₂) ν I(t).

Choose `c₀,c₂` small enough that the product of constants times
`c₀+c₂` is below one half. It follows that

    ν I(t) + ∫₀ᵗ (|E′|+|P′|+|Q′|) ≤ C_B′ D(0),
    D(t)+h(t)−h(0) ≤ (1+C_B′)D(0).

Taking c₁ sufficiently small closes both bootstraps by continuity.
The inequalities apply on every prefix and require no scalar
minimization hypothesis. In particular if `Q(0)−B> C_B′ D(0)` for
positive orientation, the charge cannot fall to the free-radiation
threshold anywhere on this regular interval.

### 4. Are the initial conditions compatible with CP1?

Fix the [CP1](AST-CUBIC-PREP.md) finite scales, hence a strictly
positive scalar margin Δ. By [CP2](AST-CUBIC-RELEASE.md), at the
first return of the labels to identity, integrated heat and its
supremum are `O(ν)` and residual elastic energy `O(ν²)`. Choose
one ν small enough for the heat bound with slack and for total
material excess less than `Δ/4`. This need only be done once.

Continue holding identity labels by a spatial balancing force, which
does **zero lab work** because velocity is zero. No scalar source
or torque acts, and the reference scalar evolution is smooth on
every finite hold by CP2. At fixed deformation [R1 relaxation](SC1-RELAX.md#L98)
converts residual elastic energy to heat exactly; it does not delete
it. Heat and elastic energy together remain below the same bill.
Natural metric tends to I in any fixed finite spatial derivative
norm for the fixed smooth compact preparation: near I the ODE in
trace-free coordinates has linearization `−ν I` and smooth quadratic
remainder. Differentiate in space and use exponential decay of the
linearized flow in a small neighbourhood, inductively integrating
products of lower derivatives. Hence one finite wait makes `√D`
as small compared with ν as required, with zero density gradient.

Finally fix a sufficiently short smooth force taper by the local
Cauchy argument of CP2, now at this finite held state. By continuity
the initial post-taper norms, including the density gradient Hölder
seminorm, can be made strictly inside the stated limits. Heat is
still counted in B. Choose enough slack that `Q(0)−B>Δ/2` and
`C_B′ D(0)<Δ/4`. Thus throughout the conditional interval

    Q(t)−B > Δ/4.

The [unit-cube consequence](AST-CUBIC-RELEASE.md#4-a-limited-observable-consequence)
applies with this gap. It is a lower bound somewhere at each time,
not a single tracked particle. The small density curvature condition
is substantive and may fail; even small first gradients are not
automatically propagated [under acoustic focusing](AST-CUBIC-REGULARITY.md).
The finite hold needs a controller, and no part of that hold counts
as survival. Analytic result after `9ea27d5`.
