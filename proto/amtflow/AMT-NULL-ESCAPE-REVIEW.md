# AT184 independent audit: escaping work

## Analytic freeze

Target: [AT184](AMT-NULL-ESCAPE.md), draft blob
`83017a8c8320f820f793b38d5188e3ef6f98ea47`, dependencies at `7a4272c`.
Test the changed three-clock law on the launch bath slices, with the
bath and experiment transformed together. Exact estimates only; no
solver or [physical admission](../../.tasks/task-shatter-relativity.md).

Reject the inference if any of these checks fails:

1. Recover the signed quadratic Maxwell forcing, outgoing polarization
   and energy normalization. Check reversed drive ordering and equal rates.
2. Bound both tails and the finite-time error separately, uniformly on
   bounded fixed-radius profile sets. Require the claimed cubic-log
   amplitude remainder without interchanging small and late limits.
3. Rule out loss of the detector signal to a zero-measure direction,
   constraint modes, acoustic leakage or a surviving work correction.
4. Test both density claims, including low frequencies, arbitrary
   positive launch radius and the order of amplitude quantifiers.

## Verdict after `a4b8c34` · pass for the stated small-data comparison

The frozen text matches `27bd043`. Taking the global estimates of
[AT183](AMT-NULL-PUMP-DECAY.md) as input, all four checks pass.
The conclusion concerns energy on late bath slices. The signed
nonlinear signal below is a patch average, not a pointwise limit.

### Signed source and detector

With [AT181's orientation](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction),
moving the φ time index past the spatial free index costs one minus.
The other time slots need a first-order spatial φ gradient, which
vanishes. Thus `J_sp,2=−K`, `K=∇u_f×∇u_h`, and `−κJ_sp,2=+κK`.
There is no factorial in this coefficient. Since K is a curl, the
retarded solution of `□V=K` (`□=∂t²−Δ`) gives
`(D₂,b₂)=κ(V_t,curl V)` with zero divergence. Outgoing differentiation
gives `r(D₂,b₂)→(a,−n×a)`, `a=κ A_τ/(4π)` in the notation of
[AT182](AMT-NULL-RADIATION.md). Integrating the spatial divergence
on the tilted plane gives `n·a=0`. Hence the outward flux coefficient
`−n·[a×(−n×a)]` and the energy coefficient are both `|a|²`.

For `h=f_x`, integrate `u_z u_xx−u_x u_xz` in x to get
`−∂z ∫u_x² dx`. Substitution `z=t−τ` therefore gives **plus**
`A_y=B′` along +z. B vanishes on a left half-line and is positive
somewhere by the launch expansion; `B″≤0` everywhere is impossible.
At a positive second derivative, `a_y` has sign κ. For bounded τ
both retarded integrals sample `|y|≤(L+c|τ|)/(1−c)`; K extended by
zero is locally C¹ since it starts quadratically. Thus convergence
is uniform and the strict sign persists on a finite positive-measure
patch P. Swapping rates negates K; reversing δ alone does not.
Equal rates keep χ and σ identical with F zero by uniqueness.

### Late-time comparison

Write `d=|δ|`. Fixed support controls the initial weighted derivatives
by H²⁰. The smooth rate chart costs `O(d²)` beyond the linear data.
AT183 at zero and at t, with the free isometry between, then gives
`‖U−δU₁‖₂=O(d²)` uniformly. In each quadratic electric product put
this difference in L² and the other factor in L∞, costing
`O(d³/(1+t))`. The [constitutive expansion](AMT-NULL-DECAY.md)
has no quadratic Maxwell derivative term; the remaining terms cost
`C‖U‖∞²‖U‖H¹`. Duhamel works on the full Maxwell space, including
the stationary longitudinal slot, so this comparison does not drop
the nonlinear charge.

Independently, on the late free acoustic shell `|r−ct|≤L`, decompose
each gradient into radial and angular parts. The radial pair cancels.
The angular part is `O(t⁻²)` in L∞: divide a rotated free displacement
by r and use the sphere formula (bounded cap area, `1/t` prefactor).
The other gradient is bounded in L² by free energy. This even gives
`‖K‖₂=O(t⁻²)` for large t, uniformly by fixed support and Sobolev;
bounded times cost a constant. In particular the weaker tail used
in AT184 suffices. Pulling both solutions back at T gives the bound

    ‖M_∞−δ²M₂,∞‖₂ ≤ C[d³ log(2+T) + d²(1+T)^(-3/8)
                                    + d²(1+T)^(-1/2)].

At `T=d⁻³` the two tail powers are `25/8` and `7/2`, both above
three. Squaring the resulting expansion costs `O(d⁵ log(2/d))`
in energy, including the squared error. No uniform Taylor expansion
at infinite time is needed.

On P the map `M(T)↦(T−τ)M(T,(T−τ)n)` has operator norm at most
one into `L²(dτ dω)` for large T by the volume Jacobian. Applied
to M₂ its limiting squared norm is `2∫_P |a|²>0`. For the exact
field the limsup distance to `δ²(a,−n×a)` there is at most
`C d³ log(2/d)` by scattering. Pairing the electric y slot with
any fixed nonnegative nonzero smooth test inside P preserves the
leading sign for sufficiently small d. Replacing D by E costs
vanishing L² error by constitutive decay. This also rules out
cancellation of the patch norm by later work.

### Work and the two density arguments

The common current is `Σj_i−κK_shift`, so subtracting it adds
`κK_shift⁰=−κX b·∇Y` with exterior constants removed. Its L¹ norm
is `O(d³(1+t)^(-1/3))` by the L⁶, L³, L² product; the tangent
remainder costs `O(d³/(1+t))`. These absolute bounds survive moving
spatial cuts. Quadratic densities converge in L¹ to those of the
free waves by Cauchy–Schwarz. Only the Maxwell term carries the
factor `½(|D|²+|b|²)` in the original field variables; the clock
norms use the rest Hessian. Separate field conservation during
pumping is unnecessary.

* **Constrained energy data.** AT183 removes longitudinal D in the
  limit. On a Fourier annulus use `−iξ·ĝ/|ξ|²` for a curl-free
  gradient g and `iξ×ŵ/|ξ|²` for either transverse field w. These
  potentials are H¹; compact smooth approximation followed by
  gradient or curl respects constraints. Approximate temporal clock
  entries directly. Removing the annular restriction costs arbitrarily
  little L² mass; no L² mode lives at ξ zero. Compact approximants
  have compact initial time derivatives by the free equations, so
  Huygens separates all three speed-c shells from the unit shell
  across `r=νT`, `c<ν<1`. Unitarity bounds the restriction error
  uniformly in T. The exterior work therefore tends to `½‖M_∞‖₂²`.
* **Drive pairs.** The shell estimate above scales by
  `‖f‖H²⁰ ‖h‖H²⁰`, giving continuous bilinear scattering. In any
  positive-radius ball choose a smooth interior bump p with `p_x≠0`
  somewhere. Along `(f,h)+s(p,p_x)` pair the scattering coefficient
  with `M₂,∞(p,p_x)`; the real polynomial has strictly positive
  quadratic coefficient. At most two s can annihilate the vector.
  This proves open density in the relative H²⁰ topology on smooth
  supported pairs. Near each nonzero coefficient continuity supplies
  a positive lower bound and a local uniform amplitude threshold.
  Density at a single prescribed nonlinear amplitude does not follow.
