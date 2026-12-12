---
id: task-uilines-round5
level: low
status: pending
blocked_by: ["task-uilines-research"]
---

# Round 5: widen the notation, test it on the smallest models again, with enough samples to mean something

Rounds r1–r4 used 4 apps × 3 samples per model and notation: differences of a few answers are noise. Round 5:

- **Widen** where real apps need it, each as a vocab.toml rule revision with its reason: `show=name` (a bool hides a
  node; native `setHidden`), list items with more than text, `run NAME` for host services with typed results,
  a number field. Keep the static-shape host unless a widening forces a reconciler, and say which one does.
- **Test** on 10+ apps (including ones the phrasebook can't be copied into), 10 samples per cell, the four models that
  ever passed (qwen2.5-1.5b, smollm2-1.7b, llama3.2-1b, qwen3-0.6b) plus any newer sub-2B model, only the two
  best notations from r4. Add grammar-constrained decoding (llama.cpp GBNF from the walker's grammar) as its own arm:
  it may make syntax free and leave only wiring and task errors.
- Run on tosh (never gold); record raw answers; report intervals, not just ratios.

Done when the round's table and its raw answers are committed with the rule revision it tested.
