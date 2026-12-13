# Independent audit of AT132

## Analytic freeze

Review [AT132](AMT-ROTATION-GAPLESS.md), worktree blob
`4e158ecfe9d2fadaa461e3fc984e9ccb4de152f8`. For both operators
derive signed work, momentum and torque from the canonical action.
Require a nonzero torque control. Test the compatible normal symbol
including mixed derivatives, the affine node and transverse leakage.
Recompute the first homogeneous exit, its time bound and its
accessibility from compact data. Reject an exit inferred only from
an incompatible mode, a singular change of variables, or assumed
smoothness of the cutoff. Separate sufficient domains from necessary
ones. Exact algebra only, no simulation or [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · the conditional obstruction holds for both controls

The homogeneous solution stays finite but loses a complete set of
wave modes at positive q. This is a failure of the proposed evolution
as a regular hyperbolic law, not a singularity of the homogeneous
trajectory. Away from that trajectory the common convexity test is
only sufficient for compatible propagation.

### Signed exchange

Write `F_:j=r_j`, `Y=D r`, `v=H_d=g d`. In the action density
`d·r_t−H`, the partials of H at fixed other arguments are
`H_r=−2aZ r`, `H_F=P`, `P_j=g L_jᵀY`. Thus `r_t=v` and
`d_t=−H_r+∂j P_j`. The explicit rotation work `H_r·v` cancels
the local momentum source in `v·d_t`, leaving

    H_t=∂j(v·P_j),
    (−d·r_i)_t=−∂j(P_j·r_i)+∂i H−∂i(d·v).

The latter uses commuting spatial derivatives. For
`T=FᵀP+(d·v−H)I`, the orbital torque is `Σ e_j×T_:j`.
An infinitesimal rotation `Ωx=ω×x` gives `P:(ΩF−FΩ)=0`
since the other partials are radial. Equating coefficients of ω
identifies that torque with `Σ r_j×P_j`. Meanwhile

    (r×d)_t−∂j(r×P_j)=−Σ r_j×P_j.

Full gradient gives zero on both sides of the exchange separately.
For curl-div take `F=s[e₂,0,e₁]`, `r=d=0` at the point and s
small and nonzero. Then `P=gs[e₂−e₃,−e₁,e₁]`. The orbital
remainder is `−gs² e₁`, the spin remainder `+gs² e₁`. Dropping
spin or transposing the stress in the flux fails this test.

### Normal modes and domains

Work directly with `d` and derivative columns. The constraint
`F−∇r` is stationary under `F_t=∇v`. For a normal derivative
perturbation `δF=w nᵀ`, put `h=L(n)ᵀY`, `z=(d,h)`, and let S
swap the two three-vector slots. Since `|L(n)w|²=|w|²`, the
variations of `(v,Pn)` at fixed r are

    K_n (δd,w),    K_n=gI−2a zzᵀ.

Terms involving `∂j m=−2a r·F_:j` are algebraic here, even
for curl-div. The normal matrix is `S K_n` with the spatial
derivative on the right. The rank-one determinant formula gives

    det(λI−S K_n)=(λ²−g²)²
      [λ²+4a(d·h)λ−g(g−2a|z|²)].

In particular the mixed term changes sign with n. On `m>6aZ`
the lower eigenvalue bound is `m−6aZ`; conjugating by `K_n^(1/2)`
gives a symmetric matrix of norm at most `g=q−a|Y|²≤q≤1`.
Uniform conditioning needs a positive margin. This argument
neither inverts `H_dd` nor assigns a local full gradient to
curl-div data.

For curl-div, `h=(curl r)×n+(div r)n`; a normal perpendicular
to the curl attains `|h|=|Y|`. For full gradient `h=Fn`,
so the largest squared norm is the largest singular value squared,
not necessarily `|F|²`. At `r=d=0`, `F=sI`, `as²=1/8`,
the full Hessian minimum is `−1/8` but every `K_n` has minimum
`3/8`. Thus a general exit from full convexity alone would not
prove the claimed failure.

### Two local controls

At cold rest both operators give `r_tt=Δr`. On the symmetric
trace-free affine release `d=Ax`, `r=0`, the linear solution is
`r=tAx` in the interior. The Laplacian of `a|r|²` is
`2at²|A|²`, canceled in its wave equation by the full gradient
term even for the curl-div Hamiltonian. This is a chain rule for
the residual, not equality of nonlinear energies. At the exact
node the symmetry `(r,d)(x)↦−(r,d)(−x)` requires invariant data
and uniqueness on the relevant domain of dependence.

Conversely `r=(u,f(x),0)`, d zero, gives `∂j P_j` along y
depending only on x for both operators. Hence
`(div d)_t=2au f′f″`. Taking `f=x+x²` locally and scaling
the whole field down preserves leakage inside the regular domain.
This falsifies universal transversality, without requiring that
this patch be reachable from zero r by a particular drive.

### First homogeneous exit

For `r=Re`, `d=ue`, `F=0`, the canonical ODE gives
`R′=qu`, `u′=aRu²`. Set `y=au²`, `y₀=aδ²`, `C=2y₀−y₀²`.
Energy conservation reads `2my−y²=C`. The relevant stiffness
is `k=m−3y=(C−5y²)/(2y)`. Since `0<y₀<1/3`,

    y₀<y_* = √(C/5)<1/3,
    R_* = √((1−3y_*)/a),    q_* = 2y_*.

Until this first zero, `R′≥2aδ³`, R increases, and y increases
after release. The bounded ODE therefore reaches it by
`R_*/(2aδ³)` with `k′=−2aRR′−3y′<0`. In the e slots the
canonical matrix is `[0 q; k 0]`; the other two pairs retain
speeds `±q`. At the zero the e block has rank one and square
zero for **every** n, including `n·e=0`. The defect is present
before any attempt to eliminate d. Beyond it the pair is imaginary.

Finally let `χ(x/L)` equal one on the unit scaled ball and vanish
outside twice that ball. In `curl[χ(x/L) δ(e×x)/2]` the cutoff
term is bounded by `δ‖∇χ‖∞`, independently of L. Choose δ small
for the initial margin, then L larger than the time bound.
Uniqueness with unit-cone dependence forces agreement up to the
exit and continuity fixes the endpoint, conditional on regular
existence that long. This uses large support, not small total
energy. The bath cone is a hypothesis for this comparison; a
joint change of observer carries the bath and initial slice too.
No material boost law, PP closure or continuation phase follows.
