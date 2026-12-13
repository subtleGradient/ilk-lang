# Rigid travel: radiation and nonlinear flux moments

**No intersonic rigid traveler, at any amplitude.** In the reversible
minor solids, finite gradient energy forces the shear radiation
numerator to vanish on the Mach cone. Its zero-frequency limit would
make the integrated nonlinear flux a scalar matrix. Instead its axial
entry is positive and its transverse trace negative.

Combining with [the earlier bounds](LAW-REVERSIBLE.md), a nontrivial
smooth isolated rigid traveler now requires

    C/(A+C) < z = speed² ≤ g = μ/w,     sup |[a H]| > 0.1.

For I-A this is `2/412 < z ≤ 3/415`; for I-B `2/408 < z ≤ 3/411`
at `α=1/137`. The endpoints and interior face different tail tests:

* **At shear** even a finite transverse first moment of gradient
  energy excludes travel. Finite energy alone leaves a specific
  Fourier regularity gap below.
* **Below shear** a nonzero dipole tail is compulsory. The gradient
  energy in `R<|X|<2R` must be asymptotic to a strictly positive
  constant times `R⁻³`. This is compatible with finite energy.

These are necessary conditions, not constructions. This test is for
**our** cold `f=0` change, not a claim about a dissipative medium
or about time-periodic profiles.

## Freeze T1 · 2026-12-12

Use the [reversible travel hypotheses](LAW-REVERSIBLE.md), both
coefficient sets. Test the remaining window without L¹ displacement,
label neutrality or an assumed far multipole expansion. Split off
the linear acoustic operator. Seek exact cone conditions from L²
gradients and L¹ nonlinear flux, separating intersonic, threshold and
sub-shear speeds. Use independent row and column variations to test
the sign of resonant low-frequency moments after null terms. If no
exclusion, identify the obstruction and a falsifier beyond the prior
scaling tests. Check exact algebra at rational parameters, not a search
or a profile simulation.

## 1. The flux that can be integrated

Use [V1's action and localization](LAW-REVERSIBLE.md#1-action-background-and-tails):
smooth compatible labels `ψ=X+u(X−vt)` on all space, intact, far
identity and rest, finite relative energy. Set `D=∇u`, axis one along
v, `P=I+D`. Then `D∈L²∩L∞`, tending uniformly to zero at infinity,
and `u∈L⁶` up to translation. Write `L=S−K` for the reduced action
density there with `u_t=−√z D e₁`. Let

    F(D)=½ L_D(D),   N(D)=F(D)−F′(0)D,   M=∫ N(D) dX.

`Div F=0` is the reduced label-shift law. Since `F(0)=0` and N
starts at second order, `|N|≤const |D|²` on this solution. Thus
N is in L¹ and L², and `N̂` is continuous with `N̂(0)=M` (Fourier
phase `−ik·X`, no forward prefactor). We do **not** integrate F,
assume an L¹ displacement or gradient, or set the label excess to
zero. Changing the representative by higher null minors does not
change M: the nonlinear derivative of a cubic null minor consists
of quadratic minors integrating to zero.

## 2. Opposite signs from compensated first variations

Use [V1's block notation and identities](LAW-REVERSIBLE.md#2-two-rigid-travel-identities):

    D = [ d   rᵀ ],    T=I₂+H,   t=det T−1,    E=dT−a rᵀ,
        [ a    H  ]    q=det P−1−t=d det T−rᵀ adj(T)a,
    R=B|r|²+C|adj(T)ᵀr|²,    h=1−z.

Brackets denote spatial integrals. In the remaining window `z<1/3`,
`C=2B`, and `A,B,C>0`. The dilation and conjugation identities give
`⟨L⟩=0` and `⟨J+2R⟩=0`, where

    J = B[h d²+|H|²]+C[t²+|H+E|²−z|E|²]+A[(t+q)²−zq²].

Two other admissible tests are stretching coordinate one alone and
scaling the two transverse displacement components alone. They give
`⟨F_{:1}·D_{:1}⟩=0` (using `⟨L⟩=0` for the Jacobian) and
`⟨Σ_{i=2,3} F_{i:}·D_{i:}⟩=0`. The same cutoff estimates as in V1
apply: shell errors are bounded by L² gradient tails and their
products with `‖u‖₆,shell`. No affine displacement is used as a test.

### Axial entry

Sort L by degree in column one of D, i.e. in `(d,a)`. Its constant
and linear parts are

    L₀=(B+C)|H|²+(A+C)t²+R,       2c=2(C H:E + A t q).

The remainder is quadratic because each minor is affine in this
column (the time column is proportional to its increment). Hence
`L−F_{:1}·D_{:1}=L₀+c` and **`⟨c⟩=−⟨L₀⟩`**.

Differentiate L in d, including the induced time-column change.
`E_d=T`, `q_d=1+t`. Removing the linear flux leaves

    N₁₁ = C|H|²+A t²+h c
          + C h(tr E−2d)+A[t−tr H+h(q−d)].

The second line integrates to zero: `tr E−2d` is the sum of the
two principal quadratic minors containing axis one, `t−tr H=det H`,
and `q−d=tr E−2d+det D`. Therefore

    M₁₁ = ⟨C|H|²+A t²−h L₀⟩.

Complete the squares **exactly**, retaining the residual:

    Q = h[B d²+C|E+H/h|²+A(q+t/h)²],
    J = Q + (B−Cz/h)|H|² + (C−Az/h)t².

Substituting `⟨J⟩=−2⟨R⟩` gives the signed identity

    M₁₁ = h ⟨Q+R⟩ > 0.

Equality forces `d=r=0`, hence `E=q=0`, then `H=0`. Independence
of the transverse coordinates and L⁶ localization force triviality.
The sign would not follow by scaling the entire first label row as
if its background also moved.

### Transverse trace

For `i=2,3`, combine `F_ii` with `F_{i:}·D_{i:}` algebraically.
This scales row i of P **and** the corresponding time component
together. In the signed minor squares, every minor containing that
row scales linearly. A spatial square with background value one
also contributes its unsquared increment, since `(m−1)m` equals
`(m−1)²+(m−1)`. After linear subtraction those extra increments
are null. More explicitly, with `N_T=N₂₂+N₃₃`,

    N_T + Σ_{i=2,3} F_{i:}·D_{i:}
      = 2L−W + C[tr(cof D)+(cof D)₁₁]+2A[det P−1−tr D].

W is the sum omitted by the two row counts: the first-row one-minors
twice, transverse one-minors once, and two-minors containing row one
once. Three-minors are never omitted. Expanding gives

    W = 2B(h d²+|r|²) + C|adj(T)ᵀr|²
        + [B−z(B+C)]|a|² + (B−Cz/h)|H|² + C h|E+H/h|².

In particular the time/first-column two-minors cost `−z C|a|²`
in this count. Both displayed coefficients are positive for
`z<1/3`. The two null terms integrate to zero, so

    M₂₂+M₃₃ = −⟨W⟩ < 0

for any nontrivial profile. The signs use the equations through
integrated variations; they are not pointwise signs of N.

## 3. Intersonic: exact nonradiation is impossible

For `k≠0` write `Π_L=kkᵀ/|k|²`, `Π_T=I−Π_L`. The linear symbol
from the rest pencil is

    P(k)=(w/2)[(|k|²−z k₁²)Π_L+(g|k|²−z k₁²)Π_T],
    P(k) û = i N̂(k) k.

These identities hold distributionally; off zero `û` is locally
L² because `|k|û` is L². No Fourier value of u at zero is needed.
For `g<z<1/3` the shear factor has a simple zero normal to the
nonzero cone `|k_⊥|²=(z/g−1)k₁²`. At **every** such k,

    Π_T(k) N̂(k) k = 0.

Otherwise continuity gives a patch on which `|û|²` dominates an
inverse squared normal distance, not locally integrable. A singular
homogeneous wave supported on the cone cannot be added in L².
This is a projected source condition, not vanishing of N itself.

Along every generator `n=(1,β e)` with `β=√(z/g−1)>0` and e any
unit transverse vector, let `k→0`. Then `M n` is parallel to n.
This continuum of eigenvectors forces M scalar even without symmetry:
the eigenvalue is continuous on the circle and takes only finitely
many values, hence is constant, and the circle spans three dimensions.
This contradicts the two signs. Together with V1's upper exclusion
this rules out **every speed strictly above shear** at arbitrary
amplitude under the smooth localization assumptions.

## 4. At shear: the precise loss of angular control

When `z=g` the shear denominator is `g|k_⊥|²`. On the nonzero axis
the same integrability argument gives `N̂_{⊥1}(s,0)=0`, but the
generators no longer span space. There is a stronger tail test.
In fixed normalized length units define

    m(ρ)=1+∫ min(|X_⊥|,2/ρ) |N(X)| dX.

For a nontrivial threshold profile one must have

    ∫₀^ε dρ / [ρ m(ρ)³] < ∞.

Indeed `ρ m(ρ)→0` by dominated convergence and
`|N̂(s,ρe)−N̂(s,0)|≤ρ m(ρ)`. Take `k=(s,ρe)`, `s>0`, and test
against `b=(−ρ/s,e)` perpendicular to k. Then

    bᵀ N̂(k) k / ρ = eᵀ N̂_⊥⊥ e − N̂₁₁
                       + (s/ρ)eᵀ N̂_⊥1 − (ρ/s)N̂_1⊥ e.

The limiting first pair has strictly negative angular average by
the signs, hence is bounded away from zero on an arc near the
origin. For a fixed sufficiently small `c>0` restrict to
`c/(2m(ρ))≤s≤c/m(ρ)`. The third term is at most c in magnitude
by the axis condition, and the last tends uniformly to zero.
Thus `|k||û|` is bounded below by a positive multiple of `s/ρ`
on this region. Integrating its square with measure `ρ dρ ds de`
gives the stated test. In particular even `m=O(log(1/ρ)^(1/3))`
fails, as does finite `∫|X_⊥||D|²`. Mere L¹ flux gives continuity
but not the needed transverse Lipschitz estimate. The potentially
canceling term is specifically the transverse variation of `N̂_⊥1`.

## 5. Below shear: a compulsory far-field dipole

For `z<g`, P is elliptic. There is no cone on which to impose the
eigenvector condition. In fact the nonzero M forces a quantitative
tail without assuming moments of N. Define the order-zero multiplier

    𝒯(k)Z = −[P(k)⁻¹ Z k] ⊗ k,      D̂=𝒯(k) N̂.

It is L² bounded for fixed sub-shear speed, with smooth homogeneous
kernel G of degree −3 off the origin (possibly also a contact term
at zero). This follows by dyadic decomposition of the smooth angular
symbol: inverse transform one annular piece, then sum its rapidly
decaying rescalings away from zero. No zero-frequency polynomial
ambiguity survives in L².

Write `E(R)=‖D‖₂,|X|>R`. Split N at R. Outside `2R`, the inner
part contributes at most `const R^(−3/2)‖N‖₁` in L² by the kernel
bound. The outer part contributes at most
`const sup_{|X|>R}|D| E(R)` by multiplier boundedness. The latter
coefficient tends to zero, so dyadic iteration (eventually choose
it below `2^(−3/2)`) gives `E(R)=O(R^(−3/2))`.

On `1<|Y|<2` it follows that

    R³ D(RY) → G(Y) M     strongly in L².

Indeed the source outside `R/2` now contributes `o(R^(−3/2))`
before rescaling, and the inner convolution converges after scaling
by dominated convergence, separated from the kernel singularity.
The limit cannot vanish: otherwise homogeneity would confine the
inverse transform of `𝒯(k)M` to the origin, making that bounded
symbol constant. Its rows are parallel to k for every direction,
so such a constant must be zero, implying `M=0`.

Thus `R³∫_{R<|X|<2R}|D|²` tends to `∫_{1<|Y|<2}|G(Y)M|²>0`.
This also excludes L¹ gradient by the nonzero limiting annular L¹
mass. A compact core with faster tails cannot be a sub-shear
survivor. Conversely the forced tail is square integrable; setting
the flux moment to zero by dropping its far boundary contribution
would incorrectly remove just this possibility.

## Replay · freeze `ae52d8f`

```sh
tools/ilk-remote --lane amt-inertia --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/law_travel_check.py -v
```

2026-12-12 · cake · [exact controls](shatter/law_travel_check.py).
First run: the projection check passed; the compensation check used
a 3D trace helper on a 2D block. With explicit 2D traces **2/2
passed**. Direct Lorentzian Gram jets with polarized linear subtraction
test both off-shell identities including nonvanishing null and
variation terms, on both sides of shear for both forks. The cone,
threshold integrability and elliptic tail limits are analytic.
