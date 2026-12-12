# flight: React Flight's encoder as laws, a reference, and a byte-exact conformance test

React Server Components stream their data to the browser as React Flight rows: `id:payload\n`, where the payload is
JSON with `$`-prefixed strings that refer to other rows. This package is the first part of
[task-flight](../../.tasks/task-flight.md): Lean laws for a basic subset of the encoder, a Python reference written
from them, and `conform`, which runs React's own encoder and client on the same inputs and compares bytes. The machine
code (AArch64, then WebAssembly) comes later and is checked against the same laws and the same test. The task for this
part is [task-flight-laws](../../.tasks/task-flight-laws.md).

Like [tick](../tick.ilk/README.md), this package is an experiment exempt from the C99 and `spec.ilk` rules (AGENTS.md).
It holds Lean laws, a Python reference and test in `ref/`, and a Node harness around React's own encoder and client in
`ref/react/`. It has no cells yet, so no `spec.ilk`.

| file | what | label |
|---|---|---|
| [laws/_flight.ilk.lean](laws/_flight.ilk.lean) | the arena, strings, numbers, the precondition `WellFormed`, the output `encode`, `pieces`, `bound` | definitions |
| [laws/number.ilk.lean](laws/number.ilk.lean) | `numberText`: the shape, ECMA-262's rule as a rule (`IsShortest`), 31 worked examples | `draft` (UNRATIFIED) |
| [laws/string.ilk.lean](laws/string.ilk.lean) | `quote`, `$`-escape, the text-row rule, 16 worked examples | `draft` |
| [laws/encode.ilk.lean](laws/encode.ilk.lean) | `Functional`, `StreamLaw`, `SizeBound`, `ReadsInside`, `pieces_join`, 25 worked examples | `draft` |
| [impl/aarch64/*.ilk.lean](impl/aarch64/) | proofs of the closed laws, about the definitions only (no cell exists yet) | lean-ok, earns nothing for a cell |
| [ref/flight_ref.py](ref/flight_ref.py) | the reference: arena builder, `validate`, `encode`, `stream`, `number_text`, `bound`; stdlib only | equals React (below) |
| [ref/conform.py](ref/conform.py) | React's encoder vs the reference vs an implementation, byte for byte; React's client decodes | see Evidence |
| [ref/xcheck.py](ref/xcheck.py) | Lean's definitions evaluated against the reference; digits against Python's `repr` | agree |
| [ref/mutants.py](ref/mutants.py) | 18 plausible encoder mistakes; does conform see each one? | 18 of 18 caught |
| [ref/lean_examples.py](ref/lean_examples.py) | writes the laws' worked examples from the reference (so no expected byte is hand-typed) | |
| [ref/react/](ref/react/) | `arena.mjs` (read and write arenas in JS), `encode.mjs` (React's server), `decode.mjs` (React's client) | |
| [ref/conform_full.sh](ref/conform_full.sh) | the evidence run; writes `ref/results/*.json` | |

## The anchor: which React, and why npm instead of a build

React is pinned at `bd1b10d8245dafb4aa78bd459ea546464fd0faa0` ([repos/repos.tsv](../../repos/repos.tsv),
`tools/repos-pull`). The harness installs `react-server-dom-webpack`, `react` and `react-dom`
`19.3.0-canary-b5cdbc46-20261210` from npm ([package-lock.json](ref/react/package-lock.json) pins each tarball's
sha512). That canary is React's own CI build of commit `b5cdbc46`, and

    git -C repos/react diff --stat b5cdbc46 bd1b10d8 -- packages/react-server/src/ReactFlight* \
        packages/react-client packages/react-server-dom-webpack packages/react-server/src/forks/ReactFlight*

is empty: between the two commits only Fizz (HTML streaming), DevTools, the reconciler and one new flag
(`enableSuspenseThrottleConfig`, read by Fizz only) changed. So the encoder and client that run are built from the
same Flight source as the pin. Building at the pin would need `yarn install` and a Rollup build of the monorepo, several
GB of memory on tosh, which other lanes had full while this ran; the npm route gives the same source with a
checkable hash. The canary channel is the one 19.3 ships from; the experimental channel enables flags (taint, etc.) that
change no byte of this subset.

The encoder runs as `NODE_ENV=production node --conditions=react-server`, through `renderToPipeableStream`
(`server.node`) or `renderToReadableStream` (`server.edge`), with the value as the root model and an empty bundler map.
Development builds add debug rows; the laws are about production output.

## The input arena

The encoder never sees JavaScript objects. A host writes the value into one flat byte array:

    header   16 bytes      u32 magic 0x31544c46 ("FLT1")   u32 node count N   u32 heap bytes H   u32 0
    nodes    16·N bytes    one record per node, in pre-order:  u8 tag  u8 0  u16 0  u32 a  u64 b
    heap     H bytes       string bytes, WTF-8

    tag  value       a              b
    0    null        0              0
    1    false       0              0
    2    true        0              0
    3    number      0              IEEE-754 binary64 bits
    4    string      byte length    heap offset
    5    array       item count     0         the items follow, each a whole value
    6    object      member count   0         each member follows: a key node (tag 8), then a whole value
    7    undefined   0              0
    8    key         byte length    heap offset

All little-endian. Why this shape:

- **One forward pass, nothing to chase.** Pre-order with counts, not offsets, is the output's own order: the model row
  is written by visiting the nodes 0, 1, 2, ... with a stack of `(kind, values left, first?)`. Commas and closing
  brackets come from the stack. No node points at another, so the encoder never jumps backwards in the arena.
- **Fixed 16-byte records.** One aligned 16-byte load (AArch64 `ldp`, WebAssembly `i64.load` twice, x86-64 `movdqu`)
  reads a whole node, and node `i` is at `16 + 16i` without a scan. The number's bits are the `b` word, ready for the
  formatter.
- **Strings stay where the host put them.** A string node is a slice of the heap; the encoder copies runs of bytes that
  need no escape and stops only at `"`, `\`, a byte below 0x20 or the lead byte 0xED of a surrogate (a 16-byte SIMD
  compare finds these). Two nodes may share heap bytes.
- **WTF-8** because a JavaScript string may hold a lone surrogate, which UTF-8 cannot carry and which React writes as
  `\udxxx`. UTF-16 would make every byte a transcoding step; WTF-8 is UTF-8 for every string that has no lone
  surrogate. The JavaScript length that decides text rows is computed from the bytes (one per lead byte, two per
  4-byte lead), and only for strings of 1024 to 3071 bytes: below 1024 bytes a string is under 1024 units, and from
  3072 bytes on it is at least 1024.
- **Two passes give React's order and stream.** React writes the text rows before row 0. Pass 1 scans the string nodes
  (a flat scan: keys have their own tag, so no stack) and writes each text row; pass 2 writes row 0. Both only move
  forward, so the output can leave in fixed-size pieces as it is made. The resumable state is the pass, the node index,
  the stack (at most `maxDepth` = 64 entries), the text-row id, and the position inside the current token (a string,
  or a number's at most 24 bytes staged in a scratch buffer).
- **A JavaScript caller can fill it.** [arena.mjs](ref/react/arena.mjs) `writeArena(value)` builds it from a plain value,
  with no dependency, so a WebAssembly encoder can be called from JavaScript (the eventual npm package,
  [task-flight-npm](../../.tasks/task-flight-npm.md), paused).

**Preconditions** (`WellFormed`, `flight_ref.validate`): the magic, sizes that add up to the arena's length,
`0 < N < 2^31` and `H < 2^31` (React's client reads row ids and text lengths with 32-bit shifts), every node's padding
and unused fields zero, every string inside the heap and well-formed WTF-8 (shortest forms; a surrogate pair must be one
4-byte code point), the nodes exactly one value in pre-order, members key first, keys distinct and in JavaScript's own
order (array-index keys ascending, then the rest: JavaScript reorders them before React sees the object), nesting at
most 64.

## The output

For a well-formed arena, React writes exactly `encode a` (laws/_flight.ilk.lean):

1. **Text rows**, for each string node (not key) that is at least 1024 UTF-16 units long and well-formed, in node
   order: `<id>:T<byte length>,<the bytes>` with ids 1, 2, ... and both numbers in lowercase hex, no newline, the bytes
   raw (no escaping, no `$`). (`renderModelDestructive`, `serializeLargeTextString`, `emitTextChunk`.)
2. **Row 0**: `0:` + the value as JSON + `\n` (`retryTask`, `emitModelRowForWire`, `pushModelChunk`). In it:
   - `null`, `true`, `false`; `undefined` as `"$undefined"`;
   - a number as below;
   - a text-row string as `"$<id>"`; another string as JSON, with one more `$` in front if it starts with `$`
     (`escapeStringValue`);
   - arrays and objects as JSON, no spaces; keys quoted like strings and never `$`-escaped.

**Strings** are JSON.stringify's QuoteJSONString (ECMA-262 §25.5.2.3, ES2019), then UTF-8: `\"`, `\\`, `\b`, `\f`,
`\n`, `\r`, `\t`; any other code point below 0x20 as `\u00xx`; a lone surrogate as `\udxxx`; hex lowercase; every other
code point as itself, including `/`, DEL, U+2028 and U+2029.

### Numbers: the exact rule, and where it comes from

`serializeNumber` (ReactFlightServer.js) handles four values itself and leaves the rest to `JSON.stringify`, which
calls ECMA-262 Number::toString(x, 10). So for binary64 `x`:

- NaN (every payload, either sign) → `"$NaN"`; +∞ → `"$Infinity"`; −∞ → `"$-Infinity"`; −0 → `"$-0"` (strings, with
  their quotes); +0 → `0`.
- Otherwise, for `x < 0` a `-` and then the rule for `−x`. For `x > 0`: let `k` be the smallest digit count such that
  some `k`-digit integer `s` and exponent `n` have `s · 10^(n−k)` round to `x` (round to nearest binary64, ties to
  even). Among those `s`, take the one whose `s · 10^(n−k)` is closest to `x`, and on a tie the even one. (Step 5 and
  its NOTE 2; V8 implements NOTE 2.) With `d` the digits of `s`:
  - `k ≤ n ≤ 21`: `d` and `n − k` zeros (`1e20` → `100000000000000000000`)
  - `0 < n ≤ 21`: `d` with a point after `n` digits (`123.456`)
  - `−6 < n ≤ 0`: `0.`, `−n` zeros, `d` (`1e-6` → `0.000001`)
  - otherwise `d₀`, then `.` and the rest if `k > 1`, then `e`, the sign `+` or `-`, and `|n − 1|` (`1e+21`,
    `1e-7`, `1.7976931348623157e+308`, `5e-324`).

In the law the rounding test is exact integer arithmetic (`roundsTo`): `x = m · 2^e` with the interval
`(4m − 2, 4m + 2)` in units of `2^(e−2)`, narrowed below to `4m − 1` when `m = 2^52` above the subnormals, closed when
`m` is even. `shortest` searches `k = 1 ... 17` with the two candidates `⌊x / 10^p⌋` and one more. `IsShortest` states
the rule itself; that the search meets it is tested, not proved (below). This is the hardest part to write in machine
code; the tests below aim hardest at it (exponent boundaries 1e21 and 1e-7, the asymmetric intervals at powers of two,
subnormals, 2^53 neighbours, random bit patterns including every NaN class).

## Laws, and what backs each one (2026-12-11)

Every law is `draft`: written by one agent (Claude Opus 5.5), not run through `ilk ratify`. The anchor is rank 1:
React's own encoder and client at the pin, run on the same inputs.

**Proved** (Lean, `ilk prove proto/flight.ilk` on tosh, 3/3 lean-ok; facts about the definitions, not about any machine
code, so a cell earns nothing from them):
- `pieces_join`: the fixed-size pieces of any bytes join back to them (a real induction, not an example).
- 72 worked examples checked by the kernel evaluating them (`decide +kernel`): 31 number texts (exponent forms and
  their boundaries, subnormals, the greatest double, asymmetric intervals, the four specials, a NaN with sign and
  payload), 10 quotings, 6 text-row decisions (bytes vs units vs code points, a lone surrogate), 8 whole encodings
  (every scalar, nesting, `$` keys, index-key order, one and two text rows), 14 precondition verdicts (8 accepted,
  6 rejected), 3 piece splits.

**Tested** (Evidence below has the numbers):
- `Functional` for `encode`: React's encoder writes the reference's bytes for every value of the hand-made set and
  the generated million (server.node), and for 100 000 more through server.edge.
- The round trip: React's own client (`createFromReadableStream`, client.edge) decodes every output, fed in pieces of
  1, 2, 3, 7, 64, 1000 bytes or whole, back to the value as the client shows it (`clientView`: an object member whose
  value is `undefined` is absent, an own `__proto__` member is dropped; everything else, -0 and NaN included, comes
  back identical).
- `StreamLaw`: the reference's resumable encoder, cut at 1, a random 2-17, 64 and 4096 bytes, gives `pieces P (encode a)`
  for every value.
- `SizeBound`: `|encode a| ≤ bound a` for every value.
- Lean = reference: `Flight.encode`, `Flight.wellFormedArena` and `Flight.numberText`, evaluated, equal the reference
  on thousands of arenas (broken ones included) and tens of thousands of numbers (xcheck).
- `ShortestRule`, `ShortestRounds`: the reference's digits equal V8's on every number of the conform runs, and Python's
  `repr` (David Gay's correctly rounded shortest digits, a different algorithm) on every number of xcheck.
- conform sees mistakes: each of 18 plausible encoder mistakes (exponent thresholds, `+` sign, -0, NaN payloads, the
  asymmetric interval, closest digits, uppercase hex, U+2028, U+FFFD for surrogates, `\/`, `$`-escape, the text-row
  threshold in bytes, code points or 1023 units, a lone surrogate in a text row, row order, row id case) makes some
  value's bytes differ from React's.

**Assumed**: that the npm canary is built from the source shown above (CI's build, the lockfile's hashes); Node 26's V8
for the JSON and number code React calls; the client not modelled in Lean (the round trip is tested only).

**Not proved yet**: `ShortestRule`, `ShortestRounds`, `QuoteBound`, `QuoteWellFormed`, `SizeBound`, `ReadsInside` for
all inputs (each is stated for one input and tested); `Functional`/`StreamLaw` for any implementation (none exists).
The machine-level safety laws (every load in the arena, every store in the output buffer, termination on every
well-formed arena) are HOOKs for the cells, as in tick.

## Evidence (2026-12-11, tosh, Node v26.13.0, React 19.3.0-canary-b5cdbc46-20261210, production)

| run | result | file |
|---|---|---|
| conform, server.node, 163 hand-made + 1 000 000 generated (seed `flight-1m`) | React == reference on 1 000 163 / 1 000 163; React's client gives back `clientView` on 1 000 163 / 1 000 163; stream and bound checks 0 failures; 555 s | [conform-node-1m.json](ref/results/conform-node-1m.json) |
| conform, server.edge, 163 + 100 000 (seed `flight-edge`) | 100 163 / 100 163 equal, 100 163 / 100 163 decoded; 44 s | [conform-edge-100k.json](ref/results/conform-edge-100k.json) |
| mutants, 163 + 20 000 | 18 of 18 caught (the fewest differing values: 22, a lone surrogate in a text row) | [mutants.json](ref/results/mutants.json) |
| xcheck: Lean evaluated | `encode` and `wellFormedArena` equal the reference on 6 829 arenas (5 255 well-formed, 1 574 broken); `numberText` on 50 111 numbers; Python `repr` digits on the same 50 111 | [xcheck.json](ref/results/xcheck.json) |
| `ilk prove proto/flight.ilk` | 3/3 lean-ok (encode 25 s, number 17 s, string 16 s); axioms `propext` or none | (no ledger beside the package) |

Run again with `tools/ilk-remote --detach tosh -- proto/flight.ilk/ref/conform_full.sh`, then `fetch ... --fetch
proto/flight.ilk/ref/results/`.

## What surprised, and what a law cannot capture

- **Text rows come before row 0**, not after: React queues each text row when its walk meets the string, and pushes
  the model row only after the walk. Text rows end without a newline (the length says where they end).
- **The threshold is 1024 UTF-16 units**, not bytes or code points, and at this pin a long string with a lone
  surrogate stays inline, escaped (`isWellFormedString`), because a text row is UTF-8 and would replace it with U+FFFD.
- **A text row is not `$`-escaped**: a long string starting with `$` is sent raw as a text row and referred to as
  `$1`; the same string under 1024 units is sent as `$$...`.
- **Keys are never escaped or outlined**: `{"$k": 1}` goes out as is; a long key stays inline.
- **The client does not give back everything the encoder writes**: `undefined` members are written (`"$undefined"`)
  and then deleted by the client; own `__proto__` keys are written (React uses `defineProperty` for them) and dropped.
  The round-trip law has to say so (`clientView`).
- **JavaScript reorders keys before React sees them** (array indices first, ascending), so React's byte order is not
  the host's insertion order. The arena makes the order an explicit precondition.
- **Every NaN is `$NaN`, `+0` is `0` but `-0` is `"$-0"`**; numbers are otherwise exactly JSON's.
- **The client's 32-bit shifts** limit row ids and text lengths to below 2^31: a precondition, not visible in the
  encoder's source.
- **What a law cannot capture**: React's scheduling. The bytes of this subset come from one synchronous task, so order
  is deterministic; once promises, async iterables or Suspense enter, row order depends on when things resolve, and the
  law will need a relation over allowed orders, not one byte string. Also beyond the laws: dev-mode debug rows, and
  React's behaviour for objects that are not plain data (getters run once, `toJSON` is called), which an arena cannot
  express.

## What the subset leaves out

In: null, booleans, undefined, every number, strings (escapes, `$`, lone surrogates), text rows (the one kind of
outlining here), arrays, plain objects, up to 64 levels deep, one root value.

Out, roughly in the order they come next: shared and cyclic objects (React refers to a second occurrence by path,
`"$0:a:b"`), Map and Set (outlined model rows, `$Q<id>` and `$W<id>`), Date (`$D`), BigInt (`$n`), promises (deferred
rows, `$@<id>`), typed arrays and ArrayBuffer (binary rows `<id>:<tag><len>,`), errors (`E` rows), symbols (`$S`),
iterators and streams, elements, components, client and server references, temporary references, the tee, ledgers,
dev-mode debug rows, and React's row-size outlining of elements (`MAX_ROW_SIZE`, only for elements and lazy values).

## Decisions, each with its reason

| decision | value | reason |
|---|---|---|
| anchor | npm canary `b5cdbc46`, Flight source equal to the pin | same source as the pin, checkable hashes, no monorepo build on a full host |
| production only | `NODE_ENV=production` | dev rows carry timing and stacks; they are not the wire format a client depends on |
| node record | 16 bytes, fixed | one aligned load per node on every target; index arithmetic, no scan |
| strings | WTF-8 in a shared heap | UTF-8 is what is written, so most strings are copied; WTF-8 keeps lone surrogates |
| key nodes | their own tag | pass 1 finds text rows with a flat scan; keys are never text rows |
| max depth | 64 | the stack is a fixed-size part of the resumable state; deep enough for real props |
| piece sizes tested | 1, 2-17, 64, 4096 | 1 cuts inside every token; small primes cut at every offset class |
| conform client | client.edge, `createFromReadableStream` | the same client every bundler uses; pieces are fed as stream chunks |

## The WebAssembly encoder (2026-12-11, task-flight-wasm)

[impl/wasm/](impl/wasm/README.md): the encoder as one module, `encode.ilk.wasm.htm` (source `encode.wat`, published `bin/wasm32/encode.wasm`,
gated by `ilk wasm`), and [js/](js/README.md), the JavaScript host an npm package would ship (not published). It writes React's bytes on
conform's million values in Node and on React-made vectors in headless Chromium. Numbers use Schubfach, as the AArch64 lane does. Its speed
against React's own encoder, in the same Node, is the table in [impl/wasm/README.md](impl/wasm/README.md).

