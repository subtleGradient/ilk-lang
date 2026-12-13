# Can a single internal rotation bind the wedge fields?

## WR1 freeze · analytic only

Take the exact [W2 return hypotheses](AST-WEDGE-RETURN.md), including
full relaxation, and the [WC1 law and strict cone](AST-WEDGE-CONE.md).
In the η far-rest frame (`c=1`) test `φ+iψ=exp(iωt) f(x)` on R³,
real ω, finite energy, including `2/5 ≤ sup a < 1` and pointwise
strict states without a uniform margin. This rotates field values,
not material parcels. W2 removes scalar exchange at material rest;
keep both area terms in the conserved field energy and variation.

Predict exclusion for real f by flattening the radial stiffness and
testing positive Helmholtz energy. Attempt complex f without a global
phase or compact support. Check the spatial symbol against WC1,
nodes, zero frequency and the free limit. Require explicit tail and
continuation hypotheses; a linearized radiation picture alone fails.
Exact identities only. This tests OURS, with the [source gaps](RELATIVITY.md)
and [physical admission](../../.tasks/task-shatter-relativity.md) open.

## WR1 result · freeze `8561b40`

**Only zero survives for real profiles, or for complex profiles with
bounded spatial gradient.** The latter includes uniform far rest of
the first-order field state. If only the values tend uniformly to zero,
smoothness and finite energy alone do not by themselves give that
gradient bound by Sobolev embedding; the unbounded-gradient complex
case is open here. Neither result prescribes a decay rate, symmetry,
sign, phase lift or compact support.

### Reduction and the two different thresholds

Zero frequency is static and W2 already kills it. Otherwise write
`k=|ω|`, `λ=κk²`, regard f as a real pair, set `p_i=∂ᵢf`,
`W_ij=det(p_i,p_j)` and `C(p)=κ Σ_{i<j} W_ij²/2`.
In the rotating basis `v=ωJf` and `F₀ᵢ=−ω f·p_i`. The energy gives
`f ∈ H¹` and `W ∈ L²`. The negative action per period divided by the
period has density

    (|p|² − λ Σ_i (f·p_i)² − k²|f|²)/2 + C(p).

The residual rotates with the fields by covariance of the sourceless
equations, so rotating test variations see every component. Thus

    div P + b = 0,
    P_i = (I−λffᵀ)p_i + C_{p_i},    b = k²f + λ Σ_i (f·p_i)p_i.

For spatial covector n and polarization z the symbol form is

    |n|² (|z|²−λ(f·z)²) + κ Σ_{i<j} det(z,n_i p_j−n_j p_i)².

It is strongly elliptic exactly for `λ|f|²<1`: take `z=f` and n
parallel to the vector with entries `det(f,p_i)` (arbitrary if zero)
for necessity. WC1 instead requires

    λ (Jf)ᵀ (I+κppᵀ)⁻¹ Jf < 1.

These agree for a fixed real line in field space. But at a jet
`f=(A,0), p₁=(0,L), p₂=p₃=0`, WC1 allows `1≤λA²<1+κL²`.
The branch condition also needs `|A|<1` through a cycle, compatible
for sufficiently large k. This is a local distinction, not a solution.
The elliptic tail exists regardless, since f tends to zero. If f
vanishes on an exterior region, it vanishes everywhere: at each
boundary point of the open zero region f and p vanish, and nearby
the analytic quasilinear system is strongly elliptic. Interior analytic
regularity (Morrey's analytic elliptic systems theorem) and the identity
theorem extend the open region. Connectedness finishes the argument
without crossing a nonelliptic core.

### Real profile: exact flattening

Allow a constant phase and use signed real f. Then `C_p=0` and

    (1−λf²) Δf − λf |∇f|² + k²f = 0.

Strict causality, continuity and decay give a positive lower bound on
`1−λf²`. Put `u=∫₀ᶠ √(1−λs²) ds`. Then `u ∈ H¹` and

    (Δ+k²)u = k²(u−f/√(1−λf²)) = O(|u|³).

The right side is analytic through zero. On exterior unit balls the
interior `W²,²` estimate and embedding bound `|u(x)|` by a constant
times its local L² norm (the coefficient of u is bounded). Apply the
tail argument below with `Y=u`. In particular even sign-changing
profiles cannot avoid the positive-frequency obstruction.

### Complex profile: obtaining a small smooth tail

Here assume `|p|≤M<∞`. If `p→0` uniformly, skip directly to the
interior estimates below. For clarity, the following small-excess
argument justifies that step even for a merely bounded gradient.
It matters because finite energy need not control pointwise spikes.

On any ball of radius `r≤1` in a tail with `|f|≤d≤1`, write

    A = mean p,    ε² = mean |p−A|² + r²d².

There is a fixed `0<θ<1/4` such that on the concentric θ-ball the
new ε is at most `ε/2` when `r, d, |A|, ε` are sufficiently small
(constants may depend on M, k, κ). Here and below use the same d
on nested balls. To see this, suppose failure along balls with all
four quantities tending to zero, ε positive. In unit coordinates y
take

    w = [f(x₀+ry)−mean f−rAy]/(rε).

These have bounded H¹ norm, hence along a subsequence converge weakly
in H¹ and strongly in L². In the rescaled equation subtract the
constant flux `P(mean f,A)` and divide by ε. The electric flux
correction tends to zero in L²: its norm is bounded by a constant
times `d² + d |A| r (|A|+ε)/ε` by Poincaré and `rd≤ε`.
The cubic flux difference divided by ε tends to zero in L¹ by
`|C_p(p)−C_p(A)|≤const (|p|²+|A|²)|p−A|` and bounded p.
The rescaled source `rb/ε` converges along a subsequence in L² to
an affine function: its nonlinear part is bounded by `const |p|²`
and tends to zero in L², while `rf/ε` is bounded by one and differs
from the affine function `r(mean f+rAy)/ε` by `r²w→0` in L².
The affine coefficients are therefore bounded.

The weak limit h solves Poisson's equation with that bounded affine
forcing. Its interior second derivatives are uniformly bounded
by the Poisson estimate. Convergence of gradients is strong on the
half ball: test with `χ²(w−h)` for an interior cutoff χ. The normalized
flux is L² bounded by bounded p and the preceding estimates, so cutoff
and source errors vanish. Subtract also the normalized flux evaluated
at `q=A+ε∇h` with the same f; this flux converges strongly to `∇h`
on the cutoff support. The remaining pairing controls
`χ²|∇w−∇h|²/2`. Indeed for `s=p−q`, each minor has expansion
`W(q+s)=W(q)+L+N` with L linear and N quadratic in s. Its contribution
to `(C_p(p)−C_p(q)):s` divided by κ is
`(L+N)(L+2N)+2W(q)N ≥ −const |q|²|s|²`
by completing the square in N. Small q and d therefore suffice.
The limiting normalized squared excess on the θ-ball is at most
`const θ² + θ²`; choose θ first to make this less than 1/4.

Start at a fixed sufficiently small radius. Finite gradient energy
and uniform value decay make the initial means and excess uniformly
small far out. Consecutive means differ by at most `θ^(−3/2) ε`;
the geometric sum keeps them small and gives `p→0` by continuity.

Now on fixed exterior balls the nondivergence equation is Laplace
plus a uniformly small principal perturbation `O(|f|²+|p|²)` with
source bounded by `const |f|`. Interior Laplacian `W²,²` and `W²,⁶`
estimates absorb the perturbation (use nested balls and the usual
interpolation for cutoff derivatives). Sobolev embedding after the
first gives local L⁶ control; after the second it gives `C¹,¹/²`.
Interior Schauder estimates and one differentiation then give

    Σ_{j=0}³ |∇ʲf(x)| ≤ const ‖f‖_{L²(B₂(x))}.

All coefficient norms used in this bootstrap are uniform by the
preceding step and bounded local L² norms. Thus with `Y=(f,∇f)`
and `H=(Δ+k²)Y`, expanding and differentiating the equation gives

    |H| ≤ const (Σ_{j=0}³ |∇ʲf|)³,
    |H| ≤ const (Σ_{j=0}³ |∇ʲf|)² |Y|.

Every cubic term retains at least one factor f or ∇f. This device
avoids division by a component at a node or a vortex.

### Tail argument for both cases

Here `H=(Δ+k²)Y` and the preceding bounds use local L² norms of Y
in either case. In particular `H ∈ L¹∩L²` by boundedness and Fubini.
Convolve with `−exp(ik|x|)/(4π|x|)`. This equals Y: in Fourier space
the outgoing regularization multiplies `Ŷ` by
`(k²−|ξ|²)/(k²−|ξ|²+iδ)`, tending to one boundedly a.e.; in position
space dominated convergence applies by local boundedness and L¹.
For `m(R)=sup_{|x|≥R}|Y(x)|`, split at `|y|=R/2`. The inside gives
`O(1/R)`; outside, extract one factor `const m(R/4)` from the cubic
bound. The remaining local squared norm has vanishing tail L¹ and
supremum, controlling the kernel beyond and within unit distance.
Thus `m(R)≤const/R+o(1)m(R/4)`, giving `m(R)=O(1/R)` by iteration.
The local estimates now yield `|H|≤const |x|⁻² |Y|` at infinity.

All polynomial L² moments follow inductively. If Y has moments
through order j, H has them through `j+2`. Divide its Fourier
transform by `k²−|ξ|²`: the trace on the sphere vanishes since the
quotient is L². In a smooth normal coordinate s equal to that
denominator, use `g(s)/s=∫₀¹ g′(ts) dt` for zero trace. Derivatives
through `j+1` cost at most `∫₀¹ t^(−1/2) dt` by Minkowski, also
with tangential derivatives. Away from the sphere division is smooth
with bounded derivatives. This proves the next moment by Plancherel;
local Laplace estimates give the same moments for ∇Y.

Finally set `t=log |x|`, `v=exp(t/2)Y`. The transformed operator is
`L=∂t²+Δ_{S²}−1/4+k² exp(2t)` with `Lv=exp(5t/2)H`.
For compactly supported w and positive m, in cylinder measure

    ‖exp(mt)Lw‖² ≥ 4m k² ‖exp((m+1)t)w‖².

Indeed conjugation adds `m²−2m∂t`; the cross term between symmetric
and skew parts gives exactly the right side by parts. Apply to v
cut off below R and equal to v beyond `2R` in radius, removing an
outer cutoff by the polynomial moments. The bounded multiple of v
from the source absorbs for large m. The inner cutoff error in norm
is at most `const_R (2R)^m`; sending m to infinity kills v beyond
`3R`. The local continuation argument above finishes. For `κ=0`
the Fourier sphere alone gives zero. No radiation condition, outgoing
flux assumption or smallness of the interior electric energy entered.
