# Can nonlinear scalar gradients stabilize a static lump?

## SG1 freeze · analytic only

Extend [SM1](AST-SCALAR-MODE.md) and [SR1](AST-SCALAR-RELAX.md)
to `L=−F(φ,X)−e(s,φ)`, `X=∂μφ ∂^μφ/2`, signature `−+++`, `c=1`.
This is **OURS**, with the same [source gaps](RELATIVITY.md) in tensor,
slip and phase dynamics; no [run admission](../../.tasks/task-shatter-relativity.md).

Predict that positive inertia and causal hyperbolic fronts on a smooth
static solution forbid stabilization by any smooth F, including mixed
φ,X dependence and arbitrary potential. Require a strict compact test
with physical labels, even for nonintegrable potential or label tails,
then check the growing mode with and without finite shear relaxation.
Reject any step needing an unproved infinite-volume dilation or an
off-profile cone bound. Controls: canonical limit, homogeneous bath,
convex gradient correction. Identify which step fails for other fields
or higher derivatives. Exact signs only; no campaigns.

## SG1 result · freeze `334a9e4`

**Yes on every sampled nonzero static gradient.** The contribution of
nonlinearity to the dilation curvature has the sign that makes the
saddle steeper. A potential can balance the first variation but cannot
repair the second. With the stable bath below, the full linear system
has a real growing mode, including for every finite positive relaxation
time satisfying SR1's bounds.

### Local test

Take a smooth static critical point in connected, filled physical
three-space, material at rest. Assume `(s,φ,g=∇φ)` tends uniformly to
`(s∞,φ∞,0)` and the laws are smooth on an open neighborhood of the
closed range, with two-sided perturbations allowed. Keep SM1's
`s, μ=e_s, A=e_ss>0` including at infinity, `B=e_sφ`, `C=e_φφ`.
Write `P=F_X`, `R=F_XX`, `D=F_Xφ`. The scalar stress
`P ∂^μφ ∂^νφ − η^μν F` has divergence `e_φ ∂^νφ` on shell, canceled
by the material. As in SM1, the static equations are

    e_s = μ constant,           div(Pg) = F_φ + e_φ,      X=|g|²/2.

The scalar principal tensor is `Pη^μν+R ∂^μφ ∂^νφ`. Coupling to
displacement through e has one derivative, below principal order.
Require positive scalar inertia P and strict spatial ellipticity
`K=P I+R g⊗g>0` including the limit (hence uniform bounds). For unit n,

    c²(n) = n·K n/P = 1 + R(g·n)²/P.

Thus `0<P+2XR≤P` is necessary and sufficient for this static scalar
block; the ray speeds also obey the bound since `K²≤P K`. Transverse
propagation is luminal. At `X>0` this forces `R≤0`; at zero the symbol
alone says nothing about R. Without positive inertia it only fixes the
sign of `R/P`. Keep `0<sA/μ≤1` for the perfect material or the stricter
[frozen shear test](AST-SCALAR-RELAX.md) with memory. These are tangent
tests, not admission on a nonlinear reachable domain.

### The constrained Hessian

Use displacement ξ, Eulerian scalar increment ψ, `f=−div(sξ)`.
The [lab-density variation](AST-SCALAR-MODE.md#which-equilibrium-and-which-dynamics)
again cancels the second density increment against the conserved label
term. Static background means no time-space kinetic mixing. The forms are

    M = ∫ (μs |ξ|² + P ψ²)
    Q = ∫ A(f+Bψ/A)² + q[ψ]
    q[ψ] = ∫ (∇ψ·K∇ψ + 2ψ b·∇ψ + U ψ²)
    b = D g,                  U = F_φφ + C − B²/A.

Use `L₀=−div(K∇)+U−div b` for the scalar Jacobi operator. The last
divergence is a multiplication term. Equivalently work directly with
the mixed form so no decay assumption on second derivatives is needed.
The square is minimized only for the static test.

### Compact dilation

Assume `∫XP<∞` (equivalently `g∈L²` here). This follows, for example,
from integrable absolute spatial stress anisotropy: the trace-free part
is `P dev(g⊗g)` in relaxed material. A conditionally finite signed
total energy is not that assumption.

Set `d=x·g`. Under evaluation at `λx` of both profiles, the density
derivative is `x·∇s=−Bd/A`. Differentiate the scalar residual
`F_φ+e_φ−div(Pg)` at `λ=1`: the transported residual vanishes, X
gets an extra factor `λ²` and the divergence term another `λ²` from
its two spatial derivatives. Thus locally

    L₀d = 2XD − 2 div(Hg),                H=P+XR.

For a smooth cutoff χ equal to one inside radius a and zero outside
2a, with `|∇χ|≤const/a`, integration by parts gives

    q[χd] = ∫ χ² d L₀d + ∫ d² ∇χ·K∇χ
           = ∫ χ² (−2XP + 4X²R)
             + 4∫ χd H g·∇χ − 4∫ χ XP x·∇χ + ∫ d² ∇χ·K∇χ.

Indeed `g·∇d=2X+x·∇X` and `XDd+H x·∇X=x·∇(XP)`.
This cancels the mixed derivative without assuming separability.
The three errors are bounded by a constant times the annular integral
of XP since `P/2≤H≤P`, `K≤P I`. The limit is at most `−2∫XP<0`
for any nonuniform solution (`A∇s=−Bg`). For `F=ZX+V(φ)` this is
exactly `−Z∫|g|²`. Neither an integrable potential nor a finite norm
of d is required. In particular a differentiated `1/r` tail costs
`O(1/a)` in the errors. Fix a finite a giving strict negativity.

**Independent tail check.** Even `∫_{a<|x|<2a}|g|²=o(a²)` along a
sequence suffices for a compact negative q, without using causality
beyond uniform ellipticity and bounded coefficients. Otherwise suppose
q nonnegative on compact tests. Choose a nonzero translation derivative
`u=∂iφ`; it changes sign since φ tends to the same value at both ends
of each coordinate line. Translation invariance gives `L₀u=0`.
Then `q[χ|u|]=q[χu]=∫u²∇χ·K∇χ→0`. By form Cauchy–Schwarz against
each fixed compact test, `L₀|u|=0` weakly (compact H¹ tests by density).
Local elliptic Harnack forces this nonnegative solution with an
interior zero to vanish identically, a contradiction. This stronger
single-real-field obstruction does not assign a sign to dilation
outside the causal branch.

### Labels and actual growth

For either compact smooth negative ψ take `f₀=−Bψ/A`. Subtract a
distant unit-integral smooth bump scaled to radius l and multiplied
by `∫f₀`. Its square cost is `O((∫f₀)²/l³)`; choose l after ψ.
The corrected f has zero mean, hence a smooth compact flux `sξ`
with divergence `−f` by the [SM1 construction](AST-SCALAR-MODE.md#a-compact-negative-direction-without-differentiating-infinite-energy).
The map `id+εξ` pushes labels exactly, with finite inertia and shear
norm, and zero initial rates preserve zero circulation. No count of
excess labels at infinity enters.

Assume `U∞≥0`. Completing the gradient square gives

    q = ∫ |K^(1/2)(∇ψ+K^(-1)b ψ)|² + ∫ W ψ²,
    W = U − b·K^(-1)b → U∞.

Thus `Q≥−‖W₋‖∞ M/inf P`; shifting by enough M controls the full
`H(div)` flux and H¹ scalar norm. Removing `−∫W₋ψ²` leaves a
nonnegative form, and this term is form-compact by scalar local
Rellich and uniform decay. The [SM1 spectral argument](AST-SCALAR-MODE.md#why-the-negative-spectrum-contains-an-eigenvalue)
therefore yields an eigenvalue `−k²<0`. Its displacement remains
`−∇(Af+Bψ)/(μk²)`. In SM1's weighted mode test replace `−ZΔ+V`
by L₀ and `Zk²` by `Pk²`: the scalar cutoff cost for weight w is
`∫ψ² ∇w·K∇w` (the mixed term cancels). The same small exponential
weight works, giving integrable mode flux and zero net label change.

For relaxed Maxwell shear add `k²M+∫2G k/(k+1/τ)|dev sym ∇ξ|²`
to Q, with [SR1's hypotheses and rate equation](AST-SCALAR-RELAX.md).
The fixed compact trial stays negative for small positive k; the
lower bound above gives positivity for large k. On compact positive
rate intervals shear controls displacement gradients, so the normalized
infimum is continuous by the same bounded near-minimizer estimate and
strictly increasing. At its zero the essential lower bound is `k²`
in M units by the W argument. Hence an eigenvector exists; SR1's
stress reconstruction and excitation pairing use only symmetry and
time-independent M,Q and apply verbatim. Compact initial rates suffice
with no initial memory or heat change. No uniform rate as τ grows follows.

### Controls and exits

* Uniform stable bath has `b=0`, `Q≥0`. For `U∞<0` long compressive
  waves already give negative relaxed stiffness; the localized spectral
  inference needs a separate bath analysis.
* `F=ZX+βX²`, `Z,β>0`, supplies a positive quartic dilation contribution
  but `c²_parallel=1+4βX/(Z+2βX)>1` wherever `X>0`. This fails the
  front test and does not demonstrate a stable solution.
* A positive static `|Δφ|²` term scales as inverse size in 3D and changes
  the Jacobi operator. Its naive spatial dynamics has unbounded high
  frequency speed; a covariant higher-time-derivative completion needs
  its own inertia and mode audit. More powers of X alone do not do this.
* Several scalars with just a positive target metric quadratic gradient
  still have the canonical Derrick scaling. Independent gradient minors
  are different: `|∇φ₁×∇φ₂|²` scales as inverse size, yet vanishes for
  parallel gradients. Plane waves probe rank-one gradient increments,
  not general simultaneous rescalings of a rank-two background; the
  single P,R inference and scalar absolute-value proof no longer apply.
  This is room for a new cone and stability test, not evidence of a
  survivor. Permanent elasticity, hard interfaces and time-dependent
  order likewise lie outside this static relaxed result.
