# Independent audit of AT201 — compact rate seed

## Analytic freeze

Target: [AT201](AMT-NULL-PHASE-PULSE-SEED.md), working blob
`db944ddb542bcafb95961e8dd9e16b9cfbe4c96c`. Take the
[AT200](AMT-NULL-PHASE-PULSE.md) positive root at fixed nonzero k as input.
Exact candidate equations in bath coordinates only; no physical run or
[relativistic admission](../../.tasks/task-shatter-relativity.md).

Reject the finite-gain inference if any link fails:

1. Reconstruct the adjoint pairing including transport, phase, mass,
   constraints and a nonzero compact rate overlap. Check a null seed control.
2. Recover a magnetic bound restricted to the moving active set, tracking
   all time powers without assuming spectral dominance.
3. Test the entire cutoff path for chart loss, residual scaling and
   radius-dependent growth constants in the exterior continuation.
4. Check causal overlap, nonlinear remainder and order of quantifiers.
   Distinguish compact initial preparation from compact observation,
   uniform lifespan, fixed output and late-time persistence.

## Verdict · pass for finite peak gain (801b844)

All four links hold for the [periodic comparison](AMT-NULL-PHASE.md).
The active set is defined by the **reference** pulse. Even if one requires
a nonzero actual longitudinal coupling derivative at detection, one can
first pick a strict witness event and then shrink the seed.

### A left solution without a spectral completeness assumption

Use `s=x−ct`, `c²=1/3`, `D=1−c²`, `m=∂s f(X)`. For the transverse
sample `(0,k)` invert the magnetic component itself: `A=widehat(b_x)/(ik)`.
Closure gives `widehat(b_z)=−A_s` and `widehat(E_y)=−(∂t−c∂s)A`.
There is no spatial gauge tail. The quadratic interaction
`f(X)b·∇(σ−φ)` integrates to `−m b_x(σ−φ)`. Its two clock variations
subtract with a factor two. Thus with `U=i widehat(σ−φ)/√2` and
`d=∂t−c∂s` the linear equations are

    (d²−∂s²+k²) A = √2 k m U,
    (3d²−∂s²+k²) U = √2 k m A.

For an independent construction apply [returning-pulse shooting](AMT-NULL-PHASE-PULSE-REVIEW.md)
to `−X(−s)`. Odd f gives coupling derivative `m(−s)`; the leading
rate is unchanged. Reflect the decaying solution back in s. This reverses
both transport signs, producing a real adjoint solution h at a positive
rate. To see equality of the roots, at either fixed positive rate the
original pencil is index zero: the diagonal symbols have positive real
parts `Dξ²+k²+λ²`, `k²+3λ²` and the second has imaginary part
`−6cλξ`. Their inverses gain two and one derivatives respectively,
so compact multiplication after inversion is compact on L². An adjoint
null vector therefore forces a right kernel, and shooting gives local
uniqueness near the common leading coefficient. If `m h_U=0`, diagonal
invertibility first kills `h_A`, then `h_U`.

With AT201's M,B,K, direct subtraction gives

    (∂t−λ)L = −∫ [(λ²M−λB+K)h]ᵀ u ds = 0,
    L(0) = (3i/√2) Ĝ(0,k) ∫ h_U F ds.

The B term cancels the mixed time derivative before integration by
parts. The indicated sign patch and positive cosine patch suffice for
real bumps; a purely imaginary sample is detectable. Openness holds
e.g. in L¹ of the rate perturbation by bounded h. Initially the spatial
triple product in Gauss vanishes even with nonzero χ gradient. Giving
φ the same rate bump as σ instead kills the overlap and keeps zero
field exactly: the equal clocks obey the same scalar law at zero field.

### Why radiation outside the layer cannot explain the gain

Let `H=H(T)` as in AT201. Direct transverse integration gives
`‖mA‖₂ ≤ π(S+T)² ‖m‖₂ H/k`. For each free norm N, transport contributes
only an s boundary term to `(N²)′`; the remaining pairing is twice
the real inner product of dV with the mass-divided source. Hence

    N_U(t) ≤ N_U(0) + C t (1+T)² H,
    N_A(t) ≤ C ∫₀ᵗ N_U(r) dr.

Here `k‖U‖₂≤N_U/c`. Recover `∂t=d+c∂s` in L, so at T
`exp(λT)|L(0)| ≤ C[(1+T)+(1+T)⁴ H]`. This yields the claimed
subtraction `(1+T)⁻³` after using a common C. No positive measure band
is needed: a single sample controls a peak because the physical seed
has finite transverse support at each time. Constants need not survive
`k→0`. The work comes from the prepared clocks via the
[reciprocal sources](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction);
`∂t f(X)=−cm` at fixed x. A growing linear sample is not extra conserved
energy in the full system.

### Exterior lifespan and joining

Write `p=ζ X′`, `w=X∇⊥ζ` with ζ already scaled. The approximate
proper square is `1−2cp−Dp²−|w|²`, within 0.04 of unity for sufficiently
large R. Drift is `√(p²+|w|²)/(1−cp)`, uniformly below 1/4.
These are strict [chart margins](AMT-NULL-PUMP.md#3-all-principal-modes).
In the exceptional current the denominator is
`J=√((1+2cp)²+2|w|²)`. The divergence is exactly

    ∂s[−c(1+2cp)/J] − div⊥(w/J).

The first bracket differs from a constant quadratically in w; the
second term has two transverse derivatives counting those in w.
Every fixed spatial derivative preserves `O(R⁻²)` on volume `O(R²)`.
The rate-gradient compatibility equations have zero residual.

In the normalized first-order system write the error as e and the
approximation as v. The source beyond the defect is of the form
`[A(v)−A(v+e)]∂v`. Integrate the coefficient derivative along `v+θe`:
bounded derivatives of v through order `m+1` and Sobolev products
bound this source in H^m by `C‖e‖_Hm` on the small ball. In the
principal commutator the pure v part uses bounded derivatives, the
difference part costs at most `C‖e‖_Hm²`; the symmetrizer time derivative
uses bounded first derivatives by the exact equation. Thus the zero-data
error is at most `C(exp(CT)−1)/R` in H^m, `m≥4`. Choosing R after T
closes continuation; higher smoothness propagates on this interval.
No global-in-time cutoff estimate follows.

For the seeded planar problem let q be the full first-order difference,
including phase. The same energy argument gives `O_T(|δ|)` in H^(m+1).
Subtract the linearized solution times δ: coefficient differences times
`∂q` and Taylor remainders against the smooth background are `O_T(δ²)`
in H^m, as is any initial Legendre conversion remainder. Linear energy
and embedding therefore give AT201's peak error without requiring
differentiability of a flow map in its top norm.

Cut at transverse radius `S+T+1/2`: on an open collar both solutions
are the planar background by unit finite speed if `R>S+2T+1`.
This joins the phases as well as gradients and fields, retains every
possible nonzero linear witness, and adds no constraint source.
Compact X makes the initial work finite, scaling as R² from the
nontrivial disk interior and bounded taper density. For target gain g
choose T so the **bound** exceeds `2g‖FG‖∞`, then a strict event,
then sufficiently large R and sufficiently small nonzero |δ|. Continuity
there preserves `m≠0` and the error costs less than half the event
amplitude. This proves a ratio to the seed alone, not to total work,
nor a fixed detector signal, cold launch, saturation or survival.
