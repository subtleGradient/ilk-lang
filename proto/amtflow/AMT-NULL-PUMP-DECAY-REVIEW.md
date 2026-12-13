# Independent review of AT183

## Freeze

Review the [AT183 argument](AMT-NULL-PUMP-DECAY.md) analytically.
Check the shift sign, boundary and Sobolev assumptions against the
[pump law](AMT-NULL-PUMP.md); distinguish integrated coercivity from
local detector work. Recheck the [decay proof](AMT-NULL-DECAY.md)
for derivative losses, Hardy endpoints, repeated speeds and nonlinear
charge. Require an integrable corrected forcing and a constrained free
limit without projecting the evolution. Flag any missing estimate or
extra hypothesis. No simulation or inference of nonzero radiation.

## Verdict · pass for the stated small, localized comparison

Reviewed [AT183](AMT-NULL-PUMP-DECAY.md) at `d1624d7`. No additional
smallness or separation of speeds is needed. The scattering state is
for the first-order fields in the launch bath. The result neither
identifies its Maxwell amplitude nor supplies a PP velocity lift.

### Shift, sign and localization

In the [AT181 conventions](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction),
the cyclic sum of clock wedges is exactly
`(dχ−dφ)∧(dσ−dφ)=dX∧dY`. Since `dF=0`, differentiating `X F∧dY`
gives the source sum times the volume form. Its spatial pullback is
`−X b·∇Y d³x`. Thus `Σj−κK` is conserved. Subtracting it from the
conserved energy current gives **plus** `κK⁰` after rest subtraction:
the Legendre slopes in the three unscaled momenta are the three
background rates, all one. No Jacobian from the constant energy
rescaling belongs in this physical current.

Outside the propagation ball the clock differences are constant in
space and time. Choose those constants zero. Then in three dimensions

    ‖X‖₆ ≤ C ‖∇X‖₂,     ‖b‖₃ ≤ C ‖b‖₂^(1/2) ‖∇b‖₂^(1/2).

Hölder with `6,3,2` bounds even `∫|K⁰|` by `C ‖U‖₂² ‖U‖_H¹`.
Only the uniform low norm makes this absorbable into the positive
quadratic work for fixed κ. A constant change of X integrates away
globally by `b·∇Y=div(Yb)`, but can change a finite detector reading.

An independent detector check uses translated Hardy on the **whole**
slice. Integrating `div((x−a)/|x−a|²)=1/|x−a|²` against `X²` gives
`‖X/|x−a|‖₂ ≤ 2‖∇X‖₂` (the inner boundary is `O(ρ)` at radius ρ).
Consequently `∫_{B_R(a)} |X| ≤ C R^(5/2) ‖∇X‖₂` by Cauchy–Schwarz.
Multiplying by both decaying sup norms gives the stated local
improvement, uniformly in a. No Hardy estimate without a boundary
term on a finite ball, nor any time derivative of a, is required.

### Repeated speeds and the forcing budget

For the full outgoing acoustic projector `P=⊕P_i`, the radial
derivative nonlinearity on two outgoing inputs has components
`B_i(P_i V_i,P_i W_i)` and zero Maxwell output. Each component is
orthogonal to its own outgoing line by [AT180 §2](AMT-NULL-DECAY.md#2-first-order-structure-and-the-null-coefficient).
Hence the vector misses **all** of the c eigenspace. Within each
clock, writing the projected inputs as `v l_i,w l_i` reduces the
paired derivative to `∂r(vw) B_i(l_i,l_i)`. The ordered sum therefore
needs the factor ½. The inverse on the remaining clock modes has
denominators `−c,−2c`. The pump adds no derivative terms; scaling
adds lower algebraic terms, leaving the ordered derivative pairing intact.

At top order the sole order-21 derivative stays in the symmetrized
principal part. Every remaining product has second largest order
at most ten. For the interior estimate, commuted `div D` consists
of determinants of three commuted gradients of total order at most
m (including lower scaling terms), costing `t M² E_m` for `m≤19`.
Thus the cutoff elliptic estimate still controls a gradient through
order 19 with `E₂₀`. The exterior estimate uses the same budget:
for a nonoutgoing projected field f through order 15, two rotations
take at most 17, and `‖∂r f‖₂ ≤ C E₂₀/t` there since `λ≤0`.
Integrating squared angular norms from r to infinity gives
`C r⁻² E₂₀²/t` before taking the square root. This includes the
longitudinal Maxwell modes. Outgoing gradients are radial and
outgoing b tangential, so both pump contractions vanish on every
pair of outgoing inputs, even across different speeds.

Inside, each cutoff factor satisfies `‖f‖₆ ≤ C E₂₀/t`, including
the `1/t` cutoff derivative. Interpolating with weights ¼ on L²
and ¾ on L⁶ gives the required `t^(−3/2)` for the L² product.
In the correction's transport error the new quadratic source times
the other field has total commutation count ≤15, so two factors
cost M and one costs `E₂₀`. No pointwise order-15 bootstrap is needed.

### Scattering with charge

With top growth `t^(1/16)` the slowest corrected source is
`O(ε² t^(−11/8))`, the correction `O(ε² t^(−7/8))`. The former
integrates to the claimed `t^(−3/8)` tail, yielding uniform `E₁₅`
and closing the pointwise bootstrap as in [AT180 §5](AMT-NULL-DECAY.md#5-close-and-scatter).
For the uncorrected field, in physical normalization,

    ‖div D_∞‖_H⁻¹ ≤ C ‖U(t)−exp(−t A·∇)U_∞‖₂
                    + |κ| ‖J⁰(t)‖₂.

Indeed free evolution fixes electric divergence and divergence maps
L² continuously to H⁻¹. The determinant costs `C M² E₁₅`, so both
terms vanish. The identical argument with zero source handles the
magnetic divergence and the three curls. This needs neither a
low-frequency inverse divergence bound nor constrained corrected
variables at finite time.
