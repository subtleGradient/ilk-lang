# Can the causal minor solids retain localized mechanics after relaxation?

**Neither fork supports a smooth, isolated, recurrent mechanical lump
under the conditions below.** Finite relaxation of even a small fraction
forces the same zero-flow result. A permanent spring does not leave a
localized static strain: a displacement scaling identity rules it out
without assuming a neutral label budget. Static heat remains possible.

**Frozen causality is not enough for stability.** Full relaxation has
a dilute longitudinal instability. The permanent spring removes that
instability at isotropic strain but not at all anisotropic strains.
Equal negative pressures do not by themselves establish phase coexistence.

## Freeze M1 · 2026-12-12

Use both [inertia forks](LAW-INERTIA.md), finite positive τ and
`f=1` or `f=b=4α/3`. Distinguish an equilibrium spring from labelling
freedom. Test whether zero production forces the normalized metric
of [SC-1 recurrence](SC1-RECURRENCE.md), using its smooth full-space
and return hypotheses. Seek a global static exclusion by scaling
displacement after minimizing the natural metric. Require a signed
relative energy, determinant work, control of cutoff errors and no
assumed compensation of the net label integral.

Test negative dilute pressure separately: distinguish traction matching,
common-tangent equilibrium and relaxed longitudinal stability, including
strong anisotropy if the equilibrium spring stabilizes isotropic states.
Check independent rational metric work, minor energies, finite
determinant shifts and frequency signs at `α=1/137`, both coefficient
sets. Compare isotropic and uniaxial dilution at `s=10⁻⁶`, plus a
compressed control. No simulation or assumption of a vacuum/interface
law. Mark any case not covered by the hypotheses unresolved.

## 1. What vanishing production implies

Use the [minor energy and rate](LAW-INERTIA.md#5-explicit-finite-strain-existence-check-for-i-a-and-i-b).
In either row `w=1+4μ/3`, `A=w/2−5μ/6`, `B=μ/6`, `C=μ/3=2B`,
all positive. A fraction `f>0` has a natural metric γ, the remainder
uses the identity. The equilibrium spring was proposed for I-B;
testing the same fraction on I-A is an additional control. No fields,
body forces, interfaces or heat flux relative to the material.

Assume the [smooth full-space return and tail hypotheses](SC1-RECURRENCE.md#1-domain-and-statement):
flat space, intact compatible labels, `s>0`, finite positive τ,
`u→U=(1,0,0,0)`, `s→1`, cold infinity. Velocity and lab heat density
`H=sχΓ` return after time T up to a common spatial translation `vT`.
On the translating spacetime shells require `∫H=o(R)` and
`∫|u−U|²=o(R²)`. For the static spring conclusion additionally require
finite integrated relative mechanical energy below. Finite total
relative energy integrated over one period suffices for all these
integrability requirements. No periodicity of the labels is needed.

In the relaxing sector `Y=γ^(1/2) h γ^(1/2)`, `h=Ψ η⁻¹ Ψᵀ`.
Write `R=dev[B Y+C(tr(Y)Y−Y²)]`. The moving cutoff heat argument
gives

    ∂·(sχu)=2f tr(R²)/(μτ)≥0   ⇒   R=0.

For eigenvalues `y_i>0`, the difference of the corresponding
eigenvalues of R is `(y_i−y_j)(B+C y_k)` for distinct i,j,k.
Thus `Y=s^(2/3) I`, **not** generally I. Equivalently
`γ=s^(2/3) h⁻¹`; the metric rate vanishes, so the material derivative
of this normalized inverse metric vanishes too. This is exactly the
condition for zero shear rate in [the compatibility identity](SC1-RECURRENCE.md#2-irreversible-heat-implies-shear-free-motion).
The permanent spring need not itself be stress-free at this step.

The [second divergence and line argument](SC1-RECURRENCE.md#3-a-second-divergence-excludes-both-expansion-and-rotation)
then give `u=U`: the divergence controls `2θ²/3+‖Ω‖²` at zero shear
rate, and far rest removes the remaining acceleration. This step
does not depend on the pressure curve. The same implication holds
under the stronger integral-return alternatives there whenever their
heat and kinematic boundary terms vanish. It does **not** follow from
a single instant of zero R, a local image return or `f=0`.

## 2. A global relative energy without charge compensation

For a static spatial label gradient `P=∇ψ`, `s=det P>0`, the minimum
over γ is attained uniquely as above: at fixed determinant the sums
of eigenvalues and of pair products are both minimized at equality.
Define

    V(s)=A s²+3B s^(2/3)+3C s^(4/3),
    L(P)=A s²+B |P|²+C |cof P|²,
    W(P)=(1−f)L(P)+f V(s)−w s+p₀,       p₀=1/2.

Here `|·|` is Frobenius norm. The subtraction is essential. In
material coordinates with `J=1/s`, the excess energy per label is
`J e−e₀+p₀(J−1)`, where `e₀=w−p₀`; this subtracts the tangent
of slope **−p₀**. Back in physical coordinates it becomes W. The
determinant is a null Lagrangian (Piola identity), not a zero
integral for all decays. Now `W(I)=0`, `W_P(I)=0`, and the spatial
flux from W is the cold flux minus `p₀ I`.

Put `x=s^(1/3)`. Direct factorization gives

    V−w s+p₀ = A(s−1)²
                +(x−1)² [C(3x²+2x+1)−B(2x+1)] ≥ A(s−1)²,
    W = V−w s+p₀
        +(1−f)[B(|P|²−3x²)+C(|cof P|²−3x⁴)] ≥ 0.

The bracket in the first line is positive since `C=2B`. Thus
even the dilute negative-pressure range has no well competitive
with far rest in this relative energy. Equality for `f=1` requires
only `s=1`; for `f<1` it requires `P∈SO(3)`.

**Lab tails.** For motion, take `P=∂space ψ` in the far-medium frame
and `n=det P=sΓ`. Define `𝓔=T⁰⁰−e₀−w(n−1)`. For each cold sector
the Gram-minor energy is the sum of the spatial minor squares minus
the squares involving the time column, with weights A,B,C. Legendre
energy changes that minus to plus, because the time-column part is
quadratic. Its determinant contribution alone is `A(n²−s²)` in
either sector. Minimizing the purely spatial terms at fixed P and
including `sχΓ²` gives

    𝓔 ≥ W(P)+A s²(Γ²−1)+sχΓ² ≥ 0 .

This controls H and the squared velocity tail when s is bounded
below at infinity. The combined relative current is conserved by
energy and label conservation; a constant total integral also needs
vanishing boundary flux. Neither `∫(n−1)` nor `∫(T⁰⁰−e₀)` need
exist separately. For example a radial map taking radius ρ to
`(ρ³+d(ρ))^(1/3)` with d zero near the origin and small constant
`d∞` outside a shell has label excess `4πd∞/3` of either sign.
The exterior strain is `O(ρ⁻³)` and W integrable. Such data are
not asserted to solve equilibrium.

## 3. Static residuals and the scaling test

The compatible labels, γ and heat are stationary once `u=U`.
Heat carries energy but no static stress. For `f=1` the stress is
hydrostatic with

    p(s)=s V′−V=A x⁶+C x⁴−B x².

Equilibrium gives `p=p₀`. This has just one positive root `s=1`
at that pressure (see below). Any stationary volume-preserving
label map with `γ=h⁻¹` is possible, a relabelling for globally
invertible maps. No elastic energy or stress deviation remains.

For `0<f<1`, momentum balance is equivalent to `Div W_P=0`:
`div(PᵀW_P−W I)=Pᵀ Div W_P` by compatibility, and the metric
variation of the minimized sector vanishes. Require `∫W<∞`,
`s→1` and a smooth orientation-preserving P everywhere. The following
cutoff details avoid assuming integrable stress, a prescribed rate
of approach of ψ to identity, or bounded distortion at infinity.

**Tail lemma.** There exist a constant rotation O and vector c with
`u₀=ψ−O x_space−c ∈ L⁶` and `P−O∈L²`. To see this:

1. For singular values σ of P, `Σ(σ_i−x)²≤|P|²−3x²` by AM–GM.
   Apply the same inequality to cof P with mean scale `x²` and
   the same polar rotation. Since `|x−1|, |x²−1|≤|s−1|`,
   W controls squared distances of both matrices to that rotation.
   In particular `P−cof P∈L²`.
2. By Piola, `Δψ=Div(P−cof P)`. The homogeneous Sobolev solution
   `Δu₀=Div(P−cof P)` has `∇u₀∈L²`, `u₀∈L⁶` by the Fourier
   gradient projection and the three-dimensional Sobolev inequality.
   The gradient of `ψ−u₀` is entire harmonic with bounded large-ball
   mean square (`∫_{B_R}|P|²=O(R³)` by step 1). Mean-value estimates
   make it bounded, hence constant. That constant lies in `SO(3)`
   by step 1 and `∇u₀∈L²`. This proves the lemma.

**Displacement scaling.** Write X for the space coordinate,
`D=P−O`, `S=W_P`. Formally the derivative of
`λ u₀(X/λ)` is `u₀−D X`, whose gradient contracts with S to
`−X·∇W`. Thus the scale derivative is `3∫W`. To justify it,
use the compact variation

    η_R(X) [T_R(u₀)−D X],

where `η_R` cuts off from one to zero on `R<|X|<2R` with
`|∇η_R|≤const/R` and `T_R(y)` is a smooth test function equal to
y for `|y|≤R`, bounded by `const min(|y|,R)` with uniformly bounded
derivative. This truncates only a virtual variation, never the state.
Integration by parts gives

    0 = 3∫η_R W + ∫(X·∇η_R) W
        +∫η_R S : [(DT_R−I)D]
        +∫(S ∇η_R)·[T_R(u₀)−D X].

Every error tends to zero. Here are details for the products that
could otherwise require extra decay. Where W is small, smoothness
and `S=0` on rotations give `|S|≤const √W`. Hence `|S||D|` is
integrable there. On the complement, with s bounded above and away
from zero by regularity and far density, one has

    |S| + |S Pᵀ| + |Pᵀ S| ≤ const W.

Indeed W controls `1+|P|²+|cof P|²` there. Differentiating a cofactor
costs one factor P, and multiplying S on either side by the transpose
of P gives principal terms bounded by the squared minors (use the
singular axes). The determinant derivative is `cof P`, and
`V′(s)` stays bounded. This proves integrability of `S Dᵀ,Dᵀ S`.
The third term vanishes by dominated convergence; the shell terms
with W and `D X` vanish by integrability. For `T_R(u₀)` on the
large-W part use its bound `const R`; on the small-W part use
`R⁻¹‖u₀‖₂,shell ≤ const ‖u₀‖₆,shell` and Cauchy–Schwarz with
`√W`. No first moment of stress is required.

Consequently `∫W=0`. The equality condition makes P a rotation
pointwise; `P=cof P` in the tail lemma then makes the rotation
constant. Thus `ψ=O X+c`, `γ=I`. Far alignment fixes O if specified.
There is no residual nonzero net label excess in either branch;
this is a **conclusion**, not the assumption used to scale.

In both cases an arbitrary admissible stationary nonnegative heat
spot remains. For nonzero translation per period a returning spot
would repeat spatially to infinity and must vanish. A static solution
with external loads, holes, singular maps or infinite spring relative
energy is outside this classification.

## 4. Negative pressure, coexistence and stability

Let `y=s^(2/3)>0`. Along isotropic equilibria,

    p=y(A y²+C y−B),        K=s p_s=(2/3)y(3A y²+2C y−B),
    G=2y(B+C y),             s V′=K+4G/3>0.

There is one positive pressure zero `y₀` and one positive minimum
location `y_m<y₀`, roots of the respective parentheses in p and K.
Only `0<y<y_m` has negative K. The interval `y_m<y<y₀` has
negative pressure but **positive** K. At `p₀>0` the unique root
is unity.

**Traction is not coexistence.** For `p_min<p_*<0` two positive
isotropic densities have that pressure. For the fully relaxed fluid
this can match normal stress across a hypothetical stationary jump.
But at equal χ,

    [(V+p_*)/s]_{s₁}^{s₂} = ∫_{s₁}^{s₂} (p−p_*)/s² ds < 0.

At the endpoints these are the chemical slopes `V′`. There is no
common tangent or exchange equilibrium at two positive densities.
If one formally adds the empty point `V(0)=0`, a line from it
supports V at `y₀`, the minimum of `V/s`. That is a vacuum
convexification candidate, not a supplied interface or a route
from pressurized rest. Heat transport, phase kinetics and an empty
phase have not been added.

For the spring, even distinct pure isotropic stretches cannot meet
as a continuous planar label map: their difference cannot have rank
one, since on the shared tangent plane the scale would have to agree.
More generally along a coherent rank-one line with varying positive
determinant, s is affine and each minor is affine. The relaxed
energy as a function of s is a positive quadratic plus `f V(s)`
and affine terms. Its second derivative has the form

    constant > 0  plus  f [(4C/3)s^(−2/3)−(2B/3)s^(−4/3)].

It changes sign just once, negative to positive. Two equal slopes
therefore have a strictly smaller derivative between them and
cannot share a tangent. At fixed determinant the permanent B term
gives strict convexity on rank-one lines. This excludes a particular
energy-minimizing laminate test, not all weak mechanical jumps or
all possible multiphase microstructures.

**Relaxed longitudinal dynamics.** Linearize around a homogeneous
static state with the relaxing metric at its minimum. Consider
propagation and displacement along a principal axis n. Use physical
amplitude one, i.e. label amplitude `P n`. Denote the permanent
sector longitudinal stiffness by `Q_p`. In the relaxing natural
frame `Y=y I`; the first deviatoric force variation is
`−G(dev ε−Z)` with normalized memory perturbation `2Z`. Thus the
proper rate is `λ=G/(μτ)>0`, not generally `1/τ`. Heat production
is quadratic. Set

    Q_R=(1−f)Q_p+f K,   Δ=4fG/3,   Q_∞=Q_R+Δ,   M=Q_∞+sχ.

The longitudinal direction decouples by reflection symmetry. The
last equality follows from the [minor light identity](LAW-INERTIA.md#5-explicit-finite-strain-existence-check-for-i-a-and-i-b)
in each sector. For growth rate z, modulus `Q_R+Δ z/(z+λ)`
gives, at wavenumber `k≠0`,

    M z³+Mλ z²+k² Q_∞ z+k² λ Q_R=0.

For positive `Q_R`, Routh–Hurwitz gives strict decay since `Δ>0`.
Zero gives a neutral mode. Negative `Q_R` gives a positive real
root, bounded above by `−λ Q_R/Q_∞` from the unexpanded equation.
This is a genuine growing mode even though the frozen fronts are
causal. It is not an imaginary high-frequency front. No continuation
to a phase or nonlinear growth outcome is inferred.

* **Full relaxation:** `Q_R=K`. Every sufficiently dilute homogeneous
  state has this instability.
* **Permanent spring at isotropic strain:** `Q_p=K+4G/3` gives
  `Q_R=2A y³+(4−8f/3)C y²+(2−8f/3)B y`, strictly positive for
  `f≤3/4`, including b. The spring stabilizes these waves even
  when the hydrostatic derivative is negative.
* **Same density, different strain:** at `P=diag(s,1,1)` along
  axis one, `Q_p=w s²`. For **any** `f>0`, `f K` is negative of
  order `s^(2/3)` at small s and dominates the permanent term.
  Both coefficient sets already give `Q_R<0` at `s=10⁻⁶` for
  `f=b`, despite the positive isotropic result at that same s.
  The necessary natural metric `γ=s^(2/3) h⁻¹` is regular for
  each such positive s. These are prepared local states, not
  evidence they are reachable from the intact far medium.

## Replay · freeze `4f93745`

```sh
tools/ilk-remote --lane amt-inertia --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/law_minors_check.py -v
```

2026-12-12, cake, [exact checks](shatter/law_minors_check.py).
**4/4** first run and **4/4** after adding explicit Piola and
reference-pressure checks. Rational spectral differences, non-coaxial
metric, static factorization, lab Legendre energy, mixed-gradient work,
signed label tails, both dilute preparations and compressed controls.
Cutoff limits and coexistence arguments are analytic.

**Next discriminator:** a recurrent mechanical survivor requires
breaking a specific return, heat, compatibility or isolation premise,
or changing the constitutive law. For transient viability, test the
reachable strain/density domain against the *relaxed* stiffness as
well as the frozen cone.

**Draft for Binyamin (unsent):** Our causal finite-strain alternatives
still exclude isolated recurrent mechanical structures with retained
heat, even with a permanent spring. At very low density a directional
relaxation instability can precede any loss of the wavefront bound.
What carries away relaxation heat, or prevents continued relaxation
in a returning circulation?
