# Which standing polarizations retain an orthogonal spatial chart?

## Freeze AT120

Generalize [AT119](AMT-WEDGE-STANDING.md) to a real horizontal
Laplacian eigenfunction on a flat periodic two-torus, with
arbitrary positive vertical frequency. Test the necessary
spatial rank identity by varying height, taking its vertical
limit and isolating extreme Fourier pairs. Treat orthogonal
wave vectors and equal amplitudes separately. Require an
explicit sufficiency control for surviving directions. Analytic only.

## Result · precisely one horizontal direction survives locally

In this separated standing family the orthogonal spatial wedge
exists on a nonempty regular open set at a nonzero magnetic
time **if and only if** the horizontal spectrum lies on one
line. Any two distinct unoriented directions rule out every
such open set, including equal amplitudes and right angles.
This is a classification of a free-wave family, not of all
polarizations of the continuum.

### 1. Family and a spatial identity

Let `−Δ_X φ=κ² φ` on a flat two-torus for nonzero real
φ and `κ>0`; let `m>0` be the vertical wave number and
use a compatible period. Write `s=sin(mz)`, `J` for the
horizontal quarter-turn and

    U=(s J∇φ,0),     B_*=(−s′ ∇φ,−κ² s φ)=curl U.

As in [AT119](AMT-WEDGE-STANDING.md), `E=h′ U, B=h B_*`
solve the matched free equations with
`h″+(κ²+m²)h=0, h(0)=0`, nonzero initial rate. Slip is
perpendicular to vorticity and `r=h U` is an ordinary
primitive. Fix a time with h nonzero.

If a local orthogonal pair exists on an open set with B
nonzero, the [intrinsic determinant](AMT-WEDGE-STANDING.md#1-intrinsic-derivative-test)
vanishes there. It then vanishes at **every** regular point.
Indeed replace orthogonal projection onto the normal plane
by `P=|B|² I−B⊗B`. The three symmetric matrices `P H_j P`
must be linearly dependent, so all their order-three minors
in symmetric component coordinates vanish. These are real
analytic functions globally, even at zeros, since φ has a
finite Fourier series. Apply the identity theorem. We can
therefore test at any convenient height and horizontal point.

### 2. The vertical limit via horizontal flow

Near `s=1` with φ nonzero use

    τ=log s,     V=∇φ/(κ² φ),      A=∇V.

Magnetic lines obey `dX/dz=τ′ V`. A is symmetric. If
`X=Φ_τ(y)` for the horizontal flow of V from the height
of maximum sine, y is a pair of independent line labels.
They need not themselves be normalized Clebsch potentials.
Let `L=∂_y Φ_τ`. Differentiating the inverse flow gives
`∂X y=L⁻¹` and `∂z y=−τ′ V(y)` since the flow transports
its generator. Along the line the Gram matrix of the two
label gradients is therefore

    G=L⁻¹ L⁻ᵀ + m²(exp(−2τ)−1) V(y) V(y)ᵀ.

For `τ<0` near zero on either flank, τ is a valid line
parameter. The intrinsic determinant implies dependence of
`G,G′,G″` by the first-integral derivative formulas; here
primes denote τ derivatives along fixed y. Pass to τ zero
by smoothness, not by dividing by the zero height derivative
there. Since `L′=A(Φ_τ)L`, at zero

    G=I,    G′=−2A−2m² VVᵀ,
    G″+2G′=4 A²−2(V·∇)A−4A.

In particular the traceless parts of the last two rows
must be proportional, including the possibility of a zero
row. This identity is rational in φ and its derivatives,
so clearing powers of φ gives a trigonometric polynomial
identity. We can evaluate it at complex X with φ nonzero.
All transposes and products in this continuation are bilinear.

### 3. Two extreme Fourier directions violate the identity

Suppose the real spectrum has at least two unoriented
directions. Choose a real vector v ordering all frequencies
strictly by `v·p`, avoiding zero projections. The two
largest p,q both have positive projections by antipodal
symmetry, so are not parallel. Set `d=q−p`. At `X=−i R v`
as R tends to positive infinity, factor out the leading
term of φ. The relative second term is

    χ=(φ_q/φ_p) exp(i d·X) → 0.

All later relative terms are `o(|χ|)` also under any fixed
number of X derivatives. Thus φ is eventually nonzero and
the rational formulas give

    V=i(p+d χ)/κ²+o(|χ|),
    A=−d dᵀ χ/κ²+o(|χ|),
    (V·∇)A=(p·d) d dᵀ χ/κ⁴+o(|χ|).

Consequently the first derivative row has leading matrix
`2m² p pᵀ/κ⁴` and the combined second row has leading matrix

    (4/κ²−2 p·d/κ⁴) d dᵀ χ.

The coefficient cannot vanish since `p·d=p·q−κ²<0`.
In a basis aligned with p, d has nonzero components both
along p and across it. Thus the traceless part of `d dᵀ`
has nonzero off-diagonal entry while that of `p pᵀ` is
diagonal and nonzero. Their determinant has a nonzero
term linear in χ, a contradiction. This argument does not
use the amplitude ratio being small on real space. In
particular for `p⊥q` it is **d**, not q, whose two
components are tested. Equal nonzero amplitudes give the
same contradiction.

### 4. Surviving control

For one line choose orthonormal horizontal coordinates
ξ along it and η along its quarter-turn. Then
`r=h s φ′(ξ) dη` as a one-form. Take
`λ=h s φ′(ξ), β=η` locally. Their spatial gradients are
orthogonal, `curl r=B`, and the radius conversion works
where B is nonzero. η may carry a period; only a local
chart is claimed. This control also explains why the
obstruction does not exclude all standing waves.

The conclusion is about the original rest slice and leading
linear light dynamics, carried together under boosts. It
does not demonstrate that the stronger gradient condition
is demanded by the source or that a failure of the radius
formula invalidates the spatial velocity budget itself.
Analytic deduction after `eada7b5`.
