---
id: task-flight-wasm
level: low
status: done
blocked_by: ["task-flight-laws", "task-flight-wasm-listings"]
---

# The Flight encoder in WebAssembly

The same encoder as WebAssembly listings, conforming byte for byte, run in Node and in browsers, and measured against React's own encoder in the same
engine. SIMD where it pays.

Done when `conform` passes in Node and a headless browser, and the speed table is in Evidence.

## Evidence

**2026-12-11. Status: done.** Conform passes byte-exact against React in Node and in headless Chromium, and the speed table is in
[impl/wasm/README.md](../proto/flight.ilk/impl/wasm/README.md). Lane `lane/flight-wasm`, started 22:32 (−05:00), finished 23:27. Generated tokens are
not recorded: the worker has no counter. Heavy runs were on tosh; gold ran only edits, git, `ilk wasm` and the stdlib unit tests.
cake was unreachable (ssh timed out), so every measurement is tosh's.

**What exists**

- [impl/wasm/encode.wat](../proto/flight.ilk/impl/wasm/encode.wat) → [encode.ilk.wasm.htm](../proto/flight.ilk/impl/wasm/encode.ilk.wasm.htm) →
  `bin/wasm32/encode.wasm`: 13,903 bytes, 14 functions, identity `wasm:ede65051cdc2c112`
  (sha256 `cfe42a427e071409f0a5c1adfbcfce70ac06c3c0f3a0da4cda3da2eb3961ddf9`). Tables by [ref/wasm/tables.py](../proto/flight.ilk/ref/wasm/tables.py).
- **Gate and identity wired**: `ilk wasm` ([ilk/mc/wasmgate.py](../ilk/mc/wasmgate.py)) requires source == listing == published module, by bytes,
  with the listing diff on drift. The identity is hash rule 2 for a module. Results files record it, and `--check` reports a file about another
  identity as stale (tested both ways). It sits beside `ilk elf`, not in `discover`/`cell_hash`/the ledger: flight has no `spec.ilk`, and `ilk check`
  calls cells through the C ABI (reasons in the design note's §15.2, now "as built"). **`ilk checks` printed the same on master (9172a9a) and on this tree**,
  after every `ilk/` edit (`ilk.py` usage text and one dispatch, `wasmgate.py`, `wasm.py`/`wasm.toml`/viewer/`mkjs.py` for SIMD).
- **The listing tool gained the 23 SIMD rows** of `fd` it now reads; the encoder uses 10 of them. `wasmcheck.py rows random 1000` on tosh: 224 rows and 1,000 random
  modules, 0 disagreements with wasm-tools (both ways) and WABT (the known WABT limits set aside, as before). `test_wasm.py` and `test_mc.py WasmViewer` pass.
- [js/](../proto/flight.ilk/js/README.md): the host an npm package would ship, `flight.mjs` (`load`, `encode`, `chunks`, `stream`, `encodeArena`,
  `writeArena`) with a stranger's README and a `private` package.json with a placeholder name. **Nothing was published.**
- [ref/wasm/](../proto/flight.ilk/ref/wasm/): `impl.mjs` (conform's `--impl`), `numbers.mjs`, `vectors.py` + `browser.html` + `browser.mjs`,
  `test_js.mjs`, `bench.mjs`, `ab.sh`, `ops.py`, `quick.sh`, `evidence.sh`. Results are in [ref/results/wasm-*](../proto/flight.ilk/ref/results/), each
  stamped with the identity.

**Results** (tosh, Node v26.13.0, Chromium 158.0.8127.107, React 19.3.0-canary-b5cdbc46-20261210, production)

| run | result |
|---|---|
| conform, server.node, 163 hand + 1,000,000 (seed `flight-1m`), the module on conform's arenas | **1,000,163 / 1,000,163 equal React's bytes** (React == reference on all, React's client decodes all); 490 s |
| the same, the whole JS path (value → the host's own arena → pieces of 1, 7, 64, 4,096 or 16,384 bytes, joined) | **1,000,163 / 1,000,163**; 571 s |
| browser: headless Chromium, 163 hand + 100,000 (seed `flight-browser`), React's bytes from server.edge | **100,163 / 100,163 on both paths**, no short piece; 6 s in the page |
| numbers: 100,000,000 binary64 values in 11 kinds, against V8's `JSON.stringify` and React's four specials | **0 differ**; 204 s |
| test_js: shapes conform doesn't make (holes, symbol keys, getters, hidden members, index-key order, `__proto__`, long strings, 63 levels) against React; refusals (null prototype, Date, Map, Set, BigInt, symbol, function, class, shared, cyclic, 65 levels, typed array); one encode at a time | all passed |

**Speed** (the full table, the method and its caveats are in impl/wasm/README.md; the load average was about 16 on 8 threads, so treat the
ratios as about ±20%): through JavaScript the encoder is 1.07–3.75 times React's speed on 6 of 8 workloads and even on the other two (doubles 0.95,
wide 0.99). The module alone is 1.3–33 times React's speed, so the JS host's arena building is now the cost. The first byte comes in 0.9–34 ms, against
React's 1.4–135 ms. Module: 13,903 bytes, 12,208 gzip; with the host, 15,865 gzip. React's encoder files are 146,732 bytes, 30,301 gzip.

**SIMD**: measured first, then kept where an A/B in one session showed a gain: `$textrow` (long strings: the module alone went from 235–238 to
1,502–1,692 MB/s) and `$quote` (ASCII prose: from 321–375 to 775–1,062 MB/s). The escape-heavy case moved within noise.

**Numbers**: Schubfach, the same choice as the AArch64 lane, with the same ECMA change: shortening from two digits. Plus an exact integer path
below 2^53. Why it suits WebAssembly too, and what WebAssembly costs it (no 128-bit multiply; the table is 71% of the module), is in impl/wasm/README.md.

**Instructions used**: 83 distinct (`ref/wasm/ops.py`; the list is in impl/wasm/README.md): integer i32/i64 arithmetic, compares and conversions;
six float instructions on the integer fast path; loads and stores of 1, 2, 4 and 8 bytes; `memory.size/grow/copy/fill`; structured control,
`br_table` and `call`; and 10 SIMD instructions. `task-flight-wasm-model` covers exactly these.

**Laws**: none found wrong; every law-backed byte matched React. One observation for the package README's "left out" list: React throws for
objects with a null prototype ("Classes or null prototypes are not supported"), so they are out of the subset in practice as well. The host
refuses them.

**Not done, or limited**

- No law is proved about the module (that is task-flight-prove, after task-flight-wasm-model). Its labels: conform-tested, not bounded and not proved.
- The module trusts its arena to be well-formed and has no `validate` export. An arena built by `js/flight.mjs` is well-formed by construction;
  a foreign arena gets memory-safe, terminating, but unspecified output.
- The speed numbers come from a loaded, shared host. Rerun `ref/wasm/evidence.sh` (its bench step) on a quiet machine for the bench task.
- The JS host's speed (arena building) is now the bottleneck; it was not tuned further.
