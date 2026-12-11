---
id: task-lawdd-gather-cell
level: low
status: pending
blocked_by: []
---

# Write `dllm:gather/aarch64` as a listing, and test it

The contract is column `gather` in [spec.ilk](../proto/dllm.ilk/spec.ilk). A tested 24-instruction draft is `gather` in
`proto/notes/lawdd-retro-1/drafts.s`. Write it as `proto/dllm.ilk/impl/aarch64/gather.ilk.a64.htm`, with no `.s` beside it
([how a listing is a cell](task-ilk-mc-source.md)). Use only the 34 admitted encodings (`count.py` in the same folder shows it).

Before any proof exists, also:

- Run it natively on **every** input of a stated small domain, with guards around `y`, as
  [bias_bounded.py](../proto/mayaz.ilk/laws/bias_bounded.py) does, and record `bounded`.
- Choose four mutants and write down whether `\ev` and the bounded run catch each. At least two must be plausible slips, not
  built to evade the tests. Retro 2 needs these to say what the proof bought.
- Compare its speed with C99 on cake. If it is slower, say so: `build` prefers this tier, so it must not ship slower.

Note the start and end time in Evidence. Done when `ilk check proto/dllm.ilk --col gather` passes on cake, `bounded` is
recorded, and the mutant table and the speed are in Evidence.
