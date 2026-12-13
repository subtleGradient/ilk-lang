# Can a compact rate seed force magnetic gain? Independent AT197 review

## Freeze

Audit the [AT197 draft](AMT-NULL-PHASE-SEED.md) against
[AT196](AMT-NULL-PHASE-TRAVEL.md) at `76afb63`. Analytic review of
this candidate only, in the stated frame; no physical admission.

1. Reconstruct the sampled generator and its left eigenfunctional.
   Reject a wrong phase, wrong adjoint, uncontrolled tail, constraint
   violation or cancellation of the real compact seed.
2. Bound that functional using the magnetic observable alone and
   launch data. Reject any appeal to positive Fourier measure, a
   truncated ladder or a constant hiding exponential time dependence.
3. Check finite-time nonlinear control, exterior lifespan, overlap
   and order of limits. Separate gain from absolute output, invariant
   load and amplification relative to the whole preparation.

## Verdict · passes for finite peak gain

Reviewed `5d70b68`. The linear estimate holds even for the x component
alone. One power of time can be saved. The nonlinear conclusion needs
the order of choices in AT197.

### A left row and a quantitative launch test

Use the unnormalized transform with negative exponential in all three
scaled coordinates. At transverse frequency `(0,l)` the quadratic
interaction `−m b_x δ(σ−φ)` from the
[AT196 review](AMT-NULL-PHASE-TRAVEL-REVIEW.md) couples only the
y potential: the other contribution to `b_x` has zero y derivative
on this slice. No global gauge choice is needed: recover A by dividing
the magnetic sample by `i lp`; induction gives its time derivative
from `−E_y/p`. The common clock decouples. Real data supply the
conjugate ladder at `−l`, not a second term at `+l`.

The shift from `j−1` carries `exp(−ivτ)`, so multiplication by
`exp(ijvτ)` removes it and likewise the reverse shift. Put `J=diag(jv)`
and `q=(∂τ−iJ)u`. The generator on `(u,q)` is

    [ iJ   I  ]
    [ −K   iJ ].

Multiplication on the left by `(-i r(w+J), r)` gives `−iw` times
that row exactly when `rK=r(w+J)²`. The pencil at conjugate w is
the adjoint, and its reduced determinant is the conjugate determinant
by Schur elimination. Thus take the adjoint of its kernel vector,
not of the growing vector at w. Compact smooth variations give rapidly
decreasing samples including time derivatives on each finite window.
This proves the evolution of L without a modal expansion of the data.

For `0<a≤10⁻³` subject also to the tilt restrictions, use the
[full spectral bounds](AMT-NULL-PHASE-TRAVEL-REVIEW.md#count-a-zero-without-discarding-the-tail).
In the divided Schur matrix `|ζ|<0.15` and each error is at most
`0.003`. Its second column implies, with `r_(Z,−1)=1`,

    |r_(A,0)| ≤ (2h·0.15+0.003)/(d/2−0.003) < 2.3.

The denominator also rules out a zero Z coordinate. On row ℓ¹ the
eliminated diagonal inverse costs at most 50 and the two shifts cost
at most `ad` by absolute row sums. Solving the complement by the same
Neumann series gives

    ‖r_tail‖₁ ≤ 3.3·50ad/(1−50ad) < 0.028.

Only Z velocity is launched in this pair. For a nonnegative bump of
mass M in the stated cosine region the real part of its main sample
is at least `M/2`; every sample has modulus at most M. Consequently
`|L(0)| ≥ 0.472 √(3/2) M/p`. The factor `1/p` converts the physical
rate to scaled time. No symmetry of the bump is needed.

### Readout without estimating magnetic time derivatives

Let B be the peak of `|b₁,x|` up to T, and `N=1+T`. Finite propagation
gives `|A_j|≤4π(R+T)³ B/(3lp)` throughout. This is an L¹ bound in
space, not an L² restriction theorem. Undo the moving phase for each
Z oscillator. The initial speed is bounded by `√(3/2) M/p`, the source
by `ad sup|A_j|`, and the free frequency is comparable to `1+|j|`.
The sine propagator and its cosine derivative give

    sup (|q_Z,j|+(1+|j|)|Z_j|) ≤ C(1+N⁴ B).

Another such integration for A gives the claimed fifth power. Instead,
for `T≥1` take a fixed smooth unit-integral weight ρ supported in
`(−1,0)` and `H(τ)=ρ(τ−T) exp(iw(τ−T))`. Then `∫H L dτ=L(T)`
and both H and its derivative have bounded L¹ norms independent of T.
The A part of this integral is exactly

    Σ_j r_A,j ∫ [−H′−i(w+2jv)H] A_j dτ.

It costs `C N³ B` since the two-derivative row bound implies
`Σ(1+|j|)|r_A,j|<∞` by Cauchy–Schwarz. The Z part costs
`C(1+N⁴ B)` by the previous estimate. Hence for fixed parameters
and profile, with `s=Im w`,

    B ≥ (c exp(sT)−1)/N⁴,    c>0 independent of T.

This tests a peak somewhere in the causal window. At zero coupling
the field remains zero and the functional has no exponential growth.

### Exact compact access

Initially both aligned spatial gradients vanish even with the rate
bump, so the charge determinant vanishes and zero field satisfies
both constraints. The [phase current identity](AMT-NULL-PHASE.md#1-periodic-action-and-exact-balances)
propagates Gauss. In the [regular domain](AMT-NULL-PUMP.md#3-all-principal-modes)
subtract the affine state, retaining the phase difference with its
rate equation. Although the affine potential is unbounded, the phase
multiplier and all needed derivatives are bounded for fixed a.
On a fixed window the symmetric energy estimate at, for example,
H⁵ keeps the perturbation `O_T(|δ|)` by continuation from strict
background margins. Subtract δ times the linearized solution: the
linearized equation for the remainder has zero data and H⁴ forcing
`O_T(δ²)` by Taylor expansion (at worst a perturbation times one
derivative of a perturbation). Energy and Sobolev embedding give the
claimed uniform pointwise error without assuming differentiability
of the flow twice in the top norm.

Outside the seed cone the unseeded solution has `φ=σ=t`, zero field
and a single free χ. Only this scalar solution needs to scale:
`L χ(t/L,x_vec/L)` scales the value deviation by L and leaves the
rate deviation unchanged. Scaling the coupled phase law would not
work. Choose g small for the fixed taper and take its unit-scale
smooth lifetime with strict margins. At physical time t the overlap
is `(R/p+t, L−t)` in radius, nonempty through `T/p` under AT197's
two inequalities. Both solutions there equal the affine state,
including phase value, so joining introduces no interface source.

Fix the law and tilt first, then choose T for twice the requested
gain, L for overlap and lifespan, and finally the seed small enough
for the error and continuation bounds. The peak divided by seed
rate can be arbitrarily large over this family. At fixed T the
output still tends to zero with δ. The traveling clock supplies
work, with preparation volume growing as L³ at fixed tilt. This
is neither gain relative to total work nor a bound on invariant
load, persistence or spontaneous formation.
