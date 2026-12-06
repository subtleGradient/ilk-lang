# MayaZ-17M performance matrix, 2026-12-06

Speed of every execution path on every host with Mayaz evidence (tosh, cake, gold), using the same packed weights
(sha256 `839e7eeb083e7aa8…`) and the same 22 golden items. Ideal limits are **estimates** from stated assumptions,
and so are the potential-achieved percentages. These are measurements, not `ilk check` evidence.

- Raw results: `perf-matrix-2026-12-06/{tosh,cake,gold}.json`, one file per host. They hold every run, its load
  average and page-cache residency, and the C-level `bench latency` output.
- Full generated tables: [`perf-matrix-2026-12-06/tables.md`](perf-matrix-2026-12-06/tables.md).
- Script: `proto/bench/perf_matrix.py`. Its `run` mode measures and its `report` mode makes the tables and estimates.

## Reproduce

From `proto/` on each host, using the published `mayaz.ilk/bin/` folders with no rebuild:

```sh
.venv-ref/bin/python -I bench/perf_matrix.py run notes/perf-matrix-DATE/HOST.json      # 3-9 min per host
.venv-ref/bin/python -I bench/perf_matrix.py report notes/perf-matrix-DATE/*.json > notes/perf-matrix-DATE/tables.md
```

Options: `--quick` (shorter), `--no-c` (skip the C `bench latency`), `--no-ref` (skip onnxruntime). The reference
path needs onnxruntime and `mayaz_fp32.onnx` (`MAYAZ_MODEL_DIR`). For this run, each remote host got a scratch copy
of `proto/`. Scratch copies were removed afterwards.

| host | how it ran | python / onnxruntime | wall time |
|---|---|---|---|
| tosh | `~/perf-matrix-scratch/proto`, the existing `~/ilk-mayaz/proto/.venv-ref`, `MAYAZ_MODEL_DIR=~/aop-adapter/model` (same onnx sha256 `0a0a9827…`) | 3.12.16 / 1.32.0 | 8.5 min |
| cake | `~/perf-matrix-scratch/proto`, a scratch venv on top of the `.venv-ref` Python with `pip install numpy onnxruntime` (the existing venv has no onnxruntime), and the onnx copied from gold | 3.9.6 / 1.19.2 | 3.5 min |
| gold | this worktree, `proto/.venv-ref` | 3.12.16 / 1.32.0 | 3 min |

## Method

- **Paths per host:**
  - `c99-cpu`: the portable folder.
  - `native-cpu`: the host-tier folder `bin/mayaz which` picks.
  - `gpu` and `auto`: that folder's GPU tier.
  - `npu`: cake only.
  - `ref-ort-1t` and `ref-ort-Nt`: onnxruntime CPU with 1 thread and N = the physical P-cores (4 on tosh and cake; 8 on gold, which counted P- and E-cores).
  - The engine actually used is recorded as the tier library that served it. For `auto`, each item's logits are compared bitwise against the cpu and gpu engines.
  - No path fell back: every platform self-test passed.
- **Correctness:** the same criterion on every path, max |logit − onnxruntime golden| over all 22 items. The tolerance is 1e-4, except npu at 5e-2, its fp16 tolerance in spec.ilk. **Every path passed on every host.**
- **Workloads:** short is `synthetic/004` (L=23, K=2), medium `012` (L=71, K=5), `018` (L=272, K=64), and long `020` (L=565, K=6). "Many" is the 22 golden items in order (mean L=101).
- **Preloaded:** one process calls `mayaz_resident.Resident(engine).preload()`, which does open plus device upload plus one warm decision (two for auto). Every timed call then goes through `Resident.logits`: lock, weights stat, and ctypes.
  - Single latency: 5 warm-ups, then 10–200 timed calls per item, about 1.5 s per item. Reports median, p90, p99, and max.
  - Many: whole 22-item passes for ≥ 3 s.
  - Sustained: item 012 for 2 s.
  - Model, device buffers, and pipelines are warm, and the weights file is in the page cache (verified on Linux).
- **No preload:** a fresh Python process per run. The first `Resident.logits` loads lazily. Reported: open (library + pack + device open), first decision, and their sum, plus the whole process wall time including Python and numpy start (~100 ms on tosh, ~170 ms on cake).
  - Short and long: 3 warm-cache runs and 2 cold-cache runs on Linux.
  - Many: 1 warm and 1 cold run (open + 22 items).
  - **Cold** means `posix_fadvise(DONTNEED)` on `weights.f32`, or on the `.onnx` for the reference, verified at 0 % resident with `mincore` before the run. **Warm** means verified 100 % resident. Libraries, the NVIDIA and Mesa shader caches, and Core ML's compiled-model cache were not dropped.
  - macOS (cake) can't drop the page cache without root, so those runs say **asfound**. `mincore` showed the weights 100 % resident for every cake library run, so they are effectively warm. They are not called cold.
- **Real batch:** **unavailable.** No batched entry point exists. `decide` takes one row, and its K options already sit side by side in that row. "Many decisions" are therefore sequential single calls on one handle.
  - Separately, the `parallel` row runs N processes with one handle each (native cpu, item 012, 3 s). That is concurrency, not batching.
- **C level:** `bench latency ENGINE` (5 warm + 50 timed per item, no Python) for native-cpu, gpu, auto, and npu. The raw output is in the JSON and tables.md. The Python medians run 0.05–0.25 ms per call above the C medians, which is the ctypes and resident overhead. tosh's 122 ms CPU call shows 0.66 ms, within its own noise.
- **Load:** the 1/5/15-min load average is recorded before and after each path. It includes the benchmark's own process (≈1).

## Hosts and conditions

| host | hardware | OS / runtime | load during run | status |
|---|---|---|---|---|
| tosh | i7-7700K (4C/8T, AVX2), GTX 1080 (NVIDIA 580.196.11, PCIe 3.0 x16), 31 GB | Omarchy, Linux 7.3.6-11-omarchy, governor powersave | 1.8 at start, from another agent's `lawfast` sweep that had just ended; 0.8–1.1 during | valid (load ≈ the benchmark itself) |
| cake | Mac mini M4 (4P+6E, 10-core GPU, ANE), 24 GB | macOS 27.0.1 | 1.6–4.4: background XprotectService ~55 % CPU, plus the benchmark | valid with caution. Tails may carry noise; medians match earlier cake notes within ~10 % |
| gold | MacBook Air M1 (4P+4E), Asahi agx GPU, 15 GB | Arch Linux ARM 7.3.0-7-1-ARCH, governor schedutil | **6.4 → 19.3** (other agents' builds) | **provisional:** load > 1 throughout, p99 inflated 3–10× |
| omnik | — | — | — | **untested**: owned by another agent |

Folders (units): tosh `linux-x86_64-x86_64_v3` 03dcbaed… and `linux-x86_64` 1d38bc18…; cake `darwin-arm64-t8132`
daee8ddc… and `darwin-arm64` 80aa83aa…; gold `linux-aarch64-t8103` 5498940f… and `linux-aarch64` 7b08e57c….

## Headline

Preloaded and warm: median ms per decision. Decisions/s for many: 22 golden items, sequential, one handle. No-preload
first-load: open + first decision at L=23, warm page cache (cake as found, 100 % resident), with the verified-cold
figure after the slash. All in ms unless marked.

| host | path | L=23 med (p99) | L=565 med | many /s | L=71 stream /s | preload open | first-load L=23 warm / cold |
|---|---|---|---|---|---|---|---|
| tosh | c99-cpu | 223 (224) | 9602 | 0.9 | 2.2 | 53 | 277 / 311 |
| tosh | native-cpu (x86_64_v3) | 4.95 (5.32) | 122 | 52 | 90 | 53 | 60 / 88 |
| tosh | gpu (vulkan) | 1.08 (1.10) | 3.67 | 780 | 883 | 136 | 142 / 176 |
| tosh | auto (→ gpu for all 22) | 1.00 (1.09) | 3.67 | 779 | 884 | 140 | 140 / 170 |
| tosh | ref onnxruntime 1t | 2.98 (3.49) | 99.5 | 72 | 132 | 147 | 143 / 172 |
| tosh | ref onnxruntime 4t | 1.80 (2.42) | 47.1 | 151 | 270 | 140 | 141 / 167 |
| tosh | 4 × native-cpu processes | | | | **346** | | |
| cake | c99-cpu | 48.5 (49.0) | 1313 | 4.6 | 8.1 | 11 | 64 / untested |
| cake | native-cpu (t8132) | 0.66 (0.70) | 12.3 | 471 | 725 | 11 | 17 / untested |
| cake | gpu (metal) | 1.05 (1.49) | 5.53 | 653 | 764 | 35 | 48 / untested |
| cake | auto (→ cpu for L ≤ 64, gpu above) | 0.65 (0.71) | 5.38 | 647 | 719 | 36 | 44 / untested |
| cake | npu (ane, fp16) | **0.47** (0.52) | **4.97** | **1094** | **1773** | 514 | 508 / untested |
| cake | ref onnxruntime 1t | 2.65 (2.80) | 87.2 | 76 | 131 | 45 | 48 / untested |
| cake | ref onnxruntime 4t | 1.09 (1.12) | 30.4 | 208 | 362 | 45 | 47 / untested |
| cake | 4 × native-cpu processes | | | | **1430** | | |
| gold* | c99-cpu | 21.7 (31.8) | 728 | 8.9 | 21 | 140 | 128 / 190 |
| gold* | native-cpu (t8103) | 1.53 (8.07) | 53.7 | 117 | 175 | 50 | 66 / 148 |
| gold* | gpu (agx) | 4.13 (9.16) | 28.9 | 109 | 125 | 137 | 113 / 144 |
| gold* | auto (→ cpu for 21 of 22; gpu only at L=565) | 2.16 (8.77) | 43.1 | 130 | 206 | 106 | 100 / 162 |
| gold* | ref onnxruntime 1t | 9.27 (25.3) | 309 | 21 | 39 | 201 | 219 / 254 |
| gold* | ref onnxruntime 8t | 20.8 (59.1) | 362 | 14 | 18 | 185 | 208 / 289 |
| gold* | 8 × native-cpu processes | | | | **595** | | |

\* gold provisional: load 6–19 from other agents. A quick run 20 min earlier at load ≈ 4 gave native-cpu 1.13 ms at
L=23 and 23.2 ms at L=565, agx 15.8 ms at L=565, and 4 × native-cpu 865/s (not kept). Re-run on an idle gold before
quoting these figures.

The npu row meets a different correctness target: fp16, worst |Δlogit| 1.3e-2 against a tolerance of 5e-2. Every
other path is fp32, worst ≤ 1.5e-5.

## Ideal limits: assumptions

Per decision, the FLOP count is computed from each item's own mask:
- 8 layers (7 encoder layers plus the head layer). Each has 557,056 projection MACs per token (Wqkv 256×768, Wo 256×256, Wi 256×768, Wmo 384×256).
- Attention costs 4·256 FLOP per allowed (query, key) pair. Pairs follow the spec mask: options see the shared text and themselves; the local layers 1, 2, 4, 5 also use the ±64 position window.
- The head adds a small amount. LN, softmax, and GELU are neglected.

That gives 0.21 GFLOP at L=23, 6.6 GFLOP at L=565, and 1.1 GFLOP on average over the golden mix. Minimum weight
traffic per decision is the 4.79 M non-embedding floats (19.2 MB fp32; 9.6 MB fp16 for the npu) plus L embedding rows.

| host | unit | peak used (FP32 unless noted) | memory | fixed cost per decision | notes |
|---|---|---|---|---|---|
| tosh | CPU | 563 GFLOP/s: 4 cores × 4.4 GHz × 32 FLOP/cycle (AVX2, 2 FMA) | 38.4 GB/s (DDR4-2400 dual channel, *assumed*: DIMM speed not read) | 0 | 19.2 MB > 8 MB L3: weights stream from DRAM |
| tosh | GPU | 8.87 TFLOP/s (2560 × 2 × 1.733 GHz rated boost; nvidia-smi max SM clock 2025 MHz, so up to 10.4) | 320 GB/s, 2 MB L2 | 5–20 µs submit + fence round trip, *assumed* | upload over PCIe 3.0 x16 at 15.75 GB/s |
| cake | CPU | 2.0 TFLOP/s for the P-cluster AMX/SME (public microbenchmarks, *assumed* ±25 %) | 120 GB/s | 0 | 16 MB P L2 + SLC: weights may partly stay on chip, so the low bound ignores DRAM |
| cake | GPU | 4.26 TFLOP/s | 120 GB/s unified | 5–20 µs, *assumed* | no host/device copy |
| cake | ANE | ~19 TFLOP/s fp16 (half the 38 TOPS INT8 rating, *assumed*) | 120 GB/s | 20–100 µs Core ML/ANE dispatch, *assumed* | correctness target fp16 |
| gold | CPU | 1.5 TFLOP/s for the P-cluster AMX (*assumed* ±25 %) | 68.25 GB/s | 0 | 12 MB L2 + 8 MB SLC: may partly fit |
| gold | GPU | 2.6 TFLOP/s (8-core; 2.29 for the 7-core) | 68.25 GB/s | 5–30 µs, *assumed* | |
| storage | | tosh 3.2 GB/s (960 EVO NVMe, spec); cake 3.0 GB/s; gold 2.5 GB/s (both *assumed*) | | | |

- **Latency ideal** for one warm decision on a dedicated device is a range:
  - low = max(F / peak, B / bandwidth, with B dropped where the weights may stay cached) + low fixed cost;
  - high = max(F / (0.7·peak), B / (0.85·bandwidth)) + high fixed cost.
  - 0.7 and 0.85 are the assumed sustainable fractions for d=256 shapes.
  - Potential achieved = 100 × ideal / measured median.
- **Throughput ideal** assumes a stream with real batching, so weights are read once per batch and the stream is compute-bound: peak / mean F (high) and 0.7 × that (low).
  - Potential achieved = 100 × measured / ideal.
  - Sequential single calls can't reach it. The gap is the price of having no batch entry point.
  - For `auto`, the yardstick is the device's faster unit alone. Using CPU + GPU together would lower the percentages.
- **First-load ideal** excludes interpreter, driver, and context start-up:
  - low: weights pre-packed and memory-mapped, touching only the needed 19.2 MB (plus storage at full speed when cold, plus the PCIe upload on tosh);
  - high: reading and packing the whole 70.7 MB file at 0.85 × bandwidth.
  - Device context creation and pipeline/Core ML compiles are counted as non-ideal overhead. They are the bulk of the gap.
- These ignore thermal limits, the E-cores, and the concurrent use of several units. The fixed costs are guesses.
  Where the inputs give no useful number, the figure is marked unknown.

## Potential achieved (estimates)

Medians from the headline table. These are ranges of estimates, not measurements. Gold is provisional.

| host | path | 1 decision L=23 | 1 decision L=565 | many (vs batched ideal) | first load L=23, warm / cold |
|---|---|---|---|---|---|
| tosh | native-cpu | 10–12 % (ideal 0.50–0.59 ms) | 10–14 % (11.7–16.8 ms) | 10–14 % (363–519/s) | 1.7–4.6 % / 8–33 % |
| tosh | gpu | 6.0–8.4 % (65–91 µs) | 20–30 % (0.75–1.08 ms) | 9.5–14 % (5.7–8.2 k/s) | 1.3–2.6 % / 4.4–17 % |
| tosh | ref ort 4t | 28–33 % | 25–36 % | 29–42 % | 0.7–2.0 % / 4.2–17 % |
| tosh | 4 × native-cpu (L=71) | | | 41–59 % (587–839/s) | |
| cake | native-cpu | 16–28 % (105–188 µs) | 27–38 % (3.3–4.7 ms) | 26–36 % (1.3–1.8 k/s) | 1.5–5.1 % (cache as found) / unknown |
| cake | gpu | 16–20 % (165–208 µs) | 28–40 % (1.56–2.24 ms) | 17–24 % (2.7–3.9 k/s) | 0.7–1.9 % / unknown |
| cake | npu | 6.6–41 % (31–194 µs; fixed cost dominates the range) | 7.4–12 % (0.37–0.60 ms) | 6.2–8.9 % (12–18 k/s) | 0.04–0.17 % / unknown |
| cake | 4 × native-cpu (L=71) | | | 48–69 % (2.1–3.0 k/s) | |
| gold* | native-cpu | 9–22 % | 8–12 % | 8.5–12 % | 0.6–2.3 % / 5.5–24 % |
| gold* | gpu | 6.9–8.7 % | 8.8–13 % | 4.5–6.5 % | 0.5–1.4 % / 5.7–24 % |
| all | c99-cpu | 0.2–1.5 % | 0.1–0.9 % | 0.2–0.9 % | ≤ 18 % |

`tables.md` has the same estimates for every path, including auto and both reference configurations.

## Findings

1. **Fastest path per host:**
   - cake: the **ANE** at every length. 0.47 ms at L=23, 4.97 ms at L=565, and 1094 decisions/s on the golden mix (1.7× the GPU), at fp16 accuracy. In fp32, auto (CPU for short rows, Metal above) is best.
   - tosh: the **GTX 1080 via Vulkan**. 1.0 ms at L=23 and 3.7 ms at L=565, 780/s, 15× the CPU tier on the mix.
   - gold: native CPU, then auto. Provisional.
2. **Single-call latency headroom is mostly fixed cost on the GPUs and the ANE.** At L=23, tosh's GPU spends ~1 ms where the roofline says ~0.07–0.09 ms, and cake's ANE 0.47 ms against ≤ 0.19 ms. Headroom is closer at L=565 (20–40 %). Per-call submit/sync overhead, not arithmetic, is the next lever for short rows.
3. **Throughput headroom is the missing batch.** The native, GPU, and NPU sequential streams on tosh and cake sit at 6–36 % of their device's batched compute ceiling (gold, provisional, lower). Running 4 native-cpu handles in parallel already reaches 41–69 %: on cake 1430/s versus 471/s for one handle. A batched `decide` that reads each weight once for many rows is the largest throughput gain available.
4. **tosh's native x86_64_v3 CPU tier is slower than onnxruntime on the same CPU.** The tier runs single-threaded, so it trails ORT on 1 thread (4.95 vs 2.98 ms at L=23; 122 vs 99.5 ms at L=565) and ORT on 4 threads by 2.7×. It reaches 10–14 % of a 4-core ideal and 29–38 % of a 1-core ideal (144 GFLOP/s, compute only). Note the powersave governor. On cake and gold the native tier beats ORT 1t by 4–7×.
5. **The portable c99 builds are 30–80× slower than the native tiers:** 223 ms at L=23 on tosh, 48 ms on cake, and 22 ms on gold (provisional). They stay correct and serve as fallbacks only. tosh's 9.6 s at L=565 matches `bench-sustain-tosh-c99.txt`.
6. **First load is dominated by non-weight work.**
   - tosh: a cold page cache adds ~28–35 ms of disk to every path. Vulkan device and pipeline setup adds ~85 ms over the CPU open (136 vs 53 ms).
   - cake: the ANE's 0.5 s open is Core ML writing and compiling fp16 weights. The CPU open is 11 ms. Once the model is resident, the ANE is the cheapest per call.
   - A fresh Python process adds a further 100–170 ms before any of it.
   - A pre-packed, memory-mapped weights format plus a cached device context would remove most of the 1–5 % "warm first load" gap.
7. **auto's crossover differs by host:**
   - tosh: GPU for all 22 items.
   - cake: CPU for L ≤ 64, GPU above. Correct on both sides: auto ≈ min(cpu, gpu) at L=23 and L=565.
   - gold (under load): CPU for everything except L=565. Re-check when idle.

## Untested or unavailable

- **omnik:** untested (owned by another agent).
- **npu:** only cake has one. tosh and gold have no NPU tier.
- **Real batch:** unavailable on every path (no batched entry point).
- **Cold page cache on cake:** untested. Dropping it needs root (`purge`).
- **Device-driver caches** (shader and pipeline caches, Core ML's compiled model): not controlled on any host. "Cold" refers to the weights file only.
- **The `bin/mayaz serve` worker across CLI calls:** not re-measured here. The resident-weights notes in `demo/README.md` give 1004 ms per one-shot CLI decision through the worker against 1380 ms without it, on a loaded gold.
- **Energy:** not measured in this matrix. See `bench-energy*.txt`.
- **gold:** all figures provisional, as above.
