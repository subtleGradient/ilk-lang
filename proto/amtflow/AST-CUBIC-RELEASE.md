# Can full excess energy stay below the radiation threshold after release?

## Freeze CP2 · finite-time manufactured control

Keep the [CP1 scalar law and fixed finite preparation scales](AST-CUBIC-PREP.md).
Test changing the **law's** positive R1 relaxation time, not prescribing
different times in different regions. Predict that sufficiently long
but finite τ pays the complete lab work bill below the free scalar
radiation threshold. For any preassigned finite observation time,
test strict persistence of the inequality and a local energy lower
bound after smooth removal of the mechanical force. Distinguish
dependence of τ on observation time from infinite survival at fixed
law. No discovery campaign or particle identification.

## CP2 result · yes on each specified finite horizon

Fix one finite CP1 preparation with signed orientation chosen positive.
For every finite horizon H, a sufficiently small **positive** constant
`ν=1/τ` gives a smooth, mechanically prepared solution for which

    Q(t) − B ≥ Δ/2 > 0    throughout the unforced interval [0,H].

Here reset the time origin to switch-off, `M=1`, B is the **total**
conserved excess including material and heat, Q the instantaneous
scalar charge, and Δ the strict scalar margin of the fixed preparation
before taper. The choice of ν may depend on H. This changes a
constitutive parameter; it is not a prediction using a measured
relaxation time. All fields start at zero before the mechanical drive.

### 1. What is small at release?

Take a final dwell with identity labels in [CP1](AST-CUBIC-PREP.md).
At fixed ε, k, L and prescribed motion, the scalar solution depends
on proper density but **not** on ν. In contrast, along material
trajectories the right sides for natural metric and heat are ν times
smooth functions of strain, heat and velocity. At the end of the
motion `γ−I,χ=O(ν)` in every fixed finite spatial Sobolev norm,
by differentiation of these ODEs on the fixed preparation slab.
The constants can be large; this is not uniform in k or L.
The lab relative material energy then consists of `O(ν²)` elastic
energy and `O(ν)` integrated heat, since `s=1`, v zero and `H_int=0`.
Counting only the quadratic elastic term would understate the cost.

During the dwell the last holding force is `O(ν)` including any
fixed number of spatial derivatives. Indeed only the deviations of
the material stress from its constant rest value need balancing.
Continue that prescribed spatial force with a smooth taper of fixed
duration inside the dwell, setting its time component by orthogonality
to the actual velocity. At ν zero it vanishes identically. At ν zero
the scalar reference keeps exactly the same energy and charge during
the dwell and forever after, with

    Δ = Q_ref−E_ref > 0.

The reference is a comparison solution at infinite relaxation time,
not the asserted finite-τ trajectory. The mechanical forcing prior
to the dwell is determined separately for each law by exact momentum
balance. There is no thermal reset or prescribed scalar initial state.

### 2. Why the reference lasts for arbitrary fixed H

For clarity, the reference after the drive solves
`u_tt−Δu+V_u=0` for a real doublet, with smooth compact data. Here
`V=|u|²/2−|u|⁴/4+8|u|⁶/6` controls both `|u|²` and `|u|⁶`. Energy
alone is not a sufficient continuation argument at critical power.
The following backward-cone argument supplies the extra step.

Translate a possible first breakdown event to `(0,0)` and use the
cone `|x|≤−t`, `t<0`. Put `e=(|u_t|²+|∇u|²)/2+V`. Its shrinking
ball integral decreases; hence the mantle integral over `−R<t<0`
of `|u_t−u_r|²/2+|∇_tan u|²/2+V` with measure `dt dS` tends to
zero as `R↓0`. Write `b(r,θ)=u(−r,rθ)`. In particular

    ∫₀ᴿ∫ (|b_r|²+|b|⁶) r² dθ dr = o(1),
    R ∫ |b(R,θ)|² dθ = o(1).

For the second claim choose a radius in `[R/2,R]` with small scaled
trace by the sixth-power integral and Hölder, then compare to R by
integrating b_r with weights `r²,r⁻²`. The same flux bounds give
`∫mantle |b||b_r| dt dS=o(R)` by Hölder.

Multiply the equation by `t u_t+x·∇u+u`. The current has density
`D=t e+u_t·(x·∇u+u)` and spatial components

    J_i=−(t u_t+x·∇u+u)·∂i u − x_i[(|u_t|²−|∇u|²)/2−V].

Its divergence is `4V−u·V_u=|u|²−8|u|⁶/3`. On the mantle
`D+J_r=−r|b_r|²−b·b_r`, whose integral is `o(R)`. The tip integral
of D vanishes by the energy bound and Hölder. The positive bulk
term `∫cone |u|²` is `O(R³)`. Thus `−∫_{|x|<R}D(−R)≤o(R)`.
Complete the square in `u_t−(x·∇u+u)/R` on that slice, using

    ∫ |x·∇u+u|² = ∫ (|x·∇u|²−2|u|²) + R∫sphere |u|².

After division by R the sole negative boundary cost is at most
`(2R)⁻¹∫sphere |u|²=o(1)`. It follows that `∫ball V→0`.

Now use the energy-class wave Strichartz pair `(4,12)` on the
backward cone, extending the source by zero outside it. Finite
propagation gives the same solution inside. The free bound is
uniform from the full initial-slice energy. For `Y=‖u‖_{L⁴L¹²}`
the quintic source costs `C‖u‖_{L∞L⁶}Y⁴` in `L¹L²`; mass and
cubic cost `O(R)` by global energy. The small cone L⁶ norm closes
the Y bootstrap on every truncated subcone. Then `L⁵L¹⁰` is finite
by interpolation. For extension past the tip, start sufficiently
late: the free evolution from that slice has small `L⁵L¹⁰` inside
the remaining cone by the solution bound and the small Duhamel
tail. By absolute continuity this persists on a slightly enlarged
cone from the same slice with tip beyond time zero. The [local
critical iteration](AST-CHARGE-REVIEW.md#L137) there gives continuation;
differentiated estimates propagate smoothness (absorb the four
undifferentiated factors on short `L⁵L¹⁰` pieces). Finite propagation
and compact support allow a finite cover of any putative first
breakdown slice. This reasoning uses only inner products and the
radial potential, not a one-component sign principle.

### 3. Transfer to a finite positive relaxation rate

For each fixed H the reference is now smooth with bounded derivatives
on the required compact spacetime region. Its material acoustic symbol
has constant strict margins since [C3](AST-CUBIC.md) has zero first
and second density derivatives at unit density. The [local smooth
symmetrizer](AST-CUBIC-REGULARITY.md#L105) is independent of a positive
lower bound on ν: the rate enters only algebraically. On a fixed
neighbourhood of this reference the differentiated energy estimate
for the first-order difference at sufficiently high Sobolev order
has bounded coefficients, an `O_H(ν)` source and `O(ν)` initial norm.
This follows by subtracting the smooth reference before estimating,
with coefficient differences multiplying known reference derivatives.
Finite-interval Gronwall and continuation give `O_H(ν)` closeness
through the taper and H, preserving strict acoustic margins. Heat
stays nonnegative by R1. There is no assertion uniform as H grows.

At switch-off conservation gives B equal to the net lab work,
including the taper. Thus `B=E_ref+O_H(ν)` and throughout the interval
`Q(t)=Q_ref+O_H(ν)`. Take ν small enough that their combined error
is less than `Δ/2`. All parameters and spacetime supports are finite
for each such test. The comparison uses the signed work, not the
absolute effort of the mechanical controller.

### 4. A limited observable consequence

Since material relative energy is nonnegative in this domain,
`E_scalar≤B`. The field mass and time kinetic terms cost at least Q
and the sextic and gradient terms are positive. Therefore on every
slice `∫|u|⁴≥2Δ`. A unit-cube Sobolev interpolation gives

    ∫|u|⁴ ≤ C sup_C ‖u‖_{L²(C)} ‖u‖_{H¹}³.

Indeed sum the products of cube L² and cubed H¹ norms. Coercivity
bounds the global H¹ norm by `C√B`. Some unit cube must therefore
contain scalar energy at least `c Δ²/B³` on every slice. This bound
does not shrink with horizon for the fixed reference, taking ν small
enough also to keep `B≤2E_ref`. The cube can change with time.
It might be one patch in a very large wave train. There is no proof
of a continuously tracked object, of closeness to a charge minimizer,
or of indefinite persistence at fixed τ. These are manufactured
reverse controls in a proposed law, not evidence of spontaneous
matter. Analytic result after `30d9cef`.
