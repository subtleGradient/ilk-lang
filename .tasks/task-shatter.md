---
id: task-shatter
level: high
status: pending
blocked_by: ["task-shatter-rules", "task-shatter-sweep", "task-shatter-particles", "task-shatter-creation", "task-shatter-collider", "task-shatter-replay"]
---

# The shatter model: a fluid that breaks at De = 1, searched for our universe's mechanics

The user's model (2026-12-11): there is only a fluid, his AMT medium. Past its breaking point, De = 1, it shatters, which cavitates. A cavity is a void whose surface slips, with the flow at its surface at c. The right cavitation pattern makes a toroidal vortex, and the right vortex is stable. Start from all his equations, then slightly tweaked versions across the latent space, until something has the mechanics of our universe: electrons, positrons, protons, antiprotons.

The plan is [SHATTER-PLAN.md](../proto/amtflow/SHATTER-PLAN.md): four axioms, eleven axes, a scorecard split into dev and holdout with a knob-against-target rule, and stages from 1D to creation.

Done when the search has stopped by its own rules (a variant passed a holdout gate, or diminishing returns, or a no-go), and the report says what matched, with how many knobs, and what killed each region of the space.

Added 2026-12-11 ([COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md)): the search runs as razors, shapes are collided and not presumed, and every run is replayable.

## User decisions (2026-12-11)

- **Budget:** "As much as it takes to do it right. Let's not cut corners nor tolerate unnecessary wasted effort." No host-day cap. The diminishing-returns rules in [COLLIDER-PLAN](../proto/amtflow/COLLIDER-PLAN.md) still apply, but here they mean change course, not stop.
- **At a wall:** "Plan to sync with Binyamin as we go. If we try our best to simulate the fluid he describes and don't see the results he expects, then we either did it wrong and need help, or his theory needs work. Feel free to propose tweaks to his theory that would make the simulations work."
  - Each wall, and each finished stage, produces a short note for Binyamin. The orchestrator shows it to the user before anything is sent. The note says what we simulated, what we expected from his text, what happened, our best guess at whether it is our mistake or his theory, and the question.
  - A proposed tweak to his theory is labelled PROPOSED, with the derivation, what it changes and what it predicts. It is run as a declared variant beside his version, never in place of it, under the same knob and holdout rules.

- **Posted:** the day-one cavity note is issue [#117](https://github.com/lilalittle/asymmetric-tensor/issues/117), linked to commit `bef8042`.
- **Objective (2026-12-12):** reality alignment is a hard filter; only then minimise distance to his theory. The wider space of media, the reality razors and the distance metric are in [ALTERNATIVES.md](../proto/amtflow/ALTERNATIVES.md) and [task-alt](task-alt.md).
