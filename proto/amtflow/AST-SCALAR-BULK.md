# Can compression itself source the missing scalar?

## Freeze SB1 · analytic discriminator

After the [exterior match](AST-SCALAR-TAIL.md), change one hypothesis:
allow explicit dependence on a **new** real canonical scalar φ in the
compressible energy. This is OURS, not an identification with PP h.
Keep the η light cone, SC-1 cold bulk at φ zero, both masses, uniform
neutral rest, no prescribed charge. Test a modulus depending on φ
against exact energy and torque exchange, causal propagation, both
signs of mechanical drive and an outgoing signal. Distinguish a cold
bulk calculation from a complete shear and thermal model.

Predict a transient monopole from squared compression, no static
source for that witness after density readjustment. For general smooth
local `e(s,φ)` test the coupled rest spectrum, static susceptibility,
the `1/r` asymptote and constrained dilation. Keep possible instability
separate from a proof of dynamical growth. No physical campaign.

## Result · the source turns on, but it does not stay on

The new field can be driven from exactly zero by mechanical loading
without prescribing a charge. In this example the same local law that
produces a pulse removes its static source. This is a **conditional
source and feedback test**, not an admitted theory of the medium.

### 1. A reciprocal source with a causal intact neighbourhood

Use `c=1`, η signature `−+++`, unit reference density and the
[SC-1 normalization](SC1-RELAX.md). The material labels conserve
`∂μ(s u^μ)=0` with proper density s. Add the following terms to the
action density, taking φ dimensionless:

    −(Z/2) ∂μφ ∂^μφ − φ(s−1)²/2,      Z>0.

Z has units of normalized pressure times length squared. Setting the
modulus slope to one fixes field normalization, not Z. This costs
an independent scalar wave with two Cauchy data, a coupling scale and
a preferred value of φ in the constitutive law. No mass term or
independent scalar driving is inserted. The cold bulk now has

    e = m s+s²/2+φ(s−1)²/2,       m=1/2 or 1,
    p = s e_s−e = s²/2+φ(s²−1)/2,
    e_s = m+1+(1+φ)(s−1),         e_φ = (s−1)²/2.

For `T_m=(e+p)uu+pη` and
`T_φ=Z(∂^μφ ∂^νφ−η^μν (∂φ)²/2)`, the equations are

    Z □φ = e_φ,       ∂μ T_m^{μν} = −e_φ ∂^νφ + f^ν,
    ∂μ T_φ^{μν} = e_φ ∂^νφ,       u·f=0.

Here f is external mechanical forcing during preparation only. These
signs also follow by contracting with u and using label conservation.
The field gains lab energy at `−e_φ ∂tφ`; the material loses exactly
that amount. Both stresses are symmetric, so orbital angular momentum
has only the applied torque. With `Δ=η+uu`, the cold material equation
is `e_s a=−Δ∂e_s+f/s`: the feedback includes the gradient of the
changed modulus, not just a plotted scalar overlay.

The cold principal speeds in local material rest are

    a_bulk²=s(1+φ)/[m−φ+s(1+φ)],       a_scalar²=1.

Indeed with the field gradient as a first-order variable its occurrence
in the force is algebraic, and the wave source contains no derivatives
of the fluid variables. The principal blocks are relativistic Euler
and a wave equation with propagated gradient constraints. For `s>0`,
`−1<φ<m`, both enthalpy and compressibility are positive and sound
is strictly sublight. The ordinary smooth Euler symmetrizer (positive
pressure weight `1/[(e+p)a_bulk²]` and spatial velocity weight `e+p`
in rest) and wave energy give local finite propagation. A joint boost
transforms both cones; no extra speed factor is applied. The static
grand energy density above the uniform bath is `(1+φ)(s−1)²/2`
plus scalar gradient energy. Nothing here proves the domain invariant.

**Shear scope.** Add the same term to [R1](SC1-RELAX.md) with its
original shear, memory and retained heat. The work from φ cancels
before the memory balance; the added term has no memory derivative.
At relaxed unit density and zero heat the longitudinal frozen speed
squared becomes `(1+φ+4α/3)/(m+1)` and the transverse one remains
`α/(m+1)`. Thus the cold bulk interval is already too broad for a
shearing material: at this state require `φ≤m−4α/3` for the longitudinal
front. No general loaded shear or connection admission follows.

### 2. A signed discriminator from rest

Set `φ=∂tφ=0`, `s=1`, velocity zero, uniform relaxed state. For
a smooth one-sided mechanical onset let `a₀=f_sp(0)/(m+1)` in the
initial lab frame. From `∂t(sΓ)+div(sΓv)=0`, `s_t=0` and

    s_tt = −div a₀−|a₀|².

The second term is required by the Lorentz factor. Therefore at each
point of a sufficiently smooth solution

    ∂t⁶φ(0) = −3(div a₀+|a₀|²)²/Z,

with all lower field jets zero: the source begins with
`t⁴(div a₀+|a₀|²)²/8`. Equivalently the coefficient of `t⁶` is
`−(div a₀+|a₀|²)²/(240Z)`. This is an onset identity, not a finite
time extrapolation. At a force zero with nonzero divergence, reversing
the drive reverses `s_tt` but leaves this field jet unchanged. Away
from a zero, reversal need not give equal magnitudes. Uniform rest
without drive stays neutral. This calculation also applies at the
relaxed R1 start because no initial stress gradient alters `a₀`.

For no incoming radiation, the exact retarded solution is

    φ(t,x)=−∫ e_φ(t−|x−y|,y)/(4πZ |x−y|) d³y.

For a compact spacetime source the outgoing `1/r` coefficient at
retarded time U in direction n is
`−∫e_φ(U+n·y,y)d³y/(4πZ)`. Any nonzero smooth such source gives a
nonzero angle-averaged pulse: its time integral is strictly negative.
The field energy flux at infinity is Z times the square of the
retarded-time derivative of this coefficient per solid angle. This
conditional pulse test does not assume a real compression history
ends in compact time. A nonnegative source is not a conserved charge.

### 3. Let the density readjust

At unforced static material rest, `∇p+e_φ∇φ=s∇e_s=0`. On a connected
positive-density domain approaching the uniform bath, `e_s=m+1`.
Thus `(1+φ)(s−1)=0`; throughout the regular branch `s=1`. The field
is harmonic and vanishes for a regular full-space solution tending to
zero at infinity. The conclusion still holds for relaxed field-free
mechanical strain with pressureless additive `sχ` heat: it contributes
neither spatial stress at rest nor a φ source. Here “relaxed” requires
the actual shear stress to vanish. A boundary, imposed force or
nonrelaxing stress would change the comparison.

### 4. What a more general local energy must change

Take an arbitrary smooth cold `e(s,φ)` with `e_φ(1,0)=0`,
`μ=e_s(1,0)>0`, `A=e_ss>0`, `B=e_sφ`, `C=e_φφ` at rest.
Linearizing label continuity, reciprocal momentum and the field gives
the exact rest dispersion determinant (`k` is wave number):

    (A k²−μω²)[Z(k²−ω²)+C] − B² k² = 0.

For `C−B²/A<0` its value at zero frequency is negative at sufficiently
small nonzero k, forcing a negative squared frequency. Causal front
speeds alone would miss this instability. For static material at rest
solve `e_s=μ` on one regular branch `s=s(φ)` and put

    W(φ)=e(s(φ),φ)−μs(φ)−[e(1,0)−μ].

Then `Z Δφ=W′`, `W″(0)=C−B²/A`. Positive curvature gives a screened
linear tail. A pure radial `φ=b/r+o(1/r)` with nonzero b and
`r²φ′→−b` requires **more** than zero curvature. Integrating
`Z(r²φ′)′=r²W′` shows that a first nonzero Taylor term of order
one, two or three in W′ gives a divergent flux change, logarithmic
even at order three. Thus through quartic order W must be flat.
Also `s−1=−Bφ/A+o(φ)`: finite squared density excess for this tail
requires B zero and hence C zero. These are necessary conditions
under the stated asymptotics, not existence criteria.

Finally let `G=∫Z|∇φ|²/2`, `V=∫W`, both absolutely finite. For a
regular static profile in three dimensions the spatial dilation
`φ(x/λ),s(x/λ)` has grand energy `λG+λ³V`. The stationary identity
`G+3V=0` follows also by multiplying the reduced equation by
`x·∇φ` with a large radial cutoff; the error is bounded by the
tail integrals of gradient energy and `|W|`. Nonnegative W excludes
all nonconstant profiles. Otherwise the formal scale curvature is
`6V=−2G<0`. Dilation alone may change label number and its scalar
tangent need not be square integrable. It is not by itself a physical
growing mode. This test says nothing about circulating material or
oscillatory bound states. Analytic results after freeze `c3bd9cd`.
