# Independent check of stationary harmonic rotation

## Freeze · AT84

Review [AT84](AMT-ROTATION-HARMONIC.md), Git blob
`ebca71837aff8dc3d01e701ddbb5f7c2f10dad42`, against the
[AT65 action](AMT-ROTATION-RECOIL.md), [label projection](AMT-DIRECTION-LOCAL.md#1-state-and-off-constraint-system)
and [rest equations](AMT-ROTATION-MASS.md). Check the DC reaction,
complex null vectors, zero curl, critical values, nodes and arbitrary
level topology. Exact analysis only.

**Pass.** In the stated cold inertial bath, a smooth transverse single
frequency with stationary regular positive g and `g→1` on all of
three-space must vanish. A constant axis reaction really is allowed.
The proof rules out localization even with that freedom.

## Label variation and a control with nonzero reaction

At rest write `P=∂x labels`, `F=P⁻¹`. Linearizing the exact identities
`u·∂ labels=0` and unit normalization gives `δu⁰=0` and
`δuⁱ=−Fⁱ_A δΨ^A_0`. There is no spatial label derivative of the
field action here, even for spatially varying F. The implicit g
variation drops out by stationarity. With `w=0`, the axis variation
of the field action per conversion factor is
`(1/g−g)b·(δu×E)`. Thus its temporal label derivative is `−Fᵀ Q`
in matrix notation, `Q=(1/g−g) E×b`. Closed stationary labels give
`∂t F=0`; multiplying the negative divergence by Pᵀ gives `∂t Q`.
The cold mechanical residual vanishes and the field adds no parameter
term. This is an exact rest-frame variation, not a slow-motion law.

Set `C=curl Z`. Direct multiplication gives

    E×b = ½ Re[iω Z×conj(C)] + ½ Re[iω Z×C exp(2iωt)].

Only the second term must vanish where `g<1`. As a control take
`Z=R(x̂+i ŷ) exp(iqz)` with constant small R and real `q≠0`.
Then `C=qZ`, `ω²=g²(1+q²)`, `g=1−2aR²(1+q²)` satisfy the field
equations and radial identity, and `E×b=ωqR² ẑ`. This unlocalized
wave would be lost by setting Q itself to zero.

## Two checks on polarization

Gauss and current conservation give `div(Z/g)=div(gZ)=0`.
Adding and subtracting after normalizing the coefficients of `div Z`
gives solenoidality and `Z·∇g=0`. Since `d_t=−ω²r/g`,
`d_t=−curl(gb)−gr` gives the stated positive `ω²/g` sign.
On `g<1, Z≠0`, the vanishing complex cross product gives `C=λZ`
by component ratios even for null Z. Put `s=gλ`. Then

    g ∇s×Z = (ω²−g²−s²)Z.

The bilinear dot with Z kills the left side. Independently, the
second harmonic of `|d|²+|r|²+|b|²` must vanish, giving
`(1−ω²/g²+λ²) Z·Z=0`, exactly the same scalar test. Neither
calculation permits replacing `Z·Z` by a Hermitian norm.

On any non-null neighbourhood `s²=ω²−g²` and `∇s×Z=0`.
Thus `g∇g=−s∇s` is a complex multiple of Z, necessarily zero by
tangency and non-nullity. This includes `s=0` without division.
Consequently throughout the open regular region the quadratures
`A,B` are orthogonal and of equal length, possibly both zero.

## Compact level and curvature

Nontriviality gives `g<1` somewhere by the positive radial sum;
the limit at infinity then gives a nonempty open regular region
below one. Z cannot vanish throughout it, since C would vanish
there too. A submersion patch with Z nonzero covers an interval;
Sard removes critical values of the **whole** map from that interval
up to a null set. For a remaining value c, outside a large ball
`g>(1+c)/2`. The closed component through the patch is therefore a
compact boundaryless surface oriented by `ν=∇g/|∇g|`.

Pull back the ambient metric duals of A,B to forms α,β. Their
exterior derivatives vanish wherever Z is nonzero because both
curls are tangent. There `β=±*α` with locally constant sign, so
both codifferentials vanish too. All four identities also hold
inside the common zero set and extend by smoothness to its boundary.
In conformal coordinates `α=f dx+h dy` gives `h_x=f_y`,
`f_x=−h_y`, hence `f−ih` is holomorphic. Connectedness and the
chosen nonzero point exclude any open zero patch by continuation;
zeros are isolated. No frame across them is needed.

For an independent component check write `A=R e₁, B=R e₂`,
`N=e₁×e₂`, `λ=k+iℓ`. This frame exists in an **ambient** open
regular patch at each nonzero point. For `V_i=R e_i`,

    curl V_i · (N×e_j) / R
      = δij ∂_N log R + ⟨∇_N e_i,e_j⟩ + ⟨e_i,∇_{e_j}N⟩.

The two columns on the left are projections onto `e₂,−e₁`,
giving rows `(-ℓ,−k)` and `(k,−ℓ)`. The middle term is skew
and the last symmetric by surface integrability. Hence the normal
derivative on tangents is scalar. Switching to ν changes at most
its sign, so the smooth trace-free part vanishes on a dense set
and everywhere. In particular a torus could support the harmonic
forms but cannot satisfy this curvature condition.

Commuting derivatives in `dν=κ dX` forces both tangential derivatives
of κ to vanish. The image lies in a plane or sphere and is open
there by equal dimension, closed by compactness. Only the whole
sphere remains. On it α is exact, and integration by parts against
its potential gives `∫|α|²=0`, contradicting the selected point.

The argument uses decay of g, not a deduction from finite energy.
Moving matter, longitudinal modes, time-dependent g and frequency
mixing remain outside this exclusion. No physical admission follows.
