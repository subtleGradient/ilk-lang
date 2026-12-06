---
id: task-mayaz-web-wasm
level: low
status: done
blocked_by: ["task-mayaz-web-contract"]
---

# Build and check the browser WebAssembly baseline

Compile the complete portable C99 Mayaz path to WebAssembly and provide the
browser bindings, text/tokenizer and asset loading needed by the web contract.
Start with a broadly usable single-threaded baseline; feature-detect SIMD or
threads rather than requiring them. Document toolchain, browser security and
serving requirements, model memory, and any cross-origin isolation needed
for optional threads.

Done when a real browser loads the actual model and runs text and golden
decisions locally with the documented correctness evidence, reports its
actual engine, reuses and releases the model, and has reproducible build and
test instructions. Record unsupported browsers or reproducible blockers.

## Evidence (2026-12-06, gold)

- Build: `python3 proto/mayaz.ilk/web/build.py` (zig cc 0.15.1 via `uv run --with ziglang`, no system packages):
  `dist/mayaz-wasm.wasm` (30,486 B) and `dist/mayaz-wasm-simd128.wasm` (31,486 B), unchanged c99 tier +
  `_model.c`, one import (`env.mayaz_web_read`), reproducible hashes (`dist/build.json`).
- Test: `bun proto/mayaz.ilk/web/test.ts` in Chromium 158.0.8127.107 headless on gold (M1 Air, Asahi aarch64):
  27/27 PASS for both engines — tokenizer parity (15 strings), render parity (22 golden + 8 text passes), golden /
  golden-poisoned / 462 pairs at abs 1e-4 (max |Δlogit| 7.15e-6, 0 flips), probs (max 1.7e-6), 5 text decisions
  incl. a 70-option tournament, asset/wasm hash verification, close → `closed`, asset-missing, asset-mismatch,
  engine-unavailable, webgpu→wasm fallback with reason, worker = page thread.
  Report: `proto/mayaz.ilk/web/evidence/2026-12-06-gold-chromium.json`.
- Memory ~145 MiB wasm; warm (load avg ~9) simd128 23/48/436 ms, wasm 93/220/2561 ms at 23/71/565 tokens.
- Threads not used (documented: would need COOP/COEP, `MAYAZ_WEB_ISOLATE=1`). Untested: Firefox, Safari,
  mobile (not installed on this host).
