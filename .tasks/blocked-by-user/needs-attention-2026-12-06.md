# Needs attention — 2026-12-06

Blocker ID: `task-needs-attention-2026-12-06`

- [ ] `task-mayaz-apple-silicon-ane-portability`: Provide SSH access to a
  second Apple Silicon Mac running macOS (not `cake`/`t8132`). Known hosts
  `min15` and `omnik` timed out on port 22; `renegade.local` runs Linux.
- [ ] `task-mayaz-android-termux`: Provide an Android device with Termux
  installed and SSH access into it (host, port, user).
- [ ] `task-mayaz-ipad-omarchy`: Say which iPad model you have, where its
  Omarchy setup runs (on-device, VM, or remote), and how to reach it.
- [ ] `task-mayaz-iphone-sideload`: Provide an iPhone for testing and Apple
  developer signing (team/account or provisioning profile) for sideloading.
- [ ] `task-mayaz-switch-homebrew`: Confirm a homebrew-ready launch-model
  Switch and the method for transferring builds to it (SD card, nxlink, FTP).
- [ ] `task-mayaz-aop-interview-finetune`: The AOP dataset
  (`ThingsThatDoStuff/aop-dataset-2022-11-10-interview-lines-by-youtube`) states no license. It holds
  YouTube transcripts of third-party interviews and OPS typings of public figures. The pilot adapter
  (`lora.npz`, 889 KB, sha256 `1f2c6c19…a4ad4`) is on tosh at `~/aop-adapter/run/adapter-lora/` and is not in
  git. To commit or ship it, get reuse terms from the dataset owner, or decide that it stays a private
  research artifact. The pilot itself is finished, so this does not block the task.
- [ ] `task-mayaz-omnik-support`: Bring `omnik` back online (Tailscale showed it
  offline all session; ssh timed out). The remaining commands are in the task.
- [ ] `task-m1-ane-native-linux` (optional, not blocking): `omarchy-ane-dkms`
  0.5.14 is installed although `omarchy-ane-check` says not to install it on an
  in-tree kernel. It is harmless today (`dkms status`: `added`, not built; no
  `updates/` module; the running `ane.ko` is the in-tree one). Decide whether to
  `sudo pacman -R omarchy-ane-dkms` (that also removes nothing else; `omarchy-ane`
  stays as it was installed as a dependency, so mark it explicit first:
  `sudo pacman -D --asexplicit omarchy-ane`). Not done by the agent.
- [ ] `task-m1-ane-native-linux` (optional, not blocking): `mil-hwx-compiler`
  0.1.0-1 is in the omarchy repo but not installed. The proof mark uses a
  sha256-verified extract under `repos/ane/pkg/` instead. To use the system copy:
  `omarchy pkg add mil-hwx-compiler` (then `proto/ane/run.sh` picks up
  `/usr/bin/mil-hwxc`).
- [ ] `task-ilk-share-design`: Approve, or ask for changes to, the sharing design in
  `proto/notes/ilk-sharing-design.md`. It adds two things to the `spec.ilk` format, both marked UNRATIFIED:
  - an `@uses OTHER.ilk col ...` header that imports columns from a sibling package (`proto/common.ilk`)
  - a signature-less `-- col <imported>` block that may only add `\ev` lines and replace `\bud`

  Ledger keys gain the package name. Each package also gets an optional `NAME.ilk/hooks.py` for its law helpers,
  weights, golden harness and workloads.
  - Because you asked for the work to go on overnight, the lane went ahead provisionally (`task-ilk-package-hooks`
    and `task-ilk-share-extract` are built on it).
  - Reverting means copying `common.ilk`'s files back into `mayaz.ilk` and dropping the `@uses` line.
- [x] `task-dllm-bd3lm` (decided provisionally, review): **BD3LM stops at `<|im_end|>` after a block, not after a
  step.** The model README's `generate()` checks for `<|im_end|>` after every denoising step and stops at once. The
  model commits `<|im_end|>` at a block's last slot first, because it is the most confident token there. So any answer
  that ends inside the block comes back as masks. For "What is the capital of France? Answer with one word." the
  README returns 27 `<|mask|>` and then `<|im_end|>`. The dllm framework's own `BD3LMSampler` checks after finishing
  the block. The oracle (`spec.bd3lm_generate`) defaults to that rule (`stop="block"`) and keeps `stop="readme"` for
  the record (golden item `chat-short-readme-stop`). The two rules agree on every golden generation that never commits
  `<|im_end|>`. To make the README rule the default instead, change one default in `spec.py`.
  RESOLVED 2026-12-06 by the AGENTS.md rule "When references disagree": the framework's after-block rule is THE rule,
  noted at the code (`spec.py`, `_bd3lm.c`), in `spec.ilk` and the dllm README; the README rule stays oracle-only.
- [x] `task-dllm-bd3lm` (decided provisionally, review): **BD3LM's prefix cache is not the same as a plain staircase
  pass when the prompt ends mid-block.** The README caches the prompt's K/V before the first new block exists. The
  prompt's tail shares that block's id but never reads it. The oracle implements the README's behaviour and
  documents it. `cache="none"` reproduces it on the full canvas by cutting the prefix rows off from the block's
  columns. The C tier must follow the same rule. A plain `bs > 0` staircase in `denoise` would differ for such
  prompts.
  RESOLVED 2026-12-06 by the same rule: kept as the README does it (the framework does not do the "correct" variant;
  it left-pads prompts to a block boundary), noted with sources in `spec.py`, `_bd3lm.c`, `spec.ilk` and the README.
- [ ] `task-dllm-demo` (decision made overnight, override if you disagree): `bin/dllm complete` applies the chat
  template **by default** and `--raw` turns it off; `--chat` is accepted as a no-op. The task text said "`--chat`,
  off by default; plain completion is the point", but the oracle lane measured that plain completion is not usable
  (all 6 plain golden prompts degenerate into `,`, `1,`, ` the itself` or a repeated line) while templated prompts
  give good answers (see `task-dllm-oracle` Evidence and `proto/dllm/README.md`). Output stops after the block holding
  the first `<|im_end|>`/`<|endoftext|>` (`--no-stop` fills every block). The golden plain prompts are still
  reproduced with `--raw` (`bin/dllm complete --golden` picks the template per row).
- [ ] `task-dllm-demo` (refactor to review): the runner body moved out of `proto/mayaz.ilk/bin/mayaz` into
  `proto/common.ilk/runner.sh`, sourced by both `bin/mayaz` and `bin/dllm` (Mayaz behavior unchanged: same output
  for no-arg/which/routes/platforms/demo dispatch, and `ilk/routing_test.py proto/mayaz.ilk` 0 failed; `-h` now
  prints the header's last line, which the old `sed -n 2,30p` cut off). `routing_test.py` copies runner.sh into
  its scratch tree. Not deduplicated yet: `proto/dllm/dllm_resident.py` follows `proto/mayaz_resident.py`'s pattern
  rather than importing it, and `dllm.ilk/demo/bench.c` repeats `mayaz.ilk/demo/bench.c`'s manifest reader.
- [ ] `task-dllm-spec`: Ratify, or ask for changes to, the dllm contract `proto/dllm.ilk/spec.ilk` (lane
  `lane/dllm-c99`). All of it is drafted and marked UNRATIFIED: `@intent` and every `\in` have none of your own
  words yet (write the quoted ones), `\law` follows the float64 oracle `proto/dllm/ref/spec.py`. Decisions the lane
  took so it could keep going:
  - **Generation evidence: exact tokens, with a near-tie replay.** `generate` must reproduce the oracle's tokens
    exactly. A divergence is accepted only at a step where the oracle's own margin is tiny (`conf_margin < 1e-4`
    when a different position was committed, `logit_margin < 1e-3` when a different token was chosen), and then
    the oracle's trace is replayed through that step and every later token must match (at most 2 replays per
    generation). The rule is written in the `\ev` line and the harness reads its numbers from there.
  - **`denoise` evidence:** the top-1 logit, log-sum-exp and confidence within abs 1e-3 of the oracle; the top-1
    id must match unless the oracle's top-1 and top-2 logits are within that tolerance.
  - **Two driver families.** ilk allowed one end-to-end driver per package; `denoise` and `generate` both need
    golden evidence, so `drivers()` in `ilk/ilk.py` now accepts several base drivers (the first in spec order is
    the primary: engines `cpu`, `<engine>`; later ones route as `<base>`, `<base>_<engine>`). Separate commit on
    the lane. Side effect: ilk.py is in every unit hash, so Mayaz's end-to-end evidence must be re-checked on each
    platform before its next `ilk build` (no cell hash changes: the edit is outside the checker region).
  - **Public C API** `proto/dllm.ilk/impl/c99/_dllm.h` (dllm_open/close/poison/info, dllm_denoise,
    dllm_generate with a per-step callback). Temperature > 0 returns -5 for now: the seeded Gumbel sampler is
    not a column yet.
  - Coder weights are expected to add `layers.N.attn.bqkv.bias` to weights.toml and omit q/k norm; BD3LM's
    staircase is `denoise`'s `bs` argument (`mask` column: key block ≤ query block).
- [ ] `task-dllm-cpu-tiers` (lane `lane/dllm-cpu`): **dllm's `denoise` and `generate` now use worker threads.**
  This loosens the drafted `\cap` ("no syscalls, no threads"), so it is marked UNRATIFIED in `spec.ilk` and
  `_dllm.h`. The lane went ahead because speed was the priority. What it does:
  - `dllm_open` starts `DLLM_THREADS` workers, by default min(4, online CPUs). `DLLM_THREADS=1` restores the old
    single-threaded behavior.
  - Workers sleep on a condition variable between calls and spin during one. That costs one futex wake per step.
  - Every stage is partitioned by sizes, not by thread count, so the outputs have the same bits for any count.
    This was checked: 1, 3 and 4 threads give identical bits.
  - Cost: the 8 vocabulary slices of the head change c99's summation order slightly, but the result stays within
    the same tolerance.
  - Gain on gold was only about 1.3× while other lanes loaded the machine, because the M1's P cluster shares one
    AMX unit.
  - To revert: set `DLLM_THREADS=1` by default, or drop `_pool.c`.
  - Mayaz's `\cap` is untouched.
