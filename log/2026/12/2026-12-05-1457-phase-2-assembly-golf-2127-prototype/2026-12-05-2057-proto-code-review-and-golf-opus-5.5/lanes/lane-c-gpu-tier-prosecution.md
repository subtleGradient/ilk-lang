Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/00-manifest-opus-5.5|review manifest]]

# Lane C prosecution: GPU tier

- **Scope:** `mayaz.ilk` `_agx_host` (321–472), every `\agx` cell, `decide_agx` (1402–1490), `decide_auto`
  (1492–1505); `ilk/ilk.py` `agx_header`, `agx_glsl`, `agx_rec_proto`, `agx_generate` (318–436) and the parts of the
  checker and ledger that judge the agx tier; generated `build/c99.c` and `build/agx/*.comp`.
- **Read from:** frozen snapshot `…/2ca0da51-…/scratchpad/frozen-3fd3d5b/proto` (HEAD 3fd3d5b).
- **Experiments in:** `$LC` = `/tmp/claude-1000/-home-tom-Work-tries-2026-12-05-assembly-code/2ca0da51-a5e5-45b9-83e7-23c37b44ab4d/scratchpad/lane-c/`
  (a copy of the frozen tree, `libmine.so` rebuilt from the frozen `build/c99.c` + `build/t8103.s` with the build's
  own flags; the frozen `c99.c` differs from a fresh `ilk extract` by one blank line). Scripts: `props.c`,
  `gemm_shapes.py`, `gemm_align.py`, `host_probe.c`, `host_probe2.c`, `auto_nogpu.py`, `agx_diff.py`,
  `golden_agx.py`, `bar/` (19 single-barrier mutants), `mut/` (bilin off-by-one mutant).
- **Device:** Apple M1 (G13G B1), "Borealis Mesa 26.3.0-devel (git-a47a8a6766)", Vulkan 1.4.363, subgroup 32
  (min = max = 32), maxPushConstantsSize 256, shared memory 32 KB, coopmat 8×8×8 f32/f32/f32 at subgroup scope,
  compute stage. Queue family 0 flags 0xf, timestampValidBits 64. Memory type 0 is 0xf (device-local, host-visible,
  coherent, cached). No validation layers are installed (`/usr/share/vulkan/explicit_layer.d` is absent), so I used
  `spirv-val`, targeted mutants and differential runs instead.
- **Not run, on purpose:** anything that could put a corrupted command stream or a wild GPU address on the shared
  GPU (a concurrent two-thread race, a mismatched-handle dispatch). On Asahi a firmware-level fault can take the
  desktop down with it. C1 and C5 rest on code, spec and address arithmetic that I computed without dispatching.
- **Timing:** none measured. Every claim below is about correctness or about signals.

## 1. Incentive (Hypothesis)

The GPU tier was built to win on latency above ~300 tokens, and its acceptance gate is the golden end-to-end set
plus per-cell `rand` evidence run through a synchronous wrapper. That gate rewards getting the arithmetic and the
barriers right, and both are right: see "Checked and found sound". It is blind to everything that sits outside a
single-threaded, driver-present, happy-path run in one process:

- what happens when the driver, the device or the GPU fails;
- what happens when two handles are used from two threads, the mitigation the earlier counsel's F2 points users to;
- whether the checker's GPU harness can see the classes of bug it reports as absent (out-of-bounds reads);
- whether a PASS survives a driver or shader-compiler update; the GPU's machine code is produced at runtime by a
  `-devel` Mesa snapshot that nothing pins.

My hypothesis: the defects live in the runtime contract and the evidence chain, not in the shaders. The experiments
bear that out.

## 2. Adversarial Attack (Falsification)

| id | severity | one line |
|---|---|---|
| C1 | risky | GPU state is process-global and unlocked: separate handles share one command buffer, fence, queue and `agx_cmd`, contradicting the per-handle contract that `decide_auto` and `mayaz_ctypes` advertise |
| C2 | risky | Every GPU failure kills the host process: no driver → SIGABRT, no device → loader abort (unchecked enumerate), DEVICE_LOST → abort. `decide_auto`'s "ag may be NULL" fallback can't be reached through the open path |
| C3 | risky | The agx checker can't see out-of-bounds reads: the guard bytes read back as −2.9e-16. An off-by-one read FAILS c99 and PASSES agx under the same evidence |
| C4 | risky | agx PASS records aren't pinned to the shader compiler or the Vulkan driver (a Mesa devel snapshot JIT-compiles every cell), and generator edits invalidate only if a hand-bumped string changes |
| C5 | risky | `decide_agx(m, ag)` never checks that `ag` was opened from `m`. With a mismatched pair the weight addresses land inside other live buffers, which predicts silent wrong logits with return 0 |
| C6 | nit | `agx_last_gpu_us` is always 0 (both timestamps are equal), yet it's documented as GPU time and printed as a `gpu µs` column |
| C7 | nit | Coverage: gemm/agx's `\ev` never reaches the big path's slow branch, partial tiles, K tails or early-returning subgroups. `decide_auto`'s GPU route is judged at a single length (565) |
| C8 | nit | Unstated agx preconditions: 16-byte coopmat alignment (VUID-…-08986, tolerated by this driver), int32 narrowing of `long` parameters, subgroup size 32 assumed and not required |
| C9 | nit | Resource and error hygiene in `_agx_host`: unchecked calls, leaks on partial failure, the memory type not checked against `memoryTypeBits`, no teardown |
| C10 | nit | `agx_tmp_in`'s "outputs start as NaN" is false at the C level (`copy` is always 1; the 0xFF branch is dead) |

I found no blocker. Every numeric path I could reach produces correct, repeatable results, and all 19 barriers
are both necessary and caught by the existing evidence.

### C1 [risky] GPU state is process-global and unlocked; the per-handle contract does not hold on the GPU route

**Claim.** Every `mayaz_agx` handle shares one `agx_ctx`. That means one `VkCommandBuffer`, one command pool, one
`VkFence`, one `VkQueue`, one query pool, the `bound` field and the static `agx_k` that `agx_begin` returns to every
caller. Nothing serializes access. `decide_agx`'s `\cap` says "one call at a time per process". But `decide_auto`'s
`\cap` doesn't, `decide`'s `\cap` says "separate handles share nothing", and the Python boundary says "one call at a
time per Model". The earlier counsel's F2 (one handle, two threads → NaN) was settled as "one call at a time per
handle". The natural mitigation, a handle per thread, is unsafe on `engine="agx"`, and on `engine="auto"` it becomes
unsafe only once inputs reach 289 tokens: the race appears in production on long inputs and never in short tests.

**Evidence.**
- [CODE] `mayaz.ilk:338` `static agx_cmd agx_k;` · `:340–342` `static agx_ctx *agx_g; … if (agx_g) return agx_g;`
  (lazy singleton, no lock) · `:411–417` `agx_begin` calls `vkBeginCommandBuffer(g->cb, …)` and returns `&agx_k` ·
  `:443–452` submit, wait and reset on the one `g->fence` · `:419–420` `agx_pipe` check-then-create on `g->pipe[i]`
  (racy too).
- [CODE] `mayaz.ilk:1410–1411` (decide_agx: "one call at a time per process") vs `:1501` (decide_auto: only "ag
  may be NULL") vs `:1351` (decide: "separate handles share nothing") vs `mayaz_ctypes.py:81` ("One call at a time
  per Model: the arena belongs to the handle"). ctypes `CDLL` drops the GIL, so two Python threads do run C concurrently.
- [RUN] `$LC/host_probe proto/golden/weights.f32` opens two models and two GPU handles:
  `handle A ctx 0xaaab94a106a0 cb 0xaaab94a61750 fence 0xaaab94a45b40 queue 0xaaab94adf2d0 · handle B ctx 0xaaab94a106a0 cb 0xaaab94a61750 fence 0xaaab94a45b40 queue 0xaaab94adf2d0 · agx_begin A 0xffff958b03a8, B 0xffff958b03a8`.
  Every object is identical.
- [SPEC] vkBeginCommandBuffer, Host Synchronization: "Host access to commandBuffer must be externally synchronized.
  Host access to the VkCommandPool that commandBuffer was allocated from must be externally synchronized."
  vkQueueSubmit: "Host access to queue must be externally synchronized … Host access to fence must be externally
  synchronized." (docs.vulkan.org, chapters/cmdbuffers)
- Not run: two concurrent `decide_agx` threads (see the header for why). `bench duo` is safe only because it has a
  single GPU thread (`bench/bench.c:93–106`: CPU lane on m, GPU lane on m2/ag).

**Reproduction (static, safe).** `cd $LC && gcc -O1 -Iproto/third_party/vulkan-headers-1.4.363/include -o host_probe host_probe.c -L. -lmine -Wl,-rpath,$PWD -lvulkan && ./host_probe proto/golden/weights.f32`

**Suggested fix.** Move `cb`, `fence` and the query pool into `mayaz_agx`, so a handle is a GPU stream. Hold a
process-wide mutex only around `vkQueueSubmit` on the single queue, and make `agx_default` a `pthread_once`.
Alternatively, put a mutex around begin…submit_wait and state the per-process rule in `decide_auto`'s `\cap` and
in `mayaz_ctypes`. Either way, add an evidence line that runs two handles from two threads.

### C2 [risky] Every GPU failure kills the host process; `decide_auto`'s CPU fallback can't be reached

**Claim.** `AGX_CK` calls `abort()` on any non-zero `VkResult`, including `vkCreateInstance`, `vkQueueSubmit` and
`vkWaitForFences`, which can return `VK_ERROR_DEVICE_LOST`. `vkEnumeratePhysicalDevices`'s result is never checked:
with zero devices `g->pd` stays NULL and the next call dies in the loader. `mayaz_agx_open` therefore can't
return NULL for "no GPU". It aborts, and it returns NULL only when a buffer allocation fails, leaking `G` when it
does. `decide_auto` is written to handle `ag == NULL`, but no caller ever gets a NULL to pass it: `mayaz_ctypes`
raises instead of degrading to CPU, and the C open path aborts before that. A "directly callable primitive" that
returns `long` codes for bad input has no code at all for GPU failure.

**Evidence.**
- [CODE] `mayaz.ilk:339` `#define AGX_CK(x) … abort();` · `:347` `uint32_t n = 1; vkEnumeratePhysicalDevices(g->inst, &n, &g->pd);` (unchecked) · `:348` `vkGetPhysicalDeviceProperties(g->pd, …)` · `:450–451` submit/wait under AGX_CK · `:466` `return NULL` without `free(G)` or releasing `G->w` · `mayaz_ctypes.py:57–59` `if not self.ag: raise RuntimeError` (no CPU fallback for `engine="auto"`).
- [RUN] no driver: `VK_DRIVER_FILES=/nonexistent.json VK_ICD_FILENAMES=/nonexistent.json python -I auto_nogpu.py $LC/libmine.so $LC/proto`
  → `agx: vkCreateInstance(&ici, NULL, &g->inst) -> -9` then `Aborted (core dumped)`, exit 134. Python never sees an
  exception.
- [RUN] driver present but no device (a container, CI, or a user without render-node access, simulated by hiding
  `/dev/dri`): `bwrap --dev-bind / / --tmpfs /dev/dri ./props` → `physical devices: 0 (r=-3)`. Then
  `bwrap --dev-bind / / --tmpfs /dev/dri python -I auto_nogpu.py …` →
  `[Vulkan Loader] ERROR: vkGetPhysicalDeviceProperties: Invalid physicalDevice [VUID-vkGetPhysicalDeviceProperties-physicalDevice-parameter]`, exit 134.
- Control: with the driver, the same script prints logits and exits 0.

**Suggested fix.** Make `agx_default` return NULL on any failure: check enumerate (`n == 0`), the queue family's
compute bit, the required features and the memory type, and tear down whatever it created. `mayaz_agx_open` should
then return NULL and free `G`. In `agx_submit_wait`, map `VK_ERROR_DEVICE_LOST` and the other errors to a negative
return that `decide_agx` propagates (for example −10), and mark the context dead so later calls fail fast. Then
`decide_auto` can fall back to `ilk_decide` on that code. In `mayaz_ctypes`, `engine="auto"` should keep
`ag = None` when the open fails.

### C3 [risky] The agx checker is blind to out-of-bounds reads (and to writes beyond 4 KB)

**Claim.** The synchronous wrapper copies each array into a GPU buffer framed by 4 KB of `0xA5` bytes. As a float,
`0xA5A5A5A5` is −2.94e-16, so a cell that reads past its declared footprint gets a value below every tolerance in
the store. Writes are caught only inside the 4 KB band. The host-side Python guards (`Arr.GUARD`, filled with
−7.25e33) never reach the GPU, so the CPU tiers get a loud canary and the GPU tier gets a silent one. The ledger
then records "PASS gemm/agx … bilin/agx" with the same authority as the CPU tiers.

**Evidence.**
- [CODE] `mayaz.ilk:401` `memset(t->b.host, 0xA5, AGX_GUARD); memset(… + AGX_GUARD + bytes, 0xA5, AGX_GUARD);` ·
  `:407–408` checks only the two 4 KB bands · `ilk/ilk.py:624–642` (Python guards with −7.25e33, never seen by the
  GPU) · `:828–831` (the agx verdict uses only `agx_guard_violations`).
- [RUN] mutant: the same off-by-one read in both tiers of `bilin` (`e < 257`, `mut/proto/mayaz.ilk:1323` and `:1332`),
  then `python -I ilk/ilk.py check mayaz.ilk --col bilin` in `$LC/mut/proto`:
  ```
  FAIL bilin/c99   4 cases  worst excess over tol +inf
       case 0 {'K': 1, 'ldv': 64, 'ldu': 32}: z[:K]: 1/1 out of tolerance; first at (0,) got np.float64(inf) want np.float64(0.634564908692571)
  PASS bilin/agx   4 cases  worst excess over tol -1.01e-05
  ```
- None of the current cells reads out of bounds (I checked each index expression against its signature; see
  "Checked and found sound"). The defect is in what a PASS can certify, not in today's shaders.

**Suggested fix.** Fill the GPU guards with a NaN pattern (`0xFF`, or `0x7FC0A5A5` so the source is recognizable).
Then an over-read poisons the result the way the CPU canary does. Optionally widen the band, and fill the bytes
between `bytes` and the next 32-float boundary with NaN as well, so a tile-sized over-read is visible too.

### C4 [risky] agx PASS records aren't pinned to what actually produces the GPU code

**Claim.** An agx cell's hash covers its GLSL text, the GLSL prelude, `_agx_host`'s C text and the string
`AGX_GEN_VERSION` (`ilk/ilk.py:181–183`, `:467–475`). It doesn't cover the SPIR-V bytes, the `glslc`/shaderc version,
or the Vulkan driver. The driver JIT-compiles every SPIR-V module at `vkCreateComputePipelines` time, and here it is
"Borealis Mesa 26.3.0-devel (git-a47a8a6766)", a development snapshot. `toolchain()` records gcc, as, objdump,
Python, numpy, scipy, the kernel and ilk.py's hash, but neither glslc nor the driver, and `binding()`/`cmd_build`
never consult the toolchain anyway. The cell hash also ignores the generator: edits to `agx_glsl` or
`agx_generate` (push-constant layout, wrapper, alias logic) keep every agx PASS valid unless someone remembers to
bump `AGX_GEN_VERSION` by hand. So after a routine Mesa or shaderc update the ledger still says PASS for machine
code that was never checked. The CPU tiers have the same gap for gcc, but there the code is fixed at build time and
the disassembly can be compared. The GPU code is regenerated on every run.

**Evidence.** [CODE] `ilk/ilk.py:314` (the hand-maintained version string), `:924–942` (`toolchain()`: no glslc,
no driver, no loader), `:488–502` (`binding()` checks status and hash only). [RUN] `props.c` prints
`driver Borealis Mesa 26.3.0-devel (git-a47a8a6766)`. `glslc --version` → `2026.4` (shaderc). The ledger's
`toolchain` has no entry for either.

**Suggested fix.** Fold into `PRELUDES["agx"]` (or a per-run agx pin checked by `binding()`) the sha256 of each
emitted `.spv`, `glslc --version`, and the `VkPhysicalDeviceDriverProperties` `driverID`/`driverInfo`/`conformanceVersion`
plus `VkPhysicalDeviceProperties.driverVersion`. Replace `AGX_GEN_VERSION` with a hash of the `agx_*` function
sources.

### C5 [risky] `decide_agx(m, ag)` trusts that `ag` was opened from `m`; a mismatch reads other live buffers as weights

**Claim.** Weight addresses are computed as `G->w.addr + 4·(ptr − G->host_w)`, with `ptr` taken from the `m`
argument and `host_w` from the model `ag` was opened with. Nothing checks that they're the same model. Two models
are distinct `posix_memalign` blocks, so the difference is arbitrary. In this process it lands inside other live
GPU buffers, which means the GPU would read activations or the other handle's weights as weights, without
faulting, and `decide_agx` would return 0. Realistic routes there: reloading weights while keeping the GPU handle,
or a two-model process that mixes up its pairs. `decide` validates every other input and refuses with −1/−2/−3.

**Evidence.**
- [CODE] `mayaz.ilk:1419` `#define W(ptr) (G->w.addr + 4 * (uint64_t)((const float *)(ptr) - G->host_w))`, with
  no check that `G->host_w == M->packed`. `decide_auto` (`:1503`) passes the pair through unchecked as well.
- [RUN] `$LC/host_probe2 proto/golden/weights.f32` (addresses computed only, nothing dispatched):
  ```
  handle 0: weights [0x2dfbbc0000, +70991872) arena [0x2df7390000, +75669504)
  handle 1: weights [0x2df2fd0000, +70991872) arena [0x2dee7a0000, +75669504)
  decide_agx(m2, ag0): W(m2->emb) = 0x2df4af8000 -> inside handle 1's WEIGHTS (+28475392)
  decide_agx(m2, ag0): W(m2->layer0.wqkv) = 0x2df7c28400 -> inside handle 0's ARENA (+9012224)
  decide_agx(m2, ag0): W(m2->layer3.wi) = 0x2df838a000 -> inside handle 0's ARENA (+16752640)
  decide_agx(m2, ag0): W(m2->bil) = 0x2df8e2e000 -> inside handle 0's ARENA (+27910144)
  ```
  `embed` indexes up to 51 MB past `emb`, and from +28 MB that runs off handle 1's weights. So some reads may fault
  (→ DEVICE_LOST → C2's abort) while others silently read wrong data.

**Suggested fix.** Store the `mayaz_model *` in `mayaz_agx` at open time and drop the `m` parameter from
`decide_agx`, or `if (G->host_w != M->packed) return -5;` in both `decide_agx` and `decide_auto`.

### C6 [nit] `agx_last_gpu_us` is always 0 but is presented as a GPU-time measurement

**Claim.** `agx_submit_wait` writes TOP_OF_PIPE and BOTTOM_OF_PIPE timestamps and reports their difference. On this
driver the two values are equal, so `agx_last_gpu_us` is 0.0 after every submit, including 1536-token decisions.
The comment calls it "GPU time of the last submit (timestamps)", and `bench latency agx` prints a `gpu µs` column of
zeros (`notes/bench-latency-agx.txt`). The author already knew: `probes/gpu_peak.c:2` says "the driver's timestamps
read 0". Each decision also pays for a query reset, two timestamps and a blocking `vkGetQueryPoolResults` to produce
that 0.

**Evidence.** [CODE] `mayaz.ilk:337`, `:414–415`, `:447`, `:453–455`; `bench/bench.c:124`. [RUN] `host_probe`:
`timestamps after a submit: r=0 t0=20676082458458 t1=20676082458458 agx_last_gpu_us=0`. `agx_diff.py` prints
`agx_last_gpu_us=0.0` for every L from 289 to 1536.

**Suggested fix.** Remove the query pool and the column, or set the value to NaN and label it "unsupported by
driver" when `t1 == t0`.

### C7 [nit] Coverage: the cell evidence never reaches gemm's big slow path; decide_auto's GPU route is judged at one shape

**Claim.** gemm/agx's `rand 40` line keeps I ≤ 128 and J ≤ 256, so there are at most 32 tiles and it always takes
the small path. The `rand 4` line is I = 576, J = 768, K = 256: whole 64×64 tiles with K % 8 = 0, always the fast
path. So the big path's shared-memory spill, its subgroup barrier, its scalar edge/K-tail epilogue and the
early-returning subgroups are never exercised by `ilk check --col gemm`. `decide_agx`'s golden run reaches them at
Lq ∈ {176, 272}. Only golden item synthetic/020 (565 tokens) is ≥ 289, so of `decide_auto`'s 506 checked
decisions, 23 take the GPU route (1 golden + 1 poisoned + 21 pairs), all at Lq = 576, where every big GEMM is
whole-tile.

**Evidence.** [CODE] `mayaz.ilk:484–485`, `:597–627`; golden lengths in `notes/bench-latency-agx.txt`. [RUN] I
filled both gaps, and the code is correct: `gemm_shapes.py` runs 48 shape/path combinations (big with partial
tiles, K ∈ {1, 7, 9, 13, 17, 61, 63, 255, 383, 1536}, I or J = 1, early-returning subgroups, Z0 null/rand/=C).
Result: `problems: 0`, max |err| 2.8e-4 at K = 1536 (inside abs 2e-4 + rel 2e-5), canaries clean, padding
columns untouched, bitwise repeatable. `agx_diff.py` compares GPU and CPU at L ∈ {289, 290, 304, 321, 566, 700,
1000, 1023, 1100, 1535, 1536}: worst 1.12e-5, no argmax change.

**Suggested fix.** Add a gemm `\ev` line with I, J ∈ {272, 300, 1536} and K ∈ {63, 64}. Add golden or "differential
vs decide" evidence for `decide_auto`/`decide_agx` at L > 565 (up to MAXL), as `agx_diff.py` does.

### C8 [nit] Unstated agx preconditions that differ from the c99 cell under the same `\law`

- **Cooperative-matrix alignment.** [SPEC] VUID-RuntimeSpirv-OpCooperativeMatrixLoadKHR-08986: "For
  OpCooperativeMatrixLoadKHR and OpCooperativeMatrixStoreKHR instructions, the Pointer and Stride operands must be
  aligned to at least the lesser of 16 bytes or the natural alignment of a row or column … of the matrix." That
  means ld, pb, qb and every tile offset must be multiples of 4 floats, with a 16-byte-aligned base. gemm's `\cap`
  states this only for t8103. The SPIR-V carries `Aligned 4` (`spirv-dis gemm.spv`). [RUN] `gemm_align.py`: with
  odd ldc/ldz/ldp/ldq/pb/qb and ld ≡ 2 (mod 4), agx is still 0 wrong out of 65,536, so this driver tolerates it.
  It's outside the spec all the same, and `decide_agx` never goes there (every stride is Lp, 32, 64 or 256).
- **int32 narrowing.** The recorders cast every `long` to `int32_t` (`build/c99.c:524`), and the shaders index with
  `int`, while the c99 cells use `long`. Shapes with ≥ 2³¹ elements wrap. They're unreachable through `decide`
  (MAXL 1536), but the `\cap`s don't say so.
- **Subgroup size.** gemm's big path assumes 128 invocations make 4 subgroups (`sg & 1`, `sg >> 1`,
  `base = sg * 1024` into `sh[4096]`). The modules are SPIR-V 1.6 (`--target-env=vulkan1.3`), and no
  `requiredSubgroupSize`/full-subgroups flag is set. On G13 min = max = 32, so it holds here. On a device with
  16-wide subgroups, `base` would overrun `sh` and tiles would overlap. A one-line `\cap` or a
  `VkPipelineShaderStageRequiredSubgroupSizeCreateInfo{32}` would make it explicit.

### C9 [nit] `_agx_host` resource and error hygiene

[CODE] `mayaz.ilk:350` assumes queue family 0 can do compute (true here: flags 0xf). `:362` picks a memory type by
flags without checking `mr.memoryTypeBits`, and if none matches, `mt == memoryTypeCount` goes into
`vkAllocateMemory`. `:382–388` leaks the `VkBuffer` when the allocation fails and the memory when the map fails.
`:387` ignores `vkBindBufferMemory`'s result. Nothing destroys the instance, device, pipelines, pool, fence or
query pool (no `agx_shutdown`; the singleton lives until exit). The device features are requested blind, never
queried first; on a device without them, `vkCreateDevice` fails and C2's abort follows. None of these bites on this
machine.

### C10 [nit] A wrong comment in the checker harness

[CODE] `mayaz.ilk:394` says "outputs start as NaN", but every generated wrapper calls `agx_tmp_in(…, 1)`
(`ilk/ilk.py:424`, `build/c99.c:530`), so the `memset(…, 0xFF, …)` branch at `:402` is dead. Outputs start as NaN
only because the Python checker pre-fills `out` arrays with NaN (`ilk/ilk.py:819–820`). A C caller of
`ilk_*__agx` gets whatever its buffer held. Either drop the `copy` parameter or fix the comment.

## 3. Simplicity (Stability)

- **One stream per handle.** Most of C1 and C5 goes away if `mayaz_agx` owns its command buffer, fence, query pool
  and model pointer, and `decide_agx(ag, …)` takes only the GPU handle. The process-global part shrinks to
  instance, device, queue and pipelines, behind `pthread_once` and one submit mutex.
- **Errors as values.** Replace `AGX_CK`'s abort with a status (`agx_ctx.dead`, a negative return), so the one
  decision function that already returns `long` can report "GPU unavailable". `decide_auto` then has a real
  fallback edge, and the store's `\cap` can state it.
- **A canary the GPU can't ignore.** NaN guard bytes (C3) and drop the dead `copy` flag (C10): fewer moving parts,
  and a signal as strong as the CPU harness's.
- **Pins over promises.** Derive the agx hash from the emitted SPIR-V bytes and the driver identity (C4) instead of
  a hand-edited version string.
- **Delete what measures nothing.** The timestamp machinery (C6) adds per-call work and a misleading column.

## 4. Reversibility (Safety)

- The GPU tier is opt-in. `mayaz_ctypes.Model()` defaults to `engine="cpu"`, and `ilk_decide` never touches Vulkan,
  so none of C1–C10 affects the default path. The exposure is `engine="agx"`/`"auto"`, `bench … agx` and
  `bench duo`. Turning the tier off is a one-word change for callers.
- Every suggested fix is local to `_agx_host`, two driver columns and the generator. C4's fix invalidates every
  current agx PASS by design, which means re-running `ilk check` for the 13 agx cells. Exhaustive `expneg`/`gelu`
  on the GPU are the long ones.
- C2 is the one with an irreversible blast radius today. An abort inside a host process (a Python service, an
  editor plugin) loses that process's state, and on a desktop it also raises a crash notification and a core dump.
  Fixing it before anyone embeds `engine="auto"` in a long-lived process is the safe order.
- My experiments changed nothing outside `$LC` and this file. The two aborts in C2 produced core dumps of my own
  test processes. No GPU work beyond correct, in-bounds dispatches was submitted.

## Checked and found sound

- **Barrier placement in `decide_agx`.** All 19 `agx_barrier` sites guard a real RAW or WAR dependency, and no
  dependent pair lacks one. The independent groups (embed/rope_gather/bias; the qk/v gemms; the 4 heads of
  scores, softmax, PV and colscale, which write disjoint rows; qp/vp; qn/vn) correctly share a stage.
  [RUN] mutation: removing any single barrier makes golden fail. The counts range from 11/22 (after colscale) to
  22/22, with NaNs or flips in most (`bar/`, `golden_agx.py`). With every barrier removed, all 22 items go NaN. So
  the barriers are necessary on this driver, and the existing golden evidence detects their absence.
- **Barrier scope and host visibility.** COMPUTE→COMPUTE with SHADER_WRITE → SHADER_READ|SHADER_WRITE covers RAW,
  WAW and WAR. The final COMPUTE→HOST barrier with HOST_READ, the fence wait and HOST_COHERENT memory make the
  logits visible without an invalidate. Host writes (weights at open, the IO tail per call, poison) happen before
  `vkQueueSubmit`, which orders them. Command buffer reuse (RESET_COMMAND_BUFFER pool, ONE_TIME_SUBMIT, re-begin
  each call) is valid.
- **GPU = CPU up to MAXL.** `agx_diff.py`: L 289…1536, K 2…64, worst |cpu−gpu| 1.12e-5, 0 argmax changes. GPU
  results are bitwise identical across repeats and after arena poisoning. Golden on my rebuild: 22/22 and
  poisoned 22/22, max |dlogit| 8.11e-6.
- **gemm/agx arithmetic.** The coopmat layouts (A column-major from Q, B row-major from P, C row-major) match the
  `\law`'s `blk(Q).T @ blk(P)`. The "big" test is the same expression in the C grid and in GLSL; with int32 vs long
  it can only disagree beyond 2³¹. 48 extra shapes are correct (C7). The big path's early return precedes only
  subgroup-scope barriers; the small path's `barrier()` is reached by all 128 invocations; shared memory is 16 KB
  of the 32 KB limit; the partials are summed in a fixed order. Z0 = C aliasing is safe: each element or tile is
  read then written by its owner, and no other invocation touches it. Stale or NaN padding columns can't leak
  into valid outputs: an MMA output element depends only on its own A row and B column, and golden-poisoned
  confirms it.
- **The other cells.** ln, softmax and embed reach every `barrier()` on all invocations, returning only after the
  last one. rope pairs each (d, d+32) exactly once; bias, rope_gather and embed fill padding as their laws say;
  pool's grid of 4×64 covers its 256 rows; bilin, colscale and geglu are bounds-guarded. Every index expression is
  inside its signature's footprint for the shapes `decide_agx` passes, and inside the arena: the carve ends below
  `a_floats − 3·AGX_IO`, and IO uses 4,800 of 24,576 floats.
- **Push constants and BDA.** The largest block is gemm's 72 B, below the 256 B range and the device's 256 B limit.
  The C struct order (8-byte pointers, then int32s, then `has_` flags) matches std430 push-constant layout.
  `bufferDeviceAddress`, `shaderInt64`, `vulkanMemoryModel` and `cooperativeMatrix` are enabled and supported.
  `spirv-val --target-env vulkan1.3` passes all 13 modules. Each module's capabilities (gemm: GroupNonUniform,
  VulkanMemoryModel, PhysicalStorageBufferAddresses, CooperativeMatrixKHR) are covered by the enabled features. The
  device lists the 8×8×8 f32 subgroup-scope coopmat type, and `cooperativeMatrixSupportedStages` includes compute.
- **Generator.** `$name` substitution refuses unknown names. Optional arrays get `has_` flags from `ptr != 0`. The
  wrapper shares buffers between aliased arguments, frees each buffer once, copies `out`/`io` back after the fence,
  and checks canaries before releasing.
- **`decide_auto` routing.** With a valid `ag` it routes on `L >= 289`, and with `ag == NULL` on the C API it uses
  the CPU. The logic is right. C2 is about never getting a NULL in the first place.
- **`bench duo`.** It has exactly one GPU thread, so it doesn't hit C1.
