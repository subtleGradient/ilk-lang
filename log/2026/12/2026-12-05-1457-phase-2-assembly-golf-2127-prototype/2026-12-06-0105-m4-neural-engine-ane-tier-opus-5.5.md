Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-06-0054-tosh-x86-and-vulkan-tiers-opus-5.5|2026-12-06-0054-tosh-x86-and-vulkan-tiers-opus-5.5]]

# ILK on the Neural Engine: the `ane` tier and `decide_npu`

The user asked:
- “I really want to add M4 NPU support on macOS @.tasks/task-mayaz-m4-ane.md take a stab at it”
- mid-way: “add a new @.tasks/ to make routing more of a pit of success generally, bug genocide style”
- then: “use @dated-log-notes to write up your experience with ILK on the NPU”

The work ran from `gold` (the M1 under Asahi) over SSH to `cake` (Mac mini, base M4, macOS 27.0.1, Xcode 27.0),
around 23:50 on 2026-12-05 to 01:05 on 2026-12-06. The implementing lane was opus-5.5.

## Outcome

| | |
|---|---|
| Selectable path | `bin/mayaz golden npu`, `decide --engine npu`, `Model(engine="npu")`, `bench latency npu` |
| What runs on the ANE | all 7 encoder layers, `final_norm`, the head layer and `head_norm`: one Core ML prediction, one ANE program (`Op0`) |
| What stays on the CPU | `embed`, `rope_gather` and `bias` (padded to the bucket); `pool` and the head; all as bound ILK cells |
| Device evidence | live `xctrace`: 1,218 ANE hardware `Prediction` intervals for 1,218 calls, per bucket exactly the items routed there |
| Decision evidence | `ilk check`: golden 22, golden-poisoned 22, pairs 462; max \|Δlogit\| 1.34e-2, 0 argmax flips, tol abs 5e-2 (unratified) |
| Latency (warm, C) | 0.40 ms at 23 tokens, 0.48 ms at 71, 2.56 ms at 272, 4.86 ms at 565 |
| Open | 0.5 s warm; 11 s cold (Core ML compile plus ANE compile of 8 lengths, then cached) |

The NPU beats both the CPU and Metal at every golden length except 272 tokens (bucket 384), where Metal is 1% faster.
At short lengths it is roughly 3× faster than Metal, whose launch overhead dominates. The numbers are in
`proto/notes/bench-latency-m4-npu.txt`, and the evidence is in [`.tasks/task-mayaz-m4-ane.md`](../../../../.tasks/task-mayaz-m4-ane.md).

Commits:
- On `master`: `489eb62`, the routing task.
- On branch `mayaz-ane`:
  - `5df6b96`: the tier, the column and ilk's `coreml` backend.
  - `79862e4`: the first publish and evidence.
  - `26695bd` and `dfa577c`: merges of `master`, then a re-check and republish as unit `daee8ddce17e190c`.

`master` fast-forwards to `mayaz-ane`.

## What the experience was like

### Spike before shaping: the empty tier's README was wrong about what mattered

The tier's README said there was no ANE path "from Linux without macOS-compiled .hwx". That was true and irrelevant:
`cake` has Core ML, and ILK's evidence model doesn't care how the native code was produced. Before touching the
package, I ran a throwaway spike in a coremltools venv on `cake`, with three questions:

- **Is the graph right?** The same MIL program in fp32 on the CPU matched golden at 6.2e-6, so any later error is
  precision, not structure.
- **What does fp16 cost?** On CPU_AND_NE: 1.34e-2 worst logit and no flips. That number never moved afterwards.
- **Does it really run on the ANE?** `MLComputePlan` said yes for every op. Then the find of the session:
  `xcrun xctrace record --instrument "Neural Engine"` needs no sudo (`powermetrics` does). It records an
  `ane-hw-intervals` table with one `…AneInference Prediction` interval per call on the ANE hardware track. This
  is device evidence, not a plan, and it is what the task's done-when asked for.

With those three answered in under an hour, the rest was integration, and the risk stayed low.

### ILK bent but did not break

ILK's model is one native file per column, each checked against its `\law`. The ANE has no columns: it runs one
compiled graph. What made it fit:

- **The driver is the unit.** `decide_gpu` already proved that a device tier can hold a lone host `.c` for a driver
  column. `decide_npu.c` is that: CPU cells, one `ane_predict`, CPU cells.
- **The graph is tier shared code.** `_graph.py` is underscored, so it names no column. `ilk.py` learned one rule: a
  tier whose shared code holds a `_*.py` graph builder is a device tier of backend `coreml`, its columns are host
  code only, and `build` runs the builder under coremltools and embeds the result. Probe, build, hash and ship
  follow the Metal path almost line for line.
- **The end-to-end evidence carried over unchanged.** Golden, golden-poisoned and pairs ran on the new driver with no
  checker edits. The poisoned arena did real work: bucket padding is only exact if every padding column is written
  (zero vectors, angle 0, a mask that sees only itself). A NaN arena makes any unwritten padding poison real tokens
  through the attention matmul, so a missed write could not have passed.
- **The arena layout was already the ANE's layout.** ILK keeps activations feature-major (`[features][Lp]`). The
  ANE's native tensor is (channels, 1, sequence). So the CPU cells' outputs are the graph's inputs byte for byte,
  `h` comes back in the layout `pool` reads, and the partition needed no glue.

### The contract had to say "different" out loud

`decide`'s `\ev` is abs 1e-4 against onnxruntime fp32. The ANE computes in fp16 and cannot meet that, whatever the
graph. Loosening `decide_gpu` would have hidden it, so `decide_npu` is its own column:

- its `\ev` is abs 5e-2, with no rel term, and drafted;
- its `\cap` carries a labeled approximation (fp16 throughout, about 1e-2 observed, not interchangeable with `decide`).

The checker also fails on any argmax flip. That turned out to be the natural floor for an fp16 engine: tolerance
says how close the logits are, and flips say whether the decision changed. The tolerance is **unratified**; it is the
first `\ev` in the package set by hardware arithmetic rather than by the reference.

### Weights stayed separate from the engine, which cost one clever bit

Every other device tier uploads `m`'s packed weights at open, so shipping a Core ML package with 11 MB of baked fp16
weights would have broken the pattern, and the weights-location task's direction with it. The design:

- `_graph.py` builds the graph with the real weights.
- It reads coremltools' MIL weight file (storage v2: a 64-byte header, then per blob a 64-byte record and its data,
  64-aligned).
- It names every blob by **value**: which canonical fp16 tensor's bytes it holds. A blob that matches none means a
  graph pass rewrote a weight, and the build stops.
- It ships the package without the weight file, plus `graph.txt` (buckets and blob layout).
- `mayaz_npu_open` writes the weight file from `m` in C (`ane_weights`), compiles once per (graph, weights, OS)
  into `~/Library/Caches/mayaz-ane/`, and loads every bucket.

`ilk build`'s `weightcheck` then compares the C-written file with coremltools' file, byte for byte. Two
implementations of the same transforms (unpack panels, transpose, the 1/8 q scale, rope's rotate-half folded into
the projection rows, fp16 RNE) check each other on every build. It passed first try, which says more about the
check than about luck.

### Sharp edges hit along the way

- **Docs are evidence.** `unit_hash` hashes every file under `impl/`, including `README.md`. I rewrote the tier
  README after starting the full check, so I had to stop and restart it. Excluding `DOC_EXT` from the unit hash, as
  `discover` already does, would remove that trap.
- **A pin in the wrong place stales everything.** My first cut put coremltools into the global `build_identity`,
  which would have invalidated every darwin PASS, including CPU and Metal cells that never touch it. The fix scopes
  it to the `coreml` tier's cell hash and to units that ship a `coreml` tier.
- **Routing by position.** `devices=ane metal` sorts the ANE first, and three consumers (runner, `bench`,
  `mayaz_ctypes`) took the first word as the GPU. I fixed it locally (find the library by the driver symbol it
  exports; `bench route gpu|npu`), with a fallback for older published `bench` binaries. The class of bug is queued
  as `task-ilk-engine-routing-pit-of-success`.
- **`ilk merge` takes too much.** `cake`'s ledger carried stale `linux-x86_64` copies, and `merge` would have
  replaced `master`'s fresh tosh records with them. I merged a darwin-only extract instead. `master` independently
  queued `task-ilk-merge-own-platform` for the same hole.
- **Compute plans see one function.** `MLComputePlan` plans only a multifunction model's default function. The other
  seven came back "unplanned", which looks like a CPU fallback and isn't. The trace is the per-bucket evidence.
- **coremltools appends `.mlpackage`** to a save path that lacks it. It cost one failed build.

### Working beside another session

Another session was committing to `master` in the same checkout the whole time (the C99 gemm rewrite, tosh
evidence, web tasks). What kept the two from colliding:

- a separate git worktree and branch (`../2026-12-05-assembly-code-ane`, `mayaz-ane`);
- a separate copy on `cake` (`~/ilk-mayaz-ane`) that reused the existing venvs through symlinks;
- no edits to the main checkout after the routing-task commit.

When `master` gained the gemm rewrite, the published evidence no longer described the merged sources. Merging `master`
into the branch, then re-running the full check and republishing on `cake`, kept "a PASS holds for the sources that
produced it" true. That cost five minutes.

## What I would carry forward

- **Spike with the reference first.** Run the reference math on the target runtime in fp32 before writing any tier
  code: it separates structural bugs from precision cost.
- **Ask for device-level evidence early.** For any accelerator, the evidence the task actually wants is often one
  instrument away (here `xctrace` with ANE hardware intervals); find it before committing to a design.
- **Let a precision class be a column, not a tolerance tweak.** The \law can stay the same, but the evidence and the
  labeled approximation must say what the hardware is.
- **Keep checking weights at build time.** Value-matching the blobs, plus a byte-exact check of the runtime writer,
  is a cheap general pattern for any compiled-graph backend that must not ship weights.

## Open

- Ratify, or change, `decide_npu`'s abs 5e-2 tolerance and its `\bud` (0.6 ms, 0.8 ms and 6 ms; measured 0.42, 0.51
  and 4.94 ms).
- Should `decide_auto` ever choose the NPU? Its answers differ from the CPU's by about 1e-2, so this is the intent
  holder's call.
- Buckets: add one near 288 to 320 (272 tokens currently pays for 384), and lengths above 576 (today refused with −1;
  the other engines go to 1,536).
- Republish the portable `darwin-arm64` folder; re-check the M1 and tosh against the new spec before their next
  build.
- `unit_hash` and docs; `ilk merge`'s platform scope; the routing task.
