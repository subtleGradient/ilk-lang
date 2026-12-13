# Can internal cycles rescue the two-gradient model?

## Freeze W2

Analytic only. Use [W1](AST-WEDGE-BIRTH.md) with full R1 relaxation,
no external drive. Test a smooth isolated lab-periodic full-state
return under the shear-free shell assumptions. Predict uniform material
density even for time-dependent fields. Combine the field amplitude
identity and stress dilation to test small gradients, predominantly
magnetic fields and truly null fields. Keep the distinct large-gradient
and characteristic questions open unless the identities close them.

## W2 result · a periodic field must be strongly electric somewhere

Take the η far-rest frame, `c=1`. Assume a smooth intact full-space
solution repeating exactly in that frame, including the two real
field values. Use the heat and velocity shell conditions of
[SC-1 recurrence](SC1-RECURRENCE.md), `s>0`, uniform far rest and
the W1 branch `1+φ>0`, `e_ss>0`. Require finite integrated field
energy over one period and bounded fields tending to zero at infinity.
Keep the [strict causal domain](AST-WEDGE-CONE.md). This is a necessary
test, not a construction or a nonlinear stability claim.

### The material cannot drive a periodic field on this branch

The new scalar work cancels in the thermal balance. The same
[nonnegative production argument](SC1-RECURRENCE.md#2-irreversible-heat-implies-shear-free-motion)
forces relaxed shear, and the subsequent kinematic argument there
forces material rest. It needs no assumption of separate material
momentum conservation. At rest the spatial balance still gives
`s∇e_s=0` **at every time**, even when φ and ψ oscillate: pressureless
retained heat carries no spatial momentum and scalar exchange cancels
the explicit field derivatives of the pressure. Far rest fixes
`e_s=m+1`; the [W1 root test](AST-WEDGE-BIRTH.md) gives `s=1`.
Both scalar sources vanish. Static heat may remain. The field stress
is now separately conserved.

### Two identities, including unresolved gradients

Use the following nonnegative pointwise quantities, with `⟨·⟩`
denoting integration over all space and one period:

    K = φ_t²+ψ_t²,                     G = |∇φ|²+|∇ψ|²,
    E = κ|φ_t ∇ψ−ψ_t ∇φ|²,            B = κ|∇φ×∇ψ|².

Energy density is `(K+G+E+B)/2`. Vary both field amplitudes together,
or multiply their divergence equations by their respective values
and integrate. The quadratic Lagrangian scales with power two and the
area term with power four. Independently test spatial momentum against
x with a large cutoff. The canonical spatial trace is `(3K−G)/2`;
the area stress is traceless in spacetime, contributing `(E+B)/2`.
Thus

    ⟨−K+G+2B−2E⟩ = 0,       ⟨3K−G+E+B⟩ = 0,
    ⟨E⟩ = 2⟨K⟩+3⟨B⟩,        ⟨G⟩ = 5⟨K⟩+4⟨B⟩.

Time boundaries cancel by return. For the spatial amplitude cutoff
the canonical error is bounded by the product of the shell L² norms
of the gradients and the fields divided by radius; the latter is
bounded by the three-dimensional Hardy inequality for fields decaying
to zero. The area error is bounded by a constant times the supremum
field amplitude divided by radius times the L² norms of F and field
gradients. The momentum error only requires the integrable energy tail.
Nothing here averages the fields before forming their squares.

Any nonconstant return has `⟨K⟩>0`, since zero K kills E and then B
and G. A null or magnetic-dominated area everywhere (`E≤B`) fails.
So does `κG<2` everywhere since `E≤κKG`. A non-strict bound `κG≤2`
would force `B=0` and equality
where K is positive. For strict `κG<2` contradiction is immediate;
at equality, continuity forces `G=2/κ` on the open set `K>0`.
There `B=0` and equality requires the field-space time vector
orthogonal to each spatial derivative. The identities alone do not
exclude this equality case.

### A frame-independent threshold

Let `H=κ du η⁻¹ duᵀ`, `u=(φ,ψ)`. Its trace is `κ(G−K)` and
determinant `κ(B−E)`. At most one eigenvalue is negative. Put
`a=max(0,−λ_min(H))`. Hyperbolicity needs `a<1`. When a is positive
the other eigenvalue is `κ(G−K)+a`, and `a≤κK` by the rank-one
time subtraction. Hence

    E−B ≤ a G,     ⟨E−B⟩/⟨G⟩ = (2⟨K⟩+2⟨B⟩)/(5⟨K⟩+4⟨B⟩) ≥ 2/5.

For `a=0` the inequality follows from nonnegative determinant.
Thus `sup a≥2/5` in **every** inertial description, although the
integrated identities used the return frame. This leaves a finite
window below one. It is not a requirement to cross the causal boundary.

For example local orthogonal gradients in field space with
`κK=2/5`, `κG=2`, `B=0` give `κE=4/5`. They meet both identities
pointwise with `a=2/5`. Constant affine fields realize the jet but
have infinite energy and do not return. A stronger exclusion needs
more than these algebraic tests. Analytic result after `60f29fc`.
