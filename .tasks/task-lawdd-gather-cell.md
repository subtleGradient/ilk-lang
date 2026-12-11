---
id: task-lawdd-gather-cell
level: low
status: done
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

## Evidence (2026-12-11)

**Started 00:44:50, ended 01:01 (EST).** No token count was recorded.

| step | time |
|---|---|
| read the tasks, notes and tools; write the listing (24 words, one wrong label number) | 00:44:50 to 00:45:50 |
| first `ilk check` on cake refused: no packed dllm weights there | 00:45:53 to 00:46:21 |
| **waiting:** copy the weights (2.4 GB) from gold into the lane on cake | 00:46:54 to 00:50:20 |
| during that wait: shared harness, `gather`'s domain and mutants | 00:47 to 00:49:34 |
| first bounded run, all mutants as predicted | 00:49:40 to 00:50:42 |
| `ilk check` passes; first speed numbers | 00:51:09 |
| speed: one rewrite and seven scratch variants, none good enough | 00:51:10 to 00:56:47 |
| keep a slower cell out of builds (`ilk.py`) | 00:56:47 to 00:58:10 |
| final run on cake, then this text | 00:58:25 to 01:01 |

cake was busy throughout (load 6 to 15 on 10 cores).

**Reached: `bounded`** for `dllm:gather/aarch64@darwin-arm64`, cell hash `bf024d5237553f4a`. Missing: `swept`, `golden`,
`footprint-proved`, `proved`. The listing has the same 24 words as the retro's draft, and it uses 10 of the 34 admitted encodings.

- `ilk check proto/dllm.ilk --col gather` on cake: pass, 8 `\ev` cases. `ilk cap`: pass, leaf.
- **Bounded:** 7,805,344 inputs in 15 s, each run twice. The domain is stated in
  [gather_bounded.c](../proto/dllm.ilk/laws/gather_bounded.c), the record is
  [gather_bounded.result.json](../proto/dllm.ilk/laws/gather_bounded.result.json). Each array lies against an unmapped page, above it
  in one run and below it in the other, so an access just past either end faults even if its value is thrown away. (`bias`'s run
  can't see such reads.) The C copy of the law agrees with `\law` on 344 cases under ilk's own checker.

### Mutants

Predictions were written before the run, and all held. `\ev` means the column's own cases, drawn and judged by `ilk check`'s code.

| mutant | kind | `\ev` | bounded |
|---|---|---|---|
| `pad-one-too-many`: pad loop stops on `>`, not `≥` | plausible | caught | caught (fault) |
| `no-empty-guard`: no test before the row loop, so `R = 0` writes a row | plausible | **slips** (no case has `R = 0`) | caught (fault) |
| `t-in-register-t`: counter `t` kept in the register spelled `t`, which is x19 | plausible in this syntax | **slips** (ctypes can't see it) | caught (callee-saved) |
| `cols-low-12-bits`: index cut to 12 bits, wrong only from 4096 up | built to slip | **slips** | **slips** |

So the bounded run catches every plausible slip here. Of these four, only the last needs the proof.

### Speed: slower than C99, so it doesn't ship

cake, 1,024 rows, lowest of 400 rounds, from [speed.py](../ilk/bounded/speed.py):

| n, ldx, ldy | C99 | this cell | ratio |
|---|---:|---:|---:|
| 1, 512, 32 | 2.5 µs | 10.2 µs | **4.09** |
| 16, 96, 32 | 5.6 µs | 10.5 µs | 1.88 |
| 33, 512, 64 | 16.2 µs | 19.7 µs | 1.21 |
| 64, 96, 64 | 13.3 µs | 18.6 µs | 1.40 |
| 64, 512, 64 | 19.6 µs | 19.9 µs | 1.01 |

Retro 1 guessed that scalar code would lose nothing. It was wrong: clang pads with `bzero`, unrolls the copy 8 times and loads two
indices with one `ldpsw`.

**Can the 34 encodings do better? Yes, but not enough.** The best variants zero the row's tail with `st1` first, then copy two
or four at a time. Over n = 1..64 they take 1.02 times C99's time at `ldx` = 512 and 1.13 to 1.22 times at `ldx` = 96, at
roughly twice the instructions ([variants and bench](../proto/notes/lawdd-gather-speed/bench.c)). The likely limit is one load per index.
Some shapes (n = 18 to 27) also lose about 20 cycles a row, which I did not explain. Since none could ship, the cell stays the
24-instruction draft, the one the retro's prediction is about. **For retro 2:** a `gather` worth shipping would be a bigger proof.

**What keeps it out.** `build` took the most specific tier that passed, with no way to refuse a slow one. Now `speed.py --record`
writes a verdict for the cell's exact words, and `build` skips a cell marked `slower` ("Held cells" in `ilk.py`'s docstring).
Checked: after the record, `gather` binds to `c99` on cake. The verdict also holds on gold and any other host that has not measured it.
Not measured on gold.

### What the third cell can reuse

[bounded.py](../ilk/bounded/bounded.py) (build, port check, mutants as edits of listing lines, record), `speed.py`, and
[a64_call.h](../ilk/bounded/a64_call.h) (guarded arrays, the call with sentinels). `gather`'s own part is 95 lines of C and 37 of Python.
`bias` still has its own copy of the trampoline: moving it means rerunning its 513 M cases, which buys nothing now.

### Friction with the listing syntax

For [the syntax experiment](task-ilk-mc-author.md). Three lines were refused, each with a clear file:line; none reached a run.

1. **Label numbers must be in address order**, so a forward branch needs a number you don't know yet, and adding one label renumbers
   the rest. I got one wrong in 24 lines.
2. **`st1.p.4s 7 a i F`:** nothing in the name says that `7` means one register or that `F` means "step by 16". I wrote
   `st1.p.4s a i` and had to read the table.
3. **A note must come before the label**, not after it.
4. **Letters hide the calling convention.** `t` is x19, callee-saved, and the natural name for a counter `t`. Nothing warns, and
   `\ev` passes. `ilk cap` could refuse a write to x18 to x29 or v8 to v15 that is not saved.
5. The style and script lines of the prologue must match byte for byte. I copied `bias`'s.
6. `and.i n n 1 62 61` is `and x13, x13, #-4`: copied from another cell and checked with `objdump`, not worked out.

### Other friction

- `ilk check` on any dllm column needs the 2.4 GB weights, though only the drivers use them. They are now in
  `lane-gather-cell` on cake (2.4 GB; `tools/ilk-remote clean cake lane-gather-cell` frees them).
- `tools/ilk-remote` breaks on a command that contains newlines and quotes (its `echo` line). A script file works.
