# Does one clock pay the full directional acceleration cost?

## Independent freeze · AT223

Audit [AT223](AMT-NULL-HESSIAN-COST.md) as read in worktree blob
`ddb49c804d8e1683e735993c647874a8565de9bc` over `82a93bd`.
Analytic local test only; no physical admission.

1. Derive the price at fixed gauge momentum. Try to evade it with
   mixed derivatives, Gauss or a longitudinal electric variation.
2. Isolate the fourth scalar derivative off shell. Check which order
   and pair assumptions imply its absence and on which cuts.
3. Recover the full gauge symbol from electric tests at one fixed jet.
   Check the hypotheses of [AT222](AMT-NULL-HESSIAN.md), the boundary
   conclusion and its quantifiers. Test sharpness with a shifted field
   and look for an invalid converse.

## Verdict · passes under the stated local, all-cut assumptions

The price is exact for each unit normal. A nonboundary linear term
forces a positive fourth-order coefficient **somewhere**, not on
every clock history or even on every cut through that jet.

### Hold the electric momentum fixed

Use `q=φ_t` via `π(φ_t−q)`. The independent velocity `r=q_t`
does not enter `S_ti=∂i q` or `S_ij=∂ij φ`. For fixed remaining
data, including the spatial field strength, solve `D=L_E` for E.
The spatial potential momentum is `−D`. At the point with F zero,

    0 = A δE + b δr,                 A=L_EE, b=L_Er,
    δL_r = (a − bᵀ A⁻¹ b) δr,       a=L_rr.

This variation generally moves **away from** F zero; imposing `δF=0` here
would compute the wrong momentum derivative. If the parenthesis is
nonzero, `L_r` independently fixes r and π remains free. The five
pairs for φ, q and the spatial potential lose just one to Gauss and
gauge freedom: the Hamiltonian uses the spatial potential through
its curl, so preservation of Gauss gives no further equation.
Even a longitudinal `δE` is admissible in this test since `δD=0`
preserves its divergence. Thus the required count forces

    a = Σ_i (b·e_i)²/λ_i

in an orthonormal eigenbasis of positive A. This gives both bounds
in [AT223 §1](AMT-NULL-HESSIAN-COST.md#1-a-directional-price-at-every-zero-field-jet)
and shows why projecting b onto transverse components would fail.
It gives a null velocity direction, not the secondary constraint.

### Hold F zero instead

For the isolated scalar, perturb φ near the event by `ε t⁴/24`
in centered adapted coordinates. All lower jets there agree. In the
Euler expression only `∂t² L_r` can see this perturbation, by exactly
`ε a`; terms differentiating p twice see at most third derivatives.
This tests the full coefficient even for nonlinear Hessian densities.
Order at most two off shell implies `a=0`; first-gradient actions
pass immediately. Independently, `a≠0` makes the isolated q momentum
invertible, giving two scalar pairs under the same unrestricted count.
Neither argument uses a reduced coupled scalar equation or infers
regular evolution from `a=0`.

### Recover the covariant symbol

Write `n=dt` and test `δE=v` with spatial v. In the convention
`δL vol=δF∧B`, commuting the two variations gives

    (v·b) vol = −n∧v∧D_S B[n⊗n] = v∧(n∧D_S B[n⊗n]).

Positivity and zero price kill b. The temporal test vanishes by
antisymmetry, so nondegeneracy of the one-form/three-form pairing
kills the bracket. Compare cuts at fixed geometric `(p,S,0)`,
transforming all components together. Positive multiples of nearby
unit normals fill an open cone. The bracket is cubic in the covector
with fixed tensor coefficients, hence vanishes identically. Cubes
span symmetric third jets, so this removes exactly the third-clock
symbol of `dB`, without assuming an order for the coupled system.

Lower derivatives still matter. On the open Hessian neighborhood
of [AT222](AMT-NULL-HESSIAN.md), differentiating the identity twice
forces three independent wedge factors into a two-form, hence
`D_S³B=0`. The quadratic quotient would be an invariant alternating
bilinear form at timelike p, forbidden by rest rotations. Those
rotations also exclude a constant term and leave only `dY∧p` and
its dual at linear order. An oblique k excludes the dual by the
wedge test. Thus `B=d(H(Y)p)` locally and `F∧B=d(F∧H(Y)p)` since
`dF=0`. This last step needs the stated background restrictions.
Zero field persists for compatible data if the scalar branch exists
and the coupled evolution is unique.

### Sharpness and converse

For the [completed shift](AMT-NULL-DERIVATIVE.md), `Y=q²−|∇φ|²`
gives `d=∂r Ẽ=−2q H′(Y)∇φ` and `∂r F̃_ij=0`. The shift is affine
in r, so `b=A d` and `a=dᵀ A d` with A evaluated at the shifted
argument. The price vanishes in the clock frame and is positive on
tilted cuts for `H′≠0`. Yet subtracting the potential shift recovers
the original variables. A positive isolated cost proves neither an
extra coupled mode nor radiation. No physical run or new admission.
