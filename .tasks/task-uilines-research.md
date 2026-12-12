---
id: task-uilines-research
level: low
status: done
blocked_by: []
---

# Research: what a "JSX for machine code" could be, tested on the smallest models

Pile and slice UI-description notations (hyperslice-jr), choose the least-unfit notation for native controls hosted
by tiny code, write a headless reference host and checker, and measure which notation the smallest models can write.

Done when the note, the lab, the raw model answers and their scores are committed.

## Evidence

2026-12-11, Claude Opus 5.5 (subagent). [JSX for machine code](../proto/notes/jsx-for-machine-code.md) and
[the lab](../proto/notes/jsx-for-machine-code/README.md).

- Reference repos read at their pins (repos/repos.tsv): rune 1e2874216e47, react bd1b10d8245d, ui-sdk 123792385d26,
  effect-ui 9a74c8278e18. GPUI from memory only (label asserted).
- Models on tosh (llama.cpp b13171 Vulkan, GTX 1080; nothing heavy on gold): gemma-3-270m, SmolLM2-360M,
  Qwen2.5-0.5B, Qwen3-0.6B, Llama-3.2-1B, Qwen2.5-1.5B, SmolLM2-1.7B; Haiku 4.5 through `opencode run` as a ceiling.
  Four rounds, 1 500 local answers + 80 hosted, all raw answers in `runs/`.
- Best round (r4): 45/240 scripted transcripts pass for the four models that pass anything (19%, 95% CI 14–24%);
  ≤0.5B models: 2/540 over r1–r3. Haiku 16–20/20 per round.
- Walker (`walk.py`) vs reference parser on every indent answer: 190 same tree, 0 tree disagreements; stage
  differences explained in the note §5.4.
- Not done (split into tasks): machine-code walker ([task-uilines-walk-a64](task-uilines-walk-a64.md)), headless
  machine-code host ([task-uilines-host-headless](task-uilines-host-headless.md)), a native host
  ([task-uilines-native-host](task-uilines-native-host.md)), round 5 ([task-uilines-round5](task-uilines-round5.md)).
