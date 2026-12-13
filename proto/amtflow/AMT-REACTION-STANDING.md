# Do opposite light modes force hidden long-wave work?

## Freeze AT164

Generalize [AT163](AMT-REACTION-DOUBLET.md) to passive
causal extensions with two transverse polarizations and
both light signs. Test destructive interference in the
primitive, the skew and the quadratic load. Require finite
energy localized packets, quantitative loss of observability
on fixed time windows, and distinction between finite-jet
work and unstable or nonlocal inference. Test compact
preparability separately. Analytic only.

## Result · even compact packets can hide order-one work for a fixed window

For a two-polarization light branch in both directions,
the issue in [AT163](AMT-REACTION-DOUBLET.md) is general
under the assumptions below. Unit energy can coexist with
arbitrarily small measured skew **and** integrated scale
load on any fixed time window. This excludes a uniformly
stable cold work readout in the specified norms, not
uniqueness from noiseless full history.

### 1. State and observation assumptions

Use the finite passive energy-normalized extension of
[AT162](AMT-REACTION-LIGHT.md). On an open low-frequency
cone of spatial Fourier vectors p assume two independent
physical polarizations at each of `ω=±k`, `k=|p|`, and
allow their linear superpositions. This includes branches
proved exactly light by AT162 wherever its saturation
argument applies; the open cone is an explicit hypothesis.
Take physical subspaces measurable, with negative spatial
frequencies compatible with real fields. The light states
are in `ker H₀` with `A(p)x=±k x`, `A(p)=k A(p/k)`.
For example this follows for the saturated blocks of AT162.
There is no such claim for an isolated accidental frequency
crossing.

Let `r=R X` be a bounded constant linear readout of the
energy state X, `b=curl r`, `e=r_t` (or its transverse
part). Include the entire specified quadratic load
`aD=|r|²+|e|²`, with the symmetric coefficient fixed by
that load in the rest bath. This does not address another
load channel that independently reads the hidden energy.
No derivative-free primitive rate on the extension is
assumed. Normalize total squared state norm to one.

### 2. Cancel the primitive, not the energy

For each p the two sign spaces are orthogonal by
self-adjointness of A(p). Their sum has dimension at least
four, whereas R has at most three rows. Choose a unit
vector x in their sum with `R x=0`. Measurable choices
suffice: project the coordinate vectors onto this kernel
and normalize the first nonzero projection. Multiply by
an L² envelope in the cone on `κ/2<k<κ`, using a small
angular sector and its conjugate opposite for reality.
This is a finite-energy realization, not a plane wave.

On that sum write `U=A(p)/k`, so `U²=I`. The solution is

    X̂(t)=[cos(kt) I−i sin(kt) U] X̂(0),
    r̂(t)=−i sin(kt) R U X̂(0).

The state norm stays one. For `|t|≤T`, Plancherel gives

    ‖r‖₂≤‖R‖ κ T,    ‖e‖₂≤‖R‖ κ,    ‖b‖₂≤‖R‖ κ² T,
    a‖D‖₁≤‖R‖² κ² (1+T²).

Every additional spatial or temporal derivative of e,b
costs at most another κ relative to the common bound
`‖R‖κ` (use the unsimplified sine and cosine). Every
positive-order derivative of r is `O(κ)` for `κ≤1`.
By the product rule and Cauchy–Schwarz every fixed jet of
D has L¹ norm `O_T(κ²)`. The estimates hold uniformly
over the window. The load itself stays small even for
`T=o(1/κ)`. The sign spaces cannot cancel in energy.

### 3. Compact instead of band limited

For this strengthening assume the physical initial
constraints are a finite constant-coefficient differential
system `C(p) X̂=0` sufficient for propagation. Include
any derivative definitions. The following stacked matrix
is polynomial in p:

    C(p),   C(p)A(p),   H₀,   H₀ A(p),   A(p)²−|p|² I,   R.

Its kernel is nontrivial on the open cone by §2, so all
full-column minors vanish identically. Gaussian elimination
over rational functions followed by clearing denominators
gives a nonzero polynomial kernel vector P. For a real
system it can be chosen with `P(−p)=conj P(p)` by taking
the sum with its reflected conjugate or i times their
difference. For this argument `H₀` can equivalently be
written as the real source matrix `−i H₀`.

The extra rows matter: `A(p)²x=k²x` alone does
not guarantee `A(p)x∈ker H₀`. The rows `H₀ A(p)`
also vanish on both sign spaces. Thus the span of P and
A(p)P supports exactly the evolution of §2 for all p.
The rows `C(p)A(p)` ensure the constraints on that span.

Apply this polynomial spatial operator to
`L^(−3/2) φ(x/L)` for a real nonzero smooth compact bump
φ, then normalize the state. If the lowest homogeneous
degree of P is j, its unnormalized norm is asymptotic
to a positive constant times `L^(−j)`: after changing
variables to `Lp`, the leading polynomial times `φ̂`
has nonzero norm and the finitely many higher degrees
decay faster. Similarly the normalized Fourier norm
weighted by `k^m` is `O(L^(−m))` for each integer m
nonnegative. The §2 bounds therefore hold in big-O form
with `κ=1/L` even without a frequency cutoff. These
starts are smooth and compact and propagate within the
unit cone by the passive energy estimate. They need not
be accessible from a particular external drive.

### 4. What this rules out

Any fixed finite sum of squared L² skew jet norms and
L¹ load jet norms, maximized over the window, tends to
zero. A continuous energy readout at zero in these data
norms cannot give one on all these states and zero on
vacuum. For example bounded quadratic local skew work
and linear load work cannot account for the full norm.
This does not exclude an inverse derivative, growing
observation time, singular readout, or a preparation
constraint eliminating one of the independent amplitudes.
The work in question is the positive extension energy;
if some modes are pure bookkeeping, their physical status
must be decided before requiring that energy to be read.
The launch, frequency window and detector refer to one
bath transported under joint boosts. Analytic deduction
after `925c1a4`.
