# Can the wave share the material's density-dependent modulus?

**OURS · necessary condition, frozen for independent challenge.** Test
the [common-state repair](LAW-COMMON.md) in the quadratic two-form
realization of [G1](LAW-GRADIENT.md). This is not an exclusion of all
internal displacements. In local material axes take

    ℒ = −e_material + (I(s) E² − K(s) B²)/2.

Assume smooth positive coefficients, `I(1)=K(1)=k>0`, no additional
couplings, and independent small field data. E and B use the dynamical
material velocity. Require positive kinetic form and causal propagation
on a two-sided neighbourhood of rest, including the homogeneous
electric backgrounds below. A constant field is a local symbol test,
not a proposed launch.

**First test: no background field.** The transverse speed squared is
`K/I`. Hence `I−K≥0` on both sides of 1 and vanishes at 1. In particular
`I′(1)=K′(1)=b`. Making I climb faster than K at rest simply moves the
violation from compression to rarefaction.

**Second test: nonzero transverse electric field at s=1.** Write the
interaction as `−K F:F/4 + (I−K) E²/2`. The second term has zero value
and zero first coefficient derivative at this density. Its Hessian
contributes only to the material block, even when varying the frame.
Take `F_0y=E₀≠0`, no magnetic field, a longitudinal label perturbation
`δψ¹=ξ(t,x)` of identity labels and `δA_y=w(t,x)`. Then `δs=ξ_x`
and the mixed quadratic term is `b E₀ ξ_x w_t`. Gauss imposes no
longitudinal field correction: the perturbed displacement is along y
and depends only on x. The magnetic perturbation is a curl.

At unit phase speed, on the two amplitudes the action principal form is

    [ M(1,E₀)    −b E₀ ]
    [ −b E₀         0  ].

The unknown diagonal entry includes the material stiffness, inertia
and field corrections. The determinant is `−b² E₀²` regardless of it.
For `b≠0` there is a negative direction. The symmetric physical pencil
is positive at sufficiently large speed by kinetic positivity, so a
real characteristic lies above one. This is the same mixed-mode
mechanism as G1, now exactly at rest density. Higher derivatives of
I cannot fix a negative determinant here.

**Consequence:** both first slopes must vanish. The shared choice
`K=αs²` has `b=2α` and fails for *every* smooth choice of inertia
under these assumptions. Matching only the rest modulus and using
quadratic strain corrections, as G1 does, escapes this necessary
test. It does not demonstrate a complete law. Anisotropic couplings,
nonlinear field energy changing the null diagonal at order `E₀²`,
or constraints removing the mixed direction require their own tests.

**Challenge before scoring:** independently differentiate the covariant
action including frame variation and Gauss reduction; test both signs
of the background, unequal slopes, equal nonzero slopes with different
curvatures, zero slopes, both material masses and the zero-field limit.
Require exact determinant and kinetic signs for the stated controls.

## Independent challenge · 2026-12-12

**Verdict: the proof survives, with one correction to its mixed
coefficient.** The checks are [an independent expansion](shatter/law_slope.py)
and [its exact tests](shatter/law_slope_check.py). Freeze `78d4cde`; this
text was left unchanged.

**How the challenge was built.** I differentiated the covariant action
independently, as a second-order jet in nine perturbation slots. Nothing
was taken from the proof's reduced form.

* **Labels:** longitudinal ξ and transverse η.
* **Field:** both polarizations, `δA_y` (parallel to E0) and `δA_z`
  (perpendicular).
* **Constraint:** the Gauss direction `δF_0x`.
* **Frame:** `u` comes from `Ψu = 0`, so E′ and B′ are taken in the
  dynamical material frame.
* **Material:** SC-1 with isotropic memory, `Φ` built from
  `s^{2/3} tr h⁻¹`.

**Run.** `tools/ilk-remote --lane amt-common --no-merge tosh -- nice -n 15 bash -c 'cd proto/amtflow/shatter && ilk-python -B law_slope_check.py'`:
**7/7 OK** in about 4 s, on the first run. All arithmetic is exact
Fractions.

**Mutations.** A scratch run applied four substantive mutations, each
caught by 1–4 tests:

* the lab frame used throughout;
* material inertia shifted;
* the background doubled;
* the slope taken from K instead of I.

Replacing the causality test with `D(1) ≥ 0` alone was **not**
distinguished by these cases. In every control the sign at unit speed
already decides.

**Checks against the proof's claims.**

* **Material block.** Inertia `m+1` and stiffness `1 + 4α/3` reproduce
  SC-1's `c_L²`.
* **Gauss.** `δF_0x` has no coupling to any dynamical slot, so Gauss sets
  `δE_x = 0` and adds no longitudinal correction (confirmed).
* **Decoupling.** The transverse label and the perpendicular polarization
  decouple from the ξ–w pair.
* **Frame.** At `I(1) = K(1)` the frame-induced `ξ_t w_x` term cancels,
  so the frame does not change the result (confirmed). This depends on
  the rest assumption. With `I(1) ≠ K(1)` the same term is
  `(K−I)E0 ≠ 0`, and a lab-frame shortcut misses it (control).
* **Correction.** The only mixed entry is `ξ_x w_t`, with coefficient
  **`I′(1)E0`**, not `K′(1)E0`. The two agree only once the first test
  has forced `I′ = K′`. The exact determinant at unit speed is
  `D(1) = −I′(1)²E0²` for every curvature, both masses and both signs of
  E0, including unequal slopes. So the field test alone requires
  `I′(1) = 0`. The zero-field test then gives `K′(1) = 0`. The
  conclusion, that both slopes must vanish, stands.
* **Superluminal root.** An exact rational bracket finds a root `u > 1`
  in every failing case. The shared choice `K = αs²` fails.
* **Zero-field controls.**
  * Unequal slopes: `K/I > 1` on one side of rest.
  * Equal slopes with `I″ > K″`: the zero-field test passes on both
    sides. **Only** the field test excludes this case, which is the
    proof's new content.
  * Equal slopes with `I″ < K″`: fails on both sides even at zero field.
* **Zero slopes.** No mixing; the field root is exactly 1 and the
  material root is `c_L²`. This mode is causal and hyperbolic.
* **Zero field.** No mixing.

**What the challenge does not cover.** It does not test a magnetic
background (`K′ B0` mixing), oblique propagation, finite strain or
memory, R1 heat, or nonzero velocity backgrounds.

## Leading-order nonlinear response that removes the obstruction (this mode only)

Add a material-frame field energy
`½f_XX X² + f_XY XY + ½f_YY Y²`, with `X = E′²` and `Y = B′²`.

**Exact Hessian entries** (checked). At the shared slopes:

* the parallel-polarization field diagonal at unit speed is
  `P − K_w = E0²(6f_XX + 2f_XY)`;
* a frame mixing term appears, `ξ_t w_x = −2E0³(f_XX + f_XY)`;
* the perpendicular polarization's diagonal is `2E0²(f_XX + f_XY)`;
* `ξ_x w_t` is unchanged at `I′E0`.

**The leading-order condition.** Write the ξ–w block's determinant as a
quadratic `D(u)` in `u = v²`. The field root `u_f` must stay at or below
1, with the material root `c_L²`. To leading order in E0:

    (6 f_XX + 2 f_XY) (A − C) ≥ I′(1)²,        A − C = m − 4α/3,
    f_XX + f_XY ≥ 0                             (⟂ polarization).

Here A is the material inertia and C its stiffness. The first line is
`D(1) ≥ 0` at order E0². The `E0³` frame term and the `E0²` corrections
to A and C enter only at higher order.

**For a Lorentz-invariant energy f(F)** with `F = (B′² − E′²)/2`:
`f_XX = −f_XY = f_FF/4`. The conditions become `f_FF ≥ I′²/(m − 4α/3)`,
with the perpendicular polarization exactly at c.

* **Exact check at `E0 = 1/1000`, both masses:** `f_FF` at twice the
  threshold passes (real roots in [0, 1]); at half the threshold it
  fails.
* **Shared slopes `I′ = 2α`, `k = α`.** In canonical field units
  (`f/k²`), the threshold is `4/(m − 4α/3)` per `ρ_τc²`, about 4.08
  or 2.02 per `P_c`. [Normalization check](LAW-NONLINEAR.md) corrects
  the factor of two in `5556f2b`. A weak-field coefficient alone
  does not determine propagation at finite field.
* **Sign.** This is the sign of Euler–Heisenberg vacuum birefringence:
  light polarized along E slows down. The bound is a minimum, not a
  measured coefficient or a prediction of its actual magnitude.

**Scope.** This is a *necessary* leading-order condition for one mode and
one background. It is not a law and not a sufficiency result.

* **Untested:** magnetic and oblique backgrounds, which would need their
  own `f_YY` or `K′` conditions; finite E0; hyperbolicity of the full
  pencil; static energy minimum.
* **Costs:** at least one new function of the field invariants, with a
  sign and a P_c-scale size, and no source in PP or CM. An alternative is
  zero slopes `I′(1) = K′(1) = 0`, for which this mode needs no
  nonlinearity. That means giving up CM's `μ ∝ q` loaded modulus at
  first order.
* **Next discriminator:** repeat the test with a magnetic background
  `B0` and the same `f`. If `K′B0` mixing then needs `f_YY`-type terms of
  the opposite sign, a single `f(F)` cannot satisfy both backgrounds.
