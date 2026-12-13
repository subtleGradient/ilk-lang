# Does the signed field survive release? Independent AT56 audit

## Freeze

Check [AT56](AMT-DIRECTION-FORCE.md) in the coupled [AT54 comparison](AMT-DIRECTION-LOCAL.md)
from cold rest. Require a uniform fixed-rescaled-time remainder through
the magnetic observable, independent signs from the axial and boost
conventions, and the full local rest energy including interaction.
Check the force, work, torque, symmetry controls and one-sided jets.
Reject a prescribed-motion substitution, a symmetry-forbidden signal
or a free-field energy substituted for the claimed rest contribution.
Analytic only; [physical admission](../../.tasks/task-shatter-relativity.md)
stays closed.

## Verdict · passes for the fixed profiles in `e9fafcb`

At bath time `2λ` the central magnetic component has sign
`sign(κ ε³ β)` for positive finite τ and sufficiently small positive λ.
The full gauge contribution W is positive on a nearby open set.
The two conclusions use different spatial observations. The free
interval is at least λ but shrinks with λ.

### What the drive controls

Write `p=(m+1)(f′φ+g′ψ)`. Compact support gives
`∫∂i p=0` and `∫x_i ∂j p=−δij ∫p`; the antisymmetric moment vanishes
about every origin. Each spatial point also receives zero integrated
force since both bumps return to zero. But `f⁰=v·∇p` enforces
four-force orthogonality, and integrated power is `−∫p div v`, not
constrained to vanish. The leading work over the pulse does cancel:
`u₁·∂s u₁=∂s |u₁|²/2`. The symmetric stress balance accounts for
higher work and internal exchange. A local axial field is not the
integrated angular momentum. These force and torque integrals use
bath slices; a change of observer must transform the power too.

### Uniform expansion and independent jet check

Subtract cold rest and use AT54's symmetric matrices on a compact
regular neighborhood. For example take spatial `H⁵` (embeds in
`C²` in three dimensions). On a fixed small norm ball the energy
inequality is `Y′ ≤ C λ (1+Y)` for the symmetrized norm Y:
spatial commutators carry λ and the time matrix differentiates
through `U_s=O(λ)` in sup norm. No bath-time derivative of the
prescribed force enters. Starting at zero closes the bootstrap
through `s=2`. For the recursively matched polynomial through order
11 all its spatial derivatives needed here are bounded independently
of λ by smoothness of the fixed profiles. The difference norm obeys
`Z′ ≤ C λ Z + C λ¹²`: put the differentiated difference on the
principal side and multiply coefficient differences by derivatives
of the polynomial. Thus `Z=O(λ¹²)` uniformly, also for smooth
algebraic observables. This is an asymptotic bound, not a numerical
choice of pulse duration.

At rest `e+p_rest=m+1`; the order-one velocity coefficient follows
by integrating the given spatial force divided by this inertia.
For the separate right jet, the first derivative of spatial stress
vanishes (initial velocity gradient and shape rates zero), and
momentum has no quadratic velocity term by inversion symmetry.
Thus `v′(0)=a`, `v″(0)=2c₂` in bath time. The unknown cubic velocity
can change the fourth-order common stretch, not the coefficient
`1/3−1/4` in the sixth-order commutator of the
[shape jets](AMT-ENTROPY-COMMUTATOR.md#3-exact-early-time-shape-jets).
This recovers [AT53](AMT-REFERENCE-DIRECTION.md)'s `κ ε³ β/(990τ)`
at order twelve. It supplies no Taylor information for the flat start.

### Ordered memory and the two curl signs

The lab deformation is `I+λ²∇ξ+O(λ³)` since `ξ_s=u₁`. Rest lengths
add `λ² u₁⊗u₁/2`; taking the normalized left square and inverse
determinant gives exactly AT56's P and H. Both shapes share P.
Integrating the linear relaxation gives `B−A=−λ³ P̄/τ+O(λ⁴)`;
proper-time conversion costs two further powers and quadratic shape
production integrates to order five. Initially even the crude
`h²[M,B]=O(λ⁸)` excludes early gauge feedback from zero data.
Since `[M,A]=0`, only `[M,B−A]` matters, with `M₂=P/5`.

Using `ax(X)_z=X₁₂`, the quadratic spatial term of `[P,P̄]₁₂` is
`24 ε β (F Ḡ−G F̄)x²`: the diagonal difference contributes
`4εF`, the off-diagonal `6βGx²`. Boost dyads cannot change this
term. The relaxation minus sign therefore gives
`j=96 κ ε³ β F² (G F̄−F Ḡ)/(5τ)`. After release the parenthesis is
`FG(mean_g s−mean_f s)>0`, with means weighted by the respective
bumps. During overlap of the **integrated** profiles the same formula
uses truncated means, so no opposite sign accumulates.

With the [two-form convention](AMT-ENTROPY-EXCHANGE.md),
`−J·(v×E)=−E·(J×v)` in the boosted action. Hence `E₁₀=d₁₀+J₉×u₁`.
The vacuum part is boost invariant and `L−I=O(λ⁴)`. Integrating
`−curl H_lab` first gives `d₁₀=2x ŷ ∫₀ˢ j+O(ρ³)`. The extra electric
term is cubic in distance ρ, so integrating `+curl E_lab` gives
`b₁₁(2)=2D ẑ+O(ρ²)`, `D=∫₀²(2−r)j(r)dr`. In particular the central
error is bounded by `Cλ¹²` against `2|D|λ¹¹`.

### Energy and symmetry controls

At release readout `v=O(λ²)`, so the rest correction `v×E` starts
at order twelve and `J×v` cannot alter `d₁₀`. On the x axis, with
`I=∫₀² j`, the electric square contributes `2I²x²+O(x⁴)` at order
twenty, the magnetic square starts at order twenty-two, and the
interaction contributes **plus** `2j(2)Dx²+O(x⁴)` at order twenty.
Both leading contributions are positive away from zero since j has
one sign. Fix x small and nonzero first, then take a closed ball
around that point where the coefficient has positive minimum; the
uniform `O(λ²¹)` error preserves positivity there. This does not
measure escaped radiation or prove positivity of W at arbitrary states.

Reflection in z leaves both potentials invariant locally and permits
an axial z component. Reflection in y reverses β and the axial z
component together. These local symmetry tests apply by finite
dependence for `2λ` inside the polynomial patch, even with asymmetric
distant cutoffs. Reversing κ and the gauge two-form together also
preserves the equations. Reversing ε switches the leading sign;
equal magnitudes to all orders do not follow. Dropping either pulse
zeros the displayed coefficient, not necessarily every later term.
The [velocity-sum obstruction](AMT-ENTROPY-VELOCITY.md) remains.
