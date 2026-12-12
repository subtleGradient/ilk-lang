# A causal strain instability: finite fastest mode, no gap law

2026-12-12 · [Work order](../../.tasks/task-opening-alternative.md) · **PROPOSED BY US**, paper only. Not a reading of Binyamin's equations.

**A finite band is possible.** A loaded material can lower its energy by
redistributing strain while its short-wave front speeds remain real and
bounded. One extra scalar with inertia and a positive gradient cost suffices.
**It does not rescue the distributed opening law.** That law has the wrong
tangent, no such field or length, and no budget for the new dynamics. The
explicit example below cannot even produce a finite gap at bounded energy.
No physical fresh-seed run is justified.

## 1. Minimal local proposal

Use a planar material coordinate X, measured as length in the homogeneous
loaded state at rest. Let w be incremental displacement, u = w_t,
e = e₀ + w_X an extensional strain with constant reference offset e₀, and z
a dimensionless internal coordinate, **not** empty fraction. The stretch
relative to this state is 1 + w_X > 0. Density ρ is mass per reference
volume. Take energy per reference volume and tensile-positive stress:

    E = ρ u²/2 + I z_t²/2 + W(e,z) + D z_X²/2,        σ = W_e = −P,
    ρ u_t = σ_X,                I z_tt + γ z_t = D z_XX − W_z .

ρ,I,D > 0 and γ ≥ 0 are constant. W has units Pa, I Pa·s², D Pa·m²,
γ Pa·s. Multiplying by u and z_t, using e_t = u_X, gives

    E_t = (σ u + D z_X z_t)_X − γ z_t² .

Momentum changes only by boundary traction; the second boundary power must
also be specified. Use periodic increments or zero microtraction D z_X
and account for the mechanical work. Set γ = 0 for a closed mechanical
test; otherwise a full energy model needs a recipient for the loss.
The same mixed derivative enters both equations. No reversed damping,
negative gradient cost or chosen destabilizing Fourier sign is needed.

Hold mean strain fixed, W_z(e₀,z₀) = 0, and define the Hessian there:

    A = W_ee > 0,    B = W_ez,    C = W_zz > 0.
    K_rel = dσ_eq/de = A − B²/C,       Δ = B²/A − C .

Indeed dz_eq/de = −B/C. Frozen modulus A is positive. Negative relaxed
modulus requires Δ > 0: a saddle of the joint energy, stable to z alone.
This is the essential new constitutive claim. A positive semidefinite
Hessian rules it out. Passivity with bounded storage allows energy release
from a prepared saddle, **not** growth about a strict energy minimum.
The preparation, time spent there and available work all matter. A slow
loading path may lose uniformity before reaching the proposed hold.

## 2. Exact spectrum at the hold

For exp(st + ikX) let y = k². The two displacement amplitudes (δw,δz)
obey a quadratic matrix pencil with diagonal entries ρs² + Ay and
Is² + γs + C + Dy and off-diagonals −ikB, +ikB. Thus

    F(s,y) = (ρs² + Ay)(Is² + γs + C + Dy) − B²y = 0.       (1)

For real k the stiffness matrix is Hermitian. Contracting with the
conjugate mode gives M s² + Γ s + H = 0 with real M > 0, Γ ≥ 0 and H
real. Any nonreal root has Re s = −Γ/(2M) ≤ 0. For s > 0, F is strictly
increasing in s. Consequently there is exactly one growing root iff

    F(0,y) = Ay(Dy−Δ) < 0,      i.e. Δ > 0 and 0 < |k| < √(Δ/D).

At k = 0, rigid translation and the stable internal oscillator give no
growth (a uniform change of mean strain is not a periodic displacement).
At small |k| the positive root is asymptotic to |k|√(−K_rel/ρ).
It returns to zero at the upper edge.

**Maximum without fitting.** Divide (1) by Ay at y > 0 and set
Q = Is² + γs + C. At fixed positive s,

    B²/A = Q + ρDs²/A + Dy + ρs² Q/(Ay).

The last two terms have a unique minimum at y = s√(ρQ/(AD)).
The minimum right side is (√Q + s√(ρD/A))², strictly increasing.
Hence the largest growth rate and its unique positive wavenumber obey

    √(I s_*² + γ s_* + C) + s_* √(ρD/A) = |B|/√A,
    k_*² = s_* √(ρ(I s_*² + γ s_* + C)/(AD)),    λ_* = 2π/k_* .    (2)

Keep the positive square root; squaring can add a false branch.
With c_f = √(A/ρ), c_z = √(D/I), the equal-speed conservative case
c_f = c_z, γ = 0 gives

    s_* = Δ/(2√(I B²/A)),    k_*² = Δ(B²/A + C)/(4D B²/A).

This is a check, not a reason to set the speeds equal. Near threshold
with other coefficients fixed and B²/A approaching C from above,

    s_* ∼ Δ/(γ + 2√(ρDC/A)),    k_*² ∼ s_* √(ρC/(AD)).

Only for zero damping does this give k_*² ∼ Δ/(2D). The maximum is temporal
growth on a stationary uniform background, not a final pattern spacing.

## 3. Causality and what cannot be removed

The principal wave operators have speeds c_f and c_z. The mixed terms
contain only first spatial derivatives of displacement and z. In first
order variables (w_X,u,z_X,z_t,z), the propagating principal blocks are
two ordinary wave systems; B z_X and B w_X are local source terms.
The domain of dependence is bounded by max(c_f,c_z), including at equal
speeds. Require both ≤ c in this rest state. Exponential growth inside
the cone does not change that bound. A group velocity near a band edge
is not a front speed. The model is not relativistically covariant: for a
moving, stretched patch the lab characteristics are u ± (1+w_X)c_i
with local frozen moduli. A rest-state check alone cannot certify a
global light cone.

- D = 0: at fixed s the right side above decreases with y; growth rises
  toward the positive root of Is² + γs = Δ at arbitrarily short scales.
  A local relaxation time alone gives no finite maximum.
- I = 0 with D > 0: γ > 0 makes the internal equation parabolic;
  γ = 0 makes it an instantaneous elliptic solve. Neither gives a finite
  signal cone. Replacing z by its static minimum in a dynamic calculation
  is not innocuous.
- A passive scalar Maxwell element has W = A(e−z)²/2 and γ z_t = A(e−z).
  Its relaxed tangent is zero. A stable parallel spring makes it positive.
  Even adding I and D to this convex energy cannot destabilize it.
  The [source Maxwell law](OPENING-LOCALIZATION.md#4-maxwell-time-damping-not-growth)
  is shear relaxation, not this normal structural mode. Reusing its name
  would still add a nonconvex energy, a conjugate momentum and a spatial
  coupling. In an isotropic medium, coupling volume strain linearly to a
  single deviatoric shear component also needs a preferred direction.

## 4. Try to kill it with a bounded energy

An existence example rather than a fitted law: a positive spring in series
with an internal coordinate having two preferred values,

    W = A(e−z)²/2 + H(z²−1)²/4,       A > H > 0 .

H is a new stiffness, not a measured AMT constant. The normalization sets
the preferred internal strains to ±1; it is not a prediction of failure
strain. On the homogeneous equilibrium branch

    e = z + (H/A) z(z²−1),          σ = H z(z²−1),
    B = −A,    C = A + H(3z²−1),   Δ = H(1−3z²).

Thus 0 < z < 1/√3 has positive compressive pressure, positive C and a
negative relaxed modulus. Infinitesimal perturbations there need not
cross P = 0. This proves compatibility of the signs, not accessibility
by the incident release. The two preferred strains were postulated.
In fact P **increases** with expansion along this interval; on the
positive-z branch it is entered from larger z by compression, not by
smooth unloading from the stable positive-pressure side. A credible
loading path cannot be inferred from the Hessian.

Three stronger failures:

1. **Wrong state.** On the [distributed plateau](OPENING-DISTRIBUTED.md)
   P is identically zero and K_rel = 0. Even without that closure, at a
   differentiable interior zero of a nonnegative equilibrium pressure,
   its derivative vanishes. A negative K_rel there would demand tension on
   one side. At a unilateral endpoint a two-sided Fourier test is invalid.
   This proposal must change the intact response before exhaustion or
   supply a different stress. The [softening readings](OPENING-SOFTENING.md)
   supply no negative branch. Stop at loss of domain, not a clamp.
2. **No finite gap in this example.** On a finite material interval,
   bounded total energy controls ∫(e−z)² and ∫z⁴, hence ∫e². On a subinterval
   of length d, |∫e dX| ≤ √d ‖e‖₂. Even a sequence of bounded-energy
   states cannot concentrate a finite displacement jump at a label.
   Localization of strain is weaker than localization of empty length.
   A separate fracture or singular-volume law with its own work balance
   would be needed. This argument is specific to coercive storage.
3. **No permanent spacing or spontaneous phase.** In a periodic system
   with fixed mean strain, stretching a repeated pattern to twice its
   period preserves mean local energy and quarters mean gradient cost.
   Where this comparison fits the domain, the energy does not favor a
   repeated fine pattern. Exact homogeneous data stay homogeneous by
   uniqueness. Noise, incident gradients, boundaries and roundoff are not
   interchangeable. A finite hold T gives at most exp(s_* T) growing-eigenmode
   amplification, not a finite signal from a vanishing seed at fixed T.
   No particle mass, topology, count or species follows from λ_*.

## 5. Degrees of freedom and tests before any physical run

Besides displacement and velocity the Cauchy data require z and z_t and
their boundary law. At fixed ρ and frozen speed, the linear spectrum
depends on B²/(AC), D/C (length²), I/C (time²) and γ/C (time); a
rescaling of z cannot remove these combinations. Lossless motion removes
the last. A known speed fixes a ratio, not an absolute spacing:
rescaling D and I by a factor a² and γ by a leaves both speeds and the
static local tangent unchanged but multiplies λ_* and the growth time
by a. Equating a clock to the electron-based Maxwell time, choosing a
Compton radius, or saturating a speed bound is additional physics.
No numerical scale is assigned here.

**Decision:** conditional mechanism for a strain instability only. Before
considering fresh seeds, require independent evidence for a loaded path
with measured frozen and relaxed slopes of opposite sign, the internal
frequency and propagation speed, loss accounting, admissible tractions
and a reason the field exists. The [source audit](OPENING-LOCALIZATION.md)
and [traction review](OPENING-TRACTION.md) do not provide them.

If those inputs arrive, falsify the linear mechanism first:

- Hold a homogeneous state at fixed mean strain. Prescribe small single
  Fourier modes with explicit initial internal data; compare rates and
  eigenvectors with (1) on both sides of the band and with Δ ≤ 0.
  A periodic box of length L has no growing mode if 2π/L ≥ √(Δ/D)
  for Δ > 0. Vary L separately from resolution.
- Check the energy and momentum fluxes and compact-pulse front bound.
  Reject a speed violation, unexplained power or mesh-selected maximum.
  Compare (2) only to allowed modes with nonzero growing projection.
- Include an exact uniform control and vary seed amplitude and spectrum.
  A single growing eigenmode should delay a fixed linear amplitude by
  ln 2/s when its seed is halved. For a changing background solve the
  time-dependent perturbation problem instead of inserting a snapshot
  wavelength. None of these tests would validate a cavity transition.
