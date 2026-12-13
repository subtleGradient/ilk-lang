# How much slowing does reciprocal motion actually require?

## Freeze AT66

Keep [AT65](AMT-ROTATION-RECOIL.md)'s least quadratic speed
coefficient. Test a radial correction at sixth speed order
against the worst mixed material polarization as the field tends
to zero. Require matching necessity and sufficiency off the
threshold, accounting for nearly saturating backgrounds, the
auxiliary scalar square, Gauss and varying material states.
Check whether the threshold itself works in an open material
neighbourhood. No campaign.

## Result · transverse recoil sets the sharp sixth-order coefficient

Fix the material mass m and energy conversion N of AT65. Write
`a=α⁻³`, `ρ²=|d|²+|b|²+|r|²+p²` and keep
`q=1−a(|d|²+|r|²)`. For a smooth radial Hamiltonian with

    H_X=gX,     g=1−aρ²−cρ⁶+O(ρ⁸),

the coupled two-load bound holds throughout some open cold
neighbourhood **if and only if**

    c > c_* = 2 N a²/(m+1−α).

Equality cannot cover both signs of nearby material density
variation. This fixes an infimum, not a unique physical law.
The longitudinal mechanical mode is closer to light than the
transverse one, but its leading dangerous coupling cancels on
the probes that matter.

### 1. Exact positive square

In [AT65](AMT-ROTATION-RECOIL.md) replace `(1−g)²/(4a)` by
V(g) satisfying `V′(g)=−ρ²(g)/2`, `V(1)=0`, using the smooth
local inverse of g as a function of ρ². Then `V″(1)=1/(2a)`
and the same stationary formula applies. The effective action
Hessian is the fixed-g Hessian plus the square of the mixed
g derivative divided by `−ℒ_gg`, with overall factor N. Here
`−ℒ_gg→1/(2a)` and ℒ denotes the unscaled field action.
All constraint, regularity and support arguments of AT65 use
only this local stationary elimination and positivity near rest.

Use either sign σ on the graph of speed q, with variables
`v` (material velocity variation), `e=δE`, `z=δw` and
`δb=σ l×e/q`, `δr=σ l z/q`, unit normal l. At fixed material
the fixed-g field block divided by N is exactly

    (1/g−g/q²)(|e|²+z²)+(g/q²)(l·e)²,
    q−g=a(|b|²+p²)+cρ⁶+O(ρ⁸).

For the pure field variation, the mixed g derivative is

    −(E·e+w z)/g² − b·δb − r·δr.

The material contribution to that derivative is `O(ρ²)|v|`
from the axis term in [AT65 §1](AMT-ROTATION-RECOIL.md#1-covariant-completion-and-conjugate-variables).
The mechanical graph form at the reference has transverse
coefficient `M_T=m+1−α` and longitudinal coefficient
`M_L=m−4α/3`, both positive. Its field correction is `O(ρ⁴)`.
The fixed-g mixed term is `O(ρ³)|v|(|e|+|z|)` uniformly.

### 2. Sufficiency without assuming a particular polarization

Suppose `c>c_*` but there are negative graph values on states
tending to cold rest. The pure mechanical block is positive;
normalize `|e|²+z²=1`. For small positive ρ the fixed-g pure
field form is nonnegative. By the mixed bound and the fixed
mechanical gap, negativity requires `|v|=O(ρ³)`. Consequently
all nonnegative terms including the g square must be `O(ρ⁶)`.
In particular

    |b|+|p|=O(ρ³),     l·e=O(ρ³),
    d·e+σ (r·l) z=O(ρ³).

The last line uses `E=g d`, `w=−g p` and the g derivative above.
At ρ zero the graph already passes. Pass to a convergent
subsequence of `d/ρ,r/ρ,v/ρ³,l,e,z` with limits `D,R,U,l,e,z`
respectively. Thus `|D|²+|R|²=1`, `e·l=0` and
`D·e+σ R_l z=0` where subscripts l denote normal components.

Differentiate the fixed-g axis variation from AT65 in the field
direction. The terms involving background b or w vanish in
the rescaled limit. After division by ρ⁶ the mixed bilinear
entry including N tends to

    2Na [σ(l×e)·(U×D)+z U·R]
      = 2Na U_perp·(−σ D_l e+z R_perp).

The longitudinal entry vanishes by the last square condition.
By Cauchy–Schwarz `|−σ D_l e+z R_perp|≤1`. Dropping the
nonnegative g square, longitudinal electric cost and extra
b,p margin, the liminf of the full divided graph is at least

    M_T |U_perp|² + M_L U_l² − 4Na |U_perp| + 2Nc
       ≥ 2Nc − 4N²a²/M_T > 0.

This contradicts negativity. Compactness in direction and the
two signs gives the claimed neighbourhood. This proof allows
material deviations tending to zero at any relative rate. The
inequality is for the full symmetric extension, hence controls
signal support and not just a selected plane wave.

### 3. Necessity, including the boundary

Take the compatible AT65 background `d=ρ l`, `b=r=p=0`,
unit transverse e and z zero. The mixed g derivative vanishes
for the whole shear probe, including the axis variation. Gauss
is satisfied with no longitudinal electric adjustment. At fixed
proper entropy density n near one and `B=I`, the transverse
mechanical graph coefficient tends to

    M_T(n)=mn+(1−α)n²

by [the rest inertia and shear stiffness](AMT-ENTROPY-SYMBOL.md).
The fixed-g mixed bilinear coefficient against `v` parallel
to e is `−σ 2Naρ³+o(ρ³)` and the pure electric value is
`2Ncρ⁶+o(ρ⁶)`. Minimize over that shear velocity. The result
divided by ρ⁶ tends to `2Nc−4N²a²/M_T(n)`. At n one this
is strictly negative for `c<c_*`. For equality choose n
slightly below one first, then ρ sufficiently small. The
coefficient is again negative because `M_T(n)` is increasing.
As in AT65 the reduced pencil therefore has a physical root
above q. Locally homogeneous n below one is compatible even
with unchanged specific entropy: use an isotropic label gradient
of determinant n on the patch, smoothly returning to identity
by a cut-off small displacement. The field Gauss datum can be
supported inside that patch. This is an initial-state test, not
an assertion of accessibility from zero field.

Thus a slowdown of order strictly higher than six cannot repair
the sharp quadratic law in this class. A positive fourth-order
slowdown would dominate the recoil but is not required. No new
coefficient is selected by the inequality itself. This result
does not recover PP induction, energy, transverse slip, onset or
exact optical equality. Analytic deduction after `2844e77`.
