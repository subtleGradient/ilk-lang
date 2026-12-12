---
id: task-shatter-channels
level: low
status: done
blocked_by: ["task-opening-traction", "task-opening-kinematic"]
---

# Audit the AMT state and force equations

From pinned TeX and Lean, map independent fields to q, transverse slip, Clebsch wedge, force, energy and momentum flux including moving faces. Specify rest frame, projection, units, gauge and domain. [Channel audit](../proto/amtflow/OPENING-KINEMATIC.md) and [traction conflict](../proto/amtflow/OPENING-TRACTION.md) identify missing links. Do not infer slip from lab velocity, the wedge from ordinary curl, or replace unknown channels by zero.

Done with a source/assumption ledger, executable forward and reconstruction checks including boosts and the singular limit, and either a closed coupling or a named obstruction plus the smallest separately versioned proposal to test. A tensor reader alone is insufficient.

## Evidence

2026-12-12 · **Audit complete; coupling obstructed.** [Derivations, six pinned
sources and replay command](../proto/amtflow/AMT-CHANNELS.md) at upstream
`02617fb634d5f106eee3da2daedf8ab296c72378`. [Forward and balance code](../proto/amtflow/shatter/amt_channels.py)
and [eight exact checks](../proto/amtflow/shatter/amt_channels_check.py)
passed on tosh, one thread, lane `amt-channels`. Passing includes reproducing
the following counterexamples:

* **C1:** PP's first-order transverse signs disagree with its matrix and
  exterior derivative. The second-order wave speed misses the conflict.
* **C2:** Even with those signs corrected, fixed-frame flat conservation
  freezes q for solenoidal slip. A smooth packet has nonzero energy and
  normal momentum residuals. **PROPOSED AC-W1** restores the tested wave
  balances but fails the perturbation-only causal energy-current test.
* **C3:** Neither boundary extension matches a free-face trace as q falls
  to zero. No transition, contact or material feedback is established.

**Closed as an obstruction, not a working law.** The [law gate](task-shatter-law.md)
now blocks the baseline and physical probes. It requires the
[channel checks](../proto/amtflow/AMT-CHANNELS.md#reproduction-and-gate)
or an explicit account of which assumptions a replacement drops.
Require a [fresh freeze](task-shatter-freeze.md) before discovery.

### 2026-12-12 · C2 with the full connection

[Connection audit and replay](../proto/amtflow/AMT-CONNECTION.md) ·
[exact affine solve](../proto/amtflow/shatter/amt_connection.py) ·
[10/10 checks](../proto/amtflow/shatter/amt_connection_check.py) passed on
tosh, one thread, lane `amt-connection`. **C2 remains obstructed.**

The crossing packet fails PP's full `□U=0`; its one-way constituent
satisfies it. Neither is a Lean raw-divergence witness. Even matching
the matrix and wave signs, PP's implicit covariant torsion and Lean's
partial wedge torsion leave energy and normal-momentum residuals under
both metric compatibility and the symmetric-Levi-Civita assumption.
For the one-way wave the second-order double divergence is `40k > 0`,
independent of smooth skew corrections. With neither connection rule,
torsion and conservation leave 36 free entries per tested event (32
with PP's volume trace). No material coupling or gate promotion.

### 2026-12-12 · Total energy and face work

[AC-W2 and exact checks](../proto/amtflow/AMT-WAVE-CURRENT.md) (`14574d6`,
8/8 on cake) correct the interpretation of C2. With PP's vacuum term,
AC-W1 passes total-current causality but fails face work and can exceed
the load budget. PROPOSED AC-W2 matches linear slip work for free waves.
This does not close q evolution, interface exchange or spin. Check whether
the background is counted exactly once when coupling to [SC-1](../proto/amtflow/CAUSAL-MATERIAL.md);
distinguish slip inertia from material inertia and test crossing packets
before admitting a coupled law.

### 2026-12-12 · Mechanical pressure is not the AMT load fraction

[SC-1a/b](../proto/amtflow/SC1-ENERGY.md) passed a [sampled acoustic test](../proto/amtflow/SC1-TANGENT.md)
and have a [proposed heat budget](../proto/amtflow/SC1-RELAX.md). The
[domain audit](../proto/amtflow/SC1-DOMAIN.md) rejects **our** identification
`q = p/P_c = s²`: compression increases mechanical pressure to first order,
while the source's squared velocity loads only deplete q to second order.
The density and stress cutoffs in the scan were ours. Do not clip or reject
generic launches to enforce them. Test separate mechanical pressure (E1)
and an energy-based ledger (E4) independently, including the frame, feedback,
conservation and a two-sided neighbourhood of rest. Neither is admitted.

[E1](../proto/amtflow/SC1-E1.md) permits compression but loses feedback
or requires an exchange law. The [joint-current audit](../proto/amtflow/AMT-JOINT-CURRENT.md)
(`d9c5464`, 7/7 exact checks) rules out counting a second vacuum background.
With the linear skew current, isotropic total-current causality requires
`κ(e−p) ≥ P_c²`; a field ending at a couple-free wall also faces a torque
and power conflict. PROPOSED JC-1 removes the linear momentum term and
assumes a reflecting conductor boundary. It has no bulk exchange, surface
source evolution or birth law. Never impose that boundary to manufacture
support or infer that physical spin-up is impossible.

[E4](../proto/amtflow/SC1-E4.md) fails the frozen common-q assumptions.
[C1+X](../proto/amtflow/SC1-EXCHANGE.md) fails as a local action for both
signs on AC-W2's transverse sector. Off-reference coefficient matches do
not close momentum. Do not integrate either as a coupled candidate.

The [spin reconciliation](../proto/amtflow/AMT-SPIN-FLUX.md#same-a-same-u-same-stored-state)
(`e5eb204`) replaces q-changing examples with same-U witnesses. Some
candidate face observables remain ambiguous; the oblique-wave obstruction
survives within its assumptions. See [state sufficiency](task-shatter-state.md).
