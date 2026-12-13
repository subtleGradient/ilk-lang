# Does the static scalar saddle actually grow?

## SM1 freeze · `fb77b51` · analytic only

Test **OURS/PROPOSED**, a distinct canonical real scalar and cold
compressible perfect material with local rest energy `e(s,φ)`, in flat
physical spacetime. This changes the [source channels](AST-SCALAR-TAIL.md);
no shear, memory, slip or phase dynamics supplied, hence no
[run admission](../../.tasks/task-shatter-relativity.md).

Predict a growing linear normal mode for a smooth nonuniform static
critical point in an infinite, stable bath. Require a physical constrained
negative test, positive kinetic metric and proof below continuous spectrum.
Attack with a massless `1/r` tail, label conservation, circulation, state
bounds and zero-frequency bath modes. Reject the normal-mode inference
if any step fails; distinguish instability of the bath itself. Control:
homogeneous stable bath must give no growth. Exact signs, no fit or run.

## SM1 result · yes, with explicit interior and bath hypotheses

There is a **finite-inertia exponentially growing eigenmode**. It need
not be the dilation. In fact the argument needs neither finite excess
label count nor integrability of the separate local energy terms.
Finite scalar gradient energy suffices for the localization step.

### Which equilibrium and which dynamics?

Use `c=1`, signature `−+++`, action density
`−e(s,φ)−Z ∂μφ ∂^μφ/2`, `Z>0`, with conserved current `s u` generated
by material maps. The field equation is `Z □φ=e_φ`; the gradient
stress has divergence `e_φ ∂^νφ`, opposite the material exchange.
With `p=s e_s−e`, projected force balance gives
`e_s a=−∇⊥ e_s` (the explicit scalar force cancels the corresponding
term in `dp`). Thus on connected, filled three-space at rest,

    e_s = μ constant,             Z Δφ = e_φ.

Take smooth states tending uniformly to a constant bath, smooth law on
an open neighborhood of their closed range, `s, μ, A=e_ss` strictly
positive including the limit. Require the physical branch
`0<s A/μ≤1` (local rest sound speed squared; scalar front speed one,
coupling lower order in displacement and scalar). Assume admissible
two-sided small perturbations; a hard state boundary requires its own
test. Write `B=e_sφ`, `C=e_φφ`, `V=C−B²/A`; require `V∞≥0`.
No radial symmetry. If φ is constant, `A∇s=−B∇φ` forces uniformity.

Let ξ be material displacement, ψ the Eulerian scalar increment and
`f=−div(s ξ)` the first density increment. Lab density `D=γs` is the
pushforward of the label measure; `s=D√(1−v²)`. Adding `μD` to the
action changes no compact material variation. At rest this cancels
the coefficient of the second lab-density variation, **not** the
velocity term from proper density. The quadratic action is
`[M(∂t ξ,∂t ψ)−Q(ξ,ψ)]/2` integrated over time, where

    M = ∫ (μs |ξ|² + Z ψ²)
    Q = ∫ [A(f+Bψ/A)² + Z|∇ψ|² + V ψ²].

There is no velocity-linear term. Variation gives

    μ ξ_tt = −∇h,       h = A f + B ψ,
    Z ψ_tt = Z Δψ − C ψ − B f.

Minimizing the square is a trial-state device only. Imposing `h=0`
throughout evolution would remove the acceleration needed for growth.

### A compact negative direction without differentiating infinite energy

Set `d=x·∇φ`. Differentiating the equilibrium equations gives
`(−ZΔ+V)∂iφ=0`, hence `Ld=−2ZΔφ` for `L=−ZΔ+V`.
Cut off with `χ=χ₀(x/R)` smooth, one inside R and zero outside 2R.
Integration by parts gives

    ⟨χd,Lχd⟩ = −2Z ∫ χ² d Δφ + Z ∫ |∇χ|² d²
              = −Z ∫ χ² |∇φ|² + O(Z ∫_{R<|x|<2R} |∇φ|²).

Indeed in the first integral integrate Δ once and use
`∇d·∇φ=|∇φ|²+x·∇|∇φ|²/2`; all cutoff errors have bounded
`|x||∇χ|`. The limit is strictly negative. For `φ−φ∞~b/r`
with differentiated asymptotics, the error is `O(1/R)` even though
`∫(χd)²` grows linearly. Fix **one finite R** giving strict negativity.

Take `ψ=χd`, `f₀=−Bψ/A`, `m=∫f₀`. Subtract from f₀ a smooth bump
`m l⁻³ ρ(x/l)` of unit-normalized shape supported at `l<|x|<2l`,
`l>2R`. The square costs at most `sup A · m² l⁻³ ∫ρ²`. Choose l
after R; no uniform bound on m as R grows is needed. The resulting f
has zero integral and is `−div(s ξ)` for smooth compact ξ: solve
`div F=−f` in a larger ball by the compact-support divergence lemma
(Bogovskii on smooth mean-zero test functions), then divide by s.
Inertia may be large but finite. The small map `id+εξ` is a
diffeomorphism, preserving labels exactly and positivity for either
sign; start at zero velocity and scalar rate. This also preserves zero
circulation. No reservoir supplies labels or does work.

### Why the negative spectrum contains an eigenvalue

Use the Hilbert norm M and form domain `sξ∈H(div), ψ∈H¹` on all
space. Compact smooth pairs are a core by cutoff and mollification
in the flux variable. The form is closed and bounded below: adding a
large multiple of M makes its norm equivalent to the domain norm by
the bounded coefficients and uniform positive weights. The associated
self-adjoint operator H generates `q_tt=−Hq`, `q=(ξ,ψ)`.

Replace V by its positive part. This gives a nonnegative operator;
the removed form `∫V₋ ψ²` is compact relative to its shifted form
norm by local Rellich compactness **on ψ only** and `V₋→0` uniformly
at infinity. Thus essential spectrum cannot extend below zero
(equivalently an orthonormal sequence in a spectral band below
`−δ<0` would be form-bounded, weakly null, and lose its entire
negative term). This avoids assuming compactness of vortical
displacements. The strict negative quotient therefore forces an
eigenvalue `−κ²<0`. Neither the acoustic continuum nor the infinite
kernel `div(sξ)=0, ψ=0` obstructs it.

The mode `exp(κt)q` has `ξ=−∇h/(μκ²)`, so its velocity carries
no forbidden circulation and its scalar is nonzero. Even the compact
zero-rate initial test has nonzero projection onto growing `cosh`
motion. For a direct check of the mode's labels, eliminate ξ:

    −div((s/μ)∇h) + κ² h/A = κ² B ψ/A,
    −Z Δψ + (V+Zκ²)ψ = −B h/A.

Here h is in H¹ by the mode equation. Both variables decay in
exponentially weighted L²: test with `W² h/κ², W² ψ` respectively,
`W=exp(α min(|x|,N))`. Cross terms cancel; completing gradient
squares costs at most `α² W²[(s/μκ²)h²+Zψ²]`. Small positive α
leaves strictly positive masses outside a fixed ball, whose interior
cost is bounded independently of N. Send N to infinity. Thus f and
sξ are integrable and `∫f=0` by cutoff. With smooth uniformly
bounded coefficient derivatives, local elliptic estimates also give
bounded smooth increments; these regularity bounds follow here by
local implicit inversion of `e_s=μ` near the bath and elliptic
bootstrapping of the static scalar equation. Growth is a linear
prediction, not continuation beyond the admissible state domain.

### Controls and limits

Uniform stable bath: Q is nonnegative, including at `V∞=0`.
If `V∞<0`, the homogeneous longitudinal Fourier stiffness determinant
is `s² A |k|² (Z|k|²+V∞)`; long waves already grow. A negative
test then need not identify a localized eigenmode. Positive local
energy and causal fronts alone do not imply bath stability. Conversely,
`V≥0` everywhere forbids the hypothesized nonconstant equilibrium
by the compact identity itself.

This excludes linear stability for the stated static branch, not
moving or time-dependent structures. Vacuum, interfaces, vanishing
bulk stiffness, extra advected constraints, derivative couplings or
gyroscopic backgrounds require a new action or domain analysis.
No lifetime, nonlinear endpoint or formation from ordinary rest follows.
