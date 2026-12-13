# Independent review of the cold flux loop (AT78)

## Analytic freeze

Audit [AT78](AMT-DIRECTION-LOOP.md) against [AT57](AMT-DIRECTION-EMISSION.md)
and [AT76](AMT-DIRECTION-EXTERIOR.md). Require a nondegenerate return
map and a controlled embedded spanning surface, real signed profiles
from finite separated gradient drives, and a single choice of scales
giving both exact cold material and spatial C¹ control of the coupled
field. Check Stokes on that surface, including units and orientation.
Reject reliance on arbitrary incident data, nonlinear superposition,
uniform late-time estimates or a regular potential at the axis.
Distinguish a smooth physical velocity from a chart and a spatial
orbit from persistence in time. Analytic only.

## Verdict · pass for a smooth physical single-pair velocity obstruction

Reviewed AT78 blob `b0ba0812` after freeze `0f340c7`. The obstruction
holds on **one ball containing the disk**. It need not hold on a thin
annulus around the line. Here is a direct construction that bypasses
the general polynomial span argument.

### Finite real launch check

Write `e_i` for coordinate vectors and `z=y₃`. For each `i=1,2` take

    Q_i = [(e_i−e₃)(y_i+z)² − (e_i+e₃)(y_i−z)²]/4
          + (3/2)e₃ y_i²
        = e_i y_i z + e₃(y_i²−z²/2).

Then `B=Q₁+Q₂+e₂ y₁−e₁ y₂−e₃`. Each square has polarization
orthogonal to its argument's gradient. Normalize the four diagonal
normals, absorbing a factor two into their coefficients. Group the
linear terms with the two axial normals `e₁,e₂` and the constant
with `e₁`. This gives six transverse polynomials, so **at most 18
launches** suffice with the three-offset construction.

For the seed, [AT57 §2](AMT-DIRECTION-EMISSION.md#2-a-transverse-source-with-a-nonzero-spacetime-moment)
uses `∂xy[(x+y)²(x−y)]=2(x−y)`; hence the signed moment survives
cutoff for small nonzero β and nonzero coupling. At fixed source
time the spatial derivative under the tilted integral becomes
`−n ∂u` after discarding a total derivative. The two minus signs
cancel and `−n×(n×v)=Π_n v`, giving the stated positive projected
second derivative. Its compact primitive before differentiation
has integral `Π_n M/(4π)≠0` for `n⊥M`. The profile cannot vanish.

In an oriented transverse basis let `A` have columns
`(W,W′,W″)` at three offsets. Failure to find invertible A would
give a fixed complex linear relation for every offset; Fourier
transformation would confine the continuous transform of W to the
finite real zero set of a nonzero polynomial. Thus for target
`p₀+p₁ q+p₂ q²`, `q=n·y`, use weights

    A⁻¹ (p₀, −p₁/δ, 2p₂/δ²)ᵀ.

Each nonzero weight w means rotate about n by `arg w` and multiply
the real force by `|w|^(1/4)`. Proper rotations preserve the axial
transformation rule. This rotates the whole leading profile, with
no claim of a phase symmetry of the nonlinear solution. The third
derivative bound gives errors `O(δ³)` before weighting for both
value and y derivative (the latter has one explicit δ). The finite
weighted error is `O(δ)`.

### Compatibility of scales

Fix δ first, then slightly rotate whole copies to distinct normals.
Continuity is needed only at these finite weights. For minimum chord
distance d between normals and maximum absolute offset s₀, center
separation is at least `Ld−2s₀`. Take L beyond the drive duration
with `Ld>2R+2s₀` and `(1−V)L>R+s₀+2δ`, using common enclosing R.
The compact **first variations** then never overlap; the quartic
source depends only on those variations. Overlap of emitted waves
or higher material orders does not invalidate this sum.

In the retarded kernel the distance gradient is `n+O(1/L)` and
`∇ₓ(L/distance)=O(1/L)` uniformly over the fixed supports. Taylor
expansion of the source and its time derivative therefore bounds
the normalized C¹ error by `C/L` with C fixed after rotations.
Enlarge L for this error before choosing ε. On `[0,L]` the
[AT57 residual estimate](AMT-DIRECTION-EMISSION.md#4-what-holds-for-the-coupled-solution)
can be taken in spatial H⁴ with one extra approximate derivative.
Sobolev embedding and rescaling give normalized C¹ error at most
`L max(1,δ) C_L |ε|`. No bound uniform in L is necessary. The
same smallness choice keeps the prescribed actual gauge coefficients
in the [AT76 material cone](AMT-DIRECTION-EXTERIOR.md#1-an-exact-slower-domain-for-material-variables):
the vacuum-subtracted first material variation vanishes at rest
and the strict speed gap at V persists. Thus the disk is in an
exact rest region, not merely one with zero linear response.

### Return, flux and Stokes

The divergence is `z+z−2z=0`. Using angle as time, the transverse
variation obeys `Δρ″=2Δρ`, so the return derivative has determinant
one but trace `2 cosh(2π√2)>2`. In particular the fixed point is
nondegenerate despite strong expansion. A small enough section
stays inside the tube for one turn by finite-interval continuity.
For the perturbed orbit `(1+a(θ),h(θ))` extend to polar disk
coordinates by `(r+χ(r)a(θ),θ,χ(r)h(θ))` with χ zero near zero
and one near one. Positive radial derivative ensures an embedding;
the orientation is upward with increasing θ on the boundary.
The flux starts at `2π(1/4−1/2)=−π/2`, so C¹ closeness gives
physical flux below `−π δ² ε⁴/(4L)` after the area and field
rescalings. This is a spatial return at one bath time.

For [the rotational part](AMT-ENTROPY-VELOCITY.md) alone, a regular
`λ dβ` is orthogonal to its curl. Even if only that identity and
`curl r=γ b` survive for a C¹ velocity on the ball, the line integral
of r is zero by tangency, while Stokes gives γ times the signed
flux. Either sign of constant `γ≠0` contradicts zero. A singular
chart retaining the two identities cannot help; a defect piercing
the disk or adding a gradient to r that breaks orthogonality changes
the premises. This excludes neither general vector potentials nor
multiple pairs and makes no claim of a persistent material object.
