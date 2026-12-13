# AT252 · independent flat release audit

## Freeze

Target: [AT252](AMT-NULL-TWO-LOCK-RELEASE.md), draft seen before
freeze, blob `f90f6d651b5f40c6f9b1dfaf3fbf029e0045b48d`.
Use [AT250](AMT-NULL-TWO-LOCK.md) and the [AT251 band](AMT-NULL-TWO-SIDEBAND.md)
at `b7874de`. Check the reverser against every row, exact initial
constraints, growing projection and signed field from the constitutive
law. Controls: opposite parity, reversed seed and zero seed. Require
a pointwise remainder smaller than the signal, a uniform-in-center
smooth window including the taper, causal matching and work accounting.
Reject a hidden source, sign error, uncontrolled limit or chart exit.

Exact analytic comparison in the bath under [relativistic admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md). No physical run or
material admission.

## Verdict · pass for each prescribed finite gain

The sign at a full pump period is **opposite to the initial field
slope** for the positive wave number and detector specified below.
Flatness pairs the growing and decaying modes; it does not project
out the growing one. The construction needs both a duration-dependent
aperture and a duration-dependent upper bound on the seed.

### 1. Check the projection at release

Use mass units and order the variables as `q=(U,Z), p=(B,J)`.
The four [sideband rows](AMT-NULL-TWO-SIDEBAND.md#2-keep-the-actual-spatial-response)
are `q̇=Cp, ṗ=−Sq`, with

    C = [[L,M₁],[M₁,L]],   S = k² [[N,Q],[Q,N]] + diag(0,3).

Both matrices are even since they depend on j, not its derivative.
Thus `−q(−t),p(−t)` differentiates to `Cp(−t),+Sq(−t)` as
required. For growing initial vector `(q₀,p₀)`, the period map
multiplies it by `exp(sP)` and its reflection by `exp(−sP)`.
Their half sum launches `(0,p₀)`; their half difference launches
`(q₀,0)` and fails flatness. At `NP` the sum preparation gives
`(q₀ sinh(sNP),p₀ cosh(sNP))` exactly. The launch uses the exact
Floquet vector, not a truncation of its entries.

For `K=√5/2`, normalizing the cosine of J to one, the limiting
sine row gives `(5/12)y=2(5/24)`, hence `y=1`. In phase θ the
leading `Z=(sin θ−cos θ)/3`, `B/A=1`. A further check on the
common potential: the mean B equation gives
`mean(U/A)=−(5/24)/K²+1/9=−1/18` to leading order. The U row
gives `(U/A)′=−(cos 2θ+sin 2θ)/3` at that order. Thus

    q₀ = (A/9 + O(A³), −1/3 + O(A²)),
    p₀ = (A + O(A³), 1 + O(A²)).

The periodic inverse in AT251 controls these traces (including the
derivative of J) by one-dimensional Sobolev embedding.

### 2. Distinguish electric polarity from invariant load

Initially both spatial gradients, z and F vanish, so the wedge,
displacement and magnetic flux vanish even in the taper. The
momentum inverse is exactly `a(π)=√3 π/√(1+2π²)`. There is no
gradient constraint on these two temporal rates. In the plane
interior the longitudinal curl rows keep both fluxes zero.
With `F₀ₓ=−E`, the [zero-displacement equation](AMT-NULL-TWO-STEEP.md#1-exact-zero-flux-mechanics)
is `E+n′(E)=h(φ_t χ_x−χ_t φ_x)` with `n′(E)=O(E³)`.
At the event `kx=π/2, T=NP`, differentiation at zero seed gives

    c = ∂ε E = −h k sinh(sT) [(a₋−a₊)U₀+(a₋+a₊)Z₀],

where `a±=a(1±A)` and `k=AK>0`. The bracket is `−2/3+O(A²)`.
In contrast, differentiating at launch gives

    ∂ε E_t = −h k [a₋ a′(1+A)(B₀+J₀) − a₊ a′(1−A)(B₀−J₀)]
           = −h k [2/3+O(A²)].

This checks both the spatial derivative and the choice of temporal
phase. At zero seed the detector sees the uniform orbit, hence zero
field; reversing a sufficiently small seed reverses the sign at T.
For `M=sup |∂ε² E(T)|` on a small closed seed interval, require
`M|ε|<|c|`. Then `|E|≥|cε|/2` with sign `sign(hε)`, and
`R/ε⁴≥|c|⁴/64` since `R=E⁴/4` exactly. Thus choosing N first
suffices for both thresholds. The optical decrement is in `q²`
in the **first clock frame** per [AT229](AMT-NULL-TWO-CONE.md);
it is not a bath coordinate speed measurement.

### 3. A smooth window on the whole slice

Fix A small and T finite. Use a bump in `[0,1]`, one through radius
D and zero beyond `2D`, centered on the detector. At each center y
subtract the uniform orbit starting at `j=Aη(y)`. Strict convexity
of the homogeneous energy near zero and its conservation bound
`|j|+|z|≤C A` uniformly, including the rest endpoint. The common
clock value need not be bounded: only gradients and z enter.

Localize the initial difference with a translated cutoff equal to one
through `T+2` and zero beyond `T+3`. Only the momenta differ.
The pump difference costs `O(A(T+3)/D)` pointwise and every positive
derivative through order l costs `O_l(A/D)` for `D≥1`. The seed
costs `O_{l,A}(|ε|)` including derivatives. Localization therefore
costs at most `C_{T,l,A}(D⁻¹+|ε|)` in Hˡ independently of y, with
all constraints intact.

Use the [symmetric reduction](AMT-NULL-TWO-LOCK-REVIEW.md#2-local-reduction-and-launch)
in a compact neighborhood of those orbits near bath rest. The
reference has no spatial derivatives, so subtracting it produces
only a smooth source difference vanishing at zero difference.
Within a small Hˡ ball (`l≥7`) the symmetrized norm X obeys
`X(t)≤X(0) exp(Ct)` by the differentiated energy estimate; the
coefficient derivatives are bounded by the ball and the equations.
Norm equivalence is uniform. Make the initial bound times this
factor strictly smaller than the continuation radius, first by D
then by the seed. Higher smooth norms propagate on this same
interval by the tame estimate with the controlled first derivatives.
No small global Hˡ norm of the broad launch is needed.

At time t use each extension only inside radius `T+2−t` about y.
On overlaps the full past unit cone lies in both initial agreement
balls, so uniqueness glues the solutions. The loaded cone lies
inside that outer cone also in the bath. For `D>T+2` the detector
therefore agrees with the periodic plane solution. On its fixed
torus the same estimate about the uniform orbit controls small
seeds. Differentiating once costs one derivative, twice costs two
(products of the first variation and its gradient); difference
quotients converge in lower norms by the same energy estimate.
This leaves ample regularity for point evaluation and finite M.

Finally the initial relative work density is the sum over clocks
of `H(π)−H(1)−(π−1)`, comparable to the squared deviations.
For `|ε|≪A` the plateau supplies the lower bound and the support
the upper bound of order `A²D³` (`m⁻³` volume factor). The opposite
lock sources exchange `−κz z_t` with positive potential work and
preserve the subtracted diagonal charge. No subsequent drive pays
for growth. These bounds give neither a fixed-aperture gain sequence
nor a nonvanishing output as the seed tends to zero at fixed T.
