# UI notation lab (for [JSX for machine code](../jsx-for-machine-code.md))

Stdlib Python 3.11+. Light enough for gold (parsing and scoring); the model runs happen on tosh.

| file | what |
|---|---|
| [vocab.toml](vocab.toml) | the single source: roles, attributes, bind types, verbs, native control per platform, a11y role, rule revisions, type aliases |
| [ui.py](ui.py) | five surface parsers (indent, xml, sexp, rows, json) → one IR; checker (`parsed`/`vocab`/`wired`); laws L1–L3; the headless host (`snapshot`, `act`); deterministic TUI layout; canonical wire rows; printers for round trips |
| [walk.py](walk.py) | the indent notation walked the way machine code would (bytes, a role table, a depth stack); cross-checked against `ui.p_indent` |
| [tasks.py](tasks.py) | the four app prompts and their scripted transcripts (`task` rung); golden transcript recorder |
| [prompts.py](prompts.py) | the system prompts per rule revision and notation; `spec/<rev>/` holds them as sent |
| [harness.py](harness.py) | runs local GGUF models through llama.cpp's `llama-server` (on tosh) and records raw answers |
| [hosted.py](hosted.py) | the same through `opencode run` for a hosted reference model (Haiku) |
| [score.py](score.py) | mechanical scoring of raw answers → `runs/<run>/scores*.md` |
| [ref/](ref/) | hand-written reference apps (indent), their wire rows and golden transcripts |
| `runs/<run>/raw/*.jsonl` | every raw model answer with model, quantization, prompt rev, temperature, seed, timing |

```sh
python3 ui.py check indent ref/todo.indent        # label reached + missing rungs + broken laws
python3 ui.py tui indent ref/settings.indent      # the TUI frame and every rect as numbers
python3 ui.py rows indent ref/login.indent        # the wire
python3 tasks.py transcript indent todo ref/todo.indent
python3 walk.py ref/*.indent runs/*/raw/*.jsonl   # walker vs reference parser
python3 score.py runs/r2                          # rescore (rules from each record's rev)
python3 score.py runs/r1 --rules r2               # r1 answers under r2 rules: the rule change alone
```

Model runs (tosh; llama.cpp b13171 Vulkan prebuilt and GGUFs in `~/ilk-lanes/jsx-llm/`, not in the repo):

```sh
python3 harness.py r3 ~/ilk-lanes/jsx-llm/runs/r3 ~/ilk-lanes/jsx-llm/llama ~/ilk-lanes/jsx-llm/models [MODEL...]
```

Conventions (written once, here and in the module docstrings): a rule revision never changes meaning under an
older rev's records (`vocab.toml [rules]`); raw answers are never edited; the walker's quoting rule is normative
and the reference parser follows it.
