# flight-wasm: React Flight's encoder in WebAssembly

**Not published.** This folder has the shape an npm package would ship one day ([task-flight-npm](../../../.tasks/task-flight-npm.md),
paused). The name in `package.json` is a placeholder, `private` blocks `npm publish`, and the licence isn't chosen yet.

It writes the bytes React's own encoder (`renderToReadableStream` in `react-server-dom-webpack`) writes for a plain JavaScript
value, from a 14 KB WebAssembly module that was written as machine code, instruction by instruction.

```js
import {load} from './flight.mjs';

const enc = await load();                    // or load(bytes | URL | Response | WebAssembly.Module)
const bytes = enc.encode({a: [1, 'two', null]});        // Uint8Array: 0:{"a":[1,"two",null]}\n
for (const piece of enc.chunks(value, 16384)) send(piece);
return new Response(enc.stream(value));      // a ReadableStream of Uint8Array pieces
```

**What it covers**: React Flight's basic subset. That is `null`, booleans, `undefined`, every number (NaN, ±Infinity, -0 as React writes
them), strings (escapes, `$` prefixes, lone surrogates), strings of 1024 UTF-16 units or more as text rows, arrays and plain objects, up to 64
levels deep. Anything else throws a `TypeError` instead of writing something React wouldn't: Date, Map, Set, BigInt, promises,
elements, components, references, getters, `toJSON`, and the same array or object met twice (a cycle, or a shared object),
which React writes as a reference to the first.

**How**: the value becomes a flat byte arena (a fixed 16-byte record per value, strings in WTF-8), which is the module's only input.
The module makes two forward passes, text rows first and then row 0. It hands its output out in pieces of at least the size
you ask, with no recursion and no allocation per value. One `load()` encodes one value at a time; load another encoder for parallel
streams. The module's memory grows to the largest arena and output it has seen, and never shrinks.

**Why trust it**: React's own encoder and client are the oracle. Every output was checked byte for byte against React's on a
million generated values and on hand-made edge cases, in Node and in headless Chromium. The numbers were also checked against
V8's own `JSON.stringify` on 100 million values. The results are in [`../impl/wasm/README.md`](../impl/wasm/README.md).

`encode.wasm` is the published module, `bin/wasm32/encode.wasm` in this repository; a package build would copy it here.
`load()` without an argument reads that file from the repository.
