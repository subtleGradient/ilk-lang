# Independent review of AT108: when must slip vanish?

## Analytic freeze

Review [AT108](AMT-WEDGE-POWER.md) against [AT104](AMT-WEDGE-TRANSPORT.md).
Require uniqueness only on the stated rank patch. Try to break advection
at zero sets, and the integral proof at sign changes, boundaries and
infinity. Check the acceleration sign, periodic caps and joint boosts
separately from changing the observer. Reconstruct both controls, including
which fields are global and whether another pair could work. Reject any
step needing an unstated evolution law. Exact identities and analytic
counterexamples only; no physical admission or simulation.

## Verdict · passes with the stated global hypotheses

Reviewed AT108 blob `ebf9c33`. Read “time-periodic cell” as a genuine
identification of the fields and geometry, or require matching weighted
flux on its two time faces. Periodicity of the two scalars alone does
not justify dropping those faces. The slice result needs no periodicity.

### Local identification and zeros

Use signature `−+++`, unit future u and spatial metric `h=g+u♭⊗u♭`.
In a rest tetrad `i_B K` vanishes on spatial vectors by antisymmetry
of the spatial cross product and on u by `−E·B=0`. In AT104 flow
coordinates both K and the pair area therefore have only transverse
components, independent of the flow coordinate by closure. Their
difference has transverse flux w with `θ_a wᵃ=0` along the whole flow
box. Differentiating twice along the flow gives three homogeneous rows;
full rank forces w zero. This identifies forms, not unique potentials.
At deficient rank this argument gives no guarantee of uniqueness.

For a common pair, contraction with u gives `E=λ̇ Dβ−β̇ Dλ`.
On the open set `Dβ≠0`, the two orthogonalities give
`d(λ²)/dτ=0` along each material segment. Continuity fixes the sign
when the constant is positive; zero fixes λ identically. Thus `λ̇=0`
there even at λ zero. Elsewhere the `λ̇ Dβ` term drops out directly.
Hence `E=f Dλ`, `f=−β̇`, including `Dλ=0`. This last step presumes
the common form even on any open rank-loss region where it was not
derived. For example `λ=x+t, β=t` in a fixed bath has `Dβ=0`,
`E=−dx` and `λ̇=1`: direction survives, advection does not.

### The unsigned flux

On a normal slice identify covectors with vectors by its metric. Write
`X=grad λ`. From `div(fX)=0` the weak derivative
`d|f|=sgn(f) df` gives `div Y=0` for `Y=|f|X`, with no surface term
on `f=0`. At a wall `Y·n=sgn(f) E·n`; zero **pointwise** normal
flux suffices, zero net flux does not. For a nonnegative cutoff χ
equal to one on a growing compact set, integration by parts gives

    ∫ χ |f| |X|²/(1+λ²) = −∫ arctan(λ) Y(χ)
                         ≤ (π/2) ∫ |E| |grad χ|.

Take χ constant one on a compact slice. Otherwise the stipulated
vanishing error forces the integral on each fixed compact subset to
vanish, without first assuming integrability of the left side. Smoothness
then gives `E=0` everywhere. In three Euclidean dimensions the annulus
estimate from Cauchy–Schwarz costs `O(R^½) ‖E‖₂,annulus`; finite energy
alone does not supply that estimate's decay. In a fixed frame
`K=dt∧E+H` gives `∂t H=d_space E` by closure, so H is stationary
if the slice result applies throughout an interval.

### Divergence and observers

Differentiating `u·E=0` gives
`h^{ab}∇_a E_b=div₄ E−a·E`, `a=∇_u u`. The left side is intrinsic
divergence on a normal slice. Check in flat accelerated coordinates
`ds²=−ρ² dη²+dρ²+dy²+dz²`, `ρ>0`: for `u=ρ⁻¹∂η`, `E=∂ρ`,
slice divergence is zero but four-divergence is `1/ρ=a·E`.

For twisting u use `X=h⁻¹ dλ` (spatial projection with raised index).
Then `X(λ)=|X|²` in the rest metric. With `div₄ E=0` the same chain
rule gives `div₄(arctan(λ)Y)=|f||X|²/(1+λ²)`. The cap integrals of
`arctan(λ)Y` must cancel with the cutoff included; use a cutoff matching
across the identification and require vanishing lateral error. This
argument needs no rest hypersurface.

A joint Lorentz boost transports h, u, K, the scalars, integration
domain, normals and identifications. Contractions and fluxes agree at
matched events for any boost direction. A new lab simultaneity cut is
not the transported slice. For example in the box below, keep the
pair `x,y−t` fixed but replace u by `γ(∂t+v∂x)`. The projected gradient
product becomes `g⁻¹(dx,dy−dt)+γv(−γ)=−γ²v`; even orthogonality
can fail under observer replacement.

### What the controls exclude

* On the torus `dx∧(dy+dt)` gives `E=−dx`, `B=∂z`. A period in x
  shifts `x dy` by that period times `dy`; neither this R nor the
  real λ descends. The field is global and solenoidal, but this is
  only a local rotation construction.
* In the box `dx∧dy+dt∧dx` gives `E=dx`, `B=∂z`, `R=x dy`.
  The pair `x,y` misses E, whereas `x,y−t` gives the very same spatial
  data **and** the full K. Thus the printed identities fail to fix
  temporal rates, not to admit a lift. The constant slip crosses the
  x faces, so even the lifted example evades the wall hypothesis.
