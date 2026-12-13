---
id: task-cavity-events
level: low
status: pending
blocked_by: ["task-source-release", "task-cavity-ledger"]
---

# What must balance: the conservation ledger for creation events

Source audit only. Distinguish frame-dependent readings from invariant charges, and require covariant flux and torque across moving surfaces under the [relativity rules](task-shatter-relativity.md). No restart of the cavity ladder.

From his texts only: for each creation or decay step he names (cavitation, slip-plane roll-up, lobe pinch-off, β decay's half-twist, collider cascade), what changes and what is conserved (charge by exterior Gauss, linking, knot type, momentum, angular momentum, helicity, energy), with file and line. List the smallest allowed events that contain a nucleon, and the forbidden ones used as planted impossibilities. Docs only.

Done when the list is in [`proto/amtflow/CAVITY-LEDGER.md`](../proto/amtflow/CAVITY-LEDGER.md) and each row cites him.

## Input: what happens to the spins when e⁻ and e⁺ meet (answer from Binyamin, relayed by the user, 2026-12-11)

It answers an earlier question whose guess, "the doubled spin leaves as the spin of the two light flashes", was wrong. There are two channels, at zero orbital angular momentum:

| | para (S = 0, J^PC 0⁻⁺) | ortho (S = 1, J^PC 1⁻⁻) |
|---|---|---|
| Spins | antiparallel: **cancel** | parallel: **add to ħ** |
| Charge | cancels | cancels |
| Magnetic moments (current circulation) | point the same way within each ↑↓ term | cancel (for m = ±1) |
| Leaves as | 2 photons, back to back, equal helicities, total J = 0 | at least 3 photons; 2 are forbidden |
| Lifetime | 0.125 ns | 142 ns (about 1100× longer) |

Checked against standard positronium physics: channels, photon counts, selection rules (C parity; Landau–Yang) and lifetimes are right. One caution: "the current doubles" holds for a single ↑↓ picture. The actual para state is an equal superposition of ↑↓ and ↓↑, and its net magnetic moment is zero, so don't use a doubled moment as a target number.

Against his text: CS l.3408 says a defect and its conjugate have circulations W₊ = +1 and W₋ = −1, which cancel and release 2mc² "as two transverse S-waves". That covers the para channel only. I found no parallel-spin, three-wave channel in his tex. His answer now supplies both: the mechanical spin circulation and the charge-weighted current circulation are separate, and "one circulation cancels while the other doubles". Treat it as HIS (personal communication, newer than the paper). Left to ask: in CS l.3408, are W₊ and W₋ the mechanical spin? That reading fits his answer, and the paper would then need the parallel-spin, three-wave case added.

Consequences for this task:
- The ledger needs **two separate rows**, mechanical spin and current circulation, plus C parity. "Circulation cancels" is not enough.
- Run backwards, two waves meeting can make only a spin-0-type pair state among S-wave pairs, never the spin-1 one. A creation event's source must match the pair's J and C. The same rule applies to p with p̄, so it constrains the reverse search.
- Added planted impossibility: two photon-like waves producing an S-wave pair with parallel spins. The search must not find it.
