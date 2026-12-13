# Independent audit of angular confinement

## Freeze · AT144

Review [AT144](AMT-CONE-ANGULAR-SUPPORT.md), working-tree blob
`f9ecef92718a0d119066cc54b3df454900e8b7a5`. Recompute the plane
limits including grazing atoms, check signs and the half-space bound,
and test the passage to every trace, full angular dimension and the
slab pressure constant. Analytic only; no physical admission.

## Verdict · passes for the global AT142 class

### Plane limit and the sign of the angular allowance

Use the [AT143 ramp and cutoff](AMT-CONE-PLANES.md) with
`ℓ=(−σ,n)`, `u=ℓ·(t,x)` and `M=∫f`. In the [launch law](AMT-CONE-LAUNCH.md)
test with the gradient of `χ_L F(u)`. This kills the bulk skew and
allows solenoidal subtraction against the complete spatial gradient
at launch. The cutoff derivative there costs only a bounded multiple
of the escaping tail of `ρ₀+|j|`, since F grows at most linearly.
The remaining pairing tends to `∫F′(n·x)(σ dρ₀−n·dj)` with j from
`J⁰ⁱ`. No first spatial moment is needed.

In [AT142 scaled coordinates](AMT-CONE-NULL.md) put `U=ℓ·(s,y)`.
The difference `F(LU)/L−M U₊` is bounded by `∫|h|f(h)dh/L`.
For the mixed term replace `F′(LU)` by M times a continuous step
from zero to one on `[−δ,δ]`. For large L the error is supported
in the closed strip on the cutoff annulus A. By matrix positivity
its integral against `S_L(ℓ,dχ)` is bounded by a constant times

    [∫_A tr_E S_L]½ [∫_{A∩{|U|≤δ}} S_L(ℓ,ℓ)]½.

The first mass stays bounded. The second has limsup at most
`∫∫ 1_A(s,sω) 1_{|sa|≤δ} a² ds dν`, `a=n·ω−σ`.
On these rays in A, `s≥1/√2`, so this is `O(δ²)` even if a whole
circle of directions carries mass at `a=0`. Thus continuous testing
followed by δ decreasing to zero suffices. With `g(s)=χ(s,sω)`,
the two errors together contribute per ray

    M a₊ ∫₀^∞ (s g″+2g′) ds = M a₊ [s g′+g]₀^∞ = −M a₊.

Moving this to the launch side, using monotone convergence on the
positive main term and integrating F′ by layers gives the density
in [AT144 §1](AMT-CONE-ANGULAR-SUPPORT.md#1-the-angular-boundary-term).
It is locally bounded and nonnegative a.e.; right continuity gives
the open half-space inequality for every h. No plane trace is needed.

An independent sign check: write `b=n·dj−σ dρ₀`, `z=n·x`.
Since `∫b=∫a dν`, the same density can be written

    ∫ a₊ dν − b{z>h} = ∫ (−a)₊ dν + b{z≤h}.

This matches reversal of the plane up to the endpoint convention
at launch atoms. At `σ=1` the first angular term vanishes; at
`σ=−1` the second does.

### Which support is confined?

For positive mass choose `σ=h_C(n)`, the maximum ray projection.
The angular allowance is zero, as is the launch tail beyond `h_K(n)`.
On that open exterior the positive contraction therefore vanishes
a.e. In the [flat PP formula](AMT-CONE-TRACE.md) it equals

    (e+p)(n·u_sp−σu⁰)² + p(1−σ²).

For interior slopes p is positive wherever ρ is positive; at either
endpoint timelikeness makes the square strictly positive there.
Thus no uniform coercivity in the boost is needed. A point strictly
outside `conv(K)+t C` is strictly separated by some normal, hence
by a nearby normal from a countable dense set. The gap persists on
a small spacetime cylinder. Every smooth energy test supported in
its spatial base vanishes for a.e. time there, hence throughout by
weak continuity. This proves the every-trace bound, including for
negative support slopes. A missing cap bounds displacement from the
launch supporting plane, not instantaneous front velocity.

### Stationary slabs and angular dimension

For solenoidal launch set `j=0`, `σ=0`. Zero first moment gives
`H(n)=½∫|n·ω| dν`. The pushforward integrates exactly
`p+(e+p)(n·u_sp)²` over any slab to its width times H, with no
coarea factor. Dropping the square gives the pressure bound.

For nonzero conserved energy, p is positive on a set of positive
spacetime volume. Exhausting a finite future time interval by balls
therefore gives some ball of radius R with pressure integral `I>0`.
Each direction encloses that same ball in a slab of width `2R`
up to null boundaries. Consequently, simultaneously for all n,

    h_C(n) ≥ H(n)/E₀ ≥ I/(2R E₀).

Convex separation gives the stated centered ball and excludes all
lower-dimensional angular hulls without compact launch support.
This uses the solenoidal condition on the specified slice; it implies
neither isotropy nor existence of a global PP evolution.
