# Independent check: can the hidden offset change the load?

## Analytic freeze · `7441925`

Audit [the nonaxial rate test](AMT-NONAXIAL-RATE.md) in its leading
inertial bath, with fixed α, no other loads and the velocity definition
of D. Require exact identities on an open slice, not agreement at a
point. Check both signs of induction, the first unequal Taylor
coefficient, spatial chart integrability and the extra gradient
restriction separately. Test smooth compact solenoidal Cauchy data
realizing the germs in their common η cone; distinguish constraints on
the slice, in the cone and everywhere. Try to defeat axis recovery with
translated axes, vanishing slip and annular offsets. Control against
whole-slice inversion. Exact algebra only, no tolerance or campaigns.
Under [relativistic admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md) this checks a mathematical
implication, not a material evolution or a loaded signal cone.

## Verdict · passes at the stated local scope

### Direct vector check

Suppress zero z components. Set `P=(y,x)`, `Q=(−x,y)`, `W=(−y,x)`,
`v=xy`, `S=x²+y²`. Differentiating the proposed streams gives

    r± = ±P + (v+t)Q + t²W,     e = Q + 2tW.

All three basis fields are solenoidal and `Q·grad v=0`. Their planar
curls are respectively `0,0,2`, and `curl(vQ)=S ẑ`. Consequently
`b=(S+2t²)ẑ`, `curl e=4t ẑ=b_t` and `−curl b=2W=e_t`.
Both r and e are perpendicular to b. The term `t⁴/6` in the stream
has no vector effect.

Since `P·Q=0`, `|P|²=|Q|²=S`, both initial H values are `S(1+v²)`
and both rates are `2vS`. The common slip adds `S` and `4Q·W=8v`
to these to give `α³D` and `α³D_t`. But `P·W=x²−y²`, so

    α³(D₊−D₋) = 4t²(x²−y²).

At `(2,1,0)` the common scaled value and rate are **30 and 36**;
the difference of scaled second derivatives is **24**. The identities
are spatial identities, so taking more spatial derivatives of the
initial entries and rates cannot reveal the sign. The offset `2P`
is twice `grad v`, harmonic and stationary, invisible to curl but
not to the acceleration.

### Chart check

Near that event `|r±|²=25` at the center. Shrink the patch so both
stay nonzero. The planar field normal to each r is `grad ψ`; its
transverse flow label β has nonzero gradient parallel to r. Extend
the label constantly in z. Smooth dependence on t gives the required
spatial lifts on a common spacetime neighborhood.

Conversely any such lift has `β_z=0` since l cannot vanish there.
Orthogonal gradients would give `Δβ=0` by solenoidality. A planar
harmonic conjugate then has nonzero gradient normal to r and hence is
locally `f(ψ)`. Harmonicity forces `Δψ/|grad ψ|²=−f″/f′`. At t zero
the left side is `1/(1+v²)`; varying v at fixed `ψ=±u+v²/2` changes
it since `v=2` at the center and `∂(u,v)/∂(x,y)=S`. Thus **neither**
sign admits the stronger chart, even after relabeling.

### Compact realization with a stronger initial control

Let A be a smooth planar compact cutoff equal to one around the
projected ball. Write `J grad` for the planar rotated gradient. Take
smooth compact z cutoffs χ and η₀, both one around the ball's z
interval, with χ identically one on a neighborhood of `supp η₀`.
Use the following data for each free vector wave:

    R± = J grad[A(±u+v²/2)],    E = J grad(Av),
    r±(0) = χ R±,               e(0) = η₀ E.

Both divergences vanish globally. Initially
`b±=χ(curl R±)+χ′ ẑ×R±`; the first term is vertical. Hence `r±·b±=0`
everywhere, and **also** `e·b±=0` everywhere because `η₀χ′=0`.
This gives local spatial charts wherever initial r is nonzero by
Frobenius, without asserting regular charts at zeros. The compact
waves preserve divergence and obey the curl pair. By finite speed
they reproduce the respective polynomials throughout the shrinking
ball, chosen small enough for both charts. The lifts and slip–wedge
condition there are exact for a nonzero time interval.

The distinction from global persistence is testable. In the inner
z taper where `χ=1`, `η₀′≠0` and `A=1` locally,
`∂t(r±·b±)|₀=η₀′(±P+vQ)·(ẑ×Q)=∓η₀′S`. Thus even initial
integrability everywhere off zeros does not preserve it outside the
test cone. In the outer taper with `e=0` locally and `A=1` locally,
`e_t=2χW+χ″R±`, so `∂t(e·b±)|₀=2χχ′ W·(ẑ×R±)`, generically
nonzero. This construction settles compact **local** realizability
only. Equal b on the entire decaying slice would force the offset
to vanish by the harmonic Liouville theorem. Neither a common
zero-r release nor a globally constrained compact history follows.

### Withheld straight axis

For [AT10](AMT-ORTHOGONAL-RADIATION.md), choose either common initial
field `e` or `−curl b` that is nonzero somewhere. On a smaller open
set it is nonzero off axis. Its directions span exactly the normal
plane: an open ball contains an arc at fixed positive radius and
axial coordinate. Two nonparallel directions therefore fix the axis
direction up to sign. In that plane their perpendiculars through the
projected sample points meet at a unique center. Translating along
the axis changes no line. If both fields vanish throughout the ball,
the wave for e has zero Cauchy data there and r is stationary in the
cone, so axis ambiguity is harmless.

One can bypass [AT11's scalar wave](AMT-SCALE-RATE.md) after identifying
the line. The difference h is azimuthal and curl free; off axis
`∂z hθ=0` and `∂ρ(ρhθ)=0`, so `hθ=C/ρ` on the connected punctured
ball (the ball minus the axis). Smoothness kills C if the axis meets
the ball. Otherwise nonzero C would force the mean r and common e
to vanish everywhere initially by equality of H and its rate: both
are azimuthal and orthogonal to h. Then b, the curl of the mean,
also vanishes, contradicting the chosen nonzero field. The stationary
case permits opposite annular offsets but no load split. This proves
uniqueness for compatible exact germs, not conditioning or a rule
for arbitrary planar polarization. All statements transport bath,
slice, axes and derivatives together under joint boosts.
