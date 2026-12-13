# Does the subedge barrier survive motion and material exchange?

## Freeze CS5

For the [CS4](AST-CUBIC-SUBEDGE.md) charges and onset b, use the
exact [bath-slice boost functional](AST-CUBIC-TRAVEL.md) and the
bounded C3 material estimates. Test a moving barrier diagnostic
with no choice of fitted profile, an exit cost in measurable charge
and momentum exchange, and conditional stability with deposited heat.
Check whether [CP6](AST-CUBIC-DWELL.md) extends to subedge targets.
Require fixed sublight drift relative to a resting bath, not a boost
of the bath. No physical admission or discovery.

## Result · a finite cost to leave the localized side

Use `c=1`, a fixed signed reference velocity `|v|<1` along x and
`Γ=(1−v²)^(−1/2)`. Keep `a,B` from CS4 and q just below or at b
so that `K(q)<B`, `K(q)−Mq<a/4`, setting `K(b)=Mb`. The result
is local to this energy basin. It does not assert that a generic
disturbance arrives on its localized side.

### A bath-slice measurement

For scalar data `(u,h)` in the lab write `y=Γx`, `f(y,x⊥)=u(x,x⊥)`,
`z=h+v∂x u` in the same coordinates, `N=∫|f|² dy d²x⊥`,
`ω=Q/N` with Q the actual lab internal charge. Reconstruct

    J=Γ(E−vP_x),          A_v=∫(|∇⊥f|²+|∂y f+iωv f|²).

This uses neither fitted frequency nor unobserved tilted data.
It applies for `N>0`; when Q stays near positive q and J bounded,
`N≥Q²/(2J)` by the [square completion](AST-CUBIC-TRAVEL.md#3-the-right-moving-variational-problem-on-a-lab-slice).
With `g=exp(iωvy)f`, one has exactly

    J=J_Q(g)+‖z−iωf/Γ‖₂²/2,          A_v=‖∇g‖₂².

Thus whenever `J≤B`, at `A_v=a` the [gradient barrier](AST-CUBIC-SPECIES-REVIEW.md#1-a-barrier-and-the-complete-threshold-alternative)
forces `J−MQ≥a/4`. Continuity of `A_v` on this domain follows
directly from its unmodulated expression. A raw lab gradient would
also price the center phase gradient and would not give this test.

Let `D` be recoverable material energy, `H=∫nχ` retained heat.
On a smooth unforced interval of the small branch, `D≥0`, H is
nondecreasing and `E+D+H` is conserved. Define signed changes
`ΔP=P_x(t)−P_x(0)`, `ΔQ=Q(t)−Q(0)`. Then

    J(t)−M Q(t) ≤ J(0)−M Q(0)+Γ D(0)−Γv ΔP−M ΔQ.

Hence starting above a, a first crossing while `J≤B` requires

    −Γv ΔP−M ΔQ ≥ a/4−[J(0)−M Q(0)]−Γ D(0).

This is a **net** exchange cost, not a total variation bound.
If J instead reaches B first it requires
`−Γv ΔP≥B−J(0)−ΓD(0)`. A trajectory passing through N zero
must first lose its positive charge. These alternatives need only
conservation, nonnegative production and the indicated domain, not
a proof that gradients stay small. At rest, loss of scalar momentum
alone cannot pay the crossing cost.

### Conditional control after release

Let `e₀=D(0)+|J(0)−K(q)|+|Q(0)−q|`, and require `A_v(0)>a`.
On the localized side with Q near q and `J≤B`, the constrained
infimum gives `J≥K(q)−C|Q−q|` by replacing Q² by q² in the square
completion. When `J→K(q), Q→q` on this side, the residual square
vanishes and the projected states minimize K(q). Compactness
follows from CS4 or the onset alternative, then modulation and
rescaling give convergence to the moving set modulo translations
and phases. This proves isolated scalar orbital stability on lab
slices by conservation and the same critical restart as in CS4.

On the [CT2 material interval](AST-CUBIC-TRAVEL.md#ct2-result--yes-for-orbital-control-not-a-bound-on-absolute-work)
use the heat accounting of [CP3](AST-CUBIC-HOLD.md). With fixed
τ, small initial heat integral and small material controls, write
`I=∫₀ᵗ d²` for the compensated mechanical integral. The prefix
inequalities are

    I ≤ C_τ[D(0)+D(t)+H(t)−H(0)],
    |ΔP|+|ΔQ| ≤ C ε I,
    D(t)+H(t)−H(0) ≤ C e₀+C(|ΔP|+|ΔQ|).

The last uses `E=J/Γ+vP_x` and the localized lower bound. The
first uses only new heat production; neither the scalar comparison
nor these bounds silently discard the inertia of older heat.
Choose ε small at fixed law and absorb. All three left sides are
`O(e₀)`. On a bootstrap up to the first possible exit from the
localized side, the net costs above are bounded away from zero
for small e₀, whereas exchanges tend to zero. This rules out exit
and closes the charge, energy and mechanical smallness bootstraps.
The [thermal center](AST-CUBIC-HEAT-TRACK.md) then follows since
all minimizing profiles at q have the same rest energy K(q) and
zero integrated spatial stress by the profile equation. This is
conditional on the material domain, not on charge conservation.

### The manufactured finite-time test

For the CP4 scaling `g=M², λ=8M²` take the dimensionless subedge
profile first. Under `y=Mx` both gradient energy and total energy
scale by `M⁻¹`, charge by `M⁻²`, so take barrier constants a and
B scaled by `M⁻¹` too. The elliptic amplitude and frequency
inequalities are unchanged in scaled units. Thus the [tilted
control](AST-CUBIC-CONTROL.md) needs no change to its source
inversion or finite-cone approximation: it uses smooth exponential
tails and the exact isolated stress, not strict binding. At the
end of motion, energy-space convergence to the chosen moving
profile places the data strictly above a. During the controlled
identity hold the isolated stability just proved supplies the
uniform narrow tube used by [CP6](AST-CUBIC-DWELL.md). Its slow
high-norm growth proof needs only that tube and uniform smooth
profile bounds, supplied by elliptic regularity as at strict
binding. Release after a sufficiently long hold uses the same
[hot reduction](AST-CUBIC-DWELL-REVIEW.md) and finite-horizon
argument. For each prescribed finite H one may therefore target
this branch at fixed law without assuming a coupled global
continuation theorem. For fixed q strictly below b the positive
gap `K(q)−Mq` even allows errors small enough that `J>MQ`
throughout the measured interval. That comparison alone would
miss the localized state. Analytic result after `26c5563`.
