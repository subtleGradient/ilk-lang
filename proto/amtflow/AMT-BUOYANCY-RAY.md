# Can a causal change of local pressure reverse the spreading of one rate profile?

## Freeze AT296

Generalize [AT295](AMT-BUOYANCY-LAUNCH.md) to smooth
Lorentz scalar first-gradient actions with arbitrary
shift clocks and a two-form gauge field. On flat
potentials launch arbitrary compact signed rates on
one straight line through an isotropic reference.
Keep the full electric constraint and kinetic mixing.
Relate normalized initial relative-work spreading
to the actual physical speeds along the launch
segment, including loaded cone bounds. Separate a
pressure deficit from the total stress. Identify
precisely where a multi-profile launch escapes the
argument. Analytic only.

## Result · initial squared-radius curvature is a weighted average of sound speeds squared

For one rate profile and regular positive kinetics, in three
dimensions the initial curvature of the work-normalized mean
square radius is **six times an average of the squared physical
longitudinal speeds**. Changing a local action to make that
curvature negative would introduce an imaginary speed somewhere
along the launch. Attraction can still reduce the curvature.
This is an instantaneous statement, not a late-time exclusion.

### 1. Hypotheses and observable

Use `c=1` and a smooth Lorentz scalar L of clock gradients
and `F=dA`, with no explicit clock values or external drive.
Allow fixed constants and pseudoscalar couplings. Use the
[AT287 field convention](AMT-FILLED-OVERLAP.md#1-a-common-scalar-load-and-a-reciprocal-action)
in the common inertial rest frame. Denote rates by the
column p, spatial derivatives by columns `g_i`, and the
electric and magnetic vectors by E,b. Reference rates p₀
are spatially uniform. Launch

    p=p₀+a(x) d,      g_i=0,     E=b=0

for constant nonzero clock direction d and smooth compact
nonzero a. This includes the relative-rate test with a
filled reference clock. Assume a smooth solution through
launch, regular positive time Hessian, full gradient and
Maxwell constraints, no additional hidden equations deleting
scalar amplitudes, and causal propagation on the tested chart.
All intermediate rates occur by continuity. The proof only
needs these time and symbol tests at launch; it supplies no
existence theorem or check of off-launch causality.

Write `π=L_p`, `j_i=L_{g_i}`, `D=L_E`, `H=−L_b`.
The shift and gauge equations are `π_t+∂i j_i=0`,
`D_t=−curl H`; compatibility gives `g_i,t=∂i p`,
`b_t=curl E`. The relative work and flux are

    e=(p−p₀)ᵀπ + E·D − L + L₀,
    J_i=(p−p₀)ᵀj_i − (E×H)_i.

These subtract the cold tangent of the canonical Hamiltonian,
not an arbitrary local energy improvement. Their conservation
is exact by the product rule. All vector first derivatives
of L in the spatial slots vanish at every launch state by
rotational isotropy. Thus both Gauss laws hold and J vanishes.
The clock time Hessian `M=L_pp` is positive definite, while
`L_EE=ε Id` with `ε>0`. Along `p=p₀+s d` differentiation gives

    e(a)=∫₀ᵃ s dᵀM(s)d ds > 0    (a≠0).

In particular the measure on either signed segment is positive:
substitute `s=τa` to obtain the weight `a² τ dτ`.

### 2. The stiffness in the work flux is exactly the wave stiffness

By isotropy write `L_{g_i g_j}=−δᵢⱼ K` and
`L_{g_i E_j}=δᵢⱼ C` for a symmetric matrix K and
a clock column C. Mixed scalar-rate/vector entries vanish.
Magnetic cross terms are allowed. At launch `b_t=D_t=0`,
so differentiating D gives

    E_i,t=−Cᵀ d ∂i a/ε,      j_i,t=−B d ∂i a,
    B=K+CCᵀ/ε.

The plus sign in B matters. The flux obeys

    J_t=−∇G(a),       G(a)=∫₀ᵃ s dᵀB(s)d ds.

For the frozen physical symbol in any normal direction n,
clock gradients are longitudinal by compatibility and the
magnetic variation transverse by Gauss. The electric longitudinal
variation is `−Cᵀ δg_n/ε` by the other Gauss equation.
Isotropy makes the longitudinal sector invariant: longitudinal
H has zero curl, and magnetic couplings cannot enter `δj_n`
since `δb_n=0`. Thus

    M ∂t δp − B ∂n δg_n=0,       ∂t δg_n=∂n δp.

The squared speeds are exactly the eigenvalues of
`M^(−1/2) B M^(−1/2)`. Negative eigenvalues give imaginary
characteristics; a zero one gives a zero-speed Jordan block
in these independent rate and gradient variables. Strong
hyperbolicity on this sector therefore requires B positive
definite. This includes kinetic mixing without treating a
coordinate clock direction as an eigenmode.

### 3. A quantitative check on any proposed repair

For fixed center X define `R²=∫|x−X|² e dx/W` with
`W=∫e dx`. By conservation and compact launch support,

    (R²)′(0)=0,       (R²)″(0)=6 ∫G dx/W.

The same holds about the work centroid since its initial
velocity vanishes. The ratio on the right before the six
is the average of `dᵀB d/(dᵀM d)` with positive weight
`a²τ dᵀM(τa)d dτ dx`. Each quotient averages squared
speeds using the squared projections of `M^(1/2)d` on
the orthonormal symbol eigenbasis. In ordinary units,
if the smallest physical speed is at least v_min and the
rest cone speed is `c q(s)`, then

    6 v_min² ≤ (R²)″(0) ≤ 6 c² ⟨q²⟩.

The brackets use the stated normalized weight. This is
an exact bath-frame derivative, not a Newtonian truncation.
For [AT295](AMT-BUOYANCY-LAUNCH.md) the directional M is
`1+24s²` and B is `1−8s²+64κ²s⁴/(1+8s²)`, recovering
both its work and its reduced but positive spreading.

The isotropic pressure at launch is L. Along this line
its second derivative is `dᵀM d>0`, so its change after
subtracting the linear pressure term is strictly positive
for either sign. An even quadratic pressure **decrease**
cannot be the whole spatial stress along the line with
positive kinetics. A background pressure deficit must
be distinguished from the other stresses, as in the
[source check](AMT-BUOYANCY-LAUNCH.md#1-which-pressure).

### 4. Scope of the obstruction

With independent rate profiles put `y=p−p₀`. The exact
formula becomes `J_i,t=−yᵀ B(p) ∂i y`. The one-form
`yᵀ B(p) dp` need not be a gradient merely because B is
symmetric: closure additionally requires
`Σ_k y_k(∂i B_kj−∂j B_ki)=0` in rate coordinates.
If exact on a star-shaped chart, radial integration
restores the positive primitive. Otherwise a general
profile cannot be replaced by straight segments inside
the divergence calculation. Nonflat launch geometry,
new constrained variables and nonlocal or delayed stresses
also need their own tests. The theorem does not exclude a
later inward turn, mutual attraction of packets or a bound
component accompanied by outgoing work. Analytic after
`ce00af9`; no physical launch.
