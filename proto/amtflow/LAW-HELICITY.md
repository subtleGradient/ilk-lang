# Does independent two-form helicity localize anything?

**No.** In both proposed laws there are smooth, finite-energy, source-free
solutions with nonzero magnetic **and** electric helicity, individually
constant, whose energy escapes every bounded ball even if its center moves
arbitrarily. At fixed helicities the energy infimum on this family is zero.
Moreover the usual optical duality charge is **not conserved in either
full coupled law**. Compact, Gauss-neutral seeds with both helicities
initially zero already witness the defect. These are different results:
even exact conservation on a special sector would not bind a particle.

## 1. Which field, and which charge?

The [preprint at upstream 02617fb](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1851)
uses divergence and Bianchi equations in weak vacuum. Its
[Mott helicity claim](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2263)
and [Lean theorem 119](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L5877)
do not derive an integrated duality current: the latter assumes the angular
factor and rewrites it. [AMT-TOPOLOGY §4](AMT-TOPOLOGY.md#4-static-homotopy-dynamical-conservation-and-pair-creation)
already distinguishes the free optical sum from the identically zero
single-pair helicity. [AMT-SCALE](AMT-SCALE.md) treats loop constraints
and the absence of universal frozen flux. Here we drop the lift, as in
[G1](LAW-GRADIENT.md) and [LAW-FINITE](LAW-FINITE.md), and test the
**dynamical** charge left open by [AMT-SPIN-FLUX](AMT-SPIN-FLUX.md).
The independent field is our proposal; its examples need not lift to PP.

Use `−+++`, `c=1`, oriented lab slices of Minkowski space. Write
`F₀ᵢ=Eᵢ`, `Fᵢⱼ=εᵢⱼₖ Bₖ`, `Dᵢ=H^{i0}`, `H^{ij}=εᵢⱼₖ Hₖ` with
`H^{μν}=−2∂ℒ/∂F_μν`. Thus `D=ℒ_E`, `H=−ℒ_B` at fixed material data.
In this note D is displacement, not G1's cold increment. Exactly
`dF=0, ∂μH^{μν}=0` give

    div B = div D = 0,       B_t = curl E,       D_t = −curl H.

In general **E is not solenoidal**. Using `curl⁻¹E` instead of a
displacement potential silently changes the electric observable. Let
`κ` be the constant far-rest coefficient (`g=α/2` for G1, `α` for
LAW-FINITE), `Y=D/κ`, `V=H/κ`. On full space choose

    curl A=B,   A_t=E+∇φ,       curl C=Y,   C_t=−V+∇ψ.

For `h_m=A·B`, `h_e=C·Y`, use `div(A×E)=E·curl A−A·curl E`:

    ∂t h_m + div(A×E−φB)    =  2 E·B,
    ∂t h_e + div(−C×V−ψY)   = −2 D·H/κ².

The optical charge here is `𝓗=∫(h_m+h_e)/2`; multiplying by κ gives
the kinetic normalization. The outward flux **subtracts** from the
enclosed charge derivative; on a moving boundary replace each current
by `j−v_boundary h`. Neither density nor subvolume flux is gauge
independent. A gauge gradient changes the integral by a surface term.
Assume smooth decay making the integrals finite, gauge surface terms zero
at infinity and spatial flux vanish on each finite slab; otherwise retain
the surface terms. For example, compact smooth constrained data or the
explicit potentials below suffice on the slices used. Finite energy alone
does not guarantee infrared integrability of inverse curl (its multiplier
has size `1/|k|`). Spatial rest at infinity at fixed time does not exclude
incoming radiation from the infinite past.

## 2. A test of the full laws, not just their far fields

For an infinitesimal constant rotation `δB=Y, δY=−B`, compatibility
requires `δE=−V, δV=E` for the usual duality. Equivalently the partial
Legendre energy `D·E−ℒ` at fixed material has directional derivative
`H·Y−κE·B`. The same defect, divided by `−κ`, is the optical source

    Δ = G − D·H/κ²,      G = E·B,       f = (B²−E²)/2.

Both dot products in Δ are pseudoscalars of the respective antisymmetric
tensors under proper boosts. Evaluate them in material axes even for
moving material; impose the Gauss constraints in **lab** axes. No gradients
of the constitutive coefficients were dropped: the curls act on the
whole excitations. A local replacement of κ by a variable coefficient
would in general spoil both `div Y=0` and its curl evolution.

* **G1.** With cold increment `W=(s−1)²/2+αs²Φ`, in material axes
  `D=εE, H=νB`, `ε=g+2W/α, ν=g+2rW/α`. Hence
  `Δ=(1−εν/g²)G`. For `W>0`, `0≤r≤1`, the coefficient is strictly
  negative, even for the invariant comparison `r=1`. Uniform undeformed
  rest is different: [G1-FOCUS](LAW-G1-FOCUS.md) proves the entire
  Maxwell restriction, so the sum is conserved there. Separate helicities
  can exchange. A constant loaded *prescribed* medium could use
  `κ²=εν`; this does not match the resting exterior.
* **[Invariant polynomial](LAW-NONLINEAR.md).** Put `K=αs²`,
  `p=c_FF, l=c_FG, q=c_GG`, `a=K−pf−lG`, `b=lf+qG`. Then
  `D=aE+bB`, `H=aB−bE`, and

      D·H = (a²−b²)G + 2ab f.

  Even at `s=1` the leading defect for `l=0` is
  `2(p−q)fG/α` at fourth field order. Both edge and interior have
  `p>q≥0` for either mass. Even `p=q>0` would leave sixth-order
  terms: at `f=0`, `Δ=q²G³/α²`. The control `p=l=q=0` still has
  `Δ=(1−s⁴)G`. Uniform material rest is not generically preserved:
  the label equation there requires spatially constant `−K′(1)f`,
  hence `f=0` for decaying fields. This condition alone does not set G
  to zero. On that restriction the `l=0` optical source is precisely
  `q²G³/α²`, subject still to the field equations.

**Actual neutral initial data.** A nonzero local polynomial alone would
not rule out a spatial cancellation. Take `B` a smooth nonnegative
azimuthal amplitude times `e_ϕ`, compactly supported away from the axis,
independent of azimuth, and `E=B/2`. Set initial material velocity zero,
memory relaxed, density constant on a neighborhood of the support.
Then D too is purely azimuthal and divergence free, even for the nonlinear
law. Both constrained fields have poloidal potentials (integrate the
azimuthal amplitude in cylindrical radius for a z component, taking zero
at large radius). Thus both initial helicities vanish, as does their
mixed pairing. There is no Gauss charge, field momentum or imposed
boundary flux. `G>0` and `D·H>0` on the nonzero bump for small amplitude:
the separate integrals immediately change with opposite signs.

For loaded G1 and **all** finite choices take `s>1` arbitrarily close
to one and then the bump sufficiently weak. The negative quadratic
optical defect dominates everywhere on the bump. Alternatively at `s=1`
the finite edge and interior have strictly positive defect for sufficiently
weak nonzero bump (`f,G>0`). Thus the **integrated** optical derivative
is nonzero. Reversing E reverses these signs for the tested `l=0` laws.
No constant nonzero linear combination of the two helicities works
universally: the weak undeformed limit first forces equal weights.
This does not classify modified currents with extra material terms.

There is no uncompensated label reservoir: take `ψ_material(x)=s^(1/3)x`
on a ball containing the bump and smoothly taper its displacement to zero
outside a larger ball. For sufficiently small dilation this is an
orientation-preserving diffeomorphism, and `∫(det ∇ψ_material−1)=0`
by change of variables. The relaxed metric can follow the shape on the
initial slice. These are compatible Cauchy data near rest, not a claim
that the material remains fixed. The rates hold for any smooth local
development. If local existence is at issue, one can instead use analytic
decaying data: take `ψ_material=x(1+δ exp(−|x|²))`, relaxed shape and
`B=ε exp(−M|x|²)(−y,x,0)` with the same E. For small fixed `δ>0`
the quadratic coefficient is negative near the origin, bounded elsewhere;
rescaling `x→x/√M` in the integral gives strict negative sign for large
M, then small ε. Axisymmetry still gives both constraints and zero initial
helicities. The analytic equations in temporal gauge solve for the
highest time derivatives near rest (invertible material and electric
kinetic blocks, first-order memory/heat where present); local analytic
existence applies with a common short time from uniform analytic bounds
on translated balls. Gauss propagates. This is no long-time stability
or cone certificate.

**Zero field is stronger than neutral.** With zero initial field, no
incoming field or source and unique smooth evolution, both laws stay
field free: excitation is homogeneous at zero and the field reversal
symmetry leaves mechanical driving unchanged, as in
[G1-REST](LAW-G1-REST.md). The bump is a seed, not creation from rest.
In a sector conserving the sum, zero total cannot become a lone nonzero
total without compensating charge or flux. Field reversal itself does
**not** reverse helicity; spatial reflection does.

## 3. Exact common counterexample: helicity in outgoing radiation

Use the standard Bateman Hopfion pair, with signs fixed here by direct
substitution. Put `R=|x|`, with Cartesian coordinates `(x,y,z)`, and

    N = R²−t²+1+2it,     a = (R²−t²−1+2iz)/N,     b = 2(x−iy)/N,
    P = (a db−b da)/2,    A+iC = P_spatial,        φ+iψ = P₀,
    Z = ∇a×∇b = B+iE,    S = 1+x²+y²+(t−z)².

There is no real pole: `|N|²=[1+(R−t)²][1+(R+t)²]`. Differentiation
gives `dP=da∧db` and

    a_t ∇b−b_t ∇a = −i Z,    Z·Z = 0,    Z·conj Z = 32 S²/|N|⁶.

Thus `curl(A+iC)=Z`, `∂t(A+iC)−∇P₀=E−iB`, including **both** Gauss
and evolution equations with `Y=E, V=B`. Nullity gives `f=G=0`.
Set identity labels, material at rest, relaxed memory and zero heat.
G1 has `W=0` with vanishing first variations; LAW-FINITE has zero
interaction label derivative `−K′f` and both polynomial corrections
to the excitation vanish identically. Thus the material equations,
memory and heat rates also hold. Excess stress is Maxwell's with energy
`κ|Z|²/2` and flux `−κE×B`. This works for both masses and every frozen
choice. Small scaling can keep amplitudes arbitrarily weak; solving
these equations does not certify all their perturbations.

At `t=0`, direct contraction gives

    h_m = h_e = 4/(1+R²)³,       energy density = 16κ/(1+R²)⁴.

The radial integrals of `(1+R²)⁻³` and `(1+R²)⁻⁴` over space are
`π²/4` and `π²/8` respectively (substitute `R=tan θ`). Hence each
helicity and the optical charge are `π²`, energy `2κπ²`. On bounded
time intervals the potentials are `O(R⁻²)` and fields `O(R⁻⁴)`.
Both helicity sources vanish and the full-space fluxes vanish in the
spatial limit, so these three charges stay fixed.

**Escape, including moving centers.** For `t≥0`, `S≤1+(R+t)²`, so

    |Z|² ≤ 32 / { [1+(R−t)²]³ [1+(R+t)²] } ≤ 32/(1+t²).

No ball of fixed radius retains a positive energy fraction. In fact
`|P_spatial|≤const · [1+(R+t)²]/|N|²` by the quotient cancellation
in P, so even the absolute helicity in any such ball tends to zero
in this gauge. The radial energy per unit R is bounded by
`64πκ/[1+(R−t)²]³`; all but an arbitrarily small fraction travels in
a sufficiently wide shell about `R=t`. The profile is localized on each
slice but not a bound object.

For either current above and fixed radius L, the **net outward** flux
from `0` to `+∞` is exactly `∫_{R<L}4/(1+R²)³ dx`, tending to `+π²`
as `L→∞`. The past half has the opposite sign; the entire solution
has an incoming branch. The future Cauchy problem needs only the given
seed. The outward energy integral similarly tends to `2κπ²`. Reflection
reverses both helicity fluxes while leaving outward energy positive.
These are signed integrals, not pointwise positivity or a gauge-free
partition into packets. Taking spatial infinity first on finite time
intervals would miss this radiation.

Finally scale the potentials by `L⁻¹ P(t/L,x/L)` in components, hence
fields by `L⁻²`. The null rest solution remains exact, both helicities
are unchanged and energy is `2κπ²/L`. Multiplying the field by a real
amplitude multiplies all three charges and energy by its square. Thus
there is neither quantization nor a positive binding floor at prescribed
equal nonzero helicities of either sign. No conclusion about other
nonlinear trapping mechanisms follows.

## Exact controls

Freeze `9184982`, [checker](shatter/law_helicity_check.py) `bd51efa`,
[receipt](shatter/law_helicity.jsonl). Tosh, 2026-12-12, exit 0:
15 constitutive cases, two signed flux jets and 6,561 Gaussian-integer
grid points. Clearing `N²` in P and `N³` in `dP` gives polynomials of
degrees at most two and three; the products tested have degree at most
six per variable. Nine distinct values per coordinate therefore check
identities by interpolation (three coordinates for the initial slice).
The small integer components and half-products are exactly representable.
The checker also rejects the opposite Bateman sign. No trajectory stored.

```sh
tools/ilk-remote --lane amt-helicity --no-merge tosh -- nice -n 15 \
  ilk-python -B proto/amtflow/shatter/law_helicity_check.py
```

## Preregistration · 2026-12-12

Analytic audit of [G1](LAW-GRADIENT.md) and [LAW-FINITE](LAW-FINITE.md)
in their actual `F₀ᵢ=Eᵢ` convention. Check against pinned source, the
[topology audit](AMT-TOPOLOGY.md) and [scale argument](AMT-SCALE.md).
Before executable controls:

* Derive magnetic and displacement helicity balances with signed boundary
  flux, gauge and tail conditions. Test the constant-weight optical duality
  charge normalized at far rest. Distinguish uniform rest restrictions from
  the full, moving constitutive laws. Check neutral divergence-free data
  changing the charges, including mechanical label compensation, versus the
  field-free invariant sector. No assertion excluding all modified currents.
* Seek an exact localized null Bateman field common to both coupled laws.
  Require exact polynomial identities for the first-order potential
  relation, null invariants, energy profile and initial signed helicity.
  Derive full-space integrals, signed outward flux and fixed-charge dilation.
  Check whether a finite fraction can remain in a moving bounded ball.
* Exact rational constitutive derivatives, oriented helicity flux signs,
  nonzero defect on loaded G1 and the finite-law control, edge and interior
  for both masses; include wrong-sign and false-invariance controls. Keep
  failures. Algebraic identities only; no evolution campaign or claim of
  natural production, law admission or physical charge.
