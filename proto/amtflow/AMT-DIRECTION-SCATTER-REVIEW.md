# Can an escaping peak evade AT80?

## Independent review freeze

Audit [AT80](AMT-DIRECTION-SCATTER.md) under exactly the fixed
bounds of [AT79 §1](AMT-DIRECTION-DECAY.md#1-quantifiers-and-relative-energy).
Analytic only, on the released directional comparison in the specified
bath. Reject a bare field stress source, a first-order velocity cost
in the shape remainder, an unpaid cutoff trace or derivative, or
absorption depending on observation time. Test the origin and both
frequency tails, the actual lab effort, the Duhamel topology and the
Gauss sector. Challenge detector decay with arbitrary translations,
concentration and free radiation. Separate any extra hypotheses from
the claim and identify which stronger conclusions the estimates miss.

## Verdict · passes conditionally

The argument works for physical, Gauss-constrained solutions on
all of spatial ℝ³, with the possibly smaller amplitude threshold
in [AT80](AMT-DIRECTION-SCATTER.md). Use the canonical boost legs
for the rest entries, or transform all entries and their derivative
bounds together. No additional integrability is needed. Below is
an independent check, including a direct route from the spacetime
estimate to the moving-detector result.

### 1. What can be put under a derivative?

Write `a=|h|+|C|`, `Z=|U|+|C|+|K|`. Subtract vacuum **at fixed K**.
In [AT45](AMT-ENTROPY-EXCHANGE.md) both `L−I` and `L⁻¹−I` vanish
quadratically in a. The [directional](AMT-REFERENCE-DIRECTION.md)
commutator is with `exp C−I`. Thus the change of action has factors
of orders `a²|K|²` and `h²|C||K|`, with smooth bounded coefficients.
One metric variation costs at most one material factor, including
the density and shape reactions in [AT47](AMT-ENTROPY-COMMUTATOR.md).
One K variation instead gives an antisymmetric correction R of order
`a²|K|+h²|C|`. The boost mixes the components of R by bounded matrices;
vacuum contributes no velocity correction. In particular this controls
both lab effort differences, including at K zero.

Normalize R so `∂μ(K^{μν}+R^{μν})=0`. By closure, the divergence
of the vacuum stress with lower spatial index i equals

    K_{iν} ∂μ K^{μν} = −∂μ(K_{iν} R^{μν}) + (∂μ K_{iν}) R^{μν}.

The last product costs at most `D₀|R|`. Every correction above
fits `O(|C|+|U| Z)` in the small ball. This is essential: the
energy bound alone would charge a bare `K²` flux on every time slice.
For the material stress, pressure at identity is `n²/2`, and rest
enthalpy at n one is `m+1`. After subtracting constants and linear
acoustic terms the remainder is `O(|C|+|U|²)`. The entropy current
remainder is `((1+h)(u⁰−1),h w)`; its source costs `O(√Q)` since
Q is bounded and temperature bounded below.

For the shape row let `e'_j` be the boost leg, `∂'_j=e'_j·∂`.
Using `u⁰∂u⁰=w·∂w` gives exactly

    L_ij = ∂'_j w_i − w_i ∂'_j u⁰/(1+u⁰).

Thus after symmetrization only `∂t(w⊗w)/2` survives at quadratic
order beyond the spatial strain rate. Differentiating log at identity
and using the projected B transport, the shear row becomes

    dev sym ∇w = ½ ∂μ(u^μ C) − ½ dev ∂t(w⊗w)
                 + O(D₀(|C|+|w|²) + √Q).

The rotation commutator and `C div u` cost `O(D₀|C|)`. This uses
the symmetric row; the analogous antisymmetric product is not a
time derivative of the dyad.

Finally the [mobility](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
gives `√Q` equivalent to the norm of the traceless log-shape
gradient at fixed rest fluxes. Evaluate that gradient at the
actual fluxes, then expand in C. The mechanical contribution is
`μ C/2+O(|C|²)`; the field contribution is bounded by
`c(a|K|²+h²|K|)`. Absorb `|C|²+|C||K|²` locally. This proves
`|C|≤c(√Q+δ |U| Z)` even off equilibrium, without differentiating
the equilibrium graph or assuming the production vanishes.

### 2. Window and absorption

For finite T the cutoff pair is L², so all distributional derivatives
are in spacetime H⁻¹. With `ℒ=A^μ∂μ` and the remainders of AT80,

    ℒ(χU) = ∂μ(χ F^μ) + χ G + χ′(A⁰ U−F⁰).

The last term costs `O(M+‖√Q‖₂)` on two bounded strips. No time
trace of a derivative enters. The squared shear symbol on w is
`|k|²|w|²/2+|k·w|²/6`; at k zero the acoustic time rows control
both entries. Compactness on the unit sphere therefore pays the
multiplier `ρ/√(1+ρ²)` for `ρ²=ω²+|k|²`. It dominates both the
high cutoff and `|k|` times the low cutoff up to constants, including
the overlap. There is no estimate for undifferentiated U near the
joint origin. Spatial L² excludes a constant mode.

Low spatial L⁶ follows by homogeneous Sobolev; low L∞ follows
also by Fourier Cauchy–Schwarz since `∫_{|k|≤2}|k|⁻² dk<∞`.
Thus high times Z costs `δY` and low times Z costs
`c(δ M²)^(1/3) Y` by spatial Hölder. Substitution of the shape
bound gives precisely an absorbable coefficient at fixed M and D₀.
Restrict to `[1,T]` before increasing T; spatial filtering commutes
with χ. The first unit interval costs finite energy times fixed
multiplier bounds.

In fact this already recovers uniform mechanical decay directly.
High U and C are spacetime L² and uniformly Lipschitz (the low
projector has an integrable convolution kernel). Recurrent peaks
would supply disjoint fixed spacetime balls of positive squared
mass. Low U is uniformly Lipschitz in time and in `L²_t L∞_x`,
so recurrent peaks would supply disjoint fixed time intervals
with the same contradiction.

### 3. Scattering and the detector

For `P=(E,H)−X` in lab components take the pointwise majorants

    f=c |h_low|² (|K|+|C|),   g=c (|h_high|²+|C|²)(|K|+|C|).

Split P in proportions `f:g` where their sum is positive and set
both parts zero elsewhere. Their time-integrated spatial L² and L¹
norms respectively cost at most `c M ‖h_low‖²_{L²_t L∞_x}` and
`c δ (‖h_high‖₂²+‖C‖₂²)`. Since L¹ embeds in H⁻² in three dimensions,
the curl source is time integrable in H⁻³. Testing the equation
against backward free evolutions of Schwartz data gives

    ‖S(−t)X(t)−S(−r)X(r)‖_{H⁻³} ≤ c ∫_r^t ‖P(s)‖_{H⁻²} ds,

where S is the unitary vacuum group. This also justifies Duhamel
without assuming square-integrable classical derivatives. Uniform
spatial L² bounds identify the limit as L² by weak subsequences;
interpolation of differences gives every strictly negative order.
Gauss passes by distributional convergence. Without it, a compact
gradient in one slot would be a stationary free counterexample.

Here is a detector check that needs no differentiation of X.
For a fixed smooth compact averaging bump φ, `φ*S(t)X₊` tends
uniformly to zero. Indeed approximate the transverse datum in L²
by smooth annular Fourier data projected transversely. Their waves
are sums with phases `x·k±t|k|`. For `|x|<t/2` integrate once in
radius; otherwise integrate on each sphere about the x axis.
In polar cosine coordinates the azimuthal average has bounded
variation (the angular derivative costs at most an integrable
`(1−cos² θ)^(−1/2)`), yielding `O(1/|x|)` on the fixed annulus.
The approximation error costs at most `‖φ‖₂` times the L² error,
uniformly even at the wavefront. The scattering error costs at
most `‖φ‖_{H¹}` times its H⁻¹ norm.

Mechanical decay and bounded K now give `‖P‖∞→0`. Hence the
averages of `(E,b)` also vanish uniformly. Take a nonnegative
unit bump of radius ε: the difference from the actual field at
its center is at most `c D₀ ε`. First let time tend to infinity,
then ε to zero. This order excludes moving spikes without claiming
a uniform decay rate for the approximate waves.

The conclusion concerns bath entries at arbitrary centers, not
components in frames of unbounded rapidity. A free radiating packet
can retain its L² norm, and bounded L² sequences can escape to high
frequency while converging in H⁻¹. Neither total wave loss nor L²
scattering follows from this argument. The review supplies no
global existence or physical admission for the proposed law.
