# AT228 independent audit: constrained light and local field

## Freeze

Target: [two-clock argument](AMT-NULL-TWO-CLOCK.md), working blob
`abdb16434b12b8108918ad1bccf818cc34862f75` (draft seen before freeze).
Exact analytic comparison in flat spacetime, unit baseline speed. No solver
or [physical admission](../../.tasks/task-shatter-relativity.md).

* Reconstruct Gauss and the physical pencil. Reject the null test if
  elimination screens transverse mixing, the root is gauge, or positivity
  at large frequency ratio fails under the stated hypotheses.
* Check both polarizations with oblique drift and independent clock
  variations. Try axial, aligned and single-coefficient controls; reject
  constancy if a nonconstant smooth pairing evades all directions.
* Check the shift in the equations, scalar reaction, initial constraints
  and signed electric slope, including a vanishing control and a causal
  example. Reject identification with free radiation if a local response
  is possible with zero free data. Bound the Taylor remainder and locate
  the first unsupported step for higher field powers.

## Verdict

**Pass under the frozen assumptions.** Both coefficients are constant
on the connected drift domain. The original electric field can turn on
even when the independent Maxwell field stays identically zero. This
distinction depends on which field a detector couples to.

### Gauss cannot hide the offending mode

Use `−+++`, `I(F)=(E²−B²)/2`, `E_i=−F₀ᵢ`. With spatial wave number
normalized to one, fix `a_sp=u⊥n` and write `a₀=z`. Then
`δE=λu+zn`, `δB=n×u`. For clock amplitudes `q=(α,β)` the full second
variation at zero field has the form

    qᵀS q + 2z bᵀq + z² + 2uᵀM q + (λ²−1)|u|².

Here `b` is at most affine in λ: only the clock variation in its
cross term carries λ. Gauss gives `z=−bᵀq`, replacing `S` by
`D=S−bbᵀ` without touching `M`. No frequency pole was divided out.
At λ=1, if `Mq≠0`, take `u=−c Mq` with sufficiently large positive c.
The form is negative regardless of D. Positive definite **reduced**
leading coefficient then forces a real zero eigenvalue at some λ>1
by continuity. Reconstruct z; the omitted longitudinal equation follows
from gauge invariance (contraction with k). No gauge freedom remains at
unit spatial wave number. This is a characteristic of the original
constrained equations. Reversing n covers the opposite time branch.
This necessary test alone does not establish hyperbolicity.

### Oblique control

For independent timelike covectors, rotations fixing both leave only
`K=p∧r` and `*K` invariant. At null k, `δK=k∧(αr−βp)` contributes
neither a wedge nor a metric contraction with `k∧u`. In p's rest frame
write `K=dT∧w·dx`, `v=w−n(n·w)`. With orientation `dT∧d³x`, the
remaining mixed density per unit volume is

    −δh u·v + δj (n×u)·v.

Choosing `u=v,n×v` isolates `−|v|²δh,−|v|²δj` respectively. For
example `h=p²` fails already for α alone since `p·k≠0`; `j=p²`
fails on the other polarization. For each clock separately the
directional derivative has form `−a+b·n`. Testing n and −n off axis
sets a to zero and leaves b orthogonal to a spanning set. Thus all
four covector derivatives vanish. Equivalently the two independent
functionals persist in any frame by transforming null polarizations
modulo gauge. Axial rays and aligned pairs alone give no such test.
Smoothness extends the density through alignment; values assigned to
coefficients solely where K vanishes are unobservable.

### Exact local witness

Constant `j F∧K=d(j A∧K)` locally. Put `G=F+hK`, `C=A+hφ dχ`.
The potential shift is invertible with clocks retained; a constant
shift of φ changes C by a gauge gradient. In variations,

    δC = δA + h(δφ r−δχ p) + d(hφ δχ).

Thus the original A equation is the C equation, and the extra clock
variations multiply that same equation after discarding gauge. For
`N=0` the on-shell scalar action is `L_mech−h²I(K)`, not `L_mech`.
The decoupled sectors have separately conserved translation currents;
assigning free Maxwell energy to F alone would miss the interaction.

Choose `L_mech=−(p²+r²)/2+h²I(K)`. This gives two free waves and
free Maxwell in C. The variation above modulo gauge is an invertible
algebraic change of principal amplitudes (project spatially transverse
after the shift), so the constrained kinetics are positive and all
physical fronts luminal. On a patch with `t₀+bx>|bT|`, `s₀>0`, take

    φ=s₀T,   χ=(t₀+bx)T,   G=0.

Both solve the wave equation. At T=0 both clocks are spatially flat,
F vanishes and Gauss holds. Exactly `E_x=h s₀ b T`, `B=0`; reversing
b reverses the slope, and b=0 kills it. Here `I(F)>0` for nonzero
response despite zero free Maxwell flux. The example is local, with
no inference about far-field power from a noncompact profile.

Generally `E_i=h(φ_T χ_i−χ_T φ_i)` for zero free data in the smooth
domain of dependence. Differentiation on the flat slice gives
`h(s∂ᵢt−t∂ᵢs)` with error in the linear approximation bounded by
`T² sup|∂²_T E_i|/2` over the interval. Proportional rates cancel
this slope, not necessarily the later field for interacting clocks.

For higher powers the actual zero-G test is
`∂_μ N_{F_{μν}}(p,r,−hK)=0` along the proposed solution, not pointwise
vanishing of the excitation. For example `N=I(F)²` gives an electric
correction proportional to `T³` on the witness, with nonzero time
derivative away from launch. The free continuation then fails even
though the cold Hessian is identical. This demonstrates neither
detached radiation nor causal propagation at nonzero field.
