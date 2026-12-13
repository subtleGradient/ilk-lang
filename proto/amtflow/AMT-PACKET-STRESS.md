# What stress can every free PP packet carry?

**Only a multiple of Maxwell if the symmetric current must conserve
itself.** Even allowing an arbitrary second-order skew reaction, neither
the energy nor the pressure can retain the PP load. There is then one
extra freedom: transport energy and momentum with different weights.
It needs a skew energy flux and disappears with exact transverse slip.

## Analytic freeze · 2026-12-13 · OURS

[AC-W2](AMT-WAVE-CURRENT.md) derives Maxwell's coefficient from linear
traction work and excludes the ledger as energy. [JC-1](AMT-JOINT-CURRENT.md)
uses that symmetric current alongside independent matter and explains
why dropping the linear traction loses the normalization. Here the new
test is **necessity for all lifts**, including spatial stress, with and
without the skew escape used in [AT3](AMT-EMPTY-BALL.md) and
[AT4](AMT-RECOIL-PULSE.md). No material tensor is available to take a
residual force.

Use the [pinned PP and Lean conventions](AMT-CHANNELS.md#source-and-assumption-ledger)
and [cold expansion](AMT-TANGENT-CLOSURE.md#1-which-variables-can-vary).
In the supplied inertial bath tetrad, η = diag(−1,1,1,1), coordinates
`(ct,x,y,z)/ℓ`, first index transporting, take the exact coefficients
of a smooth fixed-scale signed expansion:

    e = α V₁/c,   r = α R₁/c,   b = curl r,
    1−q = δ² D + o(δ²),   D = (v₀₁²+|L₁|²)/c² + (e²+r²)/α³,
    ė = −curl b,   ḃ = curl e,   div e = div b = 0.

Subscript 1 denotes first variation, including that of the background
load speed. Test all smooth local lifts satisfying these equations and
the spatial Clebsch representation, **before** imposing a second-order
balance. It suffices to take zero background and longitudinal channels
and `ṙ=e`. Do not select just those lifts a proposed stress can carry.
The bath transforms with the data under boosts; the wave cone is η's.

In units of `P_c`, ask for `∂μ(S+K)^μν=0` identically at order two.
S is the entire effective symmetric coefficient, algebraic, homogeneous
of weight two (`e,b` weight one, D two), constant coefficients, O(3)
including reflections. Compare `K=0` with unrestricted skew K. Challenge
necessity by lift offsets, counterpropagating profiles and curved field
lines; require a constructive converse. No derivatives in S, extra state,
surface sources or nonconstant background. This is a coefficient test
under [relativistic admission](../../.tasks/task-shatter-relativity.md),
not a finite-amplitude law or physical run.

## Classification

Write

    W = (e²+b²)/2,    F = −e×b,    P = W I − eeᵀ − bbᵀ.

The curl pair gives `Ẇ+div F=0`, `Ḟ+div P=0` by the product rule.
For arbitrary skew K the complete list of S is

    S⁰⁰ = a W,    S⁰ⁱ = Sⁱ⁰ = (a+h) Fᵢ/2,    Sⁱʲ = h Pᵢⱼ.

Indeed a conserved completion, rows indexed by transport, is

                [ a W    h Fᵀ ]
    S + K₀  =   [ a F    h P  ].

Every other completion differs by a separately divergence-free skew.
If `K=0`, or even just `∂i Kⁱ⁰=0` as for a transverse second slip,
the energy equation forces **h=a** since `div F` need not vanish.
Then `S=a M`, the ordinary Maxwell tensor. The converse for unequal
weights is a conservation statement only: `K₀` need not obey a second
Bianchi equation or a spin law.

Positivity alone does not recover symmetry. For the displayed completion
both observer contractions are future causal for all fields iff
`a≥|h|`: the map `diag(a,h,h,h)` on the charge index preserves the
future cone under exactly that condition, and Maxwell already does so
in every observer frame. Necessity follows from the bath density row
on a nonzero null mover (`|F|=W`). This tests the quadratic completion,
not a total containing PP's linear skew column.

### Why no other coefficients survive

Skew cancellation requires

    ∂tt S⁰⁰ + 2 ∂t div S⁰ˢ + ∂i∂j Sⁱʲ = 0.                 (1)

Here s denotes spatial slots. Isotropy and parity allow only `D,e²,b²`
in the density and isotropic pressure, `F` in the mixed slots, and
`eeᵀ,bbᵀ` in the remaining spatial part (polar e, axial b).

1. Take `r=ŷ φ(x,t)` with `φtt=φxx`. Then `e=ŷ φt`, `b=ẑ φx`.
   For `φ=t` the fields are constant and only `Dtt` is nonzero among
   second load derivatives. For `φ=x` only `Dxx` is nonzero. Both equal
   `2/α³` in their respective tests. Thus both D coefficients vanish.
   These affine patches can be cut off in the initial profiles outside
   the domain of dependence. The offset in φ is not a gauge of the load.
2. Subtract the appropriate Maxwell multiple to zero the mixed slots.
   Call the residual density `A e²+B b²`, pressure `C e²+H b²` and
   dyad coefficients `U,V`. On the same planes the dyads have zero
   double divergence. Start with `e_y=f(x), b=0`. Dividing (1) by two
   gives `(A+C) f f″ + (B+C) f′²=0`. Interchange the initial fields
   (`φx=f, φt=0`) to get `(B+H) f f″ + (A+H) f′²=0`.
   Independent profile jets force `A=B=−C=−H`.
3. For either solenoidal vector v set `Q(v)=∂i vⱼ ∂j vᵢ`.
   Then `∂i∂j(vᵢvⱼ)=Q(v)` and

       (∂tt−Δ)(e²+b²) = −2[Q(e)+Q(b)]

   by the wave equations and `|curl v|²=|∇v|²−Q(v)`. Hence
   `(U−2A)Q(e)+(V−2A)Q(b)=0`. Static `e=(x,−y,0), b=0`
   from `r=t grad[(x²−y²)/2]` and static `b=(x,−y,0), e=0`
   from `r=xy ẑ` isolate each Q at value two. Thus `U=V=2A`.
   The residual is `2A diag(W,−P)` in block notation. Adding back
   Maxwell gives exactly the two weights above.

**Compact check of the jet domain.** One can instead use only local
times of spatially compact packets with angular Clebsch charts. In
cylindrical coordinates `(ρ,θ,z)` away from the axis take
`r=g(ρ,z,t) θ̂ = ρg grad θ` and

    gtt = gρρ + gρ/ρ + gzz − g/ρ².

This is the ordinary vector wave equation for solenoidal r. Smooth
annular cutoffs of the two initial functions leave any specified interior
jets intact and support away from the axis for short times. With local
initial profiles independent of ρ, the limit of the jets as the central
radius tends to infinity gives the planes above with x replaced by z
and axes rotated. Equation (1) is polynomial in those jets, so the
limit is necessary without any finite-radius approximation claim.
For the two Q tests use, locally at `ρ=ρ₀,z=0`, respectively
`g=0, ġ=ρ` (rigid swirl, `Q(e)=−2`) and `g=(ρ−ρ₀)z, ġ=0`
(`b_ρ=−g_z, b_z=g_ρ+g/ρ`, giving `Q(b)=2`). The other field
vanishes on each initial patch. This does not require a global
single-valued angle or a lift of arbitrary crossing beams.

## What reaction remains?

* **Replacement versus addition.** Write `B=diag(D,D I)` and
  `Z=(b²−e²)/2`. Flat PP supplies B; the four AT4 readings supply
  `B+Zη` after moving the connection contraction into the effective
  flux. With the same leading skew and connection, an added order-two
  symmetric reaction must therefore be `S−B` or `S−B−Zη` respectively.
  In particular adding conserved Maxwell alone cannot repair either.
  The connection rewrite is a divergence identity, not stored energy.
* **Work.** Positive symmetric wave energy requires `a>0` and is causal
  since `W²−F²=(e²−b²)²/4+(e·b)²`. If PP's linear traction acts on V,
  its face power divided by `c P_c` at this order is `n·F/α`; matching
  the completed energy flux fixes `a=1/α` for the displayed completion.
  Work alone does not fix h. Unequal weights require an antisymmetric
  mixed current, hence a boost-angular-momentum balance beyond a
  symmetric stress. Without the traction premise, conservation fixes
  no absolute normalization.
* **Scale.** The surviving current has zero bulk divergence on the free
  pair. Its radiation traction can do boundary work given a face law;
  it supplies neither an evolution for D nor a reciprocal bulk force.
  In particular `φ=t` changes load at constant wave energy. A proposed
  active scale reaction must exhibit which hypothesis changes and show
  the opposite signed exchange in the other balance. Higher orders,
  restricted lifts and derivative stresses are open. The
  [equal-slice rate obstruction](AMT-TANGENT-CLOSURE.md#3-first-nonzero-order-two-different-obstructions)
  still applies to deterministic tensor-only prediction for all lifts.
