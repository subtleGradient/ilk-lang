# Can smooth shear exhaust the reserve at finite density?

2026-12-12 · [Work order](../../.tasks/task-opening-kinematic.md) · Upstream `02617fb`, subtree `5edc9cd`. Paper tests, OURS. Stop at first loss of domain.

**A velocity diagnostic can reach zero robustly. A regular AMT trajectory
to that zero is not established.** The reference elastic equations give
an exact pulse test. The preprint's transverse wave has an additional
induced channel. Its full source-free wave equation actually excludes a
regular finite-time zero in the fixed diagonal frame. A direct reading of
the depleted Hooke modulus also prevents smooth first contact. These are
different tests, not equations to combine into a solver.

## Which speed and which pressure?

Write ρ = ρ_τ, P_c = ρc²/2, μ₀ = αρc², a = √(μ₀/ρ) = √α c.
The [preprint (PP) 101–124](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L101)
and [149–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
give, in the stated reference frame,

    v = dh + v_perp + λ dβ,
    q = P_static/P_c = 1 − (v₀² + |dh|²)/c² − (|v_perp|² + |λ dβ|²)/a² .

Set gravity and longitudinal load to zero for the transverse tests.
The transverse slip and internal rotation are separate channels. Add
coherent contributions **within** each channel before squaring. Do not
charge the same velocity once as translation and again as slip, or infer
the rotational velocity from the curl of the entire velocity.

- [Cavitation Mechanics (CM) 117–137](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L117)
  distinguishes boundary phase speed c, material amplitude Ωξ₀ and drift
  (Ωξ₀)²/c. Only the material amplitude equals a at the quoted threshold.
  [CM 142–167](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142)
  gives a for the reference transverse elastic equation with inertia ρ,
  but c for a photon with inertia αρ and explicitly says ΔP_static = 0
  for that uncompacted wave. [CM 190–201](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L190)
  gives the Bernoulli budget along a streamline and the zero for a
  **stationary vortex**. Applying it instantaneously to arbitrary wave
  superpositions is an additional identification, in tension with the
  photon statement. A planar shear does not make a closed vortex.
- [PP 164–176](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164)
  refers slip to the metric rest frame. An absolute laboratory speed is
  not objective: a uniform transverse boost changes its square without
  changing strain or relative slip. Specify the reference congruence and
  project relative to it. A translated body is not automatically internal
  shear. Nor does choosing the instantaneous material rest frame erase
  slip relative to a second, physically identified frame.
- [PP 1022–1031](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1022)
  and [Lean v6.1 6194–6198](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L6194)
  preserve the **sum** under opposite shifts ±dχ of the first two
  components. The weighted sum of raw squares is not invariant under
  that algebra: starting from two zeros gives an extra
  |dχ|²(1/c² + 1/a²). PP invokes dressed projections. Use projected
  physical fields with specified boundary/zero modes, not arbitrary
  representatives. A nonzero Fourier mode polarized along y and varying
  only in x is unambiguously transverse to x; this alone does not recover
  the internal Clebsch channel.

The [Lean ledger](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L561)
assumes the channel relations. The [yield calculation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2568)
assumes `h_yield`; [subcritical regularity](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3519)
assumes a strict load bound. None evolves generic data to equality.
The [density-only result](OPENING-SOFTENING.md) neither excludes nor
proves a velocity-driven zero.

## Test 1 — two smooth material pulses

Take the simple shear map (X,Y,Z) ↦ (X,Y+w(X,t),Z). Its Jacobian is
one, so material density stays ρ, even kinematically at finite strain.
This says nothing about PP's proper metric volume. Put V = w_t,
G = w_X (engineering shear), τ = σ_xy. The transverse restriction of
CM's **reference** Navier–Cauchy and Hooke laws is

    G_t = V_X,    ρ V_t = τ_X,    τ = μ₀ G,
    V = F(X−at) + H(X+at),       aG = H(X+at) − F(X−at).

Take smooth compact, initially disjoint incoming packets with peak speeds
f,h strictly between 0 and a. In the same polarization with positive
peaks moving toward each other, the peak labels meet. If f+h > a,
continuity gives a first |V| = a while the solution is still smooth and
the characteristics are ±a. This is an open condition, not a tuned
collision. If ‖F‖∞+‖H‖∞ < a there is no such event. For equal
profiles reflected about the center, on the rising overlap at the center
V = 2F and τ = 0. Reverse one polarization and V cancels there while
the stress doubles. These are exact controls for the diagnostic
`q_V = 1 − V²/a²` only. Stop the diagnostic at its first zero.

**Energy and momentum.** Before that stop,

    E = (ρV² + μ₀G²)/2 = ρ(F²+H²),    E_t + (−τV)_X = 0,
    −τV = ρa(F²−H²),                 (ρV)_t + (−τ)_X = 0.

Constructive velocity interference trades elastic energy for kinetic;
it does not manufacture energy. The integrated diagnostic deficit
∫P_c(1−q_V)dX instead contains the changing overlap ∫FH dX. At V = a,
G = 0, kinetic density is αP_c, whereas the ledger charges P_c.
One cannot identify the two energy laws. Neither vanishing incremental
normal Hooke stress nor a zero in q_V establishes absolute zero traction;
generically τ is nonzero too. Making −P_c q_V the normal stress would
require its X derivative to vanish in the absence of normal acceleration
or another force. It does not. This inconsistency starts **before**
contact. No such pressure is appended here.

**Range.** A single travelling material packet has |G| = |V|/a.
At least one incoming peak must exceed 1/2 in shear strain for this
crossing. Small-strain elasticity is not a controlled approximation
there. In fact if both initial ‖V‖∞/a and ‖G‖∞ are below 1/2,
the two characteristic amplitudes preclude crossing. This test does
not show growth from arbitrarily weak data, and it ignores the
kinematic modulus depletion specified later in CM.

## Test 2 — the preprint's coupled transverse wave

[PP 1848–1874](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848)
prints a first-order pair in the defect-free weak-load vacuum. For
v_perp = V(x,t) dy choose B = c t_p Ω_xy (velocity units), with the
divergence sign of PP 1869. Then

    V_t = −c B_x,       B_t = −c V_x,
    V = F(x−ct) + H(x+ct),       B = F(x−ct) − H(x+ct),
    ∂t[(V²+B²)/2] + ∂x[cVB] = 0 .

This positive wave norm follows by multiplication; it is not an assumed
normal traction or the full metric energy. The material amplitudes are
not the propagation speed c. Setting Ω identically zero while V varies
violates induction. [Lean 4695–4712](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4695)
rearranges an assumed wave equation, not the nonlinear feedback.

For orthogonal Clebsch gradients with |dλ| ≠ 0, put r_Ω = λ/|dλ|;
then |λ dβ|² = (r_Ω/l_p)² B², l_p = c t_p. Thus the budget is

    a²(1−q) = (F+H)² + (r_Ω/l_p)²(F−H)² .

The field pair gives Ω, not λ dβ. The [Lean identity](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L433)
requires orthogonality and a nonzero denominator. At B = 0 one must
use the original channel, not silently replace 0/0 by zero. For example,
locally β = y and λ_x = Ω_xy give the same two-form for λ and λ+constant,
but different rotational speeds. This illustrates missing data, not a
claim that both choices meet every projection or boundary condition.
If all Clebsch potentials depend only on x their spatial wedge vanishes;
1D fields need not mean 1D potentials.

One bound does not need a radius: q ≤ 1−(F+H)²/a². If the complete
initial channels are subcritical and continuous, a same-sign overlap
with f+h > a forces a diagnostic zero **at or before** the slip threshold
provided the linear pair persists. Checking the isolated slip amplitudes
alone does not verify that initial condition. No analogous slip bound
forces a zero at opposite-sign cancellation.

**A falsifiable special case:** [PP 1169–1173](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1169)
singles out r_Ω = l_p for the matrix-energy bridge. *If* the rotational
speed squared equals B² throughout, the load is 2(F²+H²), not (F+H)².
This uses the full norm in PP 1171; the last slip-only expression on
1173 requires Ω = 0, not merely r_Ω = l_p.
Each isolated packet is subcritical for peak < a/√2. Two equal peaks
strictly between a/2 and a/√2 then demand first exhaustion in the
linear extrapolation **for either polarization sign**. Reversing a pulse
is therefore a sharp discriminator from Test 1. This equality is not
generic Clebsch dynamics; no constant r_Ω is imposed. Without it the
wave norm need not equal the load. Even the equal-weight case cannot
justify extrapolating weak propagation through an order-one deficit.

### A stronger obstruction if the full vacuum equation is imposed

[PP 839–843](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839)
sets □Û = 0 in the source-free limit. In a **single fixed inertial
chart** with [PP's diagonal form](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L180)
this requires both □q = 0 and □(1/q) = 0. Where q > 0,

    □(1/q) = −□q/q² + 2(q_x² − q_t²/c²)/q³ .

Thus q = L(x−ct)+R(x+ct) must have L′R′ = 0. Generic overlapping
reserve gradients fail this test, even if the antisymmetric pair solves
its wave equation. More directly, the free 1D wave for 1/q with smooth
finite data on a compact backward cone stays bounded by d'Alembert's
formula. It cannot reach infinity at the apex. A singular source, a
changing frame requiring extra derivative terms, or exit from the vacuum
equations changes this conclusion.

The same ansatz also fails a flat-current check: in the fixed rest chart
with only y slip, T̂^{x0} = T̂^{0x} = 0. Flat conservation of the linear
current would require ∂t T̂^{00} = 0 and ∂x T̂^{xx} = 0, whereas
[PP 251–263](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L251)
gives P_c(1−q) and P_c(1/q−1). The latter diverges. In particular the
quadratic wave flux above is not present in that x0 slot. [PP 1839–1846](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1839)
explicitly has a normal force from ∂x(1/q). See the [traction audit](OPENING-TRACTION.md)
for nonlinear, raised-index and curved-current limitations. These are
consistency checks on a reduction, not a no-go theorem for all AMT.

## Test 3 — does using the local modulus rescue material loading?

[CM 1142–1152](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1142)
gives μ_local = μ₀ q and local speed a√q. It does not say how a
time-dependent modulus updates stored stress. Test the **direct product**
reading τ = μ₀ q G, q = 1−V²/a², with the exact transverse momentum
equation from Test 1. This is a conditional substitution, not a new
pressure or a claim of source closure. It gives

    V_t + 2VG V_X = a² q G_X,
    (∂t + 2VG ∂X) atanh(V/a) = a G_X .

For initially subcritical data bounded away from threshold, a finite
integral of ‖G_X‖∞ on the time interval keeps |V| strictly below a.
In particular a regular interior first hit at finite time is impossible.
The principal speeds are VG ± √(V²G²+a²q), distinct on q > 0 but
not generally ±a√q. Large drift can violate a speed bound separately.
The usual mechanical book fails as well:

    ∂t(ρV²/2 + μ₀ q G²/2) − ∂X(τV) = μ₀ G² q_t/2 .

There is no identified compensating power in this reduction. Substituting
q only in front of w_XX would drop the modulus gradient and violate
the assumed divergence of traction.

**Rate versus product matters.** If instead one reads the modulus as
τ_t = μ₀ q V_X, the speeds are ±a√q. On a local patch the exact fields
τ = ρ b X, V = V_i + bt, G constant, b > 0, 0 ≤ V_i < a solve this
pair up to t = (a−V_i)/b. This is stress-gradient loading with boundary
power, not generic pulse superposition. Hyperbolicity degenerates there.
The usual elastic energy τ²/(2μ₀q) diverges for nonzero τ. More generally
a local storage E(V,τ) with sole power flux τV would need
E_V = ρV and E_τ = τ/(μ₀q) by matching independent spatial derivatives.
Their mixed derivatives disagree already inside the domain. This
interpretation needs another energy channel or different equations.
It is not the [Maxwell stress law](OPENING-LOCALIZATION.md#4-maxwell-time-damping-not-growth)
and is not offered as a repair.

## Decision

There is an open set of smooth **diagnostic** crossings, not evidence
for source-consistent finite-density exhaustion before other breakdown.
The most useful source question is: **For a planar transverse packet,
which projected velocities load q, and what conserved normal and shear
fluxes evolve them as q falls?** A proposed answer must account for
the induced rotational channel, the reversed-polarization test, normal
recoil and energy transport, and specify which wave approximation ends
where. Until then stop at the first failed assumption or boundary. No
continuation, void or persistence inference.
