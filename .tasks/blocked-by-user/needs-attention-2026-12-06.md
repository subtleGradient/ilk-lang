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
- [ ] `task-dllm-coder` (lane dllm-coder): decisions taken while you slept, all UNRATIFIED:
  - The Coder weights are a second set run through the same columns, selected per evidence line: `\ev golden 8:
    model coder ...` on `denoise` and `generate` (spec.ilk). `hooks.py` resolves those lines to `proto/dllm/golden/coder/`
    and to the Coder's packed weights, which must hash to the committed `golden/coder/weights.sha256` (a unit
    source). ilk's own `weights_file` stays Qwen3's, and ilk.py is unchanged. Alternative: a per-package list of
    weight sets in ilk itself.
  - Extra shape evidence for the imported columns: gemm with K 896, 4864 and 64, and rope_heads with hd 64. These
    change those cells' hashes, so they were re-checked.
  - Both models' plain (no chat template) code completion is unusable; see `proto/dllm/golden/coder/`. The demo's
    `bin/dllm complete --model coder` should therefore default to the Coder's chat template, which has no `<think>`
    block (README system message), as recommended for Qwen3.
  - Gold rebooted at about 11:00 and killed an in-flight `ilk check`, and `/tmp/claude-1000/gold-slot.sh` was lost
    with /tmp. The dllm-coder lane recreated the script with the same content.
