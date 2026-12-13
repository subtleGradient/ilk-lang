# Independent audit of AT126

## Freeze

Target: [split response](AMT-OPTICAL-RESIDUAL-SPLIT.md), worktree blob
`cd27da0a0ae8ef7090556d949f89cd9258e79c22`. Exact analytic checks only.
Under [relativistic admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md), this tests an invented
fixed-bath Hamiltonian. Bulk dynamics, recoil, clocks and physical signal
identification are missing; no simulation or physical admission.

Reconstruct the signed energy exchange, implicit rate branch, circulation
test with independent signed jets in both orientations and pure-slip
limits. Check compatible axial characteristics and the full directional
symbol of the proposed control, then derive the primitive acceleration
including variable coefficients. Reject individual claims on a surviving
jet, singular cold branch, sign mismatch, excess speed or negative lower
bound in scope. Test sensitivity to dropping a rate derivative, losing
convexity and crossing the release threshold. Distinguish initial
solenoidality from propagation and second order from persistence.

## Verdict after `8485aeb`

All four checks pass in the stated local domain. The unused parallel
slip derivative also forces `C_B=0` on the pure-slip axis. The control
satisfies it. No conclusion about later preservation follows.

### Branch and exchange

Use AT126 notation, `a,κ>0`, `h=A/C`. The rate equation is
`π−2aκ(r·d)h=0`. Its π derivative is `J=1−2a(r·d)π h_P`,
one at rest and positive nearby. This gives a unique small smooth
branch, including π identically zero in the perpendicular collar.
The rate equation holds on the initial slice only. Substituting the
evolution into the chain rule cancels the explicit `H_φ` work against
the π source and gives `H_t=div[(Ad)×(Mb)+CGπ∇φ]`. This checks both
flux signs. The normalized derivative Hessian starts at identity;
its positivity locally symmetrizes the curl and scalar pairs. Spatial
derivatives of explicit φ can be replaced by the gradient variable
on compatible data. No common lifespan for unbounded jets is needed.

### Disk test

Write `T` for disk flux of b divided by `2π`. Stokes and mean square
give `mean φ≥aT²` for any admissible smooth lift. Initially `T=F`,
`T_t=A d_θ`; both the gap and its rate vanish. All initial jets used
below are constant around the ring. With `s=ρ−1`, add `Ks²/2` and
`u′s` to the two plateaus under smooth cutoffs of width w. Taking
`|K|w` and `|u′|w` small keeps b and d small independently. For axial
d take the curl of the indicated azimuthal primitive with a fixed
outer cutoff: the primitive is bounded by a constant times `sup|u|`
on that annulus, so cutoff terms are small too. This permits both
signs without a derivative bound.

Evaluate the gap acceleration divided by `2aF` at fixed positive F.
For axial d its jet part is

    CG K − A[(M+F²M_B)K + F M_D u u′].

Indeed `b_z′=K−F`, `φ′=U′=P′=0`, and `π_t=−H_φ+2aκFGK`.
Both coefficients must vanish for universal payment. Taking F to
zero at fixed nonzero small u gives `M_D=0`, hence `M=1` by cold
normalization, and `CG=AM` there.

For parallel d, `π=2aκFuh`. In the acceleration the terms involving
time derivatives of the responses combine as
`π C_t/(2aκF)−u A_t=−Cu h_t`. Thus the jet part is that of

    CG K − (A+Cu²h_D)d_θ,t − Cu h_B F b_z,t − Cu h_P (π/κ)π_t.

Here `U_t=0`; `φ_t` and `(T_t)²` carry no signed jet. Differentiating
the branch **in space** yields

    J π′ = 2aκF[(h+u²h_D)u′ + u h_B F(K−F)].

Consequently the K coefficient of `P′` is `O(F³)` and the u′
coefficient is `O(F²)`. From `d_θ,t=(M b_z)′` and
`b_z,t=(Au)′+Au`, their K coefficients are `M+O(F²)` and `O(F)`.
The limiting K equation is `CG=(A+Cu²h_D)M`. Hence `h_D=0`,
`h=1`, `C=A`, `G=1` on the axis. Dropping `C_t` would replace
`Ch_D` by `A_D` and incorrectly force `A_D=0`.

For completeness divide the u′ coefficient by `−F` before the limit:

    0 = (A+Cu²h_D) M_D u + Cu h_B (A+u²A_D).

The last parenthesis tends to one as u tends to zero. Hence `h_B=0`
for small nonzero u and by continuity at zero. Since `A_B=M_D` by
mixed partials, `C_B=0` follows. These are necessary axis conditions,
not a classification away from it.

### Principal bound

On pure slip, a normal along d permits transverse d,b perturbations
with `δD=0` and a longitudinal gradient paired with π. They preserve
the divergence and curl constraints. Squaring the two symbols gives
`AM` and `CG`, respectively. Thus `√A≤1−2aD` implies the stated
one-sided derivative bound `A_D(0)≤−4a`.

For the control, the momentum Hessian R has transverse eigenvalue A
and radial eigenvalue `M−12aY`. At equality the positive symmetrizer
fails. Strictly inside, the conjugated symbol has off-diagonal block
`√M R^(1/2) diag(−n×,nᵀ)` up to overall sign and its transpose.
The two maps act on separate inputs, so the joint norm before weighting
is one. Including stationary modes gives
`|λ|≤√(MA)≤M−2aY=q−2aP`; baseline comparison still needs `q≤1`.

### Release bound

Now `h=1`, `π=2aκ r·d` initially. Componentwise expansion gives

    Lr_i = −∂j(M ∂i r_j) = −M ∂i div r + (∂j φ) ∂i r_j,
    Lφ = Z/κ,
    L|r|² = 2r·Lr + 2A|d|² − 2M|∇r|².

This reproduces the exact residual including the negative transport
term. On the saturated slice `LW=W_tt/A`, since W and its rate vanish
as fields. Initial `div r=0` removes its spatial derivative, and the
transport cost is at most `4aφ|∇r|²`. Subtracting this from `2aM`
leaves `2a(1−3φ)`. The remaining terms are
`(1/(2κ)−2aA)|d|²+(B+P+U)/κ`, nonnegative for `κ≤1/(4a)` since
`A≤1` initially. Above threshold take r identically zero and arbitrarily
small nonzero transverse d: only the first term remains and is negative
as A approaches one. This tests the chosen primitive. At zero acceleration
the sign is undecided; even away from nodes `div r_t=d·∇A` prevents
iterating the initial argument in general.
