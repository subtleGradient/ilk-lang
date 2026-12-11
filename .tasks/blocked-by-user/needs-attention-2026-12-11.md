# Needs attention — 2026-12-11

Blocker ID: `task-needs-attention-2026-12-11`

- [ ] `task-lawdd-aapcs64-checklist`, `task-lawdd-ratify-redteam-xfamily`: an agent from a model family other than Claude is needed.
  OpenAI returned "usage limit reached" on 2026-12-09, 12-10 and 12-11, and opencode's free models refuse the
  isolated runs. Any one of these unblocks both: the OpenAI limit resets or is raised, or another provider (Gemini,
  Grok, ...) is connected to OpenCode. Say "retry the outside reviews" when one is ready. The checklist review has its
  brief in the task file.

  Also waiting for the same reviewer, not blocking anything today: `ilk/lean/IlkLean/A64/Float.lean` (35 lines, each beside the Arm
  pseudocode it stands for; every float proof will rest on it) and `Abi.lean` (`task-lawdd-abi-shapes-review`).
