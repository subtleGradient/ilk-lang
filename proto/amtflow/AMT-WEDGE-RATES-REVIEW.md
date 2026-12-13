# AT117 independent review · compact electric response

## Analytic freeze

Review [AT117](AMT-WEDGE-RATES.md) at worktree blob
`5b3d7cfe90afcc42044f1fb5fe3f4c568f420ea2`. Exact identities only.
Reject on a wrong observer, density, lapse or shear factor; an uncontrolled
boundary term or loss of positivity on regular compact support; or a
misclassified [AT116](AMT-WEDGE-COLD-SYMBOL.md) wave. Reconstruct with
coordinate densities and a single vector current. Test a varying lapse,
off-diagonal metric rate, periodic label, both oblique families and axial
propagation. No physical run or [admission](../../.tasks/task-shatter-relativity.md).

## Verdict · pass in the stated domain

### Observer and density

In the zero-shift metric the unit normal is `u=∂t/N`. Pulling `i_u F`
back to the slice gives `(a dₓβ−b dₓλ)/N`. Raising with γ and using
the intrinsic divergence gives, with `ρ=√det(γ)/N`,

    √det(γ) div_γ E = ∂i[ρ(a Yⁱ−b Xⁱ)].

Thus `Lf=ρ⁻¹∂i(ρ gradⁱ f)=Δ_γ f−grad(log N)·grad f`. The spacetime
volume would insert an extra N. For flat slices, `λ=x+t, β=y, N=N(y)`
give `div E=−N′/N²`, detecting even the omission of the lapse derivative.
Differentiating the inverse matrix gives `C=−γ̇(X,Y)`, so maintaining
orthogonality requires `Ya+Xb=γ̇(X,Y)`. For `λ=x+sty, β=y` and
`γ=(dx+st dy)²+dy²+dz²`, at zero time `Ya=s`, `Xb=0`, `C=−s`;
the labels remain orthogonal. This tests the sign and multiplicity.

### One current

Write `D=ρ⁻¹∂i(ρ ·ⁱ)`, `J=a²Y+b²X`. Direct product expansion gives

    DJ=(a+b)(Ya+Xb)+(a−b)D(aY−bX)+ab(Lλ+Lβ).

For both constraints the middle term vanishes and the first is
`−(a+b)C`. Independence converts compact E support K to compact rate
support, so integrating `D(wJ)` with `w=exp(k(λ+β))` has no boundary
term. In fixed label units this yields

    k ∫K w(a²|Y|²+b²|X|²) dμ = ∫K w[(a+b)C−ab(Lλ+Lβ)] dμ.

With AT117's m,M, `2|ab|≤a²+b²` and Cauchy–Schwarz give
`(km−M/2)‖(a,b)‖≤√2 ‖C‖` in `L²(K,w dμ)` for `km>M/2`.
No large-k limit is needed. Zero C kills the rates on that slice;
static labels over time require the hypotheses on each slice. This
does not freeze the metric or infer compact E from compact initial data.

Periodicity alone can defeat the proof. On flat `R×S¹×R` take `β=θ`,
`λ=x+t h(x,z)` with nonzero smooth compact h. For sufficiently small
|t|, `λ_x>0`, and `E=h ∂θ` is compact and solenoidal with orthogonal
gradients. Cutting the circle leaves unequal weights on the two faces.
At rank loss even `E=0` need not imply zero rates (take constant β).

### Linear waves in the fixed bath

For label perturbations `(p,q)` the differentiated orthogonality and
divergence rows are respectively

    ε p_ty + f′ q_tx = 0,     ε p_ty − f′ q_tx − f″ q_t = 0.

At nonzero frequency their principal sum and difference require
`n_y p=n_x q=0` for regular backgrounds. AT116 uses `n_y=0`:
only q is excluded by this principal test for oblique `n_x≠0`.
For its pure-area q wave, `q_x=ik n_x q`; for the completed mass
wave, `q_x=(ik n_x−μ)q` but `(f′q_t)_x=ik n_x f′q_t`.
Both violate the two constraints obliquely. At `n_x=0` the massive
weighted plane wave still violates orthogonality despite zero divergence.
Instead `q=Q(t−z)` solves the AT116 linear equation for either mass
and satisfies both rows exactly. Its electric response extends across
the transverse patch. The constraints alone select no speed: arbitrary
`q(t,z)` works kinematically. This removes the particular oblique
witnesses, without proving a regular cold evolution.
