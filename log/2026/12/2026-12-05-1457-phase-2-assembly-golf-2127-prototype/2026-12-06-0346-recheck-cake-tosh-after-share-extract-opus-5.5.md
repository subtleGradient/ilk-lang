# Re-check and republish cake and tosh after the share extract (2026-12-06 03:19–03:46)

Today's ilk changes (routing and platform.toml, evidence identity, capability tiers, the shared `common.ilk` with
package hooks, `-Bsymbolic`) made every non-gold record stale. Gold was re-checked and republished first
(`linux-aarch64-apple-amx-neon`, unit `6cd2523854c5a28b`). This lane did cake and tosh from a fresh clone of the
branch, using the full sequence: `check proto/common.ilk`, `check proto/mayaz.ilk`, `cap` (both packages),
`build`, then `check --target c99` and `build --target c99`. Every command exited 0.

| host | how ilk ran | PASS records | cap | published (id, unit) |
|---|---|---|---|---|
| cake: M4 mini, macOS 27.0.1, Apple clang 21.0.0 | `nix run .#ilk --` (Python 3.14, numpy 2.5.4); coremltools 9.0 from the `.venv-coreml` beside the package | common 16, mayaz 39 | 9/9 (gemm 78 AMX words, the others 0) | `macos-arm64-apple-amx-neon` (`darwin-arm64-aarch64_amx-aarch64`, `dc3022bff9f14af9`), `macos-arm64-generic` (`darwin-arm64`, `0fdba50b8c4303ac`) |
| tosh: i7-7700K + GTX 1080, Linux 7.3.6, GCC 16.2.1, binutils 2.47 | `proto/.venv-ref` (Python 3.12) | common 15, mayaz 34 | 5/5 x86_64_v3 cells, assembled and cage-clean | `linux-x86_64-x86-64-v3` (`linux-x86_64-x86_64_v3`, `783d4c6e455fc468`), `linux-x86_64-generic` (`linux-x86_64`, `8f3e69e5616a8144`) |

- **Exhaustive sweeps ran on both hosts.** expneg: 1,118,743,637 cases, 1.9 ulp. gelu: 4,278,190,083 cases, at
  most 110.7 ulp and max rel 6.81e-6. Both passed on aarch64, c99, metal (cake) and x86_64_v3, c99, vulkan (tosh).
- **Decisions.** Each driver checked 506 decisions (golden 22, golden-poisoned 22, pairs 462).
  - Worst \|dlogit\| against onnxruntime fp32, all with 0 argmax flips:

    | host | cpu | gpu / auto | npu (fp16) |
    |---|---|---|---|
    | cake | 8.94e-6 | metal 1.45e-5 | ane 1.34e-2 (within its tolerance) |
    | tosh | 6.68e-6 | vulkan 7.63e-6 | — |

  - The units the ledger records match each published manifest's `[provenance] unit`.
- **Two fixes came out of this.** The extract itself needed none, on metal, ane or x86_64_v3.
  - `ilk/routing_test.py` crashed on any folder already published with `platform.toml` (`KeyError: 'os'` in
    `migrate_folder`). It now tests such a folder as it is and runs the legacy stage only for `PLATFORM` folders.
  - `bin/mayaz` exited 1 silently on x86-64 under `set -e`, because there is no `/proc/device-tree` and the failed
    redirect failed the assignment. It now tolerates that.
- **routing_test:**

  | host | ok | failed | folders |
  |---|---|---|---|
  | cake | 243 | 0 | the two new folders and `darwin-arm64-t8132` |
  | tosh | 116 | 0 | the two new folders |
  | gold | 119 | 0 | `linux-aarch64` (legacy) and `linux-aarch64-apple-amx-neon` |

- **From a `git archive` of the branch,** `bin/mayaz platforms` picks:
  - `macos-arm64-apple-amx-neon` on cake, with `macos-arm64-generic` also matching and passing its self-test
  - `linux-x86_64-x86-64-v3` on tosh, with `linux-x86_64-generic` also matching
  - `linux-aarch64-apple-amx-neon` on gold
- **`bin/mayaz golden E`** gives the worst values above for every engine on cake and tosh. `golden warp` refuses.
  `MAYAZ_WEIGHTS=<a copy in /tmp>` is followed by the rebuilt `bench` (`# mayaz_open … from /tmp/rr-w.f32`, same
  worst). A missing `MAYAZ_WEIGHTS` names the fix.
- **Warm decision latency, `bench latency E`:** the mean over the 22 golden items of each item's median, in µs:

  | host, folder | cpu | gpu | auto | npu |
  |---|---|---|---|---|
  | cake, apple-amx-neon | 2,035 | 1,504 | 1,402 | 823 |
  | cake, generic (c99) | 25,266 | 1,474 | 5,156 | 1,343 |
  | tosh, x86-64-v3 | 25,286 | 1,089 | 1,087 | — |
  | tosh, generic (c99) | 286,469 | 1,121 | 1,089 | — |

  tosh was shared: another lane's Python held 8 threads, load average 9–12. Read its CPU numbers as upper bounds.
- **Superseded folders removed:** `darwin-arm64`, `darwin-arm64-t8132`, `linux-aarch64-t8103`,
  `linux-aarch64-cpu-t8103`, `linux-x86_64` and `linux-x86_64-x86_64_v3`. Gold's portable folder is still the
  legacy `linux-aarch64` (`PLATFORM`, an older unit), because this lane did not load gold with a c99 check. Running
  `ilk check --target c99 proto/mayaz.ilk && ilk build --target c99 proto/mayaz.ilk` on gold publishes
  `linux-aarch64-generic` and removes it.
