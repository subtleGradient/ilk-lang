# Does switching off relaxation permit localized reversible waves?

**Switching off heat production does not restore weak localized waves.**
For both forks at `α=1/137`, under the smooth localization assumptions
below, a nontrivial rigid traveler must satisfy **both**

    C/(A+C) < speed² < 1/3,
    sup |∇u_transverse labels| > 1/10.

The first test is independent of amplitude. The second covers **all**
speeds including the precise shear cone, with no smallness required of
the longitudinal label gradient. A nonstatic time-periodic displacement
must have `sup |∇u| > 1/64`. Norms are Frobenius, speeds in units of c.
These are sufficient exclusions, not bifurcation thresholds. Large
periodic profiles and large travelers inside the window remain open.

## Freeze V1 · 2026-12-12

**OURS:** set `f=0`, no heat, in both [minor solids](LAW-INERTIA.md).
On smooth intact full space consider finite relative energy at far
identity, rigid travel `ψ=X+u(X−vt)` and time-periodic displacement.
Keep pressure work and justify dropping only genuine higher-order
null Lagrangians. Do not impose zero label excess.

* Compare integrated kinetic polarization cost to all three spatial
  minor squares. Require an explicit finite-amplitude speed exclusion.
  Challenge the intersonic gap with an independent scaling of transverse
  coordinates and transverse label components. Test whether the two
  identities cover all speeds near rest, including the shear threshold.
* Check fixed-period spatial and amplitude variations for a nonstatic
  periodic exclusion, with explicit tail conditions. Test dilation
  degeneracy against conserved quantities and nonlocalized plane waves.
* Rational controls at `α=1/137`, both forks, oblique and finite
  distortions, a signed indefinite case if present. No campaign;
  unexcluded speeds or amplitudes are not evidence of existence.

## 1. Action, background and tails

This is the deliberate **fully reversible** change to the
[minor energy](LAW-INERTIA.md#5-explicit-finite-strain-existence-check-for-i-a-and-i-b),
not CM's Maxwell law. No evolving metric, heat, interfaces or forcing.
Use `ψ=X+u`, `D=∇u`, `P=I+D`, `h=PPᵀ−u_t u_tᵀ>0`, `det P>0`.
Write `μ=α` or `α/(1−4α/3)`, `w=1+4μ/3`,
`A=w/2−5μ/6`, `B=μ/6`, `C=2B`. For the two rows `A/B=410,406`.
The squared rest shear speed is `g=μ/w=(B+C)/(A+B+2C)`.

Assume smooth full-space solutions with gradients approaching far
identity and rest uniformly (one cycle for periodic motion), finite
relative energy, integrated over one cycle in the periodic case.
Rigid travel means `u=U(X−vt)`; periodic means `u(t+T,X)=u(t,X)`
in the far-medium frame, not periodic modulo drift. All displacement
constants are immaterial. The [relative energy and tail lemma](LAW-MINORS.md#3-static-residuals-and-the-scaling-test)
apply to the spatial part with permanent fraction one. In particular
`D,u_t∈L²`, and after a constant shift `u∈L⁶` in space. For a cycle,
the constant is common since time differences lie in spatial L²;
the spatial L⁶ norm is square integrable in time by Sobolev.

With columns `p_i` of P, define

    S = B|D|² + C|cof P−I|² + A(det P−1)²,
    K = B|u_t|² + C Σ_i |u_t × p_i|² + A|(cof P)ᵀ u_t|².

Here K is kinetic energy, not bulk modulus. The Lorentzian minor
expansion gives action density `S−K` up to sign and null terms;
integrated relative energy is `∫(S+K)`. Specifically the pressure-
corrected static density `B|P|²+C|cof P|²+A(det P)²−w det P+1/2`
minus S is

    2C tr(cof D) − 2(B+2C)[tr(cof D)+det D].

These higher minors integrate to zero by compact gradient approximation
in L² and L³ (bounded D, Sobolev cutoff, then mollify); their variations
are null by compatibility. This step does **not** drop `∫tr D` or
assume that total label excess vanishes. The lab determinant term in
the original subtraction measures conserved label density.

Below, brackets integrate over space for the steady reduced action,
and space and one period for periodic motion. The traveling Euler
equations follow by substituting `∂t=−v·∇` into the divergence law.
All scalings are first variations, justified by multiplying their
generators by a spatial cutoff on radii R to 2R. The density is
quadratic at zero and its first derivatives are bounded by a constant
times `|D|+|u_t|` on the bounded states considered. After integrating
the coordinate derivative of the density by parts, shell errors with
`X∇u` are controlled by the quadratic tail, those with u by
`‖u‖₂,shell/R ≤ const ‖u‖₆,shell` times the gradient tail. Time-end
terms cancel for periodic variations. No finite first moment is needed.

## 2. Two rigid-travel identities

Align axis one with v, `z=|v|²`. Then `u_t=−|v|D e₁`. The simultaneous
scaling `U(X)→ℓ U(X/ℓ)` multiplies the action by `ℓ³`, so
`⟨S−K⟩=0`. Along a pure first-column gradient with longitudinal
component d and transverse vector a this density is exactly

    (w/2)[(1−z)d²+(g−z)|a|²].

Below shear both are positive; between shear and light they have
opposite signs. The full quadratic integrated action at rest has
the corresponding Fourier polarizations with `z` replaced by
`z k₁²/|k|²`. Its sub-shear coercivity alone does not control finite
strain or give a uniform gap at shear.

Split P into blocks

    P = [1+d   rᵀ],     T=I₂+H,      t=det T−1,
        [ a    T ]      E=dT−a rᵀ,   q=d det T−rᵀ adj(T) a.

Here t is a scalar minor, not time. Thus `det P−1=t+q`. Expand
the three sets of squares with the traveling time column:

    S−K = U_a + R_r + J,
    U_a = [B−z(B+C)]|a|² + [C−z(C+A)]|adj(T) a|²,
    R_r = B|r|²+C|adj(T)ᵀ r|²,
    J = B[(1−z)d²+|H|²] + C[t²+|H+E|²−z|E|²]
        + A[(t+q)²−zq²].

In particular the time minors containing the first spatial column
contribute `z C|a|²` and `z A|adj(T)a|²` to K. Omitting them would
change the speed test.

Now take `L=diag(1,ℓ,ℓ)` and vary `U(X)→L U(L⁻¹X)`. The volume
factor is `ℓ²`; a scales by ℓ, r by `1/ℓ`, and d,H,E,q are unchanged.
Removing the already vanishing action gives the second identity:

    ⟨U_a⟩=⟨R_r⟩,             hence ⟨J+2R_r⟩=0.

**Upper exclusion.** At `z≥1/3`, both coefficients of `U_a` are
nonpositive. Therefore `r=0`. For `z>1/3` also `a=0`; at equality
`adj(T)a=0` suffices since `r=0` and `det P>0` imply T invertible.
Each displacement component is now independent of at least one
coordinate and hence zero in L⁶. More generally the same exclusion
holds if `C/(A+C)<z<1/3` and everywhere

    σ_min(T)² > [B−z(B+C)]/[z(C+A)−C].

This gives a speed-dependent required transverse compression.

**Lower exclusion.** For `z<1`, completing squares in E and q gives

    J+2R_r ≥ [B−Cz/(1−z)]|H|² + [C−Az/(1−z)]t²
              + B(1−z)d² + A(1−z)[q+t/(1−z)]² + 2B|r|².

For `z≤C/(A+C)` every term is nonnegative and the first coefficient
is positive. Thus `H=d=r=0`; transverse independence again suffices.
The resulting lower speed is `√(2/412)` or `√(2/408)`, about 0.070,
below the respective shear speeds `√(3/415)` and `√(3/411)`.

## 3. Closing the shear gap without small longitudinal strain

Assume `|[a H]|≤0.1` everywhere. Put `z_* = 1.12 g`. At and above
this split the upper test already works: `σ_min(T)≥0.9` and

    B−z_*(B+C)+0.9²[C−z_*(C+A)] < 0

for both rows. For `0≤z≤z_*`, the lower estimate needs to recover
the potentially negative t term. Two independent controls do that:

1. `t=tr H+det H`, `|det H|≤0.05|H|`. Integrated transverse
   compatibility gives `‖tr H‖₂≤‖H‖₂` by Fourier projection, so
   `‖t‖₂≤1.05‖H‖₂`.
2. Put `l=q+t/(1−z)`. Since `|det T|≤1.15` by the Frobenius
   bound on H and `|adj(T)a|≤0.11`, one has
   `|t|≤|l|+1.15|d|+0.11|r|`. Weighted Cauchy–Schwarz gives

       (1−z)[(A/B)l²+d²]+2|r|² ≥ 0.70 t²,

   since `(B/A+1.15²)/(1−z_*)+0.11²/2 < 10/7`.

In units of B the H coefficient exceeds 0.97, and `Az/(B(1−z))`
is below 3.37. Hence the integrated lower bound dominates
`B(0.97/1.05²+2+0.70−3.37)⟨t²⟩` with a strictly positive factor.
Thus t vanishes and the original square bound forces `H=d=r=0`.
This argument does not divide by the shear detuning. It also shows
why the sign of the pure transverse coefficient alone is insufficient:
at `z=g`, `T=diag(1,h)` and `a=e₁` in the transverse block, it flips
as h crosses one.

## 4. Periodic profiles at fixed period

For a lab-periodic solution vary `u(t,X)→ℓ u(t,X/ℓ)`. The spatial
gradient stays fixed while the time column gains ℓ, so

    3⟨S⟩=5⟨K⟩.

Independently vary `u→ℓu` and denote differentiation at one by a dot.
Then `⟨Ṡ−K̇⟩=0`. The linearized amplitude identity would require
equipartition instead. The following explicit error bounds quantify
how far from rest these identities can first be consistent.

For `δ=sup |D|≤1/64`,

    |Ṡ−2S| ≤ 2δ·22 S,          |K̇−2K| ≤ 2δ·5 K.

Indeed, for each weighted vector of minors m the error is
`2m·(ṁ−m)`. For the spatial cofactor increment the residual is
`cof D`, and for the determinant increment `tr(cof D)+2 det D`.
Use `|cof D|≤|D|²`, `|tr(cof D)|≤|D|²` (expand the principal
minors), `|det D|≤|D|³`. The weighted residual norm is at most
`δ |D| √[C+A(1+2δ)²] ≤ 22δ √S`. For the time minors the residual
comes from differentiating the spatial factors alone: the cross
products cost at most `δ|u_t|` in combined norm and the cofactor
costs at most `4δ|u_t|` by its linear plus quadratic expansion.
Use `K≥A(1−δ)⁴|u_t|²` to obtain the second bound. No additional
small-velocity expansion was used.

Consequently `0.8⟨S⟩=2⟨S−K⟩≤2δ(22+5·3/5)⟨S⟩<0.8⟨S⟩` if S is
nonzero. Thus both energies vanish. At arbitrary amplitude the
two integral equalities remain necessary, but this bound loses sign.

## 5. Scale and possible charges

The exact spacetime symmetry of the **equations** is
`u→ℓ u(t/ℓ,X/ℓ)`: all first derivatives, admissibility and local
stress are copied at scaled arguments. A period grows by ℓ, a
velocity is unchanged. This is not an allowed fixed-period variation;
one cannot set the spacetime action to zero that way. There is no
intrinsic radius or period in these cold equations.

Energy and momentum conservation, label translation symmetry and
the identically conserved label-volume current survive. For example
the displacement action `K−S` has conjugate `π=∂K/∂u_t`; spatial
translation gives integrable wave momentum `∫Dᵀπ` up to sign
(`D,π∈L²`). Its conservation uses vanishing boundary flux, as for
the relative energy. The label shift charge `∫π`, absolute momentum
relative to background and label excess `∫(det P−1)` need separate
tail checks. All these first-derivative integrals scale as `ℓ³`
when defined; angular moments gain another ℓ. Fixing a nonzero
charge can distinguish scaled copies of a given shape, but gives
no preferred charge or proof of a minimizer. The virial variations
are local tests of the equations, not constrained minimizations.

As a control, a single plane phase with any smooth transverse
waveform at speed `√g` or longitudinal waveform at speed one solves
the equations while admissible: all minors are affine along a
spacetime rank-one perturbation, so the phase flux derivative is
the constant rest acoustic pencil on that polarization. Such waves
have infinite transverse extent. Their free wavelength is consistent
with dilation, not a localized counterexample.

## Replay · freeze `1409441`

```sh
tools/ilk-remote --lane amt-inertia --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/law_reversible_check.py -v
```

2026-12-12 · cake · [exact controls](shatter/law_reversible_check.py).
**3/3** initially and **3/3** after strengthening the analytic bounds.
Direct Lorentzian Gram jets versus block expansion and conjugation,
finite and oblique gradients, opposite intersonic signs, transverse
stretch reversal, rational margins for both forks, fixed-period
and amplitude variations. The localization limits are analytic.
