# Independent boundary audit

## Freeze R1 · 2026-12-12

Review [B1 and B2](AST-BOUNDARY-MASS.md) against upstream `02617fb`.
Exact analytic falsifiers only, under [relativistic admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md). No evolution or solver admission.

* Reconstruct B1 by signed interface force and boost; challenge any mass
  floor with a background subtraction. Reject an identification with PP
  if its tensor, energy or divergence differs.
* Reconstruct B2 from the current including skew terms. Try an arbitrary
  core, nondecaying outer stress and secular momentum as escape routes.
  Require the signed B1 tail to evade the positive-stress argument.
* Predict extension to a uniformly translating timelike tube by joint
  boost, subject to tail and endpoint control. Check tilted slices,
  moving annuli and oblique velocities; reject an argument needing
  unproved slice bounds. Seek weaker sufficient conditions than global
  integrability. All identities exact; no numerical tolerance.

## R1 result · both signs pass; the moving exclusion needs four equations

Freeze `b86c249`, reviewed B1/B2 through `d7950ee`. The vendored PP
and Lean 6.1 blobs match upstream `02617fb` (`03763aeb`, `34f36f42`).
The conclusions below are conditional consistency tests.

### B1: which force, which energy?

With outward normal n from the ball and positive momentum flux for
compression, exterior force **on the ball** per area is `−p_r n`.
At fixed κ the potential `E=4πA/R` supplies `−E′=+4πR²P`, hence
corresponds to **tension** `p_r=−P` if it alone does the work.
Positive `p_r` gives inward confinement; the positive integral in
[PP 1995–2048](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1995)
can then count work by confinement during contraction, not its increase
in potential. The [Lean scaling](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4859)
assumes the velocity profile. Neither gives a closed stress budget.

Independently integrate `∂k(xⁱTᵏʲ)` over the exterior: its **inner**
normal is `−n`, hence the integral is `−4πR³p_r(R) I/3=−σE I/3`.
For a stationary symmetric zero-flux tensor, a boost along any unit d
adds `Γ(β²,β) ∫T_dd` to `(E′,cP′_d)` relative to a closed mass.
This reproduces both B1 pairs. A ball needs pressure `+σP(R)`; a wall
needs tangential compression `+σRP(R)/2` (two tangent directions).
The corresponding minimum energies `E/3` and `E/2` follow from
bounding principal stresses by **excess** energy. Only the stress
integral is compulsory without that bound. For example, add resting
dust of density in energy units `2P(R)` everywhere to the zero-excess-
energy ball and B1 exterior. Absolute dominant energy holds for both
signs; the subtracted system has mass `E/c²`. Subtract the boosted
dust locally before integrating. This is a conserved stress example,
not a material response law.

### B2: what actually has the required sign?

Use `η=(−+++)`, `x⁰=ct`, and raise both indices. From
[PP 149–176](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
and [230–246](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L230),
write `K=P_c+2C₁X`, `p=K/q−P_c`, `h=K(1/q−q)`. Then

    J^{μν} = p η^{μν} + h u^μ u^ν + K A^{μν},
    J⁰⁰ = −p+h(u⁰)²,    g_i=J⁰ⁱ=h u⁰uⁱ−K A_0i,
    S = sym J_sp = p I+h u⃗u⃗ᵀ.

By the [rest ledger](AST-TRACE.md#1-which-trace-could-couple-the-channels),
`0<q≤1`, `C₁≥0` give `p≥P_c D/q`, `0≤h≤2p`. In tensor rest,
linear `J⁰⁰=P_c D` but `p=P_c D/q`, **not** the same pressure;
with correction `J⁰⁰=P_c D−2C₁Xq` can even be negative. B1 is a
granted completion, not this current. The pure longitudinal `r⁻⁴`
load follows when the printed speed is the ledger speed with other
loads absent; it is not a transformed coordinate speed prescription.

[PP 997–1000](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L997)
prints partial conservation for the **linear** current. Impose it
separately for the corrected one. [PP 423](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L423)
also treats partial conservation as an approximation. No error bound
there licenses dropping connection forces in this test. In particular,
if `∂μJ^{μν}=F^ν`, the estimate below acquires `−mean ∫F^ν W_ν`;
even a small pointwise residual needs comparison with the annular term.

### Moving proof on lab slices

Let `y=Λx` be the passive constant boost to a tube moving at `βc d`,
`|β|<1`, origins aligned. Require **all four** divergences zero outside
`r=|y⃗|≤r₀`, in distributions, with locally integrable current. This
allows arbitrary dynamics within the tube. On each lab slice

    y⃗ = B(x⃗−βd x⁰),    B=I+(Γ−1)ddᵀ,    d³x=d³y/Γ.

Thus a fixed lab-radius moving core of radius R fits if `r₀≥ΓR`.
The estimate concerns annuli outside the enclosing tube. Transform
the entire state, keeping q scalar. No assumption of a stationary
profile, or of global bounds on a tilted slice, is necessary.

Use B2's `V_i=w(r)n_i`, `n=y⃗/r`, `w=f ζ(r/L)` with ζ nonincreasing,
and the lab covector `W_ν=Λⁱ_ν V_i`. The product rule gives

    ∂μ(J^{μν} W_ν) = (ΛJΛᵀ)^{ji} ∂_{yʲ}V_i
                   = w′ S*_{nn} + (w/r)(tr S*−S*_{nn}),

where star denotes the tube frame. The full spacetime derivative
is symmetric in the contracted slots, so even mixed skew cancels
in the bulk. A translated spatial test alone misses the time component.
The lab endpoint is exactly

    Q_L = ∫ J^{0ν} W_ν d³x = ∫ (B g−Γβd J⁰⁰)·V d³x.

The minus sign follows from `Λⁱ_0=−Γβd_i`; transverse g is unchanged.
For a lab interval of length H in `x⁰`, use brackets for its mean.
With `r₀<a≤r≤b<L` on the target annulus,

    (2P_c/b) ⟨∫ann D d³x⟩
      ≤ ΔQ_L/H + ⟨∫_{L<r<2L} (−ζ′(r/L)/L) S*_{nn} d³x⟩.

This holds at regular endpoints (almost everywhere for weak currents).
The inner ramp contributes nonnegatively; no trace at the core is
used. At zero boost this recovers B2, including the positive endpoint
sign. For `p_t=−p_r=−σA/r⁴` in tube coordinates the radial integrand
after volume weighting is `σA(w/r²)′`, giving zero, as required.

**Minimal terms to control.** For each fixed L it suffices that
`limsup_{H→∞} ΔQ_L/H≤0`, and along some `L→∞` that the limsup of
the displayed shell cost tends to zero. Take H first. Only local
endpoint growth and mean radial stress on selected shells matter.
For uniformity in start time take suprema before limits. Equivalently
one may control the combined upper error along a choice `L(H)>b`
for all large H. A tube-stationary or periodic **current** cancels
endpoints after whole lab periods (`Γ` times tube periods, translating
the integration variable). Stationary spatial stress alone does not.

For example bounded local moving integrals of `|g|+|J⁰⁰|` and mean
shell integral of `tr S` equal to `o(L)` suffice, all measured in
the lab. Indeed `|J⁰⁰|≤p+h|u⃗|²≤tr S` and
`S*_{nn}≤p+h Γ²(1+|β|)²(1+|u⃗|²)≤Γ²(1+|β|)² tr S`.
Here `|u⃗*|≤Γ(|u⃗|+|β|u⁰)` works at every angle. With B2's global
lab M,G the upper error is at most

    2Γ[G √(32πL³/(3Γ)) + |β| M]/H
       + Γ²(1+|β|)² M ‖ζ′‖∞/L.

Thus the same `H^(−2/5)` rate holds for fixed subluminal drift.
A lab spherical shell centered on the moving point with inner radius
`a>r₀` and outer b lies inside the tested ellipsoidal range `[a,Γb]`.

### Escape checks

* An arbitrary interface or singularity confined to the tube cannot
  enter the identity. A wake carrying extra forces outside it can.
  An accelerating trajectory need not fit any fixed inertial tube.
* Constant positive load at fixed tensor rest gives constant stress
  and zero divergence but shell cost growing as `L²`. Even decay of
  stress to zero alone is insufficient to infer the shell estimate:
  `S*_{nn}∼r⁻²` gives order one. A bounded-frame pure longitudinal
  linear `r⁻⁴` tail gives `O(L⁻²)` instead. Load decay alone does
  not control unbounded boosts or a corrected wedge.
* In the spatial momentum equation alone, `S=p(r)I`,
  `g=−x⁰∇p` balances any smooth static compact pressure bump. Its
  endpoint grows linearly. This is a diagnostic for the missing
  hypothesis, not a PP solution. In particular one cannot discard
  skew momentum from the caps just because the bulk test kills it.

The estimate excludes persistent positive mean exterior load under
these hypotheses. It says nothing about mass hidden entirely inside
the tube, or about existence or stability under a different exchange law.
