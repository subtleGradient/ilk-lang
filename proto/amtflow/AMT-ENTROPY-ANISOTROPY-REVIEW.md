# Independent check of the cold anisotropy obstruction

## Freeze ATR44 · 2026-12-13

Audit [AT44](AMT-ENTROPY-ANISOTROPY.md) (freeze `db17833`, draft
blob `18ce874`) by exact algebra. Reconstruct the constrained symbol
and normalization with parity mixing. Test both signed null spaces,
independent shape variations, the density exception and a changing
cone. Check the force held fixed in relaxation, mobility rank and
local uniqueness. Challenge the mixed control in every direction,
including parallel fields, and recover the displacement with its order
of error. Apply the [source distinctions](RELATIVITY.md) and
[admission gate](../../.tasks/task-shatter-relativity.md). Analytic
necessary tests only; no campaign.

## Verdict · conditional pass against `fa6a029`

The fixed η bound eliminates the entire first shape derivative of the
quadratic skew energy at the saturated density. Full dissipation then
pins the nearby zero-production shape for weak fields. The mixed
control shows exactly why saturation at one density is insufficient
for that conclusion at another.

### Normalize before varying

For a wave of phase `l·x−st` put `R=l×` on the transverse plane.
The [curl equations](AMT-OPTICAL-COMMON.md#2-why-one-unmixed-row-suffices)
give `s z=JM z`, with `J=E⊗R`, `E=[[0,1],[−1,0]]`. Both factors
are skew and square to `−I`. Longitudinal gradients drop out under R:
M is the compression of the Hessian to transverse pairs, **before**
inversion. At isotropy `(EK)²=−det(K)I`, hence `(JM)²=det(K)I`.
The trace is zero, giving both signs twice.

Saturation and positivity give `S=K^(−1/2)` with determinant one.
Writing original amplitudes as `S z` preserves both divergence
constraints and `S⁻¹ E S⁻ᵀ=E`. The new Hessian is `Sᵀ M S` (spatial
identities implicit), equal to I at reference. Hold S constant:
otherwise differentiating the change of fields can introduce a
spurious force. No parity assumption enters this congruence.

### Two-sided probes

For positive M, `JM` is similar to the symmetric `M^(1/2) J M^(1/2)`.
Congruence of its two spectral bounds gives `M⁻¹−sJ ≥ 0` for
`s=±1`. At reference the corresponding kernel contains
`z=(d,−sRd)` for every transverse d. Along any signed shape path
`tC`, the scalar form on this fixed z has a minimum at zero; its
linear term is `−t zᵀ M′ z`. This tests the full degenerate space
without assuming differentiable eigenvectors.

Under proper rotations only the symmetric trace-free part of each
dyad couples to C (the other parts are scalar and vector). In the
frame `(d,Rd,l)` with unit d, probe successively with
`diag(1,0,−1)`, `diag(0,1,−1)` and `C₁₂=C₂₁=1` alone.
The three values of `zᵀ M′ z` are `A,D,−2sP`. Each nonzero value
breaks the bound for t of its sign. The sign convention merely swaps
the two probes. A varying comparison speed c with `c(0)=1` would
instead test `c M⁻¹−sJ`, allowing `zᵀ M′ z=c′|z|²` unless η
also binds.

For density the same contraction gives `A+D` since `d·Rd=0`.
This is twice the normalized speed slope. The freedom is genuine:
`K(h)=exp(hT)` for any symmetric traceless two-by-two T stays
positive with unit determinant, even for off-diagonal T. Trace zero
alone does not control higher orders of a prescribed K.

### Zero production and displacement

Let G be the trace-free C gradient at fixed `n,d,b`. For dissipative
rate `−U G`, released power is `G:sym(U)G` in the Frobenius metric.
Positive temperature and strictly positive symmetric mobility on all
five modes make zero production imply `G=0` if other contributions
are nonnegative. A projection omitting one mode would allow nonzero
G in its kernel. For comparison, the [AT36 mechanical rate](AMT-ENTROPY-CURRENT.md)
commutes with B, so in log coordinates it is `−dev B/τ`, matching
`G_mech=α n² dev(exp C)/2` with mobility `2/(α n²τ)`. Extending
that rate to the total force is an extra assumption.

At `n=1`, `G(0)=0` exactly by quadraticity. For `α>0` the mechanical
Hessian at zero is `α I/2`; continuity and a uniformly `O(r²)` skew
correction, `r²=|d|²+|b|²`, give a positive lower bound in a small
convex ball for small r. This establishes local uniqueness only.

For the control set `q=h²+tr C²`. Every plane compression L₂ has
eigenvalues between `1−3q/2` and `1−q/2` by the operator norm bound.
Here `(R L₂)²=−det(L₂)I`, so both squared speeds are exactly
`det(L₂)`, positive and at most one for `q<2/3`. Direct differentiation
gives, with `X=d⊗d+b⊗b`,

    2G = α n² dev(exp C) − 2r² C + h dev X.

For `r>0`, X has positive trace and rank at most two, so cannot be
isotropic even for parallel fields. At fixed small h the implicit
function theorem gives `C=O(r²)` from the invertible mechanical
derivative. Substitution yields `C=−h dev X/(α n²)+O(r⁴)`.
The speed check used zero-field backgrounds; it does not test this
displaced finite-field state, its moving work current or coupled
signal support.
