# Can a recurrent heated spot confine light?

**Not in an isolated lab-periodic return with nonnegative total label
excess**, under the positive-stiffness hypotheses below. Static stored
heat can remain. With no label sign, an independent Maxwell identity
requires a sufficiently strong spatial variation of the optical metric
or failure of a timelike pattern frame. For material at rest and compact
heat, even that variation cannot bind a finite-energy periodic field.
General moving or label-deficient returns are not settled.

## Freeze · 2026-12-12

Before checks or code. Study [AST-HEAT](AST-HEAT.md) on smooth intact
full space with isolated boundary conditions, cold far rest, positive
heat denominator and the reciprocal memory rate. Both SC-1 masses.
No launch or physical simulation.

* Test period returns, including translation, by retained heat balance.
  Expect zero total conjugate force, **not** isotropic memory. Recover
  [SC-1 recurrence](SC1-RECURRENCE.md) only where justified.
* Seek a signed total lab virial after label subtraction, retaining
  the Maxwell trace defect and testing the negative label budget and
  drift loopholes. Use equilibrium to constrain Maxwell principal
  stresses; try to defeat a sign claim with anisotropy or boosts.
* Independently use the source-free Maxwell dilation identity to seek
  a field-only exclusion or necessary threshold without a label sign.
  Separate static geometry from time-dependent recurrence. Require
  explicit tails, positive-domain restrictions and controls against
  inferences from pointwise equilibrium alone.
* Analytic argument and exact rational controls only. Preserve failures,
  conditional cases and the distinction between an obstruction and
  existence. Parent owns cold focusing.

## 1. What a return switches off

Use the reciprocal [AST-HEAT law](AST-HEAT.md) in its regular domain
with `c(χ)≥0`, `c(0)=0`, positive thermal denominator, positive memory
mobility, `α=1/137`, `m₀=1/2` or 1. Require smooth compatible spacelike
labels, no boundary, drive, singularities or sources. In the η far-rest
frame let the physical state recur after time T up to translation vT.
Write `u=(Γ,q)`, `y=x−vt`, and use period means in integrals. Require
integrable retained heat `sχΓ` over a period and vanishing shell flux.
For the virials require integrable deviations of the relevant currents
and integrable work terms, or explicitly vanishing cutoff errors. Smooth
cutoffs in y suffice: gradients cost `1/R`, multipliers grow at most
as R on the shell. There is no assumed cancellation of label deficit.

Integrate `∂·(sχu)=2s tr(A²)/(μτ d)`. End terms cancel, so `A=0`,
`Dγ=Dχ=0`. The same implication holds on finite slabs for strong
returns of the total heat integral at arbitrarily late times with no
escape through infinity. The period virials below require their own
endpoint cancellations. **Do not conclude `Y=I` in a field.**

If F vanishes, [the field-free proof](SC1-RECURRENCE.md#3-a-second-divergence-excludes-both-expansion-and-rotation)
does apply: `Y=I` and transported memory imply zero shear rate, the
kinematic divergence excludes expansion and rotation, and far rest
gives `u=(1,0)`, `s=1`. Require also that proof's squared-velocity
shell bound. Static heat is allowed, but a nonzero shift per period
excludes even a localized static heat spot. With fields, neither the
zero-shear step nor the original R1 heat source is valid.

## 2. A signed total virial

Let `J=T_total−T_far`, `n=sΓ−1`, `N=∫n`, `E=∫J⁰⁰` (not the positive
relative energy). By the [moving momentum identity](AMT-LOCALIZE.md#1-lab-identities-for-moving-candidates-l1)
and symmetry,

    V = tr₃ J − 3n,             ∫V = |v|² E − 3N.

**Claim:** V is nonnegative at zero production if the frozen static
mechanical stiffness after Maxwell reduction is strictly positive in all
directions. Equality requires `s=1, u=(1,0), Y=I, F=0`. This leaves
heat free. Only one pair of transverse stiffness tests is needed below.
The difficult part is that the lab spatial Maxwell trace can be negative.

### Field bound in an arbitrary lab

Use `H=PᵀγP` in material rest, `B=s^(2/3)H⁻¹` similar to Y,
`μ=αs²`, `Φ=(tr B−3)/2`. Write `D=c(χ)s^(2/3)` (not a derivative).
In B axes let `y_i` be its three positive eigenvalues, product one;
`w_i=y_i/(y_i+D)`, `f_i=1−w_i`. These are the eigenvalues of the
inverse spatial optical metric and its deficit. Below `T_f` includes
the volume factor of [AST-HEAT](AST-HEAT.md#2-reciprocal-work-not-a-passive-optical-display).

If `D=0` the Maxwell lab spatial trace equals the lab field energy.
If the field vanishes the trace is zero. Otherwise `A=0`, conjugated
by P, makes `μB+c T_f^spatial H` scalar. Hence the spatial field stress
is diagonal in these axes. In the optical orthonormal frame the Maxwell
principal pressures are `t_i=(W,λW,−λW)` for `W=T_f⁰⁰>0` in material
rest, `0≤λ≤1`. The flux lies on axis 1 with magnitude `W√(1−λ²)`.
These follow by diagonalizing `W I−κV(EEᵀ+BBᵀ)` in optical field
components; the latter B here denotes magnetic field only. Transforming
back gives η-rest pressures `w_i t_i`, flux magnitude
`W√(w₁(1−λ²))`, and

    μ y_i + f_i t_i = K                     (same K on every axis).

Put `(a,b,c)=(y₁,y₂,y₃)` in the remainder of the bound. From
[transverse stiffness](AST-HEAT.md#3-why-the-strain-obstruction-does-not-apply)
for normal 1 and polarization j we need `μa>W w₁ f_j`, hence
`K<μ(a+y_j+D)` for j=2,3. Since `t_j=(K−μ y_j)(y_j+D)/D ≤ t₁`,
subtracting the two quadratics gives `a≤y_j`. Also

    μ(c−b)=λW(f₂+f₃),       μ(b−a)=W(f₁−λ f₂).

Thus `a≤b≤c`. The field is not stress-free even when production stops.
Optical tracelessness gives the **η trace defect** in any lab:

    tr₃ T_f(lab) = W_lab − W[f₁+λ(w₃−w₂)].

For any boost `W_lab/W ≥ L`, where L is the positive root of
`L²−f₁L−w₁λ²=0` (take the larger root). Indeed `λ≤L≤1`;
subtract `L(1−|β|²)` from the boosted numerator

    1 ± 2β₁√(w₁(1−λ²)) + w₁β₁² + λ w₂β₂² − λ w₃β₃².

The transverse coefficients are nonnegative and the first-axis square
is perfect since `(1−L)(w₁+L)=w₁(1−λ²)`. Thus `L−f₁≥λ² w₁`.
Only `λ>0, w₃−w₂>λ w₁` can give a negative spatial trace.

In that case the two equilibrium differences give
`λ=(c−b)f₁/[(c−a)f₂+(b−a)f₃] ≥ (c−b)/(b+c−2a)`. Substitution yields

    D²(b+c−3a) > abc + 2a²D,    hence b+c>3a and D>a

using `bc≥a(b+c−a)`. Even dropping the positive boost remainder, the
loss is bounded by

    λW(w₃−w₂) = μ(c−b)²/(b+c+2D) ≤ (5/4) μ(a+b+c−3).

For the last inequality put `x=a/(b+c)<1/3`, `z=(c−b)/(b+c)`,
`t=(1−z²)^(1/3)`. Replace D by a and divide by `b+c`. Since `abc=1`,
it suffices that `k(1+x)−1/(1+2x)+t³/(1+2x)−3k(x/4)^(1/3)t≥0`
for `k=5/4`. Minimizing the cubic on `t≥0` leaves
`k(1+x)−1/(1+2x)−√(k³x(1+2x))`. The first two terms together are
positive; squaring against the radical and clearing denominators gives
`4−5x+230x²−300x³−600x⁴>0` on this interval. In sum,

    tr₃ T_f(lab) ≥ −(5/2) μ Φ.

### Pay for that negative trace

Write `r=Γ−1`, `δ=s−1`. Boosting the material current gives

    V = V₀ + μ[3Φ+2Φ|q|²−qᵀ(dev B)q] + tr₃ T_f(lab),
    V₀ = (3/2)(δ+2sr/3)² + s(m₀+χ+s/3)r² + s(2m₀−1+2χ)r.

For `y=max y_i`, `y−tr B/3−2Φ ≤ min(2,4√Φ)`. The first bound
uses `y≤tr B`; for `y≤4`, `2Φ≥y+2/√y−3≥(y−1)²/(2y)` gives the
second, and for `y>4` the first suffices. Apply the two bounds to
`|q|²=r²+2r` separately. Completing the square in `√Φ` yields

    V ≥ V₀ + μ[Φ/2−2r²−8r√Φ] ≥ V₀ − 34μ r² ≥ 0

because `34α<1/3`. Equality needs `r=δ=Φ=0`; an isotropic optical
metric at rest then gives positive spatial trace for every nonzero field.

**Consequences.** A nontrivial field return needs **strictly**
`3N<|v|²E`. Stationary or lab-periodic confinement therefore needs
a net label deficit. For a compact displacement of the identity, the
Jacobian boundary identity gives N zero. A finite excess or deficit
is conserved with vanishing label flux; local rarefaction alone does
not supply a global deficit. Do not infer N zero from pointwise far
rest, or from a finite observation window. A moving pattern can retain
the `|v|²E` term.

## 3. Independent field-only obstruction

No label sign or memory equilibrium is needed here. Use the optical
Maxwell balance and `X=(0,y)`, `K=(1,v)` in the lab:

    ∂_μ(T_f^μρ m_ρν X^ν) = ½ T_f : ℒ_X m
      = ℰ_K + ½ T_f : (y·∇m),        ℰ_K=−T_f^0ρ m_ρν K^ν.

The second equality uses **m** tracelessness, not η tracelessness.
If K is future m-timelike, `ℰ_K>0` on nonzero field by Maxwell energy
positivity. Periodicity and localization imply

    ∫ ℰ_K = −½ ∫ T_f : (y·∇m).

Thus confinement requires the field-energy-weighted mean of
`−T_f:(y·∇m)/(2ℰ_K)` to equal **one**. A strict upper bound below
one excludes it, independent of the material deficit. Pure conformal
variation supplies no work here. For example, at material rest with
`v=0`, spatial metric M, a sufficient exclusion is
`‖M⁻¹/²(y·∇M)M⁻¹/²‖_*<2` everywhere (sum of singular values), since
optical-frame principal pressures have magnitude at most W. Failure
of the bound is not evidence of trapping. With `χ=0` everywhere,
m is flat and no subluminal period return can carry a localized field.

### Stronger at material rest with compact heat

If `u=(1,0)` throughout, compatibility and zero production make Ψ,
γ and χ static. For smooth compact heat the metric is ultrastatic,
`−dt²+M(x)`, exactly Euclidean in space outside a ball. For a lab-periodic
finite-energy Maxwell field, each nonzero temporal Fourier mode obeys
the spatial Hodge Laplacian equation `Δ_H f=ω² f` on the electric and
magnetic forms (apply Maxwell twice). Exterior Cartesian components
solve Helmholtz and are square integrable, hence vanish by the exterior
Rellich lemma. Weak unique continuation for the Hodge Laplacian
(smooth elliptic system with scalar principal part) propagates that
zero throughout connected space. The zero mode consists of closed
and co-closed spatial one-forms after dualizing the magnetic form.
On full ℝ³ each is an exact gradient; test its divergence equation
with a squared cutoff times its potential minus its shell mean.
Uniform ellipticity and the annular Poincaré inequality bound interior
Dirichlet energy by a constant times the vanishing shell energy. Thus
the static field also vanishes. This argument does not apply to a
time-dependent medium, an imposed reflecting wall or nontrivial topology.

## 4. Controls and limits

[Algebra](shatter/ast_heat_return.py) · [checks](shatter/ast_heat_return_check.py)
· freeze `2f49a09`. Three exact checks passed on tosh in 0.025 s.
They test local identities, not recurrence or the spectral theorems.

* A genuine **negative** Maxwell trace at zero production:
  `s=1/8, χ=48, P=I/2, γ=diag(2,2,1/4)`, pure axial magnetic
  field with `W/μ=350/171`. Then `w=(1/25,1/25,1/4)`, `λ=1`,
  and `tr₃ T_f/W=2/25−1/4`. A second null-field control has
  `γ=diag(4,1/2,1/2)`, `χ=8`. Both have positive denominator and
  pass stiffness and cone bounds for both masses, despite nonzero
  old R1 loss. These are local states only.
* Two first-pass checks failed. The crude half-shear stiffness bound
  missed the null example (`1/70144 < 7/315648`). Completing the
  [acoustic square](SC1-CONE.md) with its full longitudinal coefficient
  gives the stronger factor `1−25α tr B/[9(1−3α)+20α tr B]` instead
  of 1/2. Also, solving the equilibrium differences for arbitrary
  eigenvalues can give `λ>1`; such rows are not Maxwell states and
  fail the transverse stiffness test. They remain rejection controls.
* The checks compare boosted full stresses to the relative identity
  and differentiate the moving dilation multiplier including its
  time derivative. The total and optical virials have different
  hypotheses. Neither establishes decay rates, stability or absence
  of long transients. General moving, strongly varying hot geometry
  with a permissive label budget remains open.

```sh
tools/ilk-remote --lane amt-split-resume --no-merge tosh -- nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 ilk-python proto/amtflow/shatter/ast_heat_return_check.py
```
