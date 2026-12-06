---
id: task-mayaz-resident-weights
level: low
status: in-progress
blocked_by: []
---

# Preload and reuse MayaZ-17M weights

Expose an explicit preload mode that prepares the selected engine before
the first timed decision and keeps its weights ready for subsequent calls.
Start with the existing `mayaz_open` / `mayaz_gpu_open` and Python model
handle lifetimes. Verify that each engine retains and reuses the prepared
weights it needs, including GPU uploads or compiled model state where
applicable. Distinguish that from the OS file cache.

Make reuse available through the normal Mayaz entry points. If it should
span separate CLI invocations, investigate a persistent local worker so
those calls can reach the same loaded model. Preserve ordinary one-shot
operation. Provide explicit unload and a configurable idle timeout, with
an option to keep the model loaded until explicitly closed or shut down.
Never unload within an active call; serialize calls on the same handle or
use separate arenas per concurrent call. A request after eviction should
reload cleanly, and a weights or engine change should not reuse stale state.

Done when repeated calls through the supported interface are shown to
reuse the same prepared model, explicit unload and idle eviction release
its resources, and the next call reloads with correct output. Document what
is retained on each engine, the timeout setting, and the measured one-time
preload cost.

## Evidence (2026-12-06, `gold`, M1 Air, Linux aarch64, agx GPU tier; branch `lane/weights`)

- **Interface.**
  - `proto/mayaz_resident.py` wraps the existing `mayaz_open`/`mayaz_<kind>_open` lifetimes in
    `mayaz_ctypes.Model`. `Resident(engine, weights, idle)` provides `.preload()` (open, device upload, and one
    warm decision; auto warms a short and a long row), reusing calls (`decide`, `logits`, `logits_raw`),
    `.unload()`, `.close()` and `.stats()`. `get(engine)` is the per-process shared handle.
  - Calls on one handle are serialized by an RLock. Unload and idle eviction take the same lock (eviction only with
    a non-blocking acquire), so they never run inside a call.
  - Each call re-resolves the weights (mayaz_paths) and compares path, size, mtime, ctime and inode. A different
    file reloads instead of reusing stale state. Engines get separate handles.
  - Idle timeout: `idle=` / `MAYAZ_IDLE`, default 600 s. `keep`/`never`/`0`/`None` keep the model until close.
- **Across CLI invocations.** `bin/mayaz serve [--engine E] [--idle S | --keep]` (`demo/serve.py`) runs a worker
  on a Unix socket (`$MAYAZ_WORKER`, else `$XDG_RUNTIME_DIR/mayaz-ilk/ENGINE.sock`, mode 0600) with
  `status|preload|unload|stop`.
  - `bin/mayaz decide` uses the worker ("via worker") only when engine, `MAYAZ_BIN` and the weights' stat key all
    match. Otherwise it falls back to its own Model, as before; `--no-worker` forces that.
  - A second worker on the same socket is refused. An over-long socket path gets a clear error.
  - Documented in `demo/README.md` ("Keep the model loaded": the retained-state table per engine, the timeout, the
    page-cache distinction, the measured preload cost) and in the module docstring.
- **Verified in process** (`MAYAZ_BIN=mayaz.ilk/bin/linux-aarch64-t8103 .venv-ref/bin/python -I
  bench/resident_check.py cpu gpu auto`, from proto/), for each of cpu, gpu (agx) and auto:
  - **Reuse:** 22 golden items after preload ran on the same `mayaz_model*`/`mayaz_gpu*` pointers with loads=1.
    max|dlogit| was 8.94e-06 (cpu/auto) and 8.11e-06 (gpu).
  - **Unload:** loaded=False. RSS went 151→38 MB (cpu), 308→195 MB (gpu) and 383→270 MB (auto). The remaining GPU
    RSS is the process-wide Vulkan device and pipelines, by design.
  - **Reload:** the next call reloaded (loads=2) with the same max|dlogit|.
  - **Idle eviction:** idle 0.4 s with a 1.2 s sleep gave evictions=1 and loaded=False. The next call reloaded and
    was correct. Calls every 0.1 s for 1.5 s caused no eviction. idle=None stayed loaded.
  - **Concurrency:** 4 threads made 75 calls each while another thread unloaded every 10 ms: 0 wrong results and
    51–64 clean reloads.
  - **Stale weights:** touching the file → stale reload, same logits. Rewriting it with the bilinear block scaled →
    stale reload, logits changed. MAYAZ_WEIGHTS moved to identical bytes elsewhere → reload, logits back.
    `get('cpu')` is reused, and cpu and gpu get distinct handles.
  - **Leak check:** 60 load/unload cycles each for cpu and gpu left RSS flat. 400 raw `mayaz_gpu_open`/`_close`
    cycles and 300 full gpu Model cycles also left RSS flat.
- **Verified across CLI calls** (worker, auto engine):
  - Two `bin/mayaz decide` runs hit the same handle, with calls going 0→24→48 at loads=1 after a reload.
  - `serve unload` → loaded=False and RSS 327→208 MB. The next `decide --json` reloaded (loads 3) with the same
    answer (apple 0.98954).
  - `--idle 3` with a 4.5 s wait → evicted. The next call reloaded and was correct.
  - A client with other weights (`MAYAZ_WEIGHTS=<copy>`) was refused and decided in-process. `serve stop` removed
    the socket, and decide then ran one-shot.
  - One-shot `decide --json` wall time: median 1380 ms with its own model, 1004 ms via the worker. The rest is the
    runner and Python start-up.
- **One-time preload cost** (open + first decisions; cold = file dropped from the page cache with
  `posix_fadvise(DONTNEED)` and confirmed 0% resident by mincore):

  | engine | cold | warm |
  |---|---|---|
  | cpu | 89–166 ms + 8–17 ms | 50–117 ms + 5–17 ms |
  | gpu | 159–229 ms + 17–23 ms | 49–147 ms + 12–15 ms |
  | auto | 114–227 ms + 33–58 ms | 44–119 ms + 30–71 ms |

  The host was shared with other agents and swapping, so the ranges are wide.
- **Observed once:** `mayaz_gpu_open failed` during gpu load/unload cycles while the host had about 1.6 GB available
  and 4 GB of swap in use. It did not reproduce in three reruns, 400 raw open/close cycles or 300 Model cycles.
  Likely an allocation failure under memory pressure. Separately, `mayaz_gpu_open` in `impl/agx/_runtime.c` leaks
  `G` (and `G->w`) when its second `agx_alloc` fails. Not fixed here: an impl/ change would stale evidence, and
  it is outside this lane.
- **Left:**
  - Verify the npu (ane) and metal engines on a Mac (`cake`), from proto/:
    `MAYAZ_BIN=mayaz.ilk/bin/darwin-arm64-t8132 .venv-ref/bin/python -I bench/resident_check.py cpu gpu auto npu`.
    The page-cache part uses `posix_fadvise`/`mincore` and may need a macOS variant (`purge`, or skip).
  - Then mark this task done.
