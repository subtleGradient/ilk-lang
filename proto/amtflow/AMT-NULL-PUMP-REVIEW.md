# Independent check of the AT181 mechanical pump

## Analytic freeze

Review [AT181](AMT-NULL-PUMP.md) at working blob
`7bdca931de3c32f97fb9200c433771510c6b22fa` against [AT179](AMT-NULL-EXCEPTIONAL.md).
Use exact oriented forms and inequalities, smooth compact perturbations
and fixed-data local Taylor remainders. Reject on a wrong variation sign
(including either cyclic partner), failed constraint propagation, residual
four-force, smaller source in the claimed class, new principal coupling,
lost positivity or escaping ray in the stated domain. Reconstruct the
first nonzero field and load coefficients from rate data; check exchange,
zero coupling and coincident profiles. Distinguish a local signal from
outgoing radiation. This is an OURS analytic comparison under the
[relativity gate](../../.tasks/task-shatter-relativity.md), with no simulation
or physical admission.

## Verdict · passes for prepared local onset

The signs, restricted minimum, stress balance and local cone claims
hold. Two independent rate profiles supply the missing directions.
Neither a single compression drive nor detached radiation follows.

### Variation and constraints

Modulo an exact form the interaction divided by κ is
`A∧dφ∧dχ∧dσ`: expand `d(A∧φ dχ∧dσ)` to fix the sign.
Variation of A thus gives `+J^ν δA_ν` against `−∂μ P^μν δA_ν`.
For each clock, cycle the three differentials (even permutation)
and integrate `A∧d(δφ_i)∧dφ_j∧dφ_k` by parts. The remaining term is
`+δφ_i F∧dφ_j∧dφ_k` in all three cases. The metric part contributes
`−δφ_i ∂μ j_i^μ`. No factor of two: the two antisymmetric entries
in `½ P^μν δF_μν` give one derivative of δA.

With AT181's lower F entries, `∂j P^ji=−(curl H)_i`, so
`Ḋ=−curl H−κ J_sp`; closure gives `ḃ=+curl E`. Consequently
`∂t(div D−κ J⁰)=−κ ∂μ J^μ=0` by closure of the three-form.
Magnetic divergence and clock-gradient curls also propagate.

### What is minimal

At zero F the linear coefficient splits into two rotation vectors
in the timelike clock frame. Neither can be fixed by all rotations
unless zero, even allowing the orientation tensor. For the pullback
class the source is `dB`, identically zero below target dimension
three; at dimension three a nonzero target volume form still needs
rank three on spacetime. This is not a general two-clock obstruction:
for example a metric contraction `F^μν ∂μφ ∂νχ` need not be a
boundary term and can change the principal equations. The reviewed
four-form is odd under spatial reflection with fixed scalar labels;
exchange of the two spectator kinetic terms' labels supplies the
second sign. Constant shifts survive up to boundary terms.

### Stress and work

In signature `−+++` use the gauge-improved mixed tensor

    T^μ_ν = δ^μ_ν L₀ − P^μλ F_νλ − Σ j_i^μ ∂νφ_i.

The product rule cancels the differentiated gradients and, by
Bianchi, `P^μλ ∂μ F_νλ=½ P^μλ ∂ν F_μλ`. The remaining divergence
is `−κ(F_νλ J^λ + Σ S_i ∂νφ_i)`. This vanishes: wedge the four
one-forms `A,dφ,dχ,dσ` with A replaced by `ι_ν F` for the first
term; the other three terms complete `ι_ν(F∧dφ∧dχ∧dσ)=0`.
In particular `Σ S_i φ̇_i=E·J_sp`. The metric-free density
contributes no Hilbert tensor; the metric part is symmetric after
raising the second index, including `2P′ ∂^♯φ_i⊗∂^♯φ_i+Pη` per
extra clock. Thus the orbital angular momentum current is conserved
locally. Integrated charges on infinite uniform backgrounds require
background subtraction.

### Principal and signal tests

The varied interaction uses only F and first gradients. In the
metric-part state variables even the new Gauss right side has
order zero. For each added scalar the Hessian on a covector ξ is
`−2P′ η⁻¹[ξ,ξ]+4P″(∂^♯φ_i·ξ)²`. The time coefficient is positive;
the spatial block in the φ chart is negative precisely when
`(c⁻²−1)γ² |v|²<1`, i.e. `|v|<c`. Here
`4/15<c²=1−2Y_i/3<2/5`, so the drift bound suffices. The partial
Legendre Hessians therefore give positive extra symmetrizers.
For rest ray angle θ to the boost, the boosted ray Lorentz factor
is `γ_v γ_c (1+|v|c cos θ)`, maximal forward. Hence speed is below
`(√(2/5)+1/4)/(1+√(2/5)/4)<77/100`.

For the [mixed test](AMT-NULL-CLOCK.md#3-the-surviving-speed-bound)
write `C=R/(1−W)²≤1/225`. Outside `q²=1−R≥255/256` the matched
clock gives more than `1.34ρ²` for nonzero time variation ρ.
Absorbing `3C|eρ|` costs `C|e|²/2+4.5Cρ²`, leaving
`1.34−5.01/225>0` in the clock slot and at least `C/2` in the
electric slot (strict positivity from `|v_phase|>q` even at C zero).
Thus the direct sum's symmetric energy estimate fits q and the
baseline cone. The tighter-cone counterexample embeds with both
new gradients equal to the constant φ gradient: all sources vanish
there. These are local bounds, with the whole state and slice
transformed together, not a continuation result.

### Launch and a signed cross-check

Take `f=x` and `h=y` times a common smooth compact cutoff equal to
one on a ball. Initially all spatial gradients vanish, so both
Gauss constraints hold with zero fields. Set `K=∇f×∇h`. Expanding
the spatial minors gives

    J_sp = −Σ_cyclic φ̇_i ∇φ_j×∇φ_k = −δ² T² K + O(T³).

Only the φ time slot contributes at this order because `∇φ̇=0`
initially. Zero initial fields and vanishing J and its first time
derivative force zero first and second field derivatives. The
Maxwell linearization gives `D'''(0)=E'''(0)=2κδ²K`, hence

    E = κδ² T³ K/3 + O(T⁴),    b = κδ² T⁴ curl K/12 + O(T⁵).

Here `div K=0`; the electric sign is positive along z in the ball
for positive κ. As a work check `−κ E·J_sp` starts at
`κ²δ⁴ T⁵ |K|²/3`, exactly the derivative of the leading electric
energy. Since `I=|E|²/2+O(T⁸)` and `E·b=O(T⁷)`, the load starts at
`κ⁴δ⁸ T¹² |K|⁴/324+O(T¹³)`. Smooth local evolution bounds the
Taylor errors by the next derivative supremum times the corresponding
power divided by its factorial on a fixed compact patch.

Exchange reverses F exactly by the combined swap and `F→−F`
symmetry and uniqueness, leaving R unchanged. Identical profiles
therefore give zero F; κ zero independently preserves zero F.
The ball has a nonzero electric coefficient even where `curl K=0`,
so this detector alone cannot certify outgoing energy.
