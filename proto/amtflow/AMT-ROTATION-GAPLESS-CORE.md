# Can a weak quartic core persist while shedding radiation?

## Freeze AT135

For the [AT133](AMT-ROTATION-RESTORING.md) full-gradient law
test a combined spatial and amplitude virial localized by a
slow radial cutoff. Seek a quantitative time-average estimate
for energy on a fixed-radius ball following a subluminal path,
allowing arbitrary finite-energy exterior radiation and no
assumption of periodicity. Check the amplitude current without
an L² bound on rotation, speeds, and which regimes escape.
Analytic only.

## Result · a power bound on the time spent in any weak moving core

For the [full-gradient quartic control](AMT-ROTATION-RESTORING.md)
let a smooth solution on three-space have finite conserved
energy ℰ and throughout the observation interval satisfy

    m>6aZ,       3a|r|²+5aZ ≤ 1−v−β,

with `β>0`, `0≤v<1`. For any Lipschitz path c with
`|c′|≤v` and any radius R, duration `T≥R`, the energy density
H of that control satisfies

    (1/T) ∫₀ᵀ ∫_{|x−c(t)|≤R} H dx dt
       ≤ C(β) ℰ (R/T)^δ,        δ=β/64.

The same bound holds starting at any time in the regular
range. The constants need no exterior localization scale,
frequency cutoff, or bound on the total L² norm of r. Thus
a strictly positive energy maintained for a fixed fraction
of all late times cannot follow such a path. The pointwise
weakness condition applies to the **whole solution**, not
only the core. This is a nonlinear statement independent
of the [uniform instability](AMT-ROTATION-MODULATION.md).

### 1. Combine two work identities

Use `V=κ|r|⁴/4`, `Z=(|d|²+|∇r|²)/2`,
`H=mZ−aZ²+V`, `m=1−a|r|²`, `g=m−2aZ`. Let
`p_i=−d·∂i r`, `P_j=g∂j r` and let T with indices denote
the [translation stress](AMT-ROTATION-GAPLESS.md#2-exchange-and-propagation)
including the potential. For `y=x−c(t)` one has

    ∂t(y·p)+∂j(y_i T_ij)=tr T−c′·p,
    ∂t(r·d)−∂j(r·P_j)=g(|d|²−|∇r|²)+2a|r|²Z−4V.

Subtract the second identity from the first. With
`F=y·p−r·d`, `J_j=y_i T_ij+r·P_j` this gives

    ∂t F+div J=(1−3a|r|²−5aZ)Z+V−c′·p ≥ β(Z+V).

Indeed the derivative terms before subtracting `3H`
are `4g Z−2a|r|² Z`. Here `|p|≤Z` and
`(2/3)Z+V≤H≤Z+V` by the assumed margin. The motion term
is essential: a stationary virial cannot just be evaluated
at a moving center. This is a tracking estimate in the
given bath, not a physical boost of only the solution.

### 2. A weight that pays for its own derivative

Write `ρ=|y|`, `w=(1+ρ²/R²)^(−δ/2)` so
`|∇w|≤δ w/ρ`. For `0≤δ≤1/2`,

    ∫ w |r|²/ρ² ≤ 4/(1−δ)² ∫ w |∇r|².

Indeed `div(w y/ρ²)≥(1−δ)w/ρ²` in three dimensions.
Integrating by parts and using Cauchy–Schwarz proves the
inequality first for compact data. Here `r∈L⁴` by V and
`∇r∈L²`. Cutting off on annuli of radii N to 2N costs
at most `C N^(−1/2) ‖r‖₄²` in squared gradient error
from differentiating the cutoff, so the inequality passes
to these data. In particular

    ∫ w |r| (|d|+|∇r|)/ρ ≤ 12 ∫ w Z.

The constant follows by Cauchy–Schwarz and `|d|²+|∇r|²=2Z`.
The same estimates hold with weight one.

Take a radial cutoff χ equal to one through ρ=L and
zero beyond 2L with `|∇χ|≤2/L`, `L≥R`. Integrate the
identity against `wχ`. Differentiating the weight and
cutoff uses `∂t(wχ)=−c′·∇(wχ)` almost everywhere. The
flux in the error is consequently `J−c′F`, bounded by

    |J−c′ F| ≤ 6ρ(Z+V)+|r|(|d|+|∇r|).

This follows from `T_ij=g ∂i r·∂j r+δ_ij(g|d|²−H)`.
The derivative of w therefore costs at most
`18δ ∫ w(Z+V)` per time. In applying the full-space
weighted Hardy estimate here, the portion outside ρ=L
costs at most `C (R/L)^δ ℰ`, since w is decreasing.
The derivative of χ costs the same order by unweighted
Hardy on the full space and `ρ≤2L` on its support.
As `18δ<β/2` the interior error is absorbed. In particular

    d/dt ∫ wχ F ≥ (β/2) ∫_{ρ≤L} w(Z+V) − C (R/L)^δ ℰ.

No matter or radiation is removed at L: the exterior
error is charged to the conserved energy at each time.

### 3. Endpoints and interpretation

Since `sup_{ρ≤2L} ρ w ≤ 2 L (R/L)^δ`, unweighted Hardy
also gives `|∫ wχ F|≤C L (R/L)^δ ℰ`. Integrate through
T, choose `L=T`, and use `w≥2^(−δ/2)` through radius R.
This proves the displayed time-average bound. In particular
the fraction of times with energy at least h positive in
that ball is at most `C(β)(ℰ/h)(R/T)^δ`.

This excludes even a repeatedly replenished weak core of
positive time density under the stated speed and global
conditions. It does not exclude rare returns, velocities
outside the margin, large concentrations, breakdown of
smooth evolution, or different work laws. The potential
controls an integral of the fourth power, not a quadratic
rotation energy; the estimate is for H, not a pointwise
bound on tensor contrast. The law already lacks universal
transverse slip and a dynamical material axis. Its exact
front bound is relative to the supplied rest frame, with
the full measuring setup transformed together under joint
boosts. Analytic deduction after `6ddffb1`.
