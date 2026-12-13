# Independent audit of AT225: can a smooth source restart?

## Freeze

Review [AT225](AMT-NULL-HESSIAN-SMOOTH.md), worktree blob
`3ac91181a5e9bfe8e23802496bbc2608a514305f`. Analytic necessity only.
Hold the physical jet fixed across cuts. Check the field derivative
including inverse variation and boundary subtraction, the repeated-square
polarization and basis changes, the Maxwell normalization and null kernel,
and closure of the smooth uniqueness system. Test lost hypotheses with
controls: zero-load equality alone, a two-plane, and a flat germ. Separate
local jet uniqueness from uniqueness of evolution.

## Verdict · passes at `bce0131` (same blob)

The exclusion holds locally under the stated open-load, nearby-cut
hypotheses. I take the necessary [AT223 Schur equality](AMT-NULL-HESSIAN-COST.md)
as input. No sufficiency or physical admission follows.

### Field differentiation

Use fixed field coordinates, with `P` the constant map from the six
coefficient slots to the three electric derivatives in a chosen cut.
For `r=kk` with k unit, put `v=A⁻¹ P D_r C` at zero field. Testing
against any constant field variation h gives

    ⟨h,D_r² C⟩ = (2 D_h b − (D_h A)v)ᵀ A⁻¹ P D_r C.

This uses symmetry of A and differentiation of `A A⁻¹=I`. The pairing
is nondegenerate, so these six rows suffice even though P alone has
rank three. Dependence of v on the solution is harmless when evaluating
coefficients along that solution. The [AT222 boundary](AMT-NULL-HESSIAN.md#3-the-linear-coefficient-is-exact)
has wedge coefficient proportional to `k∧p` on r, annihilated by
electric variations `k∧a`; its pure second derivatives in S or F vanish.

Control in one cut: add `x² B₁` to Maxwell with x the acceleration
and B₁ a magnetic component. The Schur residual is `2 B₁`, zero at
zero load with nonzero magnetic derivative. This isolates the invalid
differentiation if only a section is known; it is not an all-cut model.

### Polarization and null test

At first degree m the right side starts at least at m−1, hence the
degree m−2 left side vanishes. Continuation uses homogeneity to open
the cone before extending polynomially. On any signed spectral sum
the resulting polynomial is multiaffine in at most four weights, so
m cannot exceed four. For the polarized coefficient T, differentiating
`T[q²,q²,…]=0` along h gives `4 T[q⊙h,q²,…]=0` with normalized
symmetric product. This kills the linear term of a column shear;
the repeated square kills its quadratic term. Thus the output scales
by determinant squared, including zero on dependent columns by reduction.

Set `a=−k²>0`, `U=D_r C_m` now with unnormalized `r=k⊗k`.
Unit normalization contributes `a⁻²` to the scalar second variation
and `a⁻³` to the squared electric row (two insertions and one
contraction). At degree `2m−2` this gives

    a D_r² L_{2m}(S,0) = η⁻¹(ι_{k♯} U, ι_{k♯} U).

Only this polynomial identity is continued. At null k the contraction
lies in `k⊥` and has zero transverse norm, so its wedge with k vanishes.
Polarize that **linear** condition, not the norm. Within a Lorentzian
m-plane every null line then belongs to the same skew operator as an
eigenline, by the shear result. In an orthonormal triple take
`e₀±e₁, e₀+e₂`: all mutual products are nonzero, forcing pairwise
opposite eigenvalues and hence three independent kernel vectors.
Even rank forces zero. Open Lorentzian tuples suffice by polynomiality.
For two dimensions the area form of the timelike plane has both null
eigenlines yet is nonzero. Here the differentiated identity already
excludes [AT224's null survivors](AMT-NULL-HESSIAN-QUADRATIC.md#2-the-null-test):
on `S=kk` their slots are multiples of `a t u`, generically nonzero,
whereas `D_r² C₂=2 C₂(r)=0`.

### Flat germs and regularity

Ten independent squares exist even in a small timelike patch by the
quadratic annihilator argument. Write `W_J=∂_J C` for each subset of
the ten coordinate labels. If i belongs to J, put `K=J\{i}`. Then

    ∂i W_J = Σ_{H⊆K} (∂_H T_i) W_{(K\H)∪{i}}.

Otherwise append i. Thus 1,024 six-slot entries close with continuous
coefficients on a common small box. Even `L∈C¹²` suffices locally:
T_i uses third derivatives and needs nine more, C needs eleven, and
only Taylor orders through ten in C need exclusion to initialize W.
This is a sufficient bound, not a sharp threshold.

For contrast `f(x)=exp(−1/x²)` extended by zero is flat, but
`f″/f′=2/x³−3/x` off zero cannot supply a continuous coefficient.
Here segment ODE uniqueness applies to W, so no such restart is
possible. Restoring the boundary gives a zero-field branch while
the clock jets stay in the admitted neighborhood. Neither Cauchy
uniqueness nor invariance of that section under potential changes
was proved.
