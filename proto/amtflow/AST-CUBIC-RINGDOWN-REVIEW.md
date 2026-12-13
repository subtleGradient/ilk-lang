# Independent review of acoustic ringdown

## CR1-R freeze

Review [CR1](AST-CUBIC-RINGDOWN.md) draft blob
`90250579fdfc20e0e645bba94a1382ffccfe60d2` against the laws at
`964c748a`. Analytic falsification only under [relativistic admission](../../.tasks/task-shatter-relativity.md).
Before checks: reconstruct the retarded density response including all
Maxwell poles and initial constraints; count signed Fourier paths for
both masses, test the charge orientation independently, exclude competing
resonances and check detuning and the single-mode order-seven null.
Challenge the transfer with finite pulse work, transverse edge forcing,
support growth, derivative loss, feedback and the free energy threshold.
Require exact identities or controlled remainders with explicit order of
limits. A missing leading term, unjustified limit or incompatible launch
blocks the affected inference. No higher-order single-mode verdict,
campaign or physical admission.

## Verdict after `8949fc2`

**Pass for the ordered finite-time sign test.** The frozen blob is the
one committed in `9d566e2`. Two qualifications: the written cutoff is
longitudinal only in the bulk (a gradient construction below suffices
everywhere at launch), and decay to a free charged wave is proved for
periodic perturbation coefficients only. Neither small positive rate
nor frequency tuning is a prediction of the source theory.

### Retarded response

Use the [R1 tensile stress convention](SC1-RELAX.md#L166). With cosine
amplitudes d and σ for density and axial deviatoric stress, sine velocity
amplitude V and `p=jk`, the rest equations in the launch frame are

    d′=−pV,   wV′=p(d−σ),   σ′+νσ=−(4α/3)d′.

Identity labels fix lab density, not proper density. Lorentz contraction
and the velocity contribution to shape are quadratic, so `d=σ=0`,
`V=−c` initially per unit weight. Thus `d″(0)=0`. With `a=cp`,
`r=1/(wc²)=411/415`, Laplace transformation gives

    d̂(q)=a(q+ν)/[q(q²+a²)+ν(q²+r a²)].

The zero-rate cancellation at q zero is not exact at positive rate.
The real pole is `−rν+O(ν²)` with residue `(1−r)ν/a+O(ν²)`;
at `±ia` the shifts are `−(1−r)ν/2+O(ν²)` and residues
`±1/(2i)+O(ν)`. All decay; the envelope error integrates to O(1)
since both `ν exp(−bνt)` and `ν²t exp(−bνt)` do for `0<b<2/415`.
Products inherit this by telescoping bounded factors. Transverse waves,
free relaxing stresses and neutral heat or label modes have no independent
linear excitation in the periodic longitudinal data. In particular no
constant density offset enters these products.

### Frequency and orientation

Strip off the common damping per factor. For a zero spatial sum the
cubic paths are permutations of `±(1,1,−2)`; the quartic paths are
balanced pairs of one or both magnitudes. Including the cosine weights,
the spatial factors are `3/4` for A²B and `3/8,3/2,3/8` for
`A⁴,A²B²,B⁴`. In the convention `exp(+iℓωt)` the temporal coefficients
at ℓ=4 are respectively `i/8` and `1/16,−1/8,−1/4`. Multiplication
by `−1/3,−1/4` gives `C/(2i),D/2` of CR1. At the test weights
`C=±1/64`, `D=−93/16384`. For `w=3/2,2` the inverse squared speeds
are `1233/830,822/415`; an integer squared frequency would require
83 to divide n for nonzero spatial index n. None through eight qualify.
At fixed k away from all matches, every leading retarded integral is
bounded by the inverse mismatch, with O(1) additional transient error.
This is not uniform under detuning of order ν.

Check the sign directly by torque. With `F_j(t)=∫₀ᵗ exp(−jβνs)ds`,
the resonant fields are `−C F₃ cos(Mt)/(2M)` and
`D F₄ sin(Mt)/(2M)` up to bounded terms by the retarded sine kernel.
Spatial integration kills the Laplacian contribution to `Q₇′`, leaving
`⟨u S_z−z S_u⟩`. The nonoscillatory part from those two fields is
`−CD(F₃F₄)′/(4M)`. Nonconstant beats integrate to O(ν⁻¹) or less
by integration by parts (envelope variation O(ν⁻¹)); bounded field
errors against the sources and L¹ source errors against the fields
cost at most the same. Thus the terminal mean is
`−CD/(48Mβ²ν²)+O(ν⁻¹)`, positive for B positive. The final u rate
amplitude `|C|/(6βν)+O(1)` gives mean energy coefficient
`C²/(72β²ν²)+O(ν⁻¹)`. With B absent a half-period spatial shift
negates u and preserves z even with Maxwell transients, killing the
mean torque and charge at this order.

### From a periodic coefficient to a compact experiment

Choose ν first, then T with strict sign margins for both drives. For
a nonnegative unit-integral bump on `(-h,0)`, each linear mode at
release differs from its impulse response by at most h times the
supremum of the propagator derivative times the kick magnitude. Density
and stress during the kick are O(h) per unit launch strength, so the
field coefficient data cost O(h⁴), O(h⁵) in wave energy norm. The
finite-mode evolution to T is continuous. With `f⁰=v·f_sp` the force
is orthogonal to the four-velocity and the bulk work per volume at
order two is `wc²(A²+B²)/4+O(h)` (integrate the bump against its
cumulative integral). It is positive; R1 transfers loss to heat.

A transverse derivative of the cube cutoff times the axial kick gives
nonzero curl. For a strictly potential spatial impulse use instead

    ε w ∇[χ_L (c/k)(A cos(kx₁)+(B/2) cos(2kx₁))].

Here χ_L is the smooth spatial cutoff, not heat. Its additional term
has bounded derivatives independent of L at fixed k and lives only in
the taper. This establishes longitudinal forcing, not exact irrotational
nonlinear evolution. On the linear tangent the light cone bounds both
material and scalar influence. Truncating data and sources on a ball
larger than the backward cone gives uniform local Sobolev bounds by
constant-coefficient evolution and product estimates. Hence the entire
edge between the inner and outer cones contributes O(L²) at fixed
T,h,ν, including any transverse response of the original recipe.
An integer-period interior contributes order L³ for the two signed
controls. This reasoning needs no uniform-in-time edge estimate.

Fix L before reducing positive ε. In the [compatible reduction](AST-CUBIC-REGULARITY.md#L105)
the fixed smooth bump enters as a smooth lower-order source. On the
fixed slab the high-norm bootstrap gives O(ε); subtracting the tangent
leaves O(ε²) in `H^{k−1}` for `k≥6` since the principal matrix
difference multiplies one spatial derivative. This space is an algebra.
The [bounded interaction](AST-CUBIC.md#L29) contributes pressure O(ε⁵)
and opposite force O(ε⁶) once the field orders hold. To obtain those
orders without assuming them, first apply the wave energy estimate to
the doublet with bounded cosine factors and the [radial potential](AST-CHARGE.md#L9)
nonlinearity treated as a bounded multiple of each component. Zero
data give O(ε³), O(ε⁴) respectively. Substituting the density error
then bounds the wave remainders by O(ε⁴), O(ε⁵). Cauchy–Schwarz gives
integrated errors O(ε⁸) in Q and O(ε⁷) in scalar energy. Consequently
the sign survives and `E_scalar>M|Q|` at small ε. There is no binding
test passed, no infinite-time nonlinear estimate and no net charge
claim for a compact single-mode control.
