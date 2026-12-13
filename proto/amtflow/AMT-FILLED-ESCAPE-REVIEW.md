# Independent review of AT288 · filled escape

## Freeze

Audit [AT288](AMT-FILLED-ESCAPE.md), working blob
`61db95f91964bce28eb4d0f13020421b32686443` over `6c0e146`,
against the [filled launch](AMT-FILLED-OVERLAP.md). Analytic relativistic
comparison only; no [physical admission](../../.tasks/task-shatter-relativity.md).

1. Check constraint propagation, commutators, derivative counts and
   time integrability at coincident speeds, including continuation.
2. Require a transverse on-shell witness after time integration. Test
   resonance, compact data, genericity and the radial control separately.
3. Reconcile the sign and size of accumulated work with stored energy,
   bound the scattering remainder uniformly, and test local retention
   without assuming speed separation.

## Verdict · pass in the small fixed-support chart

The outgoing coefficient measures a free Maxwell channel in the bath
frame. It need not occupy a different shell from the clocks. The small
quantity for continuation is a high regularity norm with support cost,
not just the initial work. This gives no large-data or PP verdict.

### 1. Commutation and decay

Let `A(∂)` have two `(div,grad)` blocks and one `(−curl,curl)`
block. For the tangent-subtracted Hamiltonian h the system is

    U_t=A(∂)(U+G(U)),     G=∇_U h−U=O(U³),     B=I+G′.

The load starts at `Q=O(U²)`, so the quartic action correction changes the time inverse
only at cubic order. B is symmetric positive near the bath by
[AT287](AMT-FILLED-OVERLAP-REVIEW.md). The constraints annihilate
the image of A. Simultaneous rotations act on each vector slot and
its argument, intertwining both A and the constraints; G is equivariant.
Scaling S has `[S,∂_μ]=−∂_μ` for **every** spacetime derivative,
so the two extra terms cancel on the equation. Equivalently differentiate
the equation for the translated, rotated and dilated solutions with
no amplitude weight. This avoids any linear scaling error.

For a nonempty word with `V=Z^I U`, the differentiated flux is `BV`
plus terms `G^(k)[V₁,…,V_k]` with `k≥2` and positive word lengths
summing to `|I|`. For `k=2` the coefficient still costs one U.
A spatial derivative hitting it gives a third factor `∂U`; hitting
a slot costs at most order 20 since another slot has positive order.
Thus at most one factor exceeds ten out of 21 derivatives. All but
one go in supremum norms, giving `CM² E₂₀` for the remainder.
The principal matrices after multiplication by B are `B A^i B`;
derivatives of B cost `CM²` including time. At order zero use
`U_t=A^i B ∂_i U` directly. This proves the stated energy inequality
for the square root, without differentiating order 21 in the error.

For clarity, if C collects the two gradient curls and two divergences,
Plancherel gives exactly

    ‖∇W‖₂²=‖A(∂)W‖₂²+‖CW‖₂².

For `W=ζ(x/t)V`, ζ supported inside `|x|<ηt`, `t≥1`, commute
the cutoff at cost `O(E₁₅/t)` in both operators. Substitute
`t A(∂)V=SV−x·∇V−t(V_t−A(∂)V)`. For `|I|≤14` this yields

    t‖∇W‖₂ ≤ C_η(1+tM²) E₁₅ + η t‖∇W‖₂.

Here the free residual includes the differentiated top slot, allowed
at order 15. Absorb for fixed small η. Nested cutoffs and one
translation give first and second derivative bounds `O(E₁₅/t)` for
words through ten. The Fourier weight `(|ξ|²+|ξ|⁴)⁻¹` is integrable
in three dimensions, giving the interior supremum. Outside, integrate
the derivative of `r²∫|V|²dω` from r to infinity, dropping the favorable
term and using Cauchy–Schwarz; repeat through two angular derivatives
for sphere Sobolev. Ordinary angular derivatives differ from simultaneous
ones by constant matrices. This costs at most order 13 and gives
`O(E₁₅/r)`.

Compact initial support controls all weights after time substitution.
Thus the bootstrap exponent is bounded by `CK²a²`, and choosing K
then a closes both estimates. Small bath variables keep the inverse
regular and the gradient bounded, enough for symmetric continuation.
The [joint cone](AMT-FILLED-OVERLAP-REVIEW.md#2-joint-cone-and-support)
excludes superluminal physical propagation; zero constraint speeds
also lie inside the baseline cone. No division by a speed difference
occurs. Two spatial derivatives on G still leave two low factors,
so the free interaction variable converges in H¹ with the stated tail.

### 2. Resonance survives the forward limit

On transverse slots at frequency k, `ρ=|k|>0`, write `C_k=i k×`.
Then `C_k²=ρ² I` there. Applying the inverse Maxwell flow to
`(0,−C_k P̂)` gives

    (−ρ sin(ρt) Π_T P̂, −cos(ρt) C_k P̂).

Since ψ is odd and its rate even, P is odd. Only the first slot
survives integration over the whole line, doubling the forward D.
In particular a nonzero full-line half-wave projection cannot be
explained by a purely backward signal.

For the proposed triple, the signed energies in thirds are `±3,±6,±2`;
only `3+6−2=7` matches the positive output. With k fixed the phase
gradient in a is `e₁+e₃` at the center. Orthogonality removes all
spatial dot products, leaving the polarized vector and cross product

    v=(−4,−4,4)/3,      k×v=(32,−20,12)/9.

The positive-frequency projection retains half the magnetic source.
All permutations in the polarized coefficient add with the same
signed sine product. Localizing to this branch excludes the opposite
time signs; testing the first magnetic component with a fixed phase
therefore gives a strictly signed surface integral. Gaussian time
cutoff gives `√(π/λ) exp(−phase²/(4λ))`, of mass `2π` in phase.
Regularity of that level set justifies the limit on the bump supports;
the free decay estimate gives an integrable `L²_x` majorant in time.
No assumption about degenerate collinear resonances elsewhere is needed.

The trilinear bound uses two free low factors and one L² derivative
budget, continuous in finitely many Schwartz seminorms. Vanishing
on every real diagonal would kill its complex polarization. Cut off
a real nonzero witness in space, then dilate: the outgoing L² norm
scales by `λ^(3/2)` since the curl and time integration scale inversely.
This fits any ball of positive radius. In fixed support the same bound
uses H²⁰ alone; pairing the cubic along a line with the witness output
gives a scalar polynomial with nonzero leading coefficient. This proves
openness and density for the coefficient. Radial data instead force
each of D and b to be radial and divergence free, hence zero by
regularity at the center. This does not force E to vanish at finite time.

### 3. Work and the order of limits

For the flat launch the only nonzero canonical perturbation initially
is `j_χ⁰=δf+8δ³f³`. The exact initial relative work is
`δ²‖f‖₂²/2+6δ⁴∫f⁴` by the time Legendre transform. Put
`W_M=∫(|D|²+|b|²)/2`. Integration by parts in the bath gives

    W_M′ = ∫ [−D·curl(H−b) + b·curl(E−D)].

The rest of the conserved work, including interaction, has precisely
the opposite derivative. At cubic field order `H−b` has zero coefficient
and `E−D` contributes `−P`, so the leading integrated transfer is
`−∫₀^∞ ⟨b₃,curl P⟩ dt = ‖M₃,+‖₂²/2` by the forced free energy identity.
This sign is for net transfer; instantaneous power need not be positive.

Indeed the H¹ scattering estimate and initial correction give
`‖U−δU₁‖_H¹≤C_f |δ|³` uniformly. In the differentiated cubic difference
put this factor (possibly differentiated) in L² and the other two
in the decay estimate. This costs `O_f(|δ|⁵/(1+t)²)`; higher flux
terms cost `O_f(|δ|⁴/(1+t)³)`. Thus the exact field interaction
variable is within `C_f(|δ|⁴+|δ|³/(1+t))` of `δ³ M₃,+` and has norm
`O_f(|δ|³)`. Squaring, and using the decaying L² difference of E and D,
gives for the measured field

    |∫(|E|²+|b|²)/2 − δ⁶‖M₃,+‖₂²/2|
        ≤ C_f (|δ|⁷ + |δ|⁶/(1+t)).

The total nonquadratic remainder separately costs `O_f(δ⁴/(1+t)²)`;
it is not an additional radiated channel. At fixed small nonzero
amplitude the conserved positive work bounds the denominator of the
retained fraction away from zero for nonzero f. The local numerator
is `O_L(R³a²/(1+t)²)` by convexity and decay, independently of the
center path. This excludes a bounded persistent share, not overlap
of outgoing waves or a transient at finite time.
