# Independent audit of the sine tilt threshold

## Analytic freeze · AT194

Target: [AT194](AMT-NULL-PHASE-BAND.md), worktree blob
`7ddbe02022fcf8077e0d10895ef9f4493e9bde6d`, against
[AT193](AMT-NULL-PHASE.md) at `21abf48`. Exact analysis of an OURS
comparison in the aligned clock chart under [relativistic admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md). No solver or physical admission.

1. Reconstruct constrained modes and signed exchange from the equations.
   Check both tilt signs, oblique propagation, zero transverse momentum
   and any omitted free channels.
2. Check the scaling, mass pencil and both directions of the growth
   criterion. Challenge the sharp bound at arbitrary real Bloch phase,
   including zone edges, and independently test the long-wave coefficient.
3. Distinguish strict cell positivity, uniform relative control, zero
   modes and actual growth at the endpoints. Check the local energy
   comparison and what the trial interval certifies.

## Verdict · pass for existence of exponential modes

For fixed nonzero `μ=κg`, positive amplitude and continuous real
quasimomenta, the critical amplitude is **one**, excluded from the
growing side. This is a sharp threshold in amplitude. The trial
interval is **not** the exact unstable band in wave number: even its
positive upper endpoint is unstable. AT194 uses it only for sufficiency.

### Constraint and normalization

On [AT188's background](AMT-NULL-TILT.md#1-linearize-a-genuine-background)
the repeated clock gradients kill the background current, and the
background field vanishes. Thus varying the slope contributes nothing;
the linear equations use `h=∂x f=μ cos(p₀x)`, `p₀=|μ|/a`. The current
has zero density and `div(h x̂×∇y)=0`. Both divergence constraints
propagate. With `exp(ikz)` after transverse rotation, the electric
source is `−ikh y` along the second axis. For `k>0`, induction and
magnetic Gauss give `b_x=ikA`, `E_y=−A_t`, `b_z=−∂x A`. Hence with
`D=−∂x²+k²`,

    A_tt + D A = ik h y,       3 y_tt + D y = −2ik h A.

The two work rates cancel the derivative of `Re ∫ h ȳ ikA`.
Setting `y=√2 Z` makes the stiffness entries `−i√2 kh, +i√2 kh`
adjoints, with mass `M=diag(1,3)`. Dividing by `p₀²` gives magnitude
factor `√2 a l`, `l=k/p₀`; the sign of μ is removable by reversing A.
The remaining Maxwell polarization is free. The aligned sum and tilted
χ obey free acoustic equations with real frequencies on the
[AT181 domain](AMT-NULL-PUMP.md#3-all-principal-modes). The pump adds
no principal derivatives. This is relative tilt, with no observer reset.

For dimensionless stiffness K, squared frequencies in units `p₀²`
are eigenvalues of `M^(−1/2) K M^(−1/2)` on the matched Bloch cell.
This self-adjoint operator has compact resolvent by ellipticity on a
finite cell. Congruence preserves negative directions; diagonalizing K
alone tests the sign, not the rates. Negative eigenvalues give actual
growing solutions, made real by pairing conjugate momenta. A zero
eigenvalue allows affine time dependence only.

### All phases and the endpoint

An independent reduction to periodic data is `w=|u|`: the trace is
periodic even at half-integer phase, `|w′|≤|u′|` almost everywhere,
and the potential is unchanged. Thus the periodic bottom is worst
for either scalar sign (related by half-period translation).

AT194's direct argument also works: in cell means the cosine moment
of order m is `Re Σ c̄_j c_(j+m)` without a boundary term for any real
phase. Replacing coefficients by moduli preserves the derivative norm
with weights `(j+θ)²`, dominates the absolute first moment and makes
the second nonnegative. For that series v, `‖sin ξ v‖²≤‖v‖²/2`.
Integration by parts and Cauchy therefore bound the original first
moment in absolute value by `√2 ‖u‖ ‖u′‖` in matching mean norms.
This gives relative lower bound `1−a` for `a≤1`. At one and `l>0`,
a zero would require both a vanishing second moment of v and
`v′=−d sin ξ v`, `d>0`. But `|v|²` would be proportional to
`exp(2d cos ξ)`, whose second Fourier coefficient contains the
positive term `d²/2` and no negative terms. Compactness gives a
strict cell gap, uniform in phase for each fixed positive l.

For a separate long-wave check, normalize the periodic bottom
eigenfunction of `−∂ξ²+l²−√2 a l cos ξ` to mean one. At zero the
constant eigenvector is simple with gap one. Bounded analytic
perturbation gives a convergent local expansion; half-period translation
makes its eigenvalue even. Writing `u=1+Σ l^j u_j`, the first two
zero-mean equations give `u₁=√2 a cos ξ`, `u₂=(a²/4) cos 2ξ`.
At third order `−u₃″=√2 a cos ξ u₂−a²u₁`, so its first cosine
coefficient is `−7√2 a³/8`. Taking the mean equation gives

    λ_min(K) = (1−a²) l² + (7/8) a⁴ l⁴ + O_a(l⁶)    (θ=0).

This is stiffness, not squared frequency. At one the uncoupled form
is at least `l²` per unit norm, so relative coercivity fails. For
`a>1`, even the truncated trial `1+l u₁` gives negative mean work
`(1−a²)l²+a²l⁴` on the stated interval. At `l²=1−a⁻²` this work
vanishes but the operator applied to the trial has second harmonic
`−a²l² cos 2ξ`. A nonnegative operator would annihilate a zero-form
vector. Thus the bottom is still negative there and nearby, including
oblique phases by continuity (conjugate the derivative to `∂ξ+iθ`).

At `k=0` only the periodic sector can carry constant `b_x=B`, and
induction fixes B. The scalar forcing has zero mean and static
particular solution `−2Bh/p₀²`; the free mean can drift. No missing
exponential root occurs at zero. Zero tilt or slope instead switches
off the source; `a=0` is outside the sine formula.

### Local work control

Writing `q=∇Y`, the opposite half gradients minimize the two aligned
clock costs. The remaining local form is exactly
`|b−f q|²/2 + (1−2f²)|q|²/4`. Equality at `|f|=1/√2` permits
`b=f q` pointwise. For constant f the integrated cross term vanishes
by magnetic Gauss and compatible boundaries. Neither this algebraic
degeneracy nor the infinite tilted background decides finite-work
ground states beyond [AT193's sufficient range](AMT-NULL-PHASE.md).
