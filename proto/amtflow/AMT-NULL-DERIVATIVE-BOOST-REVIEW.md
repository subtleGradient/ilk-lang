# Independent audit of AT221

## Freeze

Target: [AT221](AMT-NULL-DERIVATIVE-BOOST.md), working blob
`e7c1755a66fc18ee6def07a54ed5a941e3b8264b`. Exact analytic test
of an OURS extension under [relativistic admission](../../.tasks/task-shatter-relativity.md).
No physical run or admission.

1. Count constraints with the multiplier and temporal potential retained.
   Look for a scalar constraint hidden in Gauss or spatial derivatives.
2. Derive the velocity determinant directly on physical K. Test a
   nonlinear remainder invisible at zero and an exact shift as controls.
3. Boost the same loaded jet. Check what is fixed in differentiation
   versus in the limit, and whether every direction and nonzero K is tested.
4. Given the [AT220](AMT-NULL-DERIVATIVE-FLUX.md) slope condition,
   invert the transform and check both form signs and the boundary.
   Reject a counterexample to necessity; flag any missing hypothesis.

## Decision · pass as a local necessity result

I recover the shift plus a divergence on the weak chart. The count
is for the unrestricted local action on **each nearby cut**. It does
not establish that arbitrary data evolve well, or that a degenerate
velocity matrix by itself removes exactly one pair.

### Count before gauge fixing

Use coordinates `(φ,q,λ,A₀,A_i)` with term `λ(φ_t−q)`. Replacing
mixed derivatives by spatial derivatives of q is valid on the
multiplier equation. Conversely the q equation defines λ (including
the spatial divergence from varying ∇q); substituting it into the φ
equation gives the original higher derivative equation.

Where the four remaining velocities invert, the primary constraints
are `P_λ=0`, `P_φ−λ=0`, `P₀=0`. The first two have unit mutual
bracket and fix two multipliers. With `P_A=−D`, the reduced Hamiltonian
density up to a divergence is

    P_φ q + P_q q_t + D·E − L + A₀ div D.

Preserving `P₀` gives Gauss. Its generator changes A by a gradient,
so it commutes with the curl dependence and the other momenta.
There are two first-class constraints including `P₀`, no tertiary
constraint, and `(14−2−2×2)/2=4` local pairs. One can vary `P_q`
and `P_φ` independently at fixed divergence-free D. In particular
the q equation evolves `P_q`; it does not prescribe `P_φ` on a cut.
Spatial derivatives of coordinates do not require inversion of a
spatial operator for these velocities. A prescription discarding a
branch by boundary conditions would be additional input.

### Intrinsic determinant and boost

Use `a_i=K_i0` as coordinates even away from rest. Since `q≠0`,

    K_ij = (a_i g_j − a_j g_i)/q,       g=∇φ.

Compose L with this graph **before** differentiating. A change of
`u=q_t` sends `δa=r δu`, `r=−2qg`, leaving the displayed spatial
entries fixed. Write `W=L_EE`, `T=L_Ea`, `U=L_aa` on the graph.
The velocity Hessian in `(A_i,t,u)` has blocks `W,−Tr, rᵀUr`
(upper left, upper right, lower right). Thus

    det = det(W) rᵀ(U−TᵀW⁻¹T)r.

At fixed `p,b,D`, `δE=−W⁻¹T δa`, so the middle matrix is exactly
`ℓ_aa` for `ℓ=L−D·E`. This derivation needs no unphysical variations.
Nonzero determinant anywhere implies the extra pair on an open set.

At rest choose `φ_ti=k_i/(2s²)` to realize any small a=k, and
choose F independently. Boost the whole jet, including the scalar
Hessian and F. In each new chart D is evaluated anew; keeping it
fixed **inside** the derivative does not keep it fixed across charts.
For rapidity ε along n the determinant divided by
`det(W) 4q²s² sinh² ε` equals `nᵀℓ_aa n` for ε nonzero. The graph,
electric inverse and transformed arguments are smooth at ε zero.
The limit therefore tests the same rest Hessian for all n. Axes
and normalized pairwise sums kill every entry. Rest alone gives
`r=0` even for a nondegenerate rest Hessian in k.

For example adding `(K_μν K^μν)²/4` to L adds `|k|⁴` to the rest
transform. It passes the zero-K curvature test but contributes
`4|k|²+8(n·k)²` to the limit. Conversely an exact shift gives
`ℓ=ℓ₀(p,D,b+h b_K)+h D·a` with `b_K` the magnetic entry of K;
along r that entry is constant, so the determinant vanishes even
when the untransformed electric quadratic term is nonzero.

### Return to the original action

Shrink to a product box in `(s,D,b,k)` by regular inversion. Integrate
the zero Hessian along each segment from zero at fixed fluxes. This
excludes even smooth flat remainders. The [AT220 slope](AMT-NULL-DERIVATIVE-FLUX.md#4-integrate-the-surviving-identities)
is a separate input: the count alone leaves the slope arbitrary.
Stationarity of `D·(E+h k)+ℓ₀+j b·k` gives `−ℓ₀,D=E+h k`,
so the stationary value is `L₀(p,F+hK)+j b·k` at rest.

With [lower entries](AMT-NULL-PUMP.md) `F_12=−b₃`, `K_03=−k₃`,
the `12,03` product contributes `+b₃k₃` to `F∧K` in time-first
orientation; cyclic terms complete the dot product. For `J′=j`,
`H′=h`, closure gives

    j F∧K = d(J F∧p),         F+hK = d(A+H p).

These are identities of the original forms, so rest equality extends
by covariance without boosting a Legendre density as a scalar.
The potential substitution has a local inverse at fixed φ. Neither
that fact nor the count selects which field an optical probe reads.
