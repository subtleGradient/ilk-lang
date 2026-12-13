# AT128 independent review · can the surplus be a gradient speed?

## Freeze

Audit [AT128](AMT-OPTICAL-RESIDUAL-CARRIER.md), working blob
`232bfd7ec8ea68001577f84208c06eddb0ac0b8e` over `c0451b8`.
Exact analytic checks only:

1. Reconstruct both release costs from [AT126](AMT-OPTICAL-RESIDUAL-SPLIT.md).
   Reject a sign argument that loses the threshold or fails on the core circle.
2. Test the global extremum against exterior topology, time gauge and
   arbitrary angular dependence.
3. Test shrinking, switching and singular chart limits using only smooth
   physical one-forms. Independently check the surviving branches by periods.
4. Identify which budget, domain and regularity assumptions carry the
   contradiction. Check a curl-preserving change outside the chart class.

This is a mathematical falsifier under [relativistic admission](../../.tasks/task-shatter-relativity.md).
No evolution run or physical admission.

## Verdict · pass within the stated class

### Release and threshold

On the tube `ρ≥R−δ>0`. The derivative of `u−2au³` is `1−6au²`,
exactly the initial strict margin `M−12aY`. Scaling the bump down
therefore gives a smooth positive small branch, flat at the outer
boundary and extendible by zero near the axis. The azimuthal field
is divergence free. Initially `Z=Y=u²/2`, so `π_t=−H_φ=u²/2`,
`φ_t=0` and `φ_tt=A u²/(2κ)`. The canonical rate is `A u e_θ`,
whose dual is `w dθ` since `|dθ|=1/ρ`. Thus the residual coefficient is

    E = φ_tt/2 − a A²u² = A u² [(1/(4κ)−a) + 2a²u²].

At `κ=1/(4a)` this is `2a²A u⁴`, positive even at `s=0` where
the wedge rate vanishes. Positivity needs no uniform lower bound.

### Chart limit

By [AT127 polarization](AMT-OPTICAL-RESIDUAL-RING.md#1-preserve-the-polarization),
write the canonical form as `t f dθ` for `t>0`. The profile f is the
time average of `ρ ∂t r_θ`, hence tends to w in spatial C² locally.
For any competing smooth form p, equality in the [velocity budget](AMT-CHANNELS.md#L77)
forces `p(0)=0`. Matching the wedge gives `dp=t df∧dθ` (spatial d).
Consequently `v=lim p/t` satisfies `dv=d(w dθ)` on filled space.

Use `T_f=−f_z ∂ρ+f_ρ ∂z` along the common lines. For `G_f=ρ²|∇f|²`,

    T_w G_w = −16 ρ z s (w′)³.

This stays nonzero at each fixed regular point with `z≠0` for
sufficiently small t, by C² convergence. In a flow box the chart
functions λ,β depend only on f,θ because both annihilate the line
direction under differentiation. Their Jacobian is t. Orthogonality
reads `λ_f β_f G_f + λ_θ β_θ=0`. Differentiating along the line
kills the coefficients, forcing both products to vanish. This works
on arbitrarily small open charts. The nonzero determinant leaves
`p=λ dβ` parallel to either df or dθ, allowing p itself to vanish.

In particular `|(p/t)∧df| |(p/t)∧dθ|=0`. Passing this product to
the limit needs neither bounded chart derivatives nor a fixed branch.
Continuity fills the equatorial plane on `0<s<δ²`. Only on this
regular tube do we resolve `v=j dw+l dθ`, with `jl=0`.

### Independent period check

Hold meridional angle and θ fixed when differentiating in w.
Where `l≠0`, j vanishes locally, so `dv=dw∧dθ` gives `∂w l=1`.
Inside the zero set the derivative is zero; continuity on the
closure of these two open sets gives `∂w l≤1` everywhere on the
regular tube. The rate budget gives v zero wherever `u=0` because
`φ_tt=0` there. Thus `l=v(∂θ)→0` as `w↓0`, and integration from
positive levels followed by this limit gives `l≤w`.

The difference `v−w dθ` is globally closed and smooth, including
the axis since w vanishes nearby. Its integral around each azimuthal
circle is zero on filled space. Thus l has angular mean w and never
exceeds w: it equals w pointwise. This excludes even angularly
localized branch changes. Then `j=0` and continuity fixes v on
the core circle too. No chart on that circle was required.

### Global extremum and scope

The exact cold far exterior at each early time forces the spatially
uniform background cost to vanish. The single longitudinal velocity
starts at zero and its smooth rate is closed, hence `∇k` on all of
three-space, independently of any time-dependent potential offset.
Dividing the equality by `t²` now requires `|∇k|²=E`. The exterior
of the solid torus is connected (the central hole opens to infinity),
so k has one exterior constant, also its boundary value. After
subtraction, a nonzero k attains a positive maximum or negative
minimum strictly inside the compact closure. Either forces a zero
gradient where E is positive. Identically zero k also fails.

This excludes smooth continuation from this release, not a local
fit or an isolated later slice. The period step uses filled space;
the extremum step uses one scalar and one exterior value. For a
control, `w dθ+w dw=w d(θ+w)` preserves the curl but increases
the squared rate by `w²|dw|²` on the regular tube. Its displayed
gradients have dot product `|dw|²`, so it evades orthogonality,
without establishing equality. Other lifts without that restriction,
additional carriers and nonsmooth rates are undecided. The argument
uses the bath rest slice transported with the apparatus under joint
boosts. It tests the split law with prescribed slip, not spontaneous
production from cold data or a general exclusion of PP.
