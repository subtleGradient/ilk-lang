# Does the two-shape polarization preserve the loaded η cone?

## Independent analytic freeze

Target [AT47](AMT-ENTROPY-COMMUTATOR.md), draft blob `8cc30c1`
on `ba0d2ce`, with [AT45](AMT-ENTROPY-EXCHANGE.md) conventions.
Physical η, `c=1`, either material mass. Test the constant principal
equations only, by exact inequalities, adapting the
[reviewed margin](AMT-ENTROPY-MARGIN-REVIEW.md).

For each fixed finite real κ require a positive strain neighbourhood
and a positive field radius uniform down to zero optical slack.
Include unequal and noncommuting shapes, arbitrary field and shape
orientations, both propagation signs and all directions. Account for
the full material and mixed variations even at zero field. Identify
the null kernel, propagate constraints, exclude defective stationary
modes and prove local support on the original data. Distinguish a
failed bound from a constrained superluminal root; test whether the
reference distortion needs a bound. No evolution or campaign.

## Verdict · local pass, not uniform over all reference histories

After freeze `c979977` (file blob). Fix **any compact set** of
positive unimodular A, for example `‖log A‖≤R` for finite R. For
each κ there are `ρ,ε>0` such that the frozen test passes for

    C=log B,   h=n−1,   r²=h²+tr C² ≤ ρ²,
    f²=|E|²+|b|² ≤ ε²,   L=(1−r²)I+h C.

The radii may depend on R and κ. There is no requirement that
`A−I=O(r)`. At `r=0` two optical modes per sign still touch light.
For nonzero κ a bound on r alone cannot suffice (§4).

### 1. Differentiate the reference too

Use a fixed inertial tetrad at a material rest event. Write `z=(v,P)`
for displacement time and space derivatives and `w=(e,g)` for
fixed-tetrad electric and magnetic increments. In a rotation-free
rest basis the common label variation is

    δn=−n tr P,   δX=K_X(P)=P X+X Pᵀ−2(tr P)X/3,   X=A,B.

It is **γ₀** that is frozen into the labels. Holding A fixed in
space would lose work. The natural metric γ and entropy per label ζ
are also fixed for the moving principal variation: only B receives
the extra algebraic rate Z and only ζ the heat rate. These rates
have no principal derivatives. Thus the moving equations follow by
varying labels and gauge potential with these parameters held fixed:
on the gauge equations the diffeomorphism identity of
[AT45 §3](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
reduces spatial stress balance to the label equations for constant
parameters (invertible spatial label gradient). Independent parameter
gradients enter as stationary forcing below.

Let `F=(E,b)` in the fixed tetrad and `M_b` project a fixed two-form
to its comoving magnetic vector. The extra action is `−j·F` with
`j=M_bᵀ J`, `J=κ h² ax[A,B]`. Its exact Hessian contribution is

    −2 j′[z]·w − j″[z,z]·F.

In particular `j′·w=δJ·g+J·(v×e)` with the AT47 sign.
Writing `D=ax[A,B]=ax[A,B−I]`, the derivatives along the label
increment are

    J′ = κ(2h n′ D+h² D′),
    J″ = κ(2((n′)²+h n″)D+4h n′ D′+h² D″),
    D′ = ax([K_A(P),B]+[A,K_B(P)]).

Here `|D|≤const·r` even for a large bounded A. First and second
derivatives of D, n and the magnetic projection are bounded by
constants times `|z|, |z|²` respectively: in normalized background
label coordinates these are smooth functions of the inverse label
gradient, proper volume and boost near rest, with the two background
shapes in compact sets. Hence by the product rule, including both
boost derivatives,

    |j| ≤ c|κ|r³,   |j′| ≤ c|κ|r²|z|,   |j″| ≤ c|κ|r|z|².

The mixed term survives at zero field in general. At `h=0` only
the material term can remain, from `2κ(n′)² D`; at `r=0` even that
vanishes. At `A=B` the common variation keeps them equal to all
orders, although an independent natural-metric offset need not.

### 2. Uniform null estimate

For unit l and either σ set `x=(v,e)`, `y=(P,g)=σ T_l x`,
`T_l x=(v⊗l,l×e)`. At reference the bare material inertia is
`(m+1)I` and acoustic form `α|v|²+(1+α/3)(l·v)²` (the shear
term is `α tr K_I(v⊗l)²/2`). Thus on small closed r the material
null gap is at least `μ|v|²`, `μ=min_m(m−4α/3)/2>0`.

Subtract the Lorentz-invariant vacuum action before differentiating
the quadratic field term. The remainder has coefficient the boost
congruence of `diag(L⁻¹−I,I−L)`. Both blocks dominate `r²I/2`
since `|h| ‖C‖≤r²/2`; differentiation gives first derivative
`O(r)` and bounded second derivative as in the
[finite-field calculation](AMT-ENTROPY-MARGIN.md#1-which-derivatives-enter).
Combining with §1 gives the following lower bound on the full
null action Hessian, with finite positive constants independent
of σ, l, r and orientations:

    N ≥ (μ−a f²−b₁ |κ|r f)|v|² + (l·e)² + r²|e|²/2
        −2r(k f+k₁ |κ|r)|v||e|
      ≥ μ|v|²/2 + (l·e)² + r²|e|²/4

provided `a ε²+b₁ |κ|ρ ε+4(k ε+k₁ |κ|ρ)² ≤ μ/2`.
This is possible for every fixed finite κ. No division by r or
restriction on longitudinal electric data was used. At `r=0`
the mixed block is zero and the kernel is exactly `v=0, e⊥l`;
these are actual vacuum modes satisfying both Gauss laws. The
quadratic field term can still change the material stiffness.
Shrink both radii to keep `L, Θ` positive; `E=L d` also gives a
uniform weak radius in rest flux variables.

### 3. Constraints and support

Write the quadratic action as `(x·U x+2x·V y−y·H y)/2`.
In H replace the bare reference spatial material Hessian by
`α|P|²+(1+α/3)(tr P)²` via a constant difference with zero
rank-one symbol. This changes neither gradient equations nor N.
At `r=f=0` both U and H are strictly positive; by §1 and compactness
they stay uniformly so after shrinking the radii. In particular
check H even at `f=0`, because of the `δJ·g` cross term.

For the moving system variation gives

    y_t=T_i ∂i x,    (Ux+Vy)_t=T_iᵀ ∂i(Hy−Vᵀx).

The electric component of `Ux+Vy` is the varied **lab** displacement,
including `−J×v` from the added action. The adjoint of `l×` is
`−l×`, giving `g_t=curl e` and displacement rate minus curl of
the varied lab magnetic intensity. This reverses the curl block
of the [earlier review](AMT-ENTROPY-MARGIN-REVIEW.md) at `ba0d2ce`
to match AT45's `K_i0=E_i, K_ij=−ε_ijk b_k` with P the positive
displacement gradient. The absolute bounds work for either sign.
Both divergences propagate;
the rows of P stay curl free. The two determinant constraints
follow from `tr(X⁻¹K_X)=0`. For compatible reference data the
increment is generated by the same label gradient throughout:
integrating `P_t=∇v` preserves initial gradient compatibility.

Eliminate `y_t` in the first momentum equations and multiply the
kinematics by H. The system is symmetric with time form
`diag(U,H)`; twice energy plus either signed normal work term is

    (y+σ T_l x)·H(y+σ T_l x) + N(x,−σ).

This bounds absolute flux by energy, with equality only on the
corresponding null graph and kernel. Every future timelike normal
has positive time form. Boost the whole frozen state and slice.

For original reduced data set P initially zero and retain initial
`(δ log n,δA,δB)` as offsets from `K(P)=(−tr P,K_A(P),K_B(P))`.
They are time constant at principal order. Their gradients force
the momentum and curl equations; include any offset contribution
in the displacement when imposing Gauss. The spatial correction
acts only on P. Differentiate in time to drop stationary forcing.
Initial time derivatives are local by invertibility of U. On an
initially empty ball the differentiated energy stays zero on balls
shrinking at unit speed by the flux inequality. Integrating back
proves η support for original compact perturbations without a
nonlocal reconstruction.

For each l the moving subspace `y∈im T_l`, electric displacement
transverse, has dimension `5+6−1=10`. At speed zero `T_l x=0`
makes v zero and e longitudinal, so Gauss gives `x·(Ux+Vy)=0`.
The other equation gives `y·(Hy−Vᵀx)=0`. Adding forces both
variables zero. Thus this symmetric restriction has a uniformly
bounded inverse by compactness. In the enlarged reduced strain
space K on `p⊗l` has rank three (already the B component is
injective near I). Split off its orthogonal complement, dimension
`1+5+5−3=8`. Using total electric displacement as coordinate,
the symbol has form `(Mu+Nz,0)` for moving variables u and
stationary offsets z. The bounded shift `u↦u+M⁻¹Nz` diagonalizes
these blocks, excluding a zero Jordan chain. Eight stationary
modes count the enlarged system, not eight freely specifiable
compatible reference strains. Restricting to invariant compatible
data preserves the estimate.

### 4. Control: relaxed B does not bound A

Take `κ≠0`, `B=I`, `n=1+h` with small nonzero h, zero field,
`A=diag(t,1/t,1)`, `t≥1`. Then `L=qI`, `q=1−h²`, and `J=0`.
Along axis 1 use displacement and electric potential polarized
along axis 2. For `P=p⊗l`, `δJ₃=κ h²(t−1/t)p₂`: the A variation
commutes with I but the B variation does not commute with A.
Diagonal A pairs the other shear with the other transverse field
and leaves compression out. Thus this pair closes; magnetic flux
is along axis 3 and electric displacement transverse. The shape
variations are compatible, with no independent offsets.

At unit spatial frequency the speed determinant is

    [(mn+n²)λ²−α n²](λ²/q−q) − [κ h²(t−1/t)]².

Indeed the mixed action is spatial shear times magnetic gradient,
with no time factor. Choose t so the square equals
`2(mn+n²−α n²)(1/q−q)`. This is possible by continuity and
unboundedness, and for small enough |h| the square is below
`α n² q`, retaining positive spatial stiffness in this pair.
The determinant is negative at one and positive at large speed:
a constrained root exceeds one in magnitude in both directions.
Reversing κ or interchanging the two reference stretches changes
the mixing sign only. This falsifies uniformity over unrestricted
A, not reachability of that state from a given drive. Neither
the local pass nor this control establishes nonlinear admission.
