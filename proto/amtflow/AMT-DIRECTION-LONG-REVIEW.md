# Independent audit of long-wave rotational cost

## Analytic freeze · AT62

Review [AT62](AMT-DIRECTION-LONG.md), working blob
`481bd298d340de59cc04a0e4c9dd10f53bf8e763` over `2d014fb`.
Mathematical falsifier under [relativistic admission](../../.tasks/task-shatter-relativity.md)
only. No campaigns. Keep the material tetrad, fixed smooth action,
positive proper relaxation time and fixed nonzero slot conversion.

1. Reject access if varying material dependence or correcting exchange
   changes the fourth drive coefficient or loses fixed-time control.
2. Recompute the dilated magnetic witness. Require a nonzero pairing
   on a fixed separated patch without uniform nonlinear time control.
3. Derive a necessary cost from the constrained symbol. Fail the
   contradiction if constants grow with dilation after the amplitude
   limit, or if any choice of gradient can evade the local test.
4. Check projected derivatives by duality for rough lifts. Distinguish
   a projected curl law from a spatial Clebsch wedge. Keep missing
   temporal data unresolved unless controlled by the hypotheses.

## Verdict · passes for the two stated curl laws

The minimum required peak rotational **load** on the patch scales
at least as `L²` relative to the squared field scale. The constrained
optical allowance in those units stays bounded. This excludes a
fixed local repair for all these drives, conditional on charging
rotation instantaneously. It does not establish superluminality
relative to η or close the general moving Clebsch problem.

### 1. Vary the axis too

Write material variables collectively as m. Taylor expansion with
smooth remainder gives `G=Σ K_i K_j K_k K_l g_ijkl(m,K)` locally.
At fixed inertial K, differentiating the rest frame inside g costs
no inverse field power. Thus `G_mm,G_mK,G_KK` start at degrees
`4,3,2`. Vanishing only at the reference m would not suffice.

Use the full material Euler and explicit parameter forces, gauge
divergence and corrected conjugate rates together. In the electric
Legendre transform at fixed displacement the implicit electric
variation cancels by stationarity; the direct new parameter effort
is quartic, with the electric solution shifted by `O(|K|³)`.
This preserves the work cancellation with heat and relaxation in
[AT45](AMT-ENTROPY-EXCHANGE.md); holding the old rates or dropping
axis stress would not justify it. Antisymmetry still propagates
Gauss from cold data.

In [AT54](AMT-DIRECTION-LOCAL.md) recompute U, V, H and Q, including
the parameter trace force. The same rank-one correction and shift
`H⁻¹Q` work by cold positivity and continuity, including positivity
on the bath time normal near rest. Insert the original fourth-order
drive polynomial into the corrected equations. K and its derivatives
start at order four, so the new gauge divergence starts at twelve
and direct material variation at sixteen. Smooth row operations
preserve the order-five residual. At each finite L the symmetric
energy estimate on the finite observation interval first keeps
small data near rest, then bounds the zero-data difference by
`C_L |ε|⁵` in sufficiently high spatial Sobolev norm. The equations
give the time derivative with one fewer spatial derivative. Thus
[AT58's mechanical support](AMT-DIRECTION-GENERIC.md) gives the
claimed exterior C¹ estimate without assuming the desired cone.

### 2. Separate before taking limits

Two spatial derivatives cancel the `L²` in the potential. The
memory derivative alone supplies `a=τ/L`. In particular

    [D(P+aP_s),a D P_s] = a β u² [Dφ,Dψ].

The force per ε scales as `1/L` times the scaled bracket gradient
of [AT57](AMT-DIRECTION-EMISSION.md); the displacement can grow as
L while its gradient stays bounded. Both sides of the magnetic wave
equation acquire `L⁻²`. Removing a therefore leaves a response
polynomial of degree at most two in a. Setting a to zero **before**
removing it would erase the test.

At a zero the β-linear z moment after division is
`(4κ/5) ∫u⁴ ds ∫ψ ∂₁₂[(y₁+y₂)²(y₁−y₂)] d³y`.
The derivative is `2(y₁−y₂)>0` on the bump. Fix β giving nonzero
moment M. For small k perpendicular to M the outgoing magnetic
amplitude `(∂s+i|k|) b̂₀` after removing its phase is
`−|k|²(M+o(1))`. It cannot vanish on a whole late time interval.
For scaled drive end T, choose `(1−c_L)s>T+2R`: the inner shell
radius `s−T−R` already exceeds the mechanical outer radius. Here
`c_L` denotes speed, not a dilation-dependent parameter.

Choose `Φ=χ b₀` with a nonnegative smooth cutoff inside a nonzero
patch. Put `I=∫χ|b₀|²>0`, `J=∫|curl_y Φ|`. Then `J>0`: a compact
curl-free test pairs to zero with the globally solenoidal b₀.
For all sufficiently large L, `|∫Φ·b_a|≥I/2`. The actual magnetic
pairing survives for sufficiently small nonzero ε **at that L**.

### 3. Compare costs on the same patch

Let `d=|ε|⁴a` and `W=|r|²/α³=|R|²/(α c²)` by the
[channel ledger](AMT-CHANNELS.md). At speed q the unit transverse
probe has field norm squared `1+q²≤2`. With longitudinal potential
zero, the new Hessian costs at most `C|K_rest|²`; original linear
polarization costs zero. The original optical matrix and inverse
depart quadratically in density and elastic shape. Even with mixed
electric-magnetic terms, eliminating the positive scalar Gauss
block subtracts a square. A negative test would force a root above
q by continuity to the positive large-speed reduced pencil. As in
[AT60](AMT-DIRECTION-CONE.md), restoring the scalar, compatible
gradients and zero advected variations gives a constrained mode.
Consequently on admissible histories

    W ≤ 1−q ≤ 1−q² ≤ C (|K_rest|² + |n−1|² + |log B|²).

After division by d² the material terms are `O_L(ε²/a²)`, and the
rest field divided by d tends to the bounded scaled pair. Thus
`limsup ‖W/d²‖∞ ≤ M_*` uniformly in L **after** taking ε to zero.
The constant depends on the fixed law and profile.

Conversely testing the flat curl against Φ gives

    liminf ‖W/d²‖∞ ≥ (L |γ| I / (2J))² / α³.

Indeed `curl_y(r/d)=L b_PP/d`; integration by parts transfers the
curl onto Φ, annihilating any added spatial gradient. Distributional
convergence of the normalized slot suffices. Choose finite L making
this lower bound strictly larger than `M_*`. No admissible sequence
can approach zero amplitude there. Since `Ld=τ|ε|⁴`, the required
peak cost is at least of order `τ²|ε|⁸`, while optical allowance is
at most of order `τ²|ε|⁸/L²` in this iterated comparison. This is a
local peak bound, not an integrated energy or a scattering claim.

### 4. Which curl?

In a smooth boosted orthonormal frame `e_i` with dual spatial forms
`θ^k`, write the rotational form `r_k θ^k`. Its projected curl is

    ε_ijk e_j(r_k) + ½ ε_ijk r_m dθ^m(e_j,e_k).

After scaling by L, the derivative coefficients differ from flat
ones by `O_L(|ε|⁵)` in C¹ and the algebraic coefficient is that
small in C⁰. With compact spacetime Φ the adjoint differentiates
both the test and the coefficients, including the time component.
Thus J in the lower bound can be replaced before the limit by
`J+O_L(|ε|⁵)`. No derivative estimate on r or global rest slicing
is needed. Joint boosts carry the bath and test along.

For signature `−+++`, `Dβ=dβ+u♭ u(β)`. Projecting both legs gives

    H² d(λ Dβ) = Dλ ∧ Dβ + λ u(β) H² du♭,

where `H²` means projection on two slots. The second term survives
even after removing all explicit factors of u♭ on free indices.
Bounded `λ u(β)` would suffice at fixed L since `|ε|⁵/d→0`, as
would zero projected vorticity. The ledger bounds only the spatial
product. Without control of that extra pairing, the wedge reading
alone remains unresolved. No source identification or physical
admission follows from the conditional exclusion.
