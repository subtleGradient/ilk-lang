# Dev hosts: remote first, gold last (SOP)

`gold` (M1 Air, 16 GB) is the machine the user is sitting at. When agents saturate its CPU or GPU, the desktop
lags enough that the user may reboot mid-check. So do heavy work elsewhere, and come to gold only for what has to
run there.

## Which host for what

| host | ssh | use it for |
|---|---|---|
| `tosh` | `ssh tosh`: i7-7700K + GTX 1080, 32 GB, Linux | the default for development, builds, long sweeps, model runs, CUDA/Vulkan, x86_64 evidence |
| `cake` | `ssh lila@cake`: M4 mini, macOS, Nix | aarch64 and AMX logic, Metal and Core ML/ANE, darwin-arm64 evidence |
| `renegade` | `ssh renegade.local`: Firefly RK3328, 4x Cortex-A53, 4 GB, Linux; wired to tosh at 10.42.0.184 | ARM Linux performance (`tick`), with the load generator on tosh; nothing else runs there |
| `gold` | local | only the final gold-specific work, once the basics pass elsewhere: agx and aarch64_amx/Linux evidence, `build` for gold's folders, and demos meant for this desk |

Evidence counts only on the platform that produced it. A PASS on cake or tosh says nothing about gold, so gold
still needs its own run at the end. That run should be a short confirmation, not where the debugging happens.

## Remote runs: `tools/ilk-remote`

```sh
tools/ilk-remote tosh -- ilk check proto/mayaz.ilk --col colscale      # sync, run, fetch the ledger, ilk merge
tools/ilk-remote cake --rm -- ilk check proto/mayaz.ilk --col colscale # ...and remove the lane dir afterwards
tools/ilk-remote --fetch proto/mayaz.ilk/bin/ tosh -- ilk build proto/mayaz.ilk   # bring published binaries back too
tools/ilk-remote ls tosh                                                # lane dirs, sizes, live runs
tools/ilk-remote clean tosh [LANE|--all]                                # remove lane dirs
```

### Long runs: `--detach`

A foreground run is tied to the shell that launched it. If SSH drops, or the local shell times out and kills the
launcher (exit 143), the receipt is lost and the remote process can keep running as an orphan. Run anything longer
than a few minutes detached:

```sh
tools/ilk-remote tosh --lane my-lane --detach -- ilk-python nuclear/x.py   # sync, start, print the JOB id, return
tools/ilk-remote status tosh JOB                    # running (with PIDs) / exited rc=N / died, and the log's tail
tools/ilk-remote fetch tosh JOB --fetch nuclear/out.json   # full log, ledger merge, outputs; exits with CMD's rc
tools/ilk-remote kill tosh JOB                      # end the job's whole process group, then fetch it
tools/ilk-remote ps tosh [LANE]                     # every process working in a lane dir, orphans included
```

- **Survival.** The command runs in its own session (`setsid nohup`; Perl's `setsid` on macOS), so it does not
  depend on any SSH connection. It does not survive a host reboot; `status` then says `died`. `systemd-run --user`
  is not used, because without linger (tosh) its units end with the last login.
- **Files.** The lane's `.ilk-remote/<job>.{log,rc}` hold stdout and stderr together, and the exit code.
- **One unfetched job per lane.** Until a finished or dead job is fetched, syncing into its lane (foreground or
  detached) and cleaning it are refused with exit 73, and `clean --all` skips it. Use another `--lane` meanwhile.
- **Outputs.** A later sync never deletes a file a job wrote; `clean` does. A sync can still *overwrite* a file the
  job changed if the worktree has the same path (for example, a tracked results file), so `--fetch` those first.
  `fetch` lists what the job wrote, and can be repeated until the lane is synced or cleaned.
- **`fetch` exit codes.** CMD's own; 76 while still running (copies what exists, does not mark it fetched); 70 if
  the job died without an exit code; 1 if a copy failed (run it again).
- **Orphans.** `kill` covers detached jobs. For a dropped foreground run, find it with `ps HOST LANE` and `kill` the
  PIDs over SSH. Check the lane name first: other lanes belong to other workers.

- **Sync.** The script sends the worktree as git sees it: every tracked file (including uncommitted changes and
  tracked files that an ignore rule matches, such as `nuclear/cards/data/models/rms.csv`), plus untracked files
  that git does not ignore. Git builds the list (`git ls-files -co --exclude-standard`), so `!` negations and
  `.git/info/exclude` behave as they do in git. It never sends `.git` or venvs. Each lane gets its own directory,
  `~/ilk-lanes/<branch>`. A lane file that is not in the list and that git would not ignore is deleted, so
  local deletions reach the host. Ignored files on the host, such as `proto/build/` and run outputs, survive
  between runs, so rebuilds there are incremental. Other lanes are never touched.
  **Several workers on one branch must each pass `--lane NAME`** (e.g. `--lane alpha-gas`). Otherwise they
  share `~/ilk-lanes/<branch>`, and each sync deletes files another worker's run is still using
  (seen 2026-12-07 on lane/nuclear). Clean those lanes with `clean HOST NAME` when done.
- **Run.** The command runs from the lane root under `nice 5`, with `ilk` on PATH. On Linux, `ilk` uses a shared
  venv, `~/ilk-lanes/.venv-ref`, which is created on the host's first run. On macOS, `ilk` is the lane's own flake,
  built with Nix, and Core ML finds an existing `.venv-coreml`. Before the command starts, the script prints the
  host's load, GPU use, and other live lane runs.
- **Evidence.** The script fetches the host's `proto/ledger.json` and runs `ilk merge` on it, which chooses record
  by record: a record valid for the files here beats a stale one, and between two valid ones the newer wins
  ([the rule](../ilk/ledgermerge.py)). When a record can't be judged here, ours stays, the fetch counts as incomplete,
  and the fetched ledger is kept in a temp file whose path is printed. Commit the merged ledger as you would any
  check result.
- **Cleanup.** Pass `--rm` for a one-off run. Otherwise keep the lane dir while the lane is active, and run
  `clean` when the lane merges. A lane dir is about 105 MB plus its build.
- **Host offline (exit 75) or busy.** If the script reports a load above the host's CPU count or a busy GPU, use the
  other host when the work allows, or run smaller pieces (`--col`). Do not move heavy work to gold because a host is
  down. Wait, or note it in the task.

## Heavy work on gold: `tools/gold-slot`

Every model process and every CPU- or GPU-heavy check or build on gold runs through the wrapper:

```sh
GOLD_SLOT_ETA="~10 min" tools/gold-slot python3 ilk/ilk.py check proto/dllm.ilk ...
GOLD_SLOT_GPU=1 GOLD_SLOT_ETA="~2 min" tools/gold-slot ...   # GPU-heavy (agx, vulkan): also takes the one GPU slot
```

- **Limits.** At most 2 heavy or model processes at a time, since each dllm model needs 2 to 4 GB of the 16 GB. At
  most 1 GPU-heavy job at a time. Jobs wait for a free slot.
- **Warning the user.** While a job holds a slot, a desktop notice stays up. It names the job, the slot, and its
  ETA, and says that the desktop may lag. When the job ends, a short notice replaces it with the duration and exit
  code. The wrapper does not change any system configuration.
- **Politeness.** The job runs under `nice 10` and `ionice` best-effort 7, in a transient `systemd-run --user`
  scope with `CPUWeight=20`. Desktop apps run at weight 100, so they win the CPU.
- **GPU.** Neither the wrapper nor the kernel can throttle the GPU. Keep gold GPU runs short and focused, such as
  `--col` checks and the final evidence pass. Run exhaustive GPU sweeps and benchmarks on tosh or cake. If a gold
  GPU job is expected to take more than about 10 minutes while the user is active, ask first in the day's
  `.tasks/blocked-by-user/needs-attention-*.md`.
- **Interim copy.** `/tmp/claude-1000/gold-slot.sh` was the interim copy. The repo wrapper has the same CLI and
  uses the same lock files, so jobs under either wrapper count against the same slots.

## Options considered for the warning

- **Desktop notices** come from the wrapper and are chosen. Nothing needs to be installed, and the notice stays up
  while the job runs.
- **A status-bar widget** (an Omarchy shell plugin) would show live agent load. It is user config under
  `~/.config/omarchy/plugins`, so it is proposed in needs-attention and not installed.
- **System-wide cgroup or GPU limits** and **quiet hours** need system configuration or the user's schedule, so
  they are not used. The per-job user scope gives most of the benefit without them.

## Hard decisions: `tools/gan`

`tools/gan QUESTION.md [--context FILE ...] [--effort high] [--rounds 3]` runs an adversarial planning debate:
Claude Opus 5.5 (`claude-agent/opus`) and GPT-6.2 Astra (`openai/gpt-6.2-astra`) answer blind, attack each other's
plans, revise until neither has a blocking objection, then one synthesizes and the other audits. Results go to
`log/YYYY/MM/...-gan-SLUG/` (`FINAL.md`, `DISSENT.md` if disagreement remains, `run.json`). Debaters run as the
read-only `gan-debater` agent (`.opencode/agent/`). Override the sides with `GAN_A`/`GAN_B`. If one model is unavailable,
its side switches to the other model for the rest of the run. The sides still use separate sessions and turn files,
and `run.json` records the switch. It calls hosted models only, so it doesn't load any machine. See `tools/gan --help`.

## Off-machine backup: `tools/backup-branches`

An OpenCode automation on gold's repo runs this every 15 minutes. It force-pushes `master`, every `lane/*` branch,
and a snapshot of the uncommitted nuclear work (`backup/nuclear-wip`) to `origin`. The user authorized these pushes
(2026-12-08); agents still do not push by hand. Local always wins, so a history rewrite reaches `origin` on the next
run. Remote branches are never deleted. The GitHub repo is public, so anything committed on these branches is
published within about 15 minutes.

## Upstream sync: `tools/upstream-sync`

The same automation runs this before each backup (user's request, 2026-12-08). When asymmetric-tensor `main` has
moved, it squash-merges the new revision into `lane/nuclear` with `tools/subtree-pull`, adds a
`task-nuclear-upstream-internalize-<rev>` task under [the upstream task](../.tasks/task-nuclear-upstream.md), and
fast-forwards the lane. Other branches get the update when they merge. Receipts keep their pinned revisions. A
conflict or diverged upstream changes nothing and shows only in the automation's last output.

## Outside repositories: `tools/repos-pull`

Reference repositories under `repos/` that are gitignored (for example `repos/react`) are listed in `repos/repos.tsv` with a pinned commit.
`tools/repos-pull` clones any that are missing at their pin (blobs on demand), `--check` reports without changing anything, and `--update` moves each to its
branch tip and prints the new pin to commit. To add one: a line in `repos.tsv`, a `/repos/<name>` line in `.gitignore`, then `tools/repos-pull`.

## WebAssembly tools: `tools/wasm-toolchain`

`tools/wasm-toolchain install` puts pinned releases of wasm-tools, WABT, Binaryen, wasi-sdk and SpiderMonkey's `js` shell under
`~/.local/opt/ilk-wasm` (nothing system-wide), each checked against the sha256 in the script. `eval "$(tools/wasm-toolchain env)"` puts them on
PATH, and `versions` prints them. The WebAssembly listings are checked against them on tosh:
`tools/ilk-remote tosh -- bash -c 'eval "$(tools/wasm-toolchain env)"; python3 ilk/mc/wasmcheck.py'`.

## Pages in a browser: `tools/browser.js`

A page's tests can use a hand: `tools/browser.js` starts headless Chromium from Node and points, drags, taps, types and takes pictures, with no
packages to install. It has no network, so a page that quietly needs the internet fails here. Its header has the calls. Run it on tosh or on
cake, through the tests that use it:

```sh
tools/ilk-remote tosh -- node --test proto/dusk.ilk/web/test.js                    # the teaching page
tools/ilk-remote tosh --fetch proto/notes/ilk-mc-listing/shots/ -- \
    node proto/notes/ilk-mc-listing/shoot.js proto/notes/ilk-mc-listing/shots       # the listing viewer, over every listing
tools/ilk-remote cake -- nix shell nixpkgs#nodejs -c node --test proto/dusk.ilk/web/test.js                        # Chrome on a Mac
tools/ilk-remote cake -- nix shell nixpkgs#nodejs -c env ENGINE=webkit node --test proto/dusk.ilk/web/test.js      # Safari's engine; or firefox
```

Try a page in all three before you say that it works in browsers. The other two ([engines.js](engines.js)) found within minutes what Chromium never
showed: that a tap beside a button misses in Safari, and that four numbers at once are 2.4 times as fast in Chrome and only 1.7 in Safari's engine.

tosh draws WebGL in software there, so a time measured on its pages says nothing about a graphics chip.

## Markdown navigation

```sh
tools/markdown-links                 # fix tracked Markdown across the worktree
tools/markdown-links --check         # preview fixes without writing
tools/markdown-links .tasks README.md  # limit fixes to files or directories
git config --local core.hooksPath .githooks  # enable the repo hooks once per clone
```

The hooks also install `proto/ledger.json`'s merge driver (`tools/ilk-ledger-merge --install`, on each checkout
and commit). With the driver installed, a lane merge chooses evidence record by record, using the same rule as
`ilk merge`, and judges records against the merged tree. Without it, git falls back to a text merge with conflict
markers. `tools/ledger-merge-replay OURS THEIRS` replays a merge in a throwaway worktree and checks that no label
that still holds was lost.

The tool links explicit `.md` paths (including paths in backticks) to tracked
documents and computes the destination relative to the source. Bare filenames
must exist beside the source; paths with directories can also resolve from
the repo root. Start with `./` or `../` to make a path source-relative.
The tool skips ambiguous or missing targets, existing links, code blocks,
frontmatter, vendored docs, debate archives, and frozen evidence documents.
Stage new docs first so the tool can see them.

The pre-commit hook checks the **staged** versions of changed Markdown files.
If it reports a path, run the fixer, review the changes, and stage the link
edits you want to commit. If you already use custom hooks, add
`tools/markdown-links --staged` to your existing pre-commit hook.
