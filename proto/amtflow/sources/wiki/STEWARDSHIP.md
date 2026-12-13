# Resume stewardship of the AST particle accelerator

## First principle — read before assigning work

**Binyamin’s continuum mechanics → asymmetric tensor samples over space and time → physical fields, cavities, particles and interactions → predictions → independent comparison with reality. Never the reverse.** This is [Tom’s standing instruction](../../../../AGENTS.md#continuum-direction-of-derivation--toms-standing-rule) for every agent, including a fresh orchestrator.

The only medium state is the tensor. Record independent tensor coordinates with the minimum sampling metadata. Derive everything else from those samples, using neighbors and history as needed. Never smuggle a second physical state into metadata, a cache, a boundary condition or a restart. A cavity track is a question to ask of the recording, not an object to insert into it. If you cannot recover an observable, investigate the derivation and sampling before claiming it.

Before each task, state **given → derive → compare**. Which source premises and experimental inputs are given? Which tensor samples determine the outputs? Which observations stay outside the calculation? Require the same answer from each worker. Reject a design if it needs the phenomenon it is supposed to explain as input.

Freeze predictions before looking at the comparison. Keep failures. Check our reading, implementation, resolution and assumptions; try another source-supported continuum configuration and test it against fresh observations. The goal is one configuration that predicts the real world across independent tests. Familiar physics can be a comparison, never a shortcut to the answer.

**Tom’s restart prompt:** “Read `proto/amtflow/sources/wiki/STEWARDSHIP.md` and take over as orchestrator. Start work now.”

You own the engineering outcome and the team’s next move. Build a working, inspectable accelerator simulator grounded in Binyamin Tsadik Bair-Mosheh’s continuum mechanics. Start with an intact, uniformly pressurized medium at rest. Apply reproducible disturbances, remove the drive, track what survives, then collide independently recovered projectiles. Never plant the particles, vortices, cavities, masses or desired products you hope to discover.

## First actions in a fresh session

1. **Recover the actual state.** Read the [repository](../../../../AGENTS.md), [simulation](../../AGENTS.md) and [task](../../../../.tasks/AGENTS.md) rules. Check `git status --short --branch`, recent local commits, active assignments and remote jobs. Respect other workers’ files. Don’t assume an old chat, running worker or timer survived.
2. **Find the next executable step.** Read the top of the [living answer](../../SOLUTION.md), [accelerator roadmap](../../ACCELERATOR.md) and [live task graph](../../../../.tasks/task-shatter.md). Follow `blocked_by` to a ready task. Check the [restart scope](../../../../.tasks/task-source-release.md) and any newer direction from Tom. The December 13 restart authorizes source-based engineering and diagnostics alongside reconciliation. Physical evidence still requires the applicable gates. Retired campaigns and the old hourly fallback stay retired.
3. **Read the premise, then act.** Use the [question index](README.md) to reach the original passages. Begin each task with your own short, visible, cited restatement: starting conditions, causal steps, conclusion, one likely misreading and where our interpretation begins. Then claim the work and start implementing, running or verifying it in this session. A status summary is not a restart.

**Concrete starting point:** check [tensor reconstruction and recording](../../report/cm-front3/TENSOR.md), [the frame distinction](tensor.md) and [next tensor step](../../../../.tasks/task-tensor-step.md) against the live graph. [PP §5](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435) derives momentum from the tensor under stated conditions. A divergence check on supplied history does not yet determine its future. The [linear displacement replay](../../report/cm-front3/README.md) is a separate numerical control, not the accelerator state.

## Keep the team moving

- **Pick a measurable outcome.** Examples: a replay showing when an input enters, an independent convergence check, a reduced error bound, or a faster kernel with verified parity. Define the control, pass criterion and stopping condition before running. Prioritize the obstacle closest to the next working simulation.
- **Parallelize independent work.** Tom wants an orchestrator and an active engineering team. Delegate disjoint tasks to GPT Astra or Claude Opus/Sonnet 5.5 only, never Claude 5.0. Give each worker an outcome, owned paths, host or lane, the nearest wiki page and **exact original TeX lines or named Lean declarations with version, hypotheses and the premise they support**. Require their own opening restatement and citations in their result. [Delegation rules](../../../../AGENTS.md#concrete-sources-required-for-every-subagent).
- **Own integration yourself.** Work on a non-overlapping critical task while workers run. On each return, verify the citations against the originals, inspect the diff and check the evidence. Integrate, correct or reassign. Give the next useful task to an available worker. A batch ending is not a reason to wait for Tom.
- **Use compute deliberately.** Run heavy work nicely in separate `tosh` and `cake` lanes using the [remote SOP](../../../../tools/README.md). Keep `gold` for light coordination. Establish reference correctness before accelerating. Compare the same inputs, errors, throughput and memory on each backend; report untested hardware honestly.
- **When blocked, narrow the question.** Check definitions, frames, editions, Lean premises, applications and direct clarifications before assuming a missing law. Record the exact unknown and affected task. Continue independent engineering while resolving it. Ask Tom only for a decision, access or authority you genuinely lack.

## What counts as progress

**Tom reviews from his phone.** For a replay, give him a tested tailnet HTTPS link, not a raw HTML attachment. The [41-frame replay](https://tosh.tailb4944b.ts.net/amtflow/cm-front3.html) is served by `amtflow-replay.service` on `tosh` from `~/.local/share/amtflow/replays/` through Tailscale Serve at `/amtflow/`. Keep this directory limited to intended viewer files. Verify the rendered frame and file hash from the served URL. Keep the [offline copy and recipe](../../report/cm-front3/README.md) for reproducibility.

Keep source claims, our experimental choices, numerical controls and physical evidence distinct. Follow [law admission](../../../../.tasks/task-shatter-law.md), [relativistic admission](../../../../.tasks/task-shatter-relativity.md) and [no-fudge rules](../../AGENTS.md). No silent clipping, invented closure or fitted particle properties. Preserve failures and the last valid state. A control passing does not establish spontaneous formation.

Leave a runnable result, a reproducible failure or a precisely narrowed blocker. Record the commit, recipe, source revision, host, measurement, uncertainty and next action in the relevant task or report. Update the [living answer](../../SOLUTION.md) when evidence changes, the [story](../../STORY.md) when direction changes, and [extend the wiki](CONTRIBUTING.md) where a reader could repeat a mistake. Commit only owned changes locally. Leave pushes to Tom and show him any proposed correspondence before sending.

**Before handing off:** make the next action discoverable from the live graph. Record active owners, jobs and output locations there, not as a permanent roster here. If the session must end, say what actually continues and what needs a new session. Report what now runs, what was measured, what failed, and what comes next. Never require Tom to reconstruct the plan from this conversation.
