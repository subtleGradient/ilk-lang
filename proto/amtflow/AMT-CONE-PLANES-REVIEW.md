# Independent audit of the moving null planes

## Freeze · AT143

Audit [AT143](AMT-CONE-PLANES.md), working-tree blob
`74e85a4f15c0c1fdd48b027e57c548304b48240e`. Reconstruct the launch
slots and signs, check both cutoff limits without a first moment or
angular diffuseness, and test the passage from plane integrals to
every energy trace. Identify where the physical interpretation stops.
Analytic only.

## Verdict · passes under the stated global hypotheses

### Launch and the meaning of a plane

Insert `ψ=∂Φ`, `Φ=χ_L F(n·x−t)` in the [launch law](AMT-CONE-LAUNCH.md).
The Hessian kills the skew in the bulk. On the boundary the minus
sign multiplies `∂t F=−F′` and `∇F=n F′`, giving `ρ₀−n·j`, with
`j` from `J⁰ⁱ`, not `Jⁱ⁰` or their average. Subtract the solenoidal
part against the **whole compact gradient**; neither product-rule
piece has to kill it separately. On the launch annulus `|F|≤C(1+2L)`,
so the derivative of the cutoff costs at most a constant times the
tail of `ρ₀+|j|`. The other pairing converges by bounded convergence.

Since `F′(a)=∫_{h<a} f(h) dh`, Fubini gives the open tail with no
surface normalization factor: the observable is a pushforward in
`dh`. A positive smooth majorant of each compact interval gives local
finiteness once the cutoff limit below is taken. The open tail of a
finite signed measure is right continuous, so a negative value would
persist on an interval. Its left limit includes any launch atom on
the plane. Neither convention assigns a pointwise bulk flux there.

### Cutoff and a beam exactly parallel to the plane

The [dilation](AMT-CONE-NULL.md) absorbs one inverse power of L.
For the twice-differentiated cutoff the remaining scalar satisfies

    |F(LU)/L − U₊ ∫f| ≤ L⁻¹ ∫ |h| f(h) dh.

This costs a moment of the **test** only. The limiting multiplier
vanishes on `U=s(n·ω−1)≤0`. For the cross term one can avoid any
discontinuous test: take a continuous ramp `bδ` zero below `−2δ`,
one above `−δ`, between zero and one. For fixed δ and large L,
`|F′(LU)|≤‖f‖₁ bδ(U)`. Matrix Cauchy–Schwarz bounds the absolute
cross integral by twice `‖f‖₁` times

    (∫ a bδ² S_L(ℓ,ℓ))¹ᐟ² (∫ S_L(dχ,dχ))¹ᐟ²,

where a is a nonnegative compact bump equal to one on `supp dχ`.
The [PP symmetric form](AMT-CONE-TRACE.md) is positive semidefinite
by congruence to `diag(e,p,p,p)`. Both factors now admit continuous
compact tests. After L tends to infinity the first squared factor
has ray weight `a bδ² (1−n·ω)²`. As δ decreases to zero it vanishes
by domination: at positive s only the parallel ray survives the ramp
and its weight is exactly zero; the vertex has zero ray time measure.
This covers atoms and concentration approaching the ray. Monotone
convergence of the main term needs no prior total flux bound.

### From spacetime to support

Outside each supporting plane the zero pushforward forces zero
contraction almost everywhere. In the loaded PP phase `e+p>0` and
`u⁰>|u_sp|`, so this forces zero energy there without a uniform boost
bound. A null beam could evade that implication for one direction;
the limiting ray tensor is not the finite-time constitutive law.
Countably many dense normals suffice by strict separation from
`conv(K)+closed_ball(t)`, whose support function is `h_K+t`.
Any compact test strictly outside at one time stays outside for a
time interval by its positive clearance. Its pairing vanishes almost
everywhere there, hence throughout by [weak continuity](AMT-CONE-SHELL.md).

This bounds excess energy for a global solution, not the skew field
or the response to a local change of data. It fills convex gaps in
the **bound** only. With the additional local boost and compression
bounds of [AT3](AMT-EMPTY-BALL.md), the open cold exterior instead
rules out a nonzero load on the connected future. No existence or
hyperbolic evolution follows.
