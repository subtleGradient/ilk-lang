# Can quadratic production without a pressure potential pay the work?

## Freeze AT170

Relax the pressure-gradient hypothesis in
[AT169](AMT-REACTION-COMPRESSION.md) to arbitrary quadratic
scalar rates on collinear outgoing profiles. Assume positive
cold scalar work. Use a spatial antiderivative only for
preparing a diagnostic jet. Keep the return to zero outside
the wave, derive the reciprocal constant-state identity,
and determine the sign of the resulting nonlocal work.
Test resonant rows separately. Analytic only.

## Result · the return work strengthens the sign obstruction

For the class below a nonconservative quadratic scalar
source cannot supply the missing sign. Its extra contribution
to the weight-three identity is a **nonnegative square**.
Keeping the scalar return outside the wave is essential.

### 1. Coefficients and two launch identities

Keep [AT169](AMT-REACTION-COMPRESSION.md) except that
the longitudinal quadratic source on `(u,u_x)=(s h,p h)`
is now any column

    f(s,p)=b s²+d s p+c p².

Use `G=I−Λ≥0`. Take scalar quadratic work with strictly
positive undifferentiated matrix M, allowing arbitrary
finite derivative terms. Its integrated variation is
`K(∂x)z` for a formally self-adjoint matrix polynomial
with `K(0)=M`. Conservation under linear scalar translation
requires K to commute with Λ: the symmetric part of
`K Λ ∂x` vanishes, hence the polynomial commutator
times ∂x is zero. In particular M respects the splitting
into equal-speed blocks. Assume the cone is at most
baseline on arbitrary signed small scalar jets as well
as the loaded bound on the prepared profiles below.

The first-order principal test of [AT169 §2](AMT-REACTION-COMPRESSION.md#2-check-the-resonant-row-first)
on pure outgoing jets forces `d_i s+2c_i p=0` in every
resonant row (`G_ii=0`). Apply the same test on pure
scalar jets z and `z_x`: the outgoing-to-outgoing block
of the principal correction vanishes. Consequently the
outgoing h component of the quadratic reverse coupling
on these collinear data has the form

    s (lᵀ z + mᵀ z_x).

Terms in `p z` or `p z_x` would have contributed to
that principal block. There are no other quadratic
terms in this component by rotation through π.

For the second identity test the cubic work derivative
on outgoing profiles and a scalar plateau z constant
over their support and tapered off outside. Take the
coefficient linear in this plateau and quadratic in the
outgoing amplitude. The cubic work itself contributes
nothing: subtract common right translation as in AT169,
leaving only `G z_x` at linear order, which is zero on
the wave. Quadratic work paired with quadratic rates gives

    ∫ [(μs−νs_xx)s lᵀz + zᵀ M f(s,p)] dx = 0.

All scalar derivatives vanish on the plateau and
`∫s p=0`. Vary the plateau vector and dilate the profile
to separate the two remaining weights:

    M b=−μ l,        M c=−ν l.

Thus in a resonant block c zero implies l and b zero.
There is no leading scalar production there. This argument
requires free small signed plateau data; a constrained
or one-sided scalar reservoir is a different law.

### 2. A preparation with a return outside the wave

Restrict scalar calculations now to the strictly slower
blocks. For any compact profile s choose a smooth Z with

    Z_x=−G⁻¹ f(s,p)

throughout an interval containing the wave and a collar.
It may have different constant values on the two sides.
Taper those constants to zero in disjoint exterior regions,
and set the resonant entries identically zero. This
antiderivative specifies initial data only. Launch
`u=δ s h`, `v=0`, `z=δ² Z`. For each fixed profile take
δ to zero before varying its length.

Write the outgoing h component of the cubic rate at zero
scalar data as `j s³+A₀ s²p+B₀ s p²+C p³`. After subtracting
common translation, the effective cubic component on the
wave is

    P(s,p)+s lᵀ Z,
    P=j s³+A₀ s²p+B₀ s p²+C p³−s mᵀ G⁻¹ f.

Let A be the `s²p` coefficient of P. The speed bound
requires `A≥1/a`, `3C≥1/a`. To see the mixing explicitly,
at each point hold s and Z fixed and vary the initial
gradient in the direction

    w=(h,0,−δ G⁻¹ f_p)

with zeros in resonant rows. The translated rate on
jets `U=(δs h,0,δ² Z)`, `U_x=(δp h,0,−δ² G⁻¹f)`
has no order-two term for **all** p. Differentiating
it in p and dividing by δ gives `(I−P_char)w`, where
`P_char=−F_(U_x)`. Its outgoing h component is
`δ² ∂p P+O(δ³)` and the entire vector is `O(δ²)`.
The [AT169 symmetrizer argument](AMT-REACTION-COMPRESSION.md#3-work-and-characteristics-on-the-same-prepared-jet)
therefore bounds `∂p P` below by `(s²+p²)/a`. Holding
Z fixed in this local principal derivative is necessary;
the preparation is not a constraint on perturbations.

### 3. The exterior term and its sign

Inside the wave the translated scalar rate vanishes to
second order. Outside, the transverse data vanish, so
at quartic amplitude the exterior work derivative is

    ∫outside (K Z)ᵀ G Z_x dx = ∫wave Zᵀ M f dx.

Indeed the undifferentiated term integrates to its
endpoint quadratic form on each taper. Equivalently its
whole-line integral vanishes and its inside value has
the opposite sign. All positive-derivative terms integrate
to zero on each taper: the derivatives of Z vanish at the
ends and the bilinear operator is skew after one transport
derivative, since K is self-adjoint and commutes with G.
Explicitly for derivative order i positive the integral
pairs `∂x^(i−1) Z_x` with `Z_x` through a matrix of
transpose parity `(-1)^i`, giving zero by parts.

The wave and exterior together consequently require

    0=∫ [(μs−νs_xx)(P+s lᵀZ)+Zᵀ M f] dx.

There is no cubic-work variation left on the exterior at
this amplitude because only order-two scalar data occur
there. Integrate `−ν s_xx s lᵀZ` by parts. The terms
with Z times `s²,p²` cancel by §1. The remaining terms
besides the P pairing are

    ∫ [ν s p lᵀ Z_x + s p dᵀ M Z] dx
      = ∫ [−ν s p lᵀ G⁻¹ f + ½ s² dᵀ M G⁻¹ f] dx.

The second term has at most two spatial derivatives in
total. In the first, the weight-three coefficient is
`−ν lᵀ G⁻¹ c = ν² lᵀ G⁻¹ M⁻¹ l ≥ 0`. Thus dilating
as in [AT167](AMT-REACTION-GRADIENT-SPEED.md#2-isolate-one-term-in-the-work-derivative)
and choosing a profile with nonzero `∫s p³` gives

    μ C + ν A + ν² lᵀ G⁻¹ M⁻¹ l = 0.

This contradicts the speed bounds, including when l
vanishes. The calculation concerns freely preparable
gapless transports with a positive scalar work matrix,
not relaxation, independent massive clocks, entropy
inequalities or a singular transition. All signs refer
to the same launch bath and its jointly boosted apparatus.
Analytic deduction after `85bad39`.
