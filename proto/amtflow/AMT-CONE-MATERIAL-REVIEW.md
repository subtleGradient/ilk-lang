# Independent audit of moving first arrivals

## Freeze · AT269

Audit [AT269](AMT-CONE-MATERIAL.md) in the [flat current problem](AMT-CONE-HOLE.md)
only. Check label volume and localization including launch, the change
of Hessian and degeneracy, and the weighted proper-time contradiction
with all constants chosen before the exceptional set. Try to break
openness via multiple maximizers or gaps in support; recompute expansion
and projected vorticity without assuming geodesic motion. Separate chart
regularity from axis regularity. Analytic only; no physical admission.

## Verdict · passes under the stated local hypotheses

Reviewed source blob `4b0d5c42b39f`. The pressure constant is local to a
fixed regular box and cap family. The graph conclusion needs a C¹
material extension **in a neighborhood**, agreeing with loaded velocities
almost everywhere. It does not by itself give a C² material flow box.

### Moving contact set

On the [exposed set](AMT-CONE-TILTS.md#2-the-tilt-maximum-is-strongly-convex)
the two supports imply `|Δt|≤(1−b)|Δx|`. Split a displacement first
along one line and then across labels at fixed s in a product box.
The first part has spatial length at most its time increment in
absolute value. Thus `|Δx|≤|Δt|+2C|ΔY|`; the inverse chart supplies
the reverse Lipschitz bound locally. In particular no positive volume
is lost to repeated labels. There is no need for orthogonal slices.

The unpenalized gap decreases at rate between c and C along each
line. On loaded points in the penalized layer this gives both
`|ΔY|≤√r` and `0≤s−β≤r/c`, even when the first support point on
that line carries no one-dimensional mass. The closed-box minimum β
is measurable by compact projection. For nearby exposed labels the
reverse inclusion costs at most `(C′+1)c₀²r+C c₀r` in gap, below r
for small c₀. On compact interior pieces the collars can be chosen
uniformly. At launch only the coordinates need extend backwards:
the full scalar test gradient pairs with zero initial energy and
divergence-free initial momentum, and its inertial Hessian kills skew.

Integrating in centers gives an upper multiplicity `O(r^(3/2))`
and a lower one proportional to `r^(3/2)d_r`. The remaining right
integral tends to zero since the β graph is null by slicing and μ is
integrable. Fatou along a sequence gives liminf zero, sufficient for
essential limsup q one, not convergence of all means.

### Pressure and curvature

Here is a direct alternative to the kernel compactness step. Write
`ξ=dYᵀη=(τ,z)` and let V be the chart line's coordinate velocity.
Then `τ=−V·z`, and `|z|≥c₃|η|` by uniform invertibility. In signature
`(−+++)` the [flat contraction](AMT-CONE-HOLE.md#1-a-timelike-normal-controls-the-hessian-error)
gives

    S(ξ,ξ)/μ = (τ+w·z)² + (1−|w|²)(|z|²−τ²)/(1+q).

If `|v|≤1−b` and `|w−v|<b/2`, this is at least
`[1−(1−b/2)²](1−sup|V|²)c₃²|η|²/2`. Otherwise the mismatch
estimate pays for μ, retaining the factor `h²` for `df=h(−1,v)`.
Thus even a rotating chart works. The inertial second derivatives
of Y contract against bounded `S/μ` multiplied by small correction
slopes. Only the positive label Hessian can be large. The
[convex mollification argument](AMT-CONE-FIBERS.md#3-pass-from-smooth-tests-in-the-correct-direction)
therefore has a common integrable lower bound; exceptional label
sets lift to spacetime null sets. Fatou gives **at most zero** for
the limiting integral before any fiber comparison.

Fix margins and a positive cost bound K, then L and k using a
fixed upper bound on active height. With `N≥d e`, `μ≤C₁N+C₂p`,
choose `0<λ<j d c^(k−2)/(4 K C₂ J C^(k−1))`. Only now extract
a positive-volume failure set with common τ by countable thresholds.
Shrink R at a density point so the correction is small and
`H≤R²/(4c)<τ`. On active good lines the integrated lower bound,
omitting k, is

    (k−1)[j d c^(k−2)/2 − K C₂ J C^(k−1) λ]
        × ∫₀ᴴ (H−u)^(k−2) e du.

Indeed bound the Jacobian and f first, then use the
[two integrations](AMT-CONE-DUTY.md#2-integrate-the-curvature-term-twice)
on the polynomial weight alone. No derivative of the volume factor
or acceleration enters this comparison. Bad lines contribute strictly
where active and loaded by the curvature or mismatch bound. The
center has positive test height, so support forces positive total
contribution, regardless of the center line's own load. This proves
the impulse result. A positive essential lower bound δ for q would
give `I/D≤s/δ` including the zero convention, a contradiction.

### Why the graph has no local holes

The [shrinking layer estimate](AMT-CONE-ARRIVAL.md#1-expose-a-typical-contact-not-a-chosen-exceptional-point)
works at each new lower contact: strictify quadratically, use the
empty collar, and divide by positive layer mass. Continuity then
forces slope w even at a contact of zero fiber mass. One may maximize
over the entire original closed time interval on the smaller spatial
ball: the original support inequality and quadratic penalty isolate
the center, so small tilts keep all maxima in the extension neighborhood.
This ensures they realize the original earliest time.

For any two maximizers the tilted supports bound `|Δa|≤|Δx|`.
Consequently `Δl·Δx≥(B−sup‖G″‖−2L₀)|Δx|²`. This gives uniqueness
and Lipschitz dependence of position on tilt; the slope identity
gives injectivity. Invariance of domain applies to the **open tilt
ball**, not to a presumed open set of support points. The two Taylor
bounds on its image give `∇a=w(a,x)` with Lipschitz gradient, hence
C² by composition. This describes earliest support, not a filled
region of positive load.

### Intrinsic sign check

Use tangents `T_i=(a_i,e_i)` with spatial basis vectors e_i.
Their induced metric has inverse `δij+γ²a_i a_j`. Differentiating
`u=γ(1,∇a)` **along the graph** gives
`⟨∇_{T_i}u,T_j⟩=γ a_ij` since the derivative of γ multiplies a
normal. Its antisymmetric part vanishes. Its induced trace is
`γ Δa+γ³ Hess a[∇a,∇a]`, the full divergence because
`⟨∇_u u,u⟩=0`. This is γ³ times the
[lower-test curvature](AMT-CONE-TILTS.md#1-an-exposed-cap-cannot-have-positive-limiting-curvature)
for a itself, hence nonpositive. Acceleration need not vanish.
Neither conclusion constrains arbitrary observer rotation or establishes
existence of the hypothesized incursion.
