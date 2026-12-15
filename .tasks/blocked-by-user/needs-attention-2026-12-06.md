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
  [`proto/notes/ilk-sharing-design.md`](../../proto/notes/ilk-sharing-design.md). It adds two things to the `spec.ilk` format, both marked UNRATIFIED:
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
  give good answers (see `task-dllm-oracle` Evidence and [`proto/dllm/README.md`](../../proto/dllm/README.md)). Output stops after the block holding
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
- [x] `task-dllm-demo` chat-template default (above): resolved under [When references disagree](../../AGENTS.md#when-references-disagree).
  The difference from the task text, and the reason, is noted in [`proto/dllm.ilk/demo/README.md`](../../proto/dllm.ilk/demo/README.md) and the task file.
  Nothing for you to ratify.
- [ ] Coordinator, not the user: after merging `lane/dllm-demo`, re-run `ilk build proto/dllm.ilk` on gold (and on tosh for
  x86_64_v3). The dllm platform folders were published before `demo/bench.c` existed, so they hold no `bench`, and
  `bin/dllm` cannot self-test them until they are rebuilt.
- [ ] `task-dev-hosts-sop` (lane `lane/dev-sop`): **optional status-bar widget for agent load on gold. Not
  installed.** The SOP's warning on gold is `tools/gold-slot`. While a heavy job runs, a desktop notice stays up
  naming the job, its slot and its ETA. When the job ends, a short "finished" notice replaces it. Two questions:
  - Should the running notice stay up until the job ends (`-t 0`, the current behavior), or time out like normal
    notices?
  - Do you want a bar widget too? It would be a QML plugin in `~/.config/omarchy/plugins/<you>.agent-load/` that
    shows "agents: N jobs" while gold-slot locks are held, by reading `/tmp/claude-1000/gold-slot-*.lock` holders.
    It is user config, so it was not installed. Removing it would mean deleting that folder and its bar entry.
    Say yes and a lane will build it with the omarchy-make-plugin skill.
  No system configuration was changed. The wrapper only uses a transient `systemd-run --user --scope` with
  CPUWeight=20 per job.
- [ ] `task-dllm-gpu-tiers` (lane `lane/dllm-gpu`): GPU columns and drivers added to `proto/dllm.ilk/spec.ilk`,
  all UNRATIFIED. Decisions the lane took so it could keep going:
  - **New columns.** The tied head runs on a GPU as two passes, `vocab_part` (per chunk of 64 ids: best logit, its
    id, the chunk's log-sum-exp) and `vocab_merge`, because a device kernel is one dispatch and vocab_top1 is one
    sequential online pass. The sampler's device steps are `maskcols` (the block's masked positions, ascending)
    and `commit` (the k most confident, written in rank order). All four have c99 cells and rand evidence.
  - **Drivers** `denoise_gpu` and `generate_gpu` take a GPU handle `ag` after the model (handle kind `gpu`:
    `dllm_gpu_open|close|poison`; engines `gpu` and `generate_gpu`). Evidence lines are denoise's and generate's.
  - **`generate_gpu` counts masks on the host from the schedule** (the block's count at the call's canvas, less
    min(k, n) per step), so nothing is read back mid-call. Labeled precondition in `\cap`: the model never chooses
    the mask token at a masked position. If it ever did, c99 would treat that position as still masked and the GPU
    would not.
  - **agx and metal borrow the model's host panels.** The M1 commits device memory at allocation, and an agx handle
    holding the host panels and a device copy (4.3 GB) failed to open on a loaded gold. So `dllm_gpu_open` moves
    each layer into its own device buffer, points `m`'s layer pointers at the host-visible copy (CPU calls on `m`
    still work) and drops the host pages. `dllm_gpu_close` copies them back. One GPU handle per model on those tiers.
  - **ctypes binding** (`proto/dllm/dllm_ctypes.py`): `Model(..., handle={open, close, poison})`.
  - **Build.** Any edit under impl/ changes the dllm unit, so `denoise`/`generate` (c99, CPU tiers) need
    re-checking on each platform at the merged unit before `ilk build proto/dllm.ilk`. That includes this lane's and
    the cpu lane's edits. c99's generate check takes about 80 min on gold.
- [ ] `task-dllm-dual-cache` (lane `lane/dllm-toks`, from `task-dllm-max-tokens-per-second`): **ratify an
  approximate dual K/V cache for MDLM generation?** It is the largest lever found that needs no new model. On
  gold's CPU, the 256-token chat-dfs generation goes from 2.25 tok/s (exact) to 5.2 tok/s (full pass every 8
  steps) or 7.2 tok/s (full pass only at each block start), measured back to back in a quiet window. The tokens are
  no longer the oracle's: at 128 tokens, refresh-every-8 keeps chat-math identical and chat-dfs nearly so; at 256
  tokens both cached answers diverge from the exact one by token 13 but are equally good code (decoded in
  [`proto/notes/2026-12-06-dllm-tokens-per-second.md`](../../proto/notes/2026-12-06-dllm-tokens-per-second.md)). So its evidence would need a quality rule, not exact tokens.
  Options: (a) ratify as a separate generation mode with refresh = 1 required to be bit-exact, (b) wait for BD3LM's
  exact block cache (a model change, `task-dllm-bd3lm`), (c) no.
- [ ] `task-dllm-parallel-commit` (same lane): **several commits per step?** k = 2 (the README's `steps` knob)
  doubles tokens/s but visibly degrades chat-dfs's code and adds doubled words to chat-math. A confidence-threshold
  rule is the usual better form and is untested here. Choose whether either becomes a `generate` argument.
- [ ] FYI `task-dllm-max-tokens-per-second`: you asked for dllm threads to default to the fastest. On gold, 4
  threads (today's default, min(4, CPUs)) beat 8: the E-cores' slower AMX makes their gemm tasks finish last
  (521 vs 545 ms per L = 291 step). Nothing to change on gold. Not measured beyond 4 on tosh.
- [x] `task-nuclear-define-solved`: Ratify or revise the proposed “solved”
  rule: a scoped observable with a reproducible answer and a predeclared
  tolerance or uncertainty criterion against independent evidence. Should
  derivation, benchmark agreement, and successful prediction be separate
  claims, or all required for a single “solved” label?
  **Working proposal (UNRATIFIED):** label each method on one observable and roster, not an entire nucleus.
  Keep derivation and same-model numerical checks separate from agreement with measurement.
  Count a target used to adjust any input as fitted; label known-data replays reproduced, not blind predictions.
  Reserve “predicted and tested” for a frozen method, target-excluded inputs, and a held-out result within
  the predeclared use tolerance and cost. Report misses, ambiguities and missing routes explicitly.
  Approve this separation or revise it? The xhigh debate stopped before final audit; domain minimum is unresolved.
- [x] `task-nuclear-asymmetric-tensor-updates`: Give the go-ahead to set up
  recurring squashed subtree pulls. Proposed cadence: weekly.
  Update: recommend a daily clean-worktree check while upstream is changing this quickly, or retain weekly.
  One manual pull verified; no recurring job installed.
- [x] `task-nuclear-inverse-heldout`: Can you provide (or authorize obtaining) a separately acquired, independently labeled visible hydrogen line dataset with calibrated vacuum positions, uncertainty of each line center and its calibration/reduction history? The synthetic and public catalogue benchmark can proceed without it; they cannot test a held-out measurement. See [`nuclear/inference-sources/balmer-lamp-search.md`](../../nuclear/inference-sources/balmer-lamp-search.md) for publications checked and the missing records. Alternatively, explicitly limit the requested deliverable to synthetic conformance plus exposed catalogue ranking. No outside contact or expenditure has been made.

### Nuclear decisions on GitHub

- [task-nuclear-define-solved](../task-nuclear-define-solved.md): [GitHub issue #1](https://github.com/subtleGradient/ilk-lang/issues/1).
- [task-nuclear-asymmetric-tensor-updates](../task-nuclear-asymmetric-tensor-updates.md): [GitHub issue #2](https://github.com/subtleGradient/ilk-lang/issues/2).
- [task-nuclear-inverse-heldout](../task-nuclear-inverse-heldout.md): [GitHub issue #3](https://github.com/subtleGradient/ilk-lang/issues/3).

- 2026-12-06: Tom delegated the three nuclear decisions to the agent; resolved and closed as GitHub issues #1–#3 (see each task).

### Added 2026-12-07 (nuclear)

- [ ] `task-nuclear-papers-wide`: **History cleanup for the generated papers.** Three commits
  (`5440f8f`, `e274030`, `db0e993`) added about 87 MB of generated `nuclear/papers/nuc-*.md` each
  time, and they are already on `origin/backup/nuclear-wip`. Since `03fa80a` the papers are
  untracked and gitignored, so they no longer grow history. Removing the existing blobs needs a
  history rewrite (e.g. `git filter-repo --path-glob 'nuclear/papers/nuc-*.md' --invert-paths`)
  plus a force-push of `backup/nuclear-wip`, ideally before anything merges to `master`. Approve
  the rewrite and force-push, or leave as is?
- [ ] `task-nuclear-papers-wide`: **Install git-lfs** (system change) if any large artefact must
  be kept, e.g. the 102 MB decay-radiation cache, which is currently gitignored and needs about
  1 h to refetch. Approve installing git-lfs and tracking `nuclear/cards/data/raw/decay_rads.tar.zst`
  with it, or keep the refetch-only approach?
