# Independent audit of rigid periodic drift

## Freeze · AT206

Review [AT206](AMT-NULL-PHASE-DRIFT.md) as read at blob
`b1294ede42aa5dc01fabd941b923d769c4ab669a` (working tree over
`abc1050`). Derive the moving signs and allowed variations from the
action, check the finite-work cutoff limits, recompute both coercivity
margins and Taylor constants, and test the endpoint and background
interpretations. Flag any missing hypothesis or failed inequality.
Analytic model audit only, under [relativistic admission](../../.tasks/task-shatter-relativity.md);
no physical run or admission.

## Verdict · both sufficient exclusions pass

Read “texture” as nonzero gradients or field, with smooth real lifts,
uniform exterior rates, no defects or sources, on all of R³. Constant
phase offsets survive. The smallness radius is for each fixed speed.
One clarification: the **regularity** bounds of [AT186](AMT-NULL-DRIFT.md)
carry over uniformly, not its additional `h≤√D/128` hypothesis for
coercivity. That hypothesis is unnecessary here.

### Signs and admissible tests

With [AT181](AMT-NULL-PUMP.md) conventions the time-space component
after `x=y+vt` is `−E_i+v_j F_ji=−e_i`. In positive `dt d³y` orientation
the two minus signs from F and the [periodic action](AMT-NULL-PHASE.md)
give

    T_b=f b·z,       T_e=f e·(∇u × z).

Indeed `dφ=dt+du−dY/2` and the last term drops out. The electric
potential, spatial potential and Y amplitude tests respectively give
zero integrals of `P+T_e`, `B+T_b`, `Z+T_e+T_b`. The last test changes
the first two paired gradients by `−z/2,+z/2` (φ,σ) and leaves χ,
u and X fixed. Subtracting the second and optionally the third from
the first reproduces both signs in AT206. Spatial pullback transports
X too: the change in the interaction density is a divergence even
for nonconstant f. Scaling X in value would not have this property.

For `h≤1/4096`, squared proper rates differ from one by at most
`2h+h²`, bath clock speeds are at most `r=h/(1−h)` and pairwise
speeds at most `2r/(1+r²)` by rapidity addition. The field boost to
the first clock gives `W≤(1+r)/(1−r) W_lab`, with `2W_lab≤3H²`.
This verifies the regular domain even for the closed `|v|≤1` parameter
ball used to bound derivatives. Conversely `H²≤6W_lab`, so the
AT193 bound `H_rel≥0.10 G²+0.55 W_lab` gives the required L² tails.

Closure yields a gradient potential for e and a Coulomb potential
for b (inverse curl on solenoidal fields), both with L² derivatives.
Take L⁶ representatives of these and Y modulo constants. The tested
efforts are L² by linear subtraction, smoothness and bounded f; each
annulus error is bounded by the product of its L² effort and L⁶ test
tails times the scale-independent L³ cutoff derivative norm. For
the dilation, the cutoff derivative times position is bounded for
fixed weights and multiplies an L¹ stress bounded by a constant times
`G²+H²`. Apply compact spatial tests first with a unit-integral time
cutoff: the derivative of that cutoff integrates against stationary
momenta to zero. No decay rate or amplitude bound for X is needed.

### Below sound

Writing `p=v·g`, the exact subtracted pressure is
`(1+2p−√((1+2p)²+2Δ))/2`, `Δ=|g|²−3p²`, hence quadratic `−Δ/2`.
The field quadratic is `( |e+v×b|²−|b|² )/2`. Its mixed term cancels
in `P−B`; the pair difference supplies `−Z₂=Δ(z)/2`. The key
estimate uses **matched components** of the dot product:

    |b·z| ≤ √(|b∥|²+D|b⊥|²) √(z∥²+|z⊥|²/D)
           ≤ H_D √(Δ(z)/d).

Using just `|b||z|` with separate worst directions would lose a
factor. Twice this bound times a costs at most `a√(2/d)` of
`H_D²+Δ(z)/2`.

Take `C₃` in the Euclidean operator norm on `(g_i,e,b)` for metric
L only. Setting z to zero projects the pair onto its mean, so the
entire segment stays in the ball. Its z tangent has norm `|z|/√2`;
exchange symmetry and integrated Hessian error thus cost at most
`C₃ h |z|²/2`. At fixed gradients the field Hessian differs from
its origin value by at most `C₃ h`; the field effort vanishes at
zero field. Contracting costs `C₃ h H²`. The field-dependent scalar
effort starts at second order in field, costing at most
`C₃ H² |z|/(2√2)` in Z. This fits `4C₃ h` as claimed. The quadratic
dominates `d(H²+|z|²)/2`, giving exactly the stated sufficient test.
Once field and difference vanish, scalar reactions vanish. Each
subtracted clock effort is L² and its profile admits the same cutoff
test; `d−C₃ h>0` then kills each gradient separately.

### Above sound

Put `s=Σw_j=2b₀−2`, `c_j=s/2−w_j`. In the dilation the electric
square has coefficient `c_j`, the magnetic square the same times
its Maxwell weight, and the scalar square the opposite times its
acoustic weight. The mixed term has weight `w_k−w_j=0` for transverse
indices. Thus `c⊥=−1`, `c∥=1+b₀=1/|d|`. Adding twice the gauge
difference adds two to both field coefficients before weighting,
giving exactly AT206 §3.

For `q²=G²+H²`, `|s|≤2W` and each derivative multiplier in the
combined metric expression has magnitude at most `4W` (including
the complementary area and gauge terms). Taylor errors therefore
cost at most `(2/6+4/2) W C₃ h q²`, within `10 W C₃ h q²`.
Using `|z|≤√2 G`, `|∇u|≤h` gives `2|T_e|≤√2 a h q²`.
Also `2|T_b|≤2√(2/D) a H_D G`. Since the positive part dominates
`G²+H_D²≥D q²`, the proposed strict margin suffices.

Neither argument settles `0≤d≤2a²` or `0<D≤2a²`, including the
equalities. The [AT198](AMT-NULL-PHASE-SONIC.md) subsonic growth
interval `0<d<a²` is nested inside the first gap; its prepared
affine background and time-dependent perturbations are outside this
finite-work rigid class. No sharp nonlinear threshold follows.
