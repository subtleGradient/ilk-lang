# Independent audit of AT226: release from a flat clock slice

## Freeze

Audit [AT226](AMT-NULL-HESSIAN-RELEASE.md) analytically. The draft
was visible before this freeze. Check the mixed coefficient and sign,
boundary variation and velocity Hessian on tilted cuts, then whether
the shifted domain really supplies [AT225](AMT-NULL-HESSIAN-SMOOTH.md)
with all its hypotheses. Try to retain nonzero shifted initial data
via scalar acceleration or a nonconstant coupling. Test uniqueness
with variable coefficients on the actual history, including the moving
boundary and any hidden reliance on scalar well-posedness. Separate
field uniqueness from stress, cone and existence claims. No physical run.

## Verdict · passes at `bc29f68`

On a smooth slab in a sufficiently small chart, a compatible launch
has zero shifted field throughout. This is conditional on the open
Schur identity and [AT225's local result](AMT-NULL-HESSIAN-SMOOTH-REVIEW.md).
It gives neither existence nor uniqueness of the clock history.

### Change of field and boundary

At fixed timelike p only the mixed vector of S in the rest frame
can pair with either vector of F. With the normalization of
[the linear basis](AMT-NULL-DERIVATIVE-RESIDUAL.md#1-the-linear-source-space),
`I(F)+2h I(F,K)=I(F̃)−h² I(K)`. The minus sign matters for the
scalar action. Since K is linear in S at fixed p, higher total orders
cannot regenerate the missing bilinear term. Also `dp=dF=0` gives

    j F∧K = d(B F∧p),    B′=j.

Its gauge variation is a boundary for compact test variations; the
electric displacement it adds is proportional to the spatial dual
of `d_space B∧d_space φ`, hence divergence-free even on a tilted cut.
There is no need to discard surface data in a finite driven problem
to get this local statement.

In a cut with unit normal covector k, varying acceleration by one
changes S by `k⊗k`, hence K by `−2(p·k) k∧p`, purely electric.
Thus the boundary is affine in the joint velocities: each wedge
product uses one magnetic slot. Write q for the electric change of
F per acceleration at fixed F̃. For acceleration entry c, mixed
column b and electric block A the substitution gives

    c′=c+2qᵀb+qᵀAq,    b′=b+Aq,    A′=A.

The Schur difference is unchanged at corresponding jets. No normal
aligned with p is needed. The potential shift has inverse subtraction;
its extra scalar variation is the formal adjoint of the shift's
linearization applied to the gauge equation, zero on smooth solutions.

### What must be open

Take an original product box with field radius ε. Shrink p,S until
`|hK|<ε/2`; then every `|F̃|<ε/2` is allowed, including independent
variations around `F=−hK`. Electric positivity persists for a smaller
bounded set of nearby cuts by continuity. At S zero the field Hessian
is unchanged; the shifted linear coefficient and its first S derivative
vanish there for every nearby p. This supplies AT225. Its finite
direction argument can use the same spanning cuts near the bath,
shrinking the box to keep the needed inverses regular. Degeneracy
only on F zero would give neither this translated test nor the field
derivatives even for h zero.

### Gauss on the prepared slice

With `F₀ᵢ=−E_i`, `K₀ᵢ=−2s² ∂ᵢs` and `Kᵢⱼ=0`; the time derivative
of Y drops out. Thus `Ẽ=∇U(s)` with AT226's positive sign. Hold
the actual S, including acceleration, fixed along the electric segment:

    D̃ = [∫₀¹ L̃_EE(p,S,θ Ẽ,0) dθ] Ẽ.

AT225 removes the intercept. Testing Gauss by compact U gives zero
integrated pairing, while the bracket bounds it below by half the
squared norm. Thus U vanishes everywhere by connectedness and its
exterior value. Even a sign-changing h cannot cancel: U vanishes at
every intermediate rate, so differentiation forces h zero there
(and at the endpoints by continuity for a nontrivial interval).
This is a necessary compatibility test, not a construction of data.

### Uniqueness without a comparison clock

Write W for the pair `(D̃,b̃)` to distinguish it from the test
potential. With `A=L̃_EE, B=L̃_Eb, C=L̃_bb` the partial Legendre
Hessian has quadratic form

    (δD−B δb)ᵀ A⁻¹ (δD−B δb) − δbᵀ C δb.

At the Maxwell origin this is Euclidean. Regular local inversion
allows a common smaller W ball about zero for nearby p,S, so the
averaged Hessian R on each radial segment has the stated bounds.
The gradient at zero vanishes identically as a function of p,S;
there is no residual derivative of a background effort.

Set `V=RW`, `e=WᵀRW/2`. With `N z=n×z`, the symmetric curl block
`J_n=[0,−N; N,0]` annihilates longitudinal slots and has norm one
for unit n. Spatial derivatives of R are included in `∂j V`:
`Vᵀ J_j ∂j V=∂j(Vᵀ J_j V/2)`. Hence the outward term in the
energy derivative on a ball of radius `ρ+2(T−t)` is bounded by

    Vᵀ J_n V/2 − 2e ≤ Wᵀ(R²−2R)W/2 ≤ 0.

The volume remainder `Wᵀ R_t W/2 ≤ 2‖R_t‖ e` uses the **total**
derivative along this solution, bounded on the compact cone by
smoothness. Gronwall gives zero energy at T for any positive ρ
whose backward region is available. An incoming boundary or lost
regularity defeats this inference. The estimate compares against
zero for these coefficients only; it needs no separate solution of
the coupled equations and supplies no physical speed bound of one.

Thus `F=−hK` may register locally but vanishes on affine clock
patches. For the natural covariant action the shifted remainder is
quadratic or higher in F̃, so its first metric variation vanishes
on this history, including after integrating by parts. Variation
of the shift itself multiplies the gauge equation. This stress
statement presumes the same metric extension on both sides; the
flat equations alone do not fix arbitrary curvature improvements.
