---
id: task-ems-fit
level: low
status: done
blocked_by: []
---

# Find out whether Energy Minimization Search (EMS) helps anything we already do

The user (2026-12-10) pointed at [EMS](https://github.com/energy-based-model/ems) (Rodriguez, Kim, Guo and Du,
[arXiv:2612.07853](https://arxiv.org/abs/2612.07853), code at `7fc2dc1`) and asked whether it is useful for our
experiments. EMS trains one energy that does not depend on a noise level (Equilibrium Matching, plus optional
contrastive supervision), sums it over local pieces of a bigger problem, and solves by gradient descent from many
random starts, keeping the lowest energy.

Two tests, both with the control the paper leaves out:

1. **Is the learned energy needed?** Reproduce 8-Queens with the authors' code. Compare with a hand-written energy
   under the same search, and with a plain classical solver.
2. **α-centre seeds.** The one place here with EMS's shape: learn from small instances (4–8 α), compose to larger
   ones, and check with a trusted but expensive energy (Binyamin's M05). An earlier lane tried a *noise-conditioned*
   learned energy (`nuclear/anytime/diffseed.py`; its report is `nuclear/anytime/diffseed.md` at `b1858c9` on
   `lane/nuclear`). It lost to screening the same number of ordinary seeds with no model. EMS's claim is that a
   single time-invariant landscape does better than a noise-conditioned one, so this is a direct test.

## Plan for test 2, frozen before any run

- **Scope.** Exposed counts only, M05 at `03af72a`. No forecast target (11, 12, 15+ α), no measured value, no
  lockbox or holdout card.
- **Split.** Develop on 4–7 α. Test on **8 and 9 α**, opened once, after the method is committed. Each model is
  trained without the count it is tested on; for 9 α that means 4–8 α only.
- **Arms**, each allowed 128 M05 energies at Euler order 10 to choose its starts, keeping the lowest 16 that differ
  by more than 0.15 fm (rms of sorted pair distances):
  - `ems`: proposals from the learned energy.
  - `screen`: ordinary v2 seeds 0–127. No model.
- **Search.** The v3 start (`fastsearch_run.run_start`, mode `warm`) and the frozen pool's fine check, both
  unchanged, on one host.
- **Score.** Starts that reach the confirmed basin (the frozen same-basin test against the v3 checkpoint), out of 16
  per arm per count. Also the cost per hit.
- **Verdict rule.** EMS *helps* if it has at least 6 more hits than `screen` over the 32 test starts and is not
  behind at either count. *Hurts* is the mirror image. Anything else is *no demonstrated difference*, which counts
  against EMS because the screen needs no model.

## Method frozen after development (6 and 7 α only), before any M05 energy at 8 or 9 α

`emsseed.py` defaults at this commit: the paper's pairing (no alignment), λ 4, β 1, 3,000 steps, 300 descent steps
at η 0.05 with Langevin heat 0.3, seed 0, 4,096 draws cut to 128 by learned energy. One training seed. Heat was chosen
because it was the lowest that filled 16 distinct starts at 7 α. At 7 α, `ems` hit 13/16 and `screen` 11/16
(plain v3 starts on file: 5/8).

Done when both tests are scored, the report says where EMS fits and where it doesn't (with the reason for each area
considered), and any follow-up worth doing is its own task.

## Evidence (2026-12-11, lane/ems)

Summary: [what fits and what doesn't](../proto/ems/README.md). Reports: [α-centre seeds](../nuclear/anytime/emsseed.md)
and the [8-Queens control](../proto/ems/queens_control.py).

- **Test 1.** The authors' code reproduces 100/100. The exact minimiser of their matching loss solves 33, simpler
  written energies 8 and 0, and min-conflicts 100 with no energy at all.
- **Test 2, frozen verdict: no demonstrated difference.** `ems` 28/29, `screen` 25/32 over 8 and 9 α (16/16 and 16/16;
  12/13 and 9/16). Deviation from the plan: at 9 α EMS supplied only 13 distinct starts, not 16.
- **Not run:** nuclear masses, dllm and an ILK package. The reasons are in the summary and are labelled as reasoning.
- **Follow-up:** [screen the α-centre starts](task-nuclear-alpha-seed-screen.md), which needs no EMS.
