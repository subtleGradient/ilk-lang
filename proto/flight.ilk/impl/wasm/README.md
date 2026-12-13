# wasm: the Flight encoder as one WebAssembly module

[task-flight-wasm](../../../../.tasks/task-flight-wasm.md). The encoder of the basic subset ([the package README](../../README.md)): an
arena in, React's bytes out, as one module of 14 functions, written as machine code and kept as a listing.

| file | what |
|---|---|
| [encode.wat](encode.wat) | the source: the text format with names and comments; the tables between its markers come from [ref/wasm/tables.py](../../ref/wasm/tables.py) |
| [encode.ilk.wasm.htm](encode.ilk.wasm.htm) | the listing: the module, one instruction per line, canonical (`ilk wasm --accept` writes it from the source) |
| [../../bin/wasm32/encode.wasm](../../bin/wasm32/encode.wasm) | the published module, 13,903 bytes (`ilk wasm` writes it from the listing) |
| [../../js/](../../js/README.md) | the JavaScript host, the shape of an npm package (not published): value → arena → module → pieces |
| [../../ref/wasm/](../../ref/wasm/) | the checks: `impl.mjs` (conform's `--impl`), `numbers.mjs`, `browser.mjs`, `test_js.mjs`, `bench.mjs`, `ops.py`, `evidence.sh` |

## The gate and the identity (`ilk wasm`, [ilk/mc/wasmgate.py](../../../../ilk/mc/wasmgate.py))

Three files hold the same bytes: the source `encode.wat`, the listing and `bin/wasm32/encode.wasm`. `ilk wasm --check` refuses them when any two
differ, and prints the listing diff. The listing is what a reviewer reads, and what a proof will be about. The source is what people and
models edit: WebAssembly addresses everything by index, so a listing without names is hard to change by hand. The module's identity is
`wasm:` + 16 hex digits of the sha256 of its bytes, which is hash rule 2 for Arm (words only, no notes). Every results file under
[ref/results/](../../ref/results/) names the identity it is about, and `--check` reports a file that names another one as stale.

Why not through `spec.ilk`, `ilk check` and the ledger: this package is an experiment with no `spec.ilk` (as `flight` is for Arm), and `ilk check`
calls cells through the C ABI, which a module doesn't have. Wiring a `wasm` tier into `discover` and `cell_hash` would have been code that
nothing exercises. `ilk checks` printed the same on master and here, so no check version moved.

## Whole encoder: checked stream and linear-memory footprint

[Quote.wholeEncoder](../../ref/wasm/Whole.lean) proves a finite exported
trace with bytes equal to [draft `Flight.encode`](../../laws/_flight.ilk.lean)
and access bounds **on that same trace**. Use the [replay below](#checked-leaf-lit-function-6).
The hypotheses are exactly the [nested domain](#mixed-arrays-and-objects):
`Flight.WellFormed`, `Nodes`, key and string widths bounded by `M`,
`1 ≤ N < 2^27`, `B+65552 ≤ 2^32` and `B+E+6*M+120 ≤ 2^32`, for every
i32 chunk. `B = 16*floor((65536+arena.length+79)/16)`. The 64-frame
limit is part of the arena discipline, separate from engine call depth.

**Binding.** The [driver](../../ref/wasm/prove.py) extracts the type
table, signatures, locals and 14 instruction slices in module order.
Lean checks that every decode succeeds, then `moduleBinding` identifies
that module with the one used in the traversal proof. Slot 3 (`number`)
is bound even though the stream does not call that export. The driver
checks the export indices, no imports or start function, eleven mutable
zero i32 globals and one two-page memory with the Wasm32 default limit.
It applies active segments in order to zero bytes, refusing data outside
`[0,200)`, `[256,512)` and `[1024,10896)`. The last range is packed in
little-endian 128-bit entries. [Decimal.mem](../../ref/wasm/Number.lean)
is the resulting image, zero elsewhere, including future pages.
`initialTables` and `initialPairs` discharge the traversal's table
hypotheses. The caller supplies no memory or table premise.

**Footprint.** [Access.lean](../../ref/wasm/Access.lean) inspects the
current instruction and operands at every reached prefix of each call.
For scalar and vector loads, stores, both sides of `memory.copy` and
the destination of `memory.fill`, `address + length ≤ pages * 65536`
in natural numbers **before** the instruction. This includes scratch,
speculative accesses and zero-length bulk operations. Page count never
decreases or exceeds 65536. Each step's stores fit the old memory;
each call preserves every byte outside its actual store log.

`prepare` returns 65536. The host upload fits and changes only the
arena span. `start` returns zero. Each positive `next` is followed by
`out` returning `B`, a bounded host read, then another `next` on the
returned state. The terminating `next` returns zero. Only positive
`next` calls can have nonempty store logs. The proof requires a fresh
instance, exclusive state, the exact upload and reads before reuse,
validated code, sufficient engine stack and successful required grows.
The chunk is a threshold, not [fixed-size `StreamLaw` pieces](../../laws/encode.ilk.lean).
Host scheduling, duplex transport, malformed inputs, reused instances
and [early-yield-only fits](../../../../.tasks/task-flight-wasm-yield-fits.md)
are outside this claim.

The live-memory guarantee holds on the whole domain above. The stronger
[region guarantee](#region-confinement-for-checked-traces) currently
requires a per-run check.

**Verdict boundary.** [A-0014 through A-0016](../../../../ilk/lean/ADMISSIONS.md)
cover the instruction model. The Python extraction of the
module and initial image is trusted, not verified by the Lean decoder
for instruction bodies. The [proof gate](../../../../ilk/labels.py)
has no admitted binding from this multi-export trace to a Wasm cell's
footprint and functional laws. The package receipt is evidence for this
theorem, not an `@proof` record or a `proved (draft law)` verdict.

### Region confinement for checked traces

[Quote.regionalEncoder](../../ref/wasm/Regions.lean) adds one premise to
`wholeEncoder`: `inspectStream checked a arg fuel lens = true`. The inputs
to this check are the arena, chunk, fuel ceiling per positive `next` and
a proposed list of positive return lengths. The check runs the decoded
module from its fresh image. It verifies the lengths, `out` address,
upload and call sequence through zero. A wrong length, missing or extra
piece, trap or exhausted fuel cannot certify a trace. `inspectSound` and
`inspectCall` relate the check to **every prefix of the actual invocation**,
even when the stream theorem and the checker use different fuel. No address
list or caller-supplied memory is accepted.

Let `H = 65536 + Flight.heapBase a`, `A = 65536 + a.length` and `L` be
the current returned length. All intervals below are half open. Effective
address, offset and length are added in natural numbers. The policy uses
the executing function, decoded instruction and pre-step operands.

| Region | Readers | Writers |
|---|---|---|
| Digit pairs `[0,200)` | `$utoa` | none |
| Hex `[256,272)` | `$hex`, `$quote` | none |
| Literals `[288,347)` | `$lit` | none |
| Eager escape lookup `[384,640)` | `$quote` PC 77 | none |
| Powers `[1024,10896)` | `$num` | none |
| Frames `[11264,11776)` | `next` | `next` |
| Digit scratch `[11776,11808)` | `$num`, `$lit` | `$utoa` |
| Header `[65536,65548)` | `start` | host upload only |
| Nodes `[65552,H)` | `next` | host upload only |
| Heap `[H,A)` | `next`, `$quote`, `$textrow` | host upload only |
| End padding `[A,A+1)` | `next` PC 290 with length local zero | none |
| Output `[B,B+L)` | host before reuse | `next`, `$lit`, `$hex`, `$quote`, `$num` |

Only the first six bytes of any eight-byte frame are accessible. The
policy does not distinguish live from inactive slots or individual heap
slices. The host uploads the entire arena once, including reserved bytes.
An empty slice at the heap end needs one eager read; `lookupRegion` proves
the lookup permission for **all** byte values, including `384+255 = 639`,
even though the non-ASCII result is discarded. `memory.copy` checks both
ranges, and `memory.fill` checks the destination. The output bound uses
the returned piece, never the chunk, reserved space or grown capacity.

[RegionFrame.lean](../../ref/wasm/RegionFrame.lean) derives `prefixReads`
for loads and copy sources. `regionLogStep` connects the policy to the
machine's actual stores, including speculative SIMD writes that another
store overwrites. `streamFrame` proves each `next` preserves bytes outside
the permitted frame fields, scratch and **that piece**. At every yield
and terminal zero, bytes outside the frame fields, scratch and `[B,B+E)`
still equal the original uploaded memory. Growth does not widen permissions.

**Evidence and limit.** Lean checks `Regional` for `42` at chunk 64, an
empty string at chunk 0, and a mixed array at chunk 1 (a 16-byte string
with an escape in the last lane followed by `1.5`, pieces `22,5,1`).
`deepRegions` checks the monitor with 64 nested arrays around `42`,
pieces `132,1`. The separate [growth sample](../../ref/wasm/RegionGrowth.lean)
runs the Lean checker on a 12,000-byte text slice. With `B = 131040`,
the text piece fits on three pages; after yielding, the string reservation
grows to four. Returns: `12008,6,1,0`. This execution is not a kernel
proof. Proving region confinement for **all** arenas and chunks of the
nested theorem remains open.

### Symbolic traversal and remaining node rules

[Quote.bySegments](../../ref/wasm/Traversal.lean) proves the same `Regional`
conclusion without a replay, fuel ceiling or piece list **if `DispatchRule`
holds**. This remaining rule starts at model PC 188, after reservation
and separator handling, and ends at `nextHead`. It must cover keys,
values, pushes and closing frames, including calls to the quote and
number formatters. It quantifies over states satisfying the post-separator
buffer, stack and space invariants.

**Scan PC 36 to PC 80.** `longStrings` proves `StringRule` for arbitrary
valid long slices. Together with `shortScan` and the non-string path,
this discharges `firstPass`. The [classifier](../../ref/wasm/Classify.lean)
proves that every 16-byte SIMD load, scalar probe and `0xed` lookahead
fits the input slice, even when the lookahead crosses a block boundary.
The slice lies in the heap by [slice](../../ref/wasm/Root.lean) and the
node's offset and length bounds. Non-text rows skip emission.

For text rows, [emitRow](../../ref/wasm/Emit.lean) covers reservation,
growth, the ID, `:T`, byte length, comma and payload. Both reverse
[hex loops](../../ref/wasm/Hex.lean) read `[256,272)` and write within
their own digit spans. [rowCopy](../../ref/wasm/Row.lean) checks both
the heap source and the output destination of `memory.copy`. The
`Trip` proofs compose these permissions; [stringBody](../../ref/wasm/Mixed.lean)
ties the resulting end position to the accumulated row bytes.

The [segment calculus](../../ref/wasm/Passage.lean) pairs `Steps` with a
permission proof at every shorter `runGo` prefix for **any** incoming
store history. `joinRoute` splits a prefix at the segment boundary.
`clearPC` reduces fixed fragments on symbolic states; the last step's
successor comes from `Steps`. `Suffix` includes the return instruction.
The policy above is shared with the executable checker.

[Exports](../../ref/wasm/Exports.lean) covers prepare (including growth),
start (three four-byte reads at 65536, 65540 and 65544), successful `out`
and terminal zero. For node `i`, `nodeRange` uses the layout and count to
bound the first 12 bytes at `p = 65552 + 16*i` below the heap. Both passes
read `[p,p+1)`; scan strings read `[p+4,p+8)` and `[p+8,p+12)`, and the
model reads `[p+4,p+8)` before reserving space. At model PCs 154–187,
[separateNode](../../ref/wasm/Nested.lean) derives the active frame's
kind and first-item byte permissions at offsets 4 and 5. It covers
skipping the separator, clearing the flag, or writing a comma within
the returned piece. The two inductions also cover the switch's `0:`
store, the final newline, chunk tests and resumptions.

[Leg and Flow](../../ref/wasm/Flow.lean) connect each local bound to the
eventual return. A leg proves permissions for every length at least as
large as the buffered prefix it leaves. `flowBefore` obtains that lower
bound from the continuation and instantiates the permission proof at
the actual return length. A yield resets the buffered length to zero.
`weave` uses the existing `SafeTrace` to supply actual calls, termination
and bytes. Thus the local rules must cover reads and even overwritten
stores; neither a final memory comparison nor a reservation bound suffices.

**Control.** Moving both integer scratch endpoints from 11808 to 11809
preserves the exported rows for `42` and `1.5`. On `42`, byte 11808
changes from zero to ASCII `2`; on `1.5` it stays zero. Replay requires
rejection at the PC 81 step of `Decimal.toDigits`. Independently,
[denyShift and shiftSite](../../ref/wasm/RegionControl.lean) check that
the shifted trace fails the policy and its first forbidden step is a
successful in-page store by function 10 to `[11807,11809)`. The store
crosses the upper scratch boundary by one byte.

## Checked leaf: `$lit` (function 6)

[Replay](../../ref/wasm/prove.py) and [Lean statements](../../ref/wasm/Lit.lean), for
[the Wasm proof task](../../../../.tasks/task-flight-wasm-prove.md). From the repository root:

```sh
tools/ilk-remote --fetch proto/flight.ilk/ref/results/wasm-lit.json tosh -- bash -ec 'export PATH=$HOME/.elan/bin:$PATH; python3 proto/flight.ilk/ref/wasm/prove.py'
python3 proto/flight.ilk/ref/wasm/prove.py --status
```

`--status` compares inputs with [the receipt](../../ref/results/wasm-lit.json). It gives no proof credit.
Replay always reruns Lean. Its identity includes the entire gated module, the shared ILK library/model,
subset, toolchain pin and gate, plus the package definitions, leaf proof, driver and extraction code.

- The driver checks the no-import function index, signature and empty locals, requires an exact module
  round trip, and slices the **original bytes** between the locals and the end of the function, including
  `end`. Lean decodes the slice. `Lit.install` leaves the six preceding functions, all following functions,
  types and memory limit arbitrary. No behavior of another body is assumed to prove the leaf.
- `Lit.run` accounts for eight instructions with arbitrary i32 arguments and machine memory. If both
  ranges fit, the result is `dst + len` **modulo 2³²**. Bytes in the destination come from the old source
  even on overlap; other bytes, globals and page count are preserved. The log is exactly that range, or
  empty at length zero. Either range out of bounds traps before a write. `Lit.internal` resumes an arbitrary
  caller after eight steps in bounds, starting immediately **after** the call instruction enters the leaf.
- `Lit.emit` connects memory to the package's `byteAt`. `Lit.table` compares initialized bytes `[288,347)`
  with four `scalar` tag probes and four `numberText` examples from [the draft definitions](../../laws/_flight.ilk.lean).
  Neither proves that a caller selects the right slice or that earlier calls kept the table intact.
- The negative control reassembles the source with the return addition changed to subtraction, requiring
  exactly that one opcode to differ. Temporary Node probes expose the internal function without changing
  its body and check the initialized table. `$lit(100,200,3)` returns 103 versus 97; the mutated bytes
  must fail at `Lit.witness` itself, not merely fail to build.

**Trust and limits.** Beyond the [cross-checked model](../../../../ilk/lean/IlkLean/Wasm/README.md), the link
to the shipped file trusts the listing gate, module reader/span mapping, data-segment initialization and
generation of Lean inputs. The reader is not kernel-verified. No new axiom or ledger verdict. This helper
needs one activation and no growth or arena assumption. The encoder theorem needs `Flight.WellFormed`,
the module's stricter `nodeCount < 2^27` check (`start`, versus the law's `< 2^31`), non-wrapping Wasm32
space for arena, alignment, output and slack, successful required growth, enough engine call stack, and the
64-level traversal invariant. The host must provide the input, preserve module state, and collect each
piece before reuse. Scheduling and duplex transport lie outside the claim.

## Checked caller: one fixed-literal root

[Next.lean](../../ref/wasm/Next.lean) runs in the same replay. `Next.traverseRoot` starts at `next`
PC 117 (the pass-1 loop body) and stops **before** the chunk test at PC 389. PCs are zero-based
instruction indices. For arbitrary remaining fuel and prior store log, running through the segment
equals continuing at the new state with one exact destination range appended to the log.

| Arena tag | `Flight.scalar` bytes | Source | Return PC |
|---|---|---:|---:|
| 0 | `null` | 288 | 204 |
| 1 | `false` | 296 | 211 |
| 2 | `true` | 292 | 218 |
| 7 | `"$undefined"` | 301 | 225 |

The theorem assumes the loop labels and globals described by `root` and `env`: pass 1, one node,
depth zero, nodes at 65552, local index zero. Memory holds the checked table and an arena of at least
32 bytes at 65536 with one of those first tags. The proof loads the tag and field A, advances the
local index to one, reserves space, dispatches, copies, and skips closing containers. It establishes
the scalar bytes at `pos`, preservation of the arena and table, and the exact non-wrapping next
position. It assumes neither the field A value nor a particular chunk size. It does assume this entry
state; reaching it from `prepare` and `start` is a separate obligation.

For `B = pages * 65536`, require `2 ≤ pages ≤ 65536`, `cap ≤ B`,
`65536 + arena.length ≤ pos ≤ B` and `E = pos + 104 + 16 ≤ 2^32` in natural numbers.
The segment takes **82 steps** if `E ≤ cap`, **97** if `cap < E ≤ B`, and **110** if `B < E`.
In the last case the computed growth is exactly one page, within the Wasm32 maximum; the model
assumes the engine can supply it. The latter two paths refresh the cached limit. These are segment
bounds, not a global arena-size or host-allocation guarantee.

The driver also checks function signatures, locals, `next`'s export index and the memory limits.
Lean decodes the checked `$ensure` and `next` bodies. To avoid elaborator recursion on the latter,
Python proposes a flat instruction list; `Next.equal` checks every constructor, immediate and resolved
branch target against `decodeBody` in the kernel. `Next.binding` transports the execution result back
to the decoded body. The candidate generator need not be trusted for equality. The module-section
reader and byte-span mapping have the same trust boundary as for the leaf.

The caller control changes only byte 890: the null arm copies from 292 instead of 288. Both
instructions still request four bytes. Node's public `prepare` → `start` → `next` path on a null
arena returns `0:true\n` instead of `0:null\n`. Replay requires a type mismatch in `Next.enter`
on the mutated module, so a broken decoder or a failed build alone cannot satisfy the control.

## Checked streams: four canonical fixed roots

[Resume.stream](../../ref/wasm/Resume.lean) composes the exported calls on the checked module.
Use [the same replay](#checked-leaf-lit-function-6) and [receipt](../../ref/results/wasm-lit.json).
The domain is four **32-byte** arenas: the header, one null, false, true or undefined node with
zero padding and fields, and no heap. Lean checks `Flight.WellFormed` and the concatenation against
`Flight.encode` for each. The argument to `start` ranges over **every i32 bit pattern**, interpreted
unsigned; zero becomes one. These are canonical instances of the [caller domain](#checked-caller-one-fixed-literal-root).
The stream proof does not quantify over unused heap bytes, reused instances or other roots.

The entry state has two pages, eleven zero globals and the literal table at `[288,347)`. `prepare(32)`
grows to three pages and returns 65536. The host writes the arena there, calls `start`, then calls
`next` until zero. After each positive return it calls `out` and copies that many bytes from 65632
before the next call reuses the buffer. The proof requires exclusive state between calls, a successful
one-page grow and enough engine stack for `next` plus one helper. It models neither host scheduling
nor duplex transport.

Let `H` be the length of `0:` plus the literal (6, 7, 6 or 14 bytes respectively).

| Normalized chunk | Positive lengths | `next` write ranges, relative to `out` |
|---|---|---|
| `> H` | `H+1` | `[0,2)`, `[2,H)`, `[H,H+1)` |
| `≤ H` | `H`, then `1` | `[0,2)`, `[2,H)`; then `[0,1)` |

`Resume.trace` requires the exact post-states and store logs, lengths and byte contents of each
piece. Its measure is the remaining positive-call list length (initially one or two); the empty
case requires a zero return with no stores. Fuel bounds are 58 each for `prepare` and `start`,
184 for the first `next`, 33 for a resumed newline, 17 for the terminal call and 2 per `out`.
The stream proof uses the draft output definition, not a general streaming or cell verdict.

The Python boundary now checks the four export indices, memory export and global declarations.
`Resume.binding` checks `start`'s proposed normal form by the same kernel equality as `next`;
`prepare` and `out` use `decodeBody` directly. The model, subset and allowed axioms are unchanged.
The replay also compares 28 Node traces (zero, one, threshold neighbors, equality and two large
unsigned arguments for each tag). At byte 1269 a one-byte control saves field A instead of the
advanced cursor. For null at chunk 6, the first piece stays `0:null`, but the second becomes
`null\n` instead of `\n`. The driver requires rejection at `Resume.yieldPath`.

## Checked flat arrays from dispatch

[Flat.nonempty and Flat.empty](../../ref/wasm/Flat.lean) start inside `next` at pass-1 PC 188
(`Flat.opening`), after the root fetch and reservation. The root locals already contain tag 5,
the child count `n` and next index 1. `pos` points just past any prefix. These are conditional
execution proofs against `Resume.actual`, using the [same checked bodies and replay](#checked-leaf-lit-function-6).
They do not establish the header, pass-0 scan, `0:` prefix or root loads from a public invocation.

Sufficient unsigned bounds (`Flat.Domain`, `Room` and the two entry theorems):

- `N = 1 + n < 2^27` nodes, no heap in the modeled globals. The tags at `65552 + 16*i`
  for `1 ≤ i < N` match an arbitrary list of null, false, true and undefined keys.
  The literal table is present at `[288,347)`.
- `2 ≤ pages ≤ 65536`, `65552 + 16*N ≤ base ≤ pos`, `cap ≤ 65536*pages`.
  All positions, `base`, `cap` and the positive normalized chunk are i32 words.
  For nonempty arrays require `pos + 2 ≤ cap` and `pos + 1 + 14*n + 120 ≤ 2^32`;
  for `[]` require `pos + 2 + 120 ≤ cap`. The 14 bytes budget a comma, the longest
  literal and a bracket per child. The budget bounds addresses, not current memory.
  The loop needs `pos + 1` accessible at entry; each child checks its own reservation.
- As for the fixed roots, allow a helper frame and exclusive access. A host collecting bytes
  must copy each piece before restarting; `Walk` models immediate reinvocation, not host reads.

Nonempty dispatch writes `[` and pushes the count, tag and first-item flag at `[11264,11270)`
in 46 steps, **without** testing the chunk yet. Empty dispatch stores `[]` and reaches the test
in 32 steps. `Flat.traverse` inducts on the unread suffix. Each link checks the indexed loads,
separator, literal bytes, preserved buffer prefix, counter update and final `]` if due. The exact
store log accompanies the execution. `Flat.cost` is 94 (cache hit), 109 (refresh) or 122
(grow), plus 7 (first) or 11 (later), 19 for decrement and 2 (more) or 24 (last) for closing.
A chunk below threshold loops in 7 steps;
equality or above returns in 12 and restarts in 13 with the advanced index and reset buffer.
Both branches consume one child. At exhaustion `Flat.finish` checks the newline and positive
return in 20 steps and the following zero in 17, including after a last-child yield.

The [receipt](../../ref/results/wasm-lit.json) records a subtraction-to-addition mutant at
module byte 1206. Node at chunk 7 still returns `0:[null` first, then `,true\n` instead of
`,true]\n`. Lean must reject `Flat.subtractAt`. This is a traversal control, not the induction
domain. The [exported stream proof](#checked-flat-array-streams) below derives this entry
and collects the returned bytes.

## Checked flat array streams

[Flat.arrayStream](../../ref/wasm/Array.lean) proves that the positive pieces returned by
`next`, read at `out()` before each reuse, concatenate to the draft
[`Flight.encode`](../../laws/_flight.ilk.lean). The finite trace ends with a real zero return.
The theorem uses `Resume.actual` and the [same checked module and replay](#checked-leaf-lit-function-6).

**Domain.** `Flat.Canonical a ks` requires `Flight.WellFormed a`, the FLT1 header, no heap,
one array root with field A equal to `n = ks.length`, and exactly `n` following nodes tagged
null, false, true or undefined in the order given by `ks`. This is a predicate on input bytes,
not a proof of an arena builder. All orders and repetitions are allowed. The checked `start`
rejects a total node count at or above `2^27`, so **0 ≤ n ≤ 134,217,726** (`n+1 < 2^27`).
Every i32 `start` argument is covered, including zero (normalized to one).

**Capacity.** Start with two pages, zero globals and the checked table at `[288,347)`.
`prepare(32 + 16*n)` returns 65536. The alignment mask gives `base = 65632 + 16*n`;
`prepare` requests `ceil((base + 65536 + 16)/65536)` total pages. At 4,089 children the
request ends exactly at three pages; one more child requires four. `Flat.bounds` derives
`base + 65536 ≤ cap` initially and `base + 4 + 14*n + 120 ≤ 2^32` from the node bound.
The latter budgets even an unsplit row. It does **not** assume that output is preallocated.
Assume enough engine stack for the caller and helper and successful required grows, as in
the [Wasm model](../../../../ilk/lean/IlkLean/Wasm/README.md). The node maximum is symbolic,
not a measured allocation or a guarantee that an engine will supply the memory.

**Growth.** [Flat.ensurePlan](../../ref/wasm/Flat.lean) checks `$ensure` from its first
branch (PC 11) through return, for i32 `pos`, i64 `need`, a valid cached limit and
`E = pos + need + 16 ≤ 2^32` in natural arithmetic. With `B = pages * 65536`:

| Condition | Result | Steps |
|---|---|---:|
| `E ≤ cap` | keep pages and cache | 2 |
| `cap < E ≤ B` | refresh cache, no growth | 17 |
| `B < E` | grow by `ceil((E-B)/65536)` pages, refresh cache | 30 |

`Flat.extraNat` checks the subtraction, rounding, shift and i32 narrowing. `Flat.cachedNat`
proves the refreshed cache is `newPages * 65536 - 16` even at 65,536 pages, where the i32
shift wraps to zero before subtraction. The helper preserves memory and depth and logs no
stores. Each child requests 104 bytes. `Flat.Walk` carries the new layout through either
chunk branch; after a yield the cursor resumes with the same base and updated capacity.
For tags 4 and 8, `Flat.stringReserve` separately checks PC 137 through PC 154, including
the selection of `need = 6*len + 104`, under `pos + 6*len + 120 ≤ 2^32`. This proves
reservation only, not string reads, escaping or emission.

**Execution.** The host writes exactly the arena into prepared memory and preserves state
between calls. `prepare` and `start` each have 58 fuel. The first `next` enters the scan in
9 steps, skips each non-string node in 26, exits in 4, writes `0:` and enters pass 1 in 36,
then fetches and reserves the root in 52 to reach PC 188. `Flat.collectWalk` carries the
current buffer prefix across children, consuming it only on a return. `Flat.Trace` requires
each positive length, in-bounds read, `out` result (2 fuel), and the next invocation on the
returned state. `Flat.lawTail` independently reduces the draft text and model walks; the
array proof does not assume that chunk boundaries coincide with any particular law partition.

The [receipt](../../ref/results/wasm-lit.json) records 58 Node array probes checking length,
page count after each call, concatenation and exhaustion. They include 4,088/4,089/4,090
and 8,185/8,186 at `prepare` transitions, and 20,000 children with large chunks. For a
single piece of `undefined` literals, the last reservation at 6,772 children reaches
15 bytes below the four-page end (cache refresh); at 6,773 it exceeds the end by 14 bytes
(growth). Node observes page counts, not the cache itself. The four earlier controls require
specific Lean rejections. No model or trusted byte-extraction change. Reused instances,
nesting, string children and numbers remain outside this literal-only theorem.

## Checked mixed flat arrays

[Quote.mixedStream](../../ref/wasm/Mixed.lean) proves the exported stream for
nonempty flat arrays mixing strings, null, false, true and undefined in any
order. A fresh `prepare`, upload at 65536 and `start` lead to a finite
[Flat.Trace](../../ref/wasm/Array.lean) of `next` calls, with an in-bounds read
at `out` after every positive return and a final zero. The concatenation is
the [draft `Flight.encode`](../../laws/_flight.ilk.lean) for **every i32 chunk**,
including zero (normalized to one). This does not prescribe the piece sizes.

**Why the IDs match.** `prior a i` counts tag-4 nodes before index `i` for
which `Flight.isTextRow` is true. It is at most `i`. Both walks reach node
`i` with global 6 equal to this count. `idPair` identifies the ID in the
text header and the quoted reference as `prior a (i+1)`. A shared heap
slice counts once per text node. Inline strings (including escaped leading
dollars and lone surrogates) and fixed literals leave the count alone.
`rowsLaw` and `valuesLaw` reduce the two draft walks independently.

- `scanAllIds` inducts over remaining nodes from PC 9, using the checked
  tag, length and offset loads, classifier, row emission and PC 80 chunk
  test. `scanResume` retains the count both on fall-through and through a
  host read and restart. [Quote.switchModel](../../ref/wasm/Root.lean)
  takes the final count, writes `0:` and resets the count and local index.
- `beginModel` fetches and opens the array even when the last scan yield
  left a nonzero saved index. `modelAllIds` inducts over remaining children,
  carrying the first-item flag, array counter, ID and buffered bytes.
  `stringChild` checks the separator and either quote or reference path;
  `fixedChild` uses the [literal path](../../ref/wasm/Flat.lean) at the
  current ID. Each path decrements the array counter and closes `]` on the
  last child. A yield at PC 389 resumes at PC 117 with the advanced index
  and ID, even if only the newline remains. Both chunk branches consume
  one node; the pass changes only once.

**Sufficient domain.** `Mixed a n` requires `Flight.WellFormed`, the FLT1
magic and exact declared size, a tag-5 root with field A equal to `n`, and
exactly `n` scalar children as above, with bounded valid WTF-8 slices.
Offsets may be nonzero or repeated. Require `n ≥ 1`, `n+1 < 2^27`, the
checked tables at `[256,512)`, successful required growth in `prepare` and
`next`, and enough engine stack. Let `M` bound each string's **byte** length, `E` be the byte
length of `Flight.encode a`, and `B = floor((65536+a.length+79)/16)*16`.

```text
B + 65552 ≤ 2^32
B + E + 6*M + 14*n + 122 ≤ 2^32
```

These are Wasm32 address bounds, not preallocation requirements. Budgeting
the entire output covers a stream with no intermediate yield, even when
many rows use one slice. The extra terms cover the sixfold string
reservation, the fixed-child bound and prefix slack. A smaller chunk may
make a larger input work, but this theorem does not rely on early yields.
The separate literal-array proof covers `[]`. Nested containers, keys and
numbers remain outside the mixed theorem.

**Capacity across calls.** [Flat.resizeBounds](../../ref/wasm/Flat.lean)
and the checked `ensurePlan` distinguish three cases for a reservation end
`G`: a cache hit, a cache miss within physical memory (refresh only), and
growth to `ceil(G/65536)` pages. On a miss the cache becomes physical
capacity minus 16. The end may equal `2^32`; it is computed in i64.
The two inductions use the resulting layout for both continuation and
restart. Growth preserves the arena, tables, buffered prefix, stack and
ID. A yield restarts at `B` with the new capacity, not the prepared one.

| Reservation site | `G` from the current cursor `p` |
| --- | --- |
| Scan text row, byte length `L` | `p + L + 48` |
| Pass switch, `0:` | `p + 18` |
| Array opening or fixed child | `p + 120` |
| String child, including a reference | `p + 6*L + 120` |

The string reservation precedes the optional comma. After it,
[Quote.quoteWtf](../../ref/wasm/Loop.lean) needs only `6*L + 119` bytes
from the new cursor and leaves at least 65 bytes for closing brackets and newline.
Physical headroom is proved separately from the remaining Wasm32 budget.

**Growth boundary control.** At byte 468 the [driver](../../ref/wasm/prove.py)
changes the page-rounding bias from 65535 to 65534. Node starts with three
pages and targets `G = 196608 + d`, for `d` in `0, 1, 2`, at the third
text row or the third reference. Equality refreshes the cache without
growing. At one byte over, the original reaches four pages while the
mutant stays at three; at two bytes over both reach four. The reserved
slack hides the error from output and piece-length comparisons. The
[receipt](../../ref/results/wasm-lit.json) records `[length, pages]` after
each `next`, including zero. The scan case also grows to five pages in
the model after a yield. Lean rejects the changed constant at
[Next.rounding](../../ref/wasm/Next.lean), the PC 26 step used by
`Flat.growMany`. Isolating this step avoids counting a recursion limit
while reducing the later shift as a rejection.

**Changed-ID control.** The [driver](../../ref/wasm/prove.py) alters only
the pass-one `$hex` argument for ID 3. Three 1024-byte text nodes share one
slice, interleaved with all four fixed literals and inline `$ok`. All three
rows, the first two references and the piece lengths still match; the last
reference changes from `$3` to `$4`. Lean rejects the call at `Quote.refPrefix`.
The [receipt](../../ref/results/wasm-lit.json) records the original and
changed model bytes and lengths at chunks 0, 6, 1031, 2062, 3094 and
`0xffffffff`, including yields in each pass and an uncut stream.

## Checked nested arrays

### Mixed arrays and objects

[Quote.nestedStream](../../ref/wasm/Nested.lean) covers a fresh `prepare`,
arena upload, `start` and the exported stream through zero, for every i32
chunk. The concatenated pieces equal [draft `Flight.encode`](../../laws/_flight.ilk.lean).
`Nodes` admits arrays and objects (including `[]` and `{}`), keys,
strings, the four fixed literals and [all binary64 numbers](../../ref/wasm/NumberNode.lean).
Tag 3 has no predicate on field B. `Flight.WellFormed` requires a
single root, keys in member positions, distinct keys within each object
and JavaScript index-key ordering. The encoder does not sort or validate
the input. Key and string slices must be in the heap and valid WTF-8;
shared slices are allowed. Container counts fit unsigned i32.
Require `Flight.WellFormed`, initialized tables, successful required grows,
sufficient engine stack and the same host read discipline as above.

With **total** node count `N`, aligned output base `B`, encoded length `E`
and `M` bounding the byte length of **both keys and string values**,
sufficient bounds are:

```text
1 ≤ N < 2^27
B + 65552 ≤ 2^32
B + E + 6*M + 120 ≤ 2^32
```

`walkAll` charges the exact segment from `modelGo` at each step, so it
does not need the earlier per-child allowance. The bound still budgets an
uncut stream. The [same reservation sites](#checked-mixed-flat-arrays)
apply, with every container reserving `p + 120` and each key of length
`L` reserving `p + 6*L + 120` before punctuation. After the optional
comma and value, 65 bytes of physical room cover up to 64 closers and
the newline.

**Stack and cursor.** At PC 117 the local index `i` plus the number of
unread nodes equals `N`. Both passes use `prior a i` as the text ID.
`Buffer` relates the current output prefix, tables and uploaded arena to
the actual memory. Global 7 equals the length of the top-first draft stack.
For each live depth `d` starting at 1, `Live` reads the positive remaining
count at `11256 + 8*d`, kind 5 (array) or 6 (object) at offset 4 and the
first-item flag at offset 5. Popped slots are unconstrained. `shapeStep`
carries the law's `shapeGo` stack, including key histories and the
expect-key bit. Its remaining counts agree with the model stack; this
derives the push limit and final empty stack. An empty container at
depth 64 is legal: it needs no new frame.

- `enterNode` fetches and increments the index once and reserves capacity.
  Array items and object keys clear the parent's first flag or emit a
  comma. Object values skip both operations. A nonempty container writes
  `[` or `{` and pushes a frame, bypassing the chunk test.
- `emitKey` follows tag 8 through the offset load, `quote` call with
  zero extra dollars, colon and branch back to PC 117. It implements
  `Flight.quote` even for a leading `$` or a long key. Only tag 4 values
  can acquire an extra `$` or a text ID. A key neither completes a
  member nor tests the chunk boundary.
- `[]`, `{}` and scalar values reach PC 348. At PC 350 `unwindAll` implements
  `Flight.complete`: decrement, stop if children remain, otherwise write
  `]` or `}` according to the stored kind, pop and repeat. The cursor
  and ID stay fixed throughout. The chunk test at PC 389 therefore
  cannot split a chain of closes.
- `resumeWalk` uses the post-growth layout and live stack on both edges.
  A yield saves the advanced index and restarts at the output base.
  Each recursive step consumes one node, including after a yield.
  At exhaustion `shapeGo` forces the stack empty before the newline.

**Pop control.** The [driver](../../ref/wasm/prove.py) changes byte 1250
so the depth decrement subtracts zero. For `[[text,[[]]],text]` with
both strings sharing 1024 bytes, the empty leaf must close two parents
before the root's second child. At chunk 1 the original lengths are
`1031,1031,8,6,6,1,0`; the mutant gives `1031,1031,8,5,5,1,0`.
Both text rows and IDs agree but the mutant loses two `]` bytes.
The [receipt](../../ref/results/wasm-lit.json) also records chunk 10
and `0xffffffff`. Lean must reject the PC 383 constant in
[Flat.popAt](../../ref/wasm/Flat.lean).

**Key control.** Byte 970 changes the PC 241 dollar flag from 0 to 1.
The [driver](../../ref/wasm/prove.py) reuses a short slice containing
`$`, a quote and a newline, and a 1024-byte text slice, as both keys and
values. The mutant prefixes all four keys, including an empty key, with
`$`. The escaped short value, both text rows and references `$1` and `$2`
agree. The [receipt](../../ref/results/wasm-lit.json) records piece lengths
at chunks 0, 9, 1031 and `0xffffffff` and abbreviates the long key after
full byte comparison. Lean must reject the constant at `Quote.keyFlag`.

**Number nodes.** `numberCall` follows tag 3 from PC 188 through the
eight-byte field B load at PC 230 and call 13. `numericValue` uses
[the formatter proof](#checked-number-paths) to return to PC 348 with
the draft scalar bytes and unchanged text ID. `Pairs` requires the packed
digit table at bytes 0–199 and the [powers](../../ref/wasm/Tables.lean)
at `[1024,10896)` when the arena contains a number. `scratchBuffer`
preserves both tables, the live frames below 11776, the arena and the
buffered prefix across writes to `[11776,11808)` and the new output.
The existing 119 bytes after the optional comma cover a number of at
most 25 bytes and the 65 bytes needed for closers and newline.

The [receipt](../../ref/results/wasm-lit.json) includes a Node comparison
with `-9007199254740991` under 64 live frames, a second array of boundary
and special values, and two references to a shared 98,000-byte slice.
All 196,289 bytes matched at chunks 0, 1, 17, 98009 and `0xffffffff`.

## Checked number paths

[Number.lean](../../ref/wasm/Number.lean) and
[Digits.lean](../../ref/wasm/Digits.lean) check internal `$num` (13)
and `$utoa` (10). `Decimal.binding` identifies both instruction lists with
the Lean decoder's results. The [driver](../../ref/wasm/prove.py) extracts `$lit`, `$utoa`,
`$umulh`, `$rop` and `$num` and the active literal, pair and power tables
from the checked module. The formatter and traversal share a module
binding. The exported `number` test wrapper is exercised separately in Node.

- **Special values.** `nanRun` covers both signs and every nonzero
  payload, without executing a floating-point operation. `nanText` uses
  the six bytes at 313 to establish [draft `numberText`](../../laws/_flight.ilk.lean).
  `minusInfinity`, `plusInfinity` and `minusZero` return the exact
  `Lit.finish` state and log for `(330,12)`, `(319,11)` and `(342,5)`.
  `plusZero` writes one ASCII `0` directly. These invocation results
  require readable sources and writable destinations, with i32 pointer
  arithmetic; a host interpreting the result as an end address must also
  exclude wraparound.
- **Exact integers.** `Exact b x` means biased exponent `1023..1075`
  and mantissa `x * 2^(1075 - biased exponent)`. This covers either
  sign and nonzero magnitudes below `2^53`. `exactEntry` starts with
  `$num`'s frame above the continuation, no saved operands and room for
  one byte. It follows the sign store, reinterpretation, float comparison,
  truncation, equality, unsigned conversion and call at PC 82. After
  31 steps (39 negative), `$utoa` has arguments `x,11808`; only the
  optional minus has been written.
- **Independent law.** `integerRound` shows that at nonnegative decimal
  powers only the exact integer can round to this input. `search` follows
  the draft's candidate search until an exact match, at latest at power
  zero. `stripped` preserves the value when removing zeros; `rendered`
  restores them in ordinary notation. Thus `integerLaw` gives signed
  `Flight.dec x` directly from `Flight.numberText`. `div100` checks the
  reciprocal arithmetic for every unsigned i32.
- **Backward digit writes.** `Decimal.digits` covers `0 ≤ v < 10^17`.
  At `v ≥ 100000000` the first loop stores exactly four low pairs;
  with `j` left the value still to write is `hi * 100^j + x`, including
  when `x` is zero. The second loop divides the remaining unsigned i32
  by 100 until one or two digits remain. Both loops use the checked
  multiply-shift, doubled remainder, pair-table load and 16-bit store.
  `Ready` requires the 100 packed pairs at bytes 0–199, at least one
  page, a caller and enough scratch before the supplied end. `Patch`
  tracks every store, unchanged memory outside the digit span and the
  bytes themselves. At end 11808, at most 17 digits occupy `[11791,11808)`.
- **Copy and return.** `Decimal.exactPrint` follows the returned pointer
  through local 19, `11808 - start`, `$lit` and the return at PC 90.
  For a caller with no saved operands, destination at least 11808 and
  18 writable bytes with a nonwrapping end, the result is the end pointer
  of the exact draft `numberText` span. The only writes are within that
  span and scratch `[11776,11808)`. `Steps` carries the execution cost
  through arbitrary remaining fuel and prior store history.
- **Schubfach.** `fallback` follows a failed gate to PC 92. `unpack`
  reaches PC 115 with `Flight.mantOf` and `Flight.exp2Of`, including
  subnormals. [Scaling and candidate bounds](#schubfach-arithmetic)
  reach PC 217; [shortest selection](#shortest-selection) reaches
  PC 322. [Layout and return](#layout-and-return) complete the path.
  Separate full kernel executions compare the
  returned pointer, bytes and store confinement to scratch/output at
  destination 65536 in two pages. They cover the specials, `1`, `-10`,
  `99999999`, `100000000`, `2^53-1`, `0.1`, `2^53`, the smallest positive
  subnormal and the largest finite positive value.

**Control.** Changing byte 2804 from `i32.and` to `i32.or` admits fractions
to the integer path. Node's `number` export turns `1.5`, `-1.5` and `0.1`
into `1`, `-1` and `0`. The [receipt](../../ref/results/wasm-lit.json)
requires a type mismatch at `Decimal.testGate` on the mutated bytes.

**Split control.** At byte 2243 the driver increases the `$utoa` divisor
from 100000000 to 100000001 while leaving the split threshold alone.
The changed module prints `000000000` and `-000000000` at the two
signed boundaries. `99999999` and `100000001` still print correctly.
Lean rejects the constant feeding PC 6 at `Decimal.divisor`.

### Schubfach arithmetic

[Product.lean](../../ref/wasm/Product.lean) follows the decoded functions
11 and 12. `mulRun` returns in 52 steps with no writes, preserving either
an empty operand stack or one saved i64 underneath the result. `mulExact`
proves the four 32-bit partial products and carry give `floor(a*b/2^64)`
for every unsigned i64 pair. `ropRun` includes both calls and returns in
130 steps with no writes. For limbs `a,b < 2^63` and even unsigned i64
`c`, let `P = (2^63*a+b)*c`. `ropExact` gives `floor(P/2^127)` with its
low bit set if bits 64–126 of `P` are nonzero. The low 64 bits do **not**
participate in the sticky test. Even `c` matters because the high-limb
product is shifted before adding the low-limb contribution.

[Scale.lean](../../ref/wasm/Scale.lean) checks the signed Wasm multiplies,
shifts and table loads for both branches at every `-1074 ≤ e ≤ 971` by
kernel reduction. Write `N/D = 2^e / 10^k` using the draft integer powers.
The ordinary branch gives `1 ≤ N/D < 10`; the asymmetric branch gives
`1 ≤ 3*N/(4*D) < 10`. In both cases `-324 ≤ k ≤ 292`, `1 ≤ h ≤ 5`.
Two little-endian loads at `1024 + 16*(k+324)` and eight bytes later
give 63-bit limbs of `G = 2^63*a+b` with `2^125 ≤ G < 2^126` and

```text
N*2^127 < G*2^h*D ≤ N*2^127 + 2^h*D.
```

[Bounds.lean](../../ref/wasm/Bounds.lean) connects those expressions to
`$num` PCs 115–216. `throughProducts` assumes at least one page and
`Powers` (both loaded words match the checked table for every legal `k`).
It returns the exact state at PC 217, including all three `$rop` results
and the lower candidate, with no writes. The asymmetric case is precisely
`m = 2^52` and `e > -1074`. For the centre and endpoints `u`, `u*2^h`
is even and below `2^61`. The upward product error is therefore smaller
than one unit at bit 64.

That error bound alone does not rule out a near miss. For ordinary
endpoints `u` is even and `u/2 < 2^54`. `separated` uses Euclidean
division to bound how closely multiples of `N` can approach the even
grid: a near hit for `n,d` gives one for `d,n%d` with a smaller
coefficient bound. `certificates` checks the descent for each exponent;
the asymmetric branch instead checks the three fixed `u` values directly.
Thus `u*N*2^127` is either exactly `2*t*D*2^127` or differs by at least
`2^64*D`. `grid` proves that even exact ties survive the truncated sticky
test.

For `0 < m < 2^53` and the exponent range above,
[Grid.lean](../../ref/wasm/Grid.lean) proves `floorLaw` equals the
`shortestAux` floor at power `k`, `centreLaw` preserves even-grid
comparisons including the midpoint, and `intervalLaw` equates the
projected endpoint tests with [Flight.roundsTo](../../laws/_flight.ilk.lean)
for every candidate at `k`.

**Arithmetic control.** Byte 2619 changes `$rop` PC 24 from OR to XOR.
`1` and `0.1` still print correctly, but `0.013` becomes
`0.012999999999999999` and the smallest positive subnormal becomes
`4e-324` instead of `5e-324`. The [receipt](../../ref/results/wasm-lit.json)
requires rejection at `Decimal.roundBit` on the changed instruction.

### Shortest selection

[Select.lean](../../ref/wasm/Select.lean) follows `$num` from PC 217 to
PC 322 without writes. Local 5 holds decimal power `k`, local 15 the
selected coefficient. For floor `s ≥ 10`, the call to `$umulh` at PC 224,
shift and multiply produce `10 * floor(s/10)`. The two multiples of ten
are tested first. If neither wins, the unit tests compare `s` and `s+1`.
The signed midpoint difference lies between −2 and 1 because
`s = floor(vb/4)`. At zero the low bit of `s` decides which is even.

[WindowLaw.lean](../../ref/wasm/WindowLaw.lean) proves at least one
unit candidate is admissible and any two admissible coefficients differ
by less than ten. In particular, the two multiples cannot both win.
This includes the asymmetric interval and the ordinary width-one case,
where the centre is integral.

[Decision.lean](../../ref/wasm/Decision.lean) unfolds one step of the
[independent search](../../laws/_flight.ilk.lean) and relates midpoint
comparison to `Flight.dist`. `firstIndex` puts `intDigits - 1` between
`k` and `k+16`, strictly above `k` exactly when `s ≥ 10`. A candidate
at power `p+1` rounds identically to ten times that coefficient at `p`.
Any earlier success in the 17-step search must therefore reduce to
the unique admissible multiple of ten at `k`. `firstSuccess` carries
that result through the draft's trailing-zero normalization. If there
is no earlier success, the unit choice at `k` wins.

[Shortest.lean](../../ref/wasm/Shortest.lean) proves `shortestLaw` for
every `0 < m < 2^53`, `−1074 ≤ e ≤ 971`, including subnormals. With
`y` the selected coefficient and `sp = Flight.stripZeros 20 y k`:

```text
0 < y < 10^17
Flight.shortest m e = (sp.1, sp.2 + Flight.ndigits sp.1)
```

`throughSelection` connects this result to PC 115; `fallbackSelection`
starts at PC 67 after sign handling for finite nonzero bits with a failed
integer gate. Both require at least one page and initialized powers.
The equality uses the **draft** normalization: `1.5` has coefficient
`15000000000000000` at power `−16`, while the law returns `(15,1)`.
The next stage proves the corresponding operations on scratch bytes.

**Tie control.** Byte 3249 changes the PC 309 parity mask from 1 to 0.
For magnitude `2^50 + 0.75` the mutant prints `1125899906842624.7`
instead of `1125899906842624.8` for both signs. `2^50 + 0.25` still
rounds to the lower even candidate and `2^50 + 0.5` is exact. The
[receipt](../../ref/results/wasm-lit.json) requires rejection at
`Decimal.tieMask`.

### Layout and return

[Trim.lean](../../ref/wasm/Trim.lean) composes the call at PC 324 with
the checked `$utoa` proof. Each iteration at PC 332 loads the actual
last digit. ASCII `0` shortens the retained prefix by one and increments
the power; the positive coefficient has at most 17 digits, so the
draft's `stripZeros 20` suffices. At PC 356, the retained length `L`
is in `1..17`, the adjusted power `k` in `−324..311`, and `n = k+L`
in `−323..328`. These are sufficient bounds, not claimed extrema.

The dispatch uses signed comparisons. In order, the paths are:

| PC | Condition after earlier tests fail | Output |
|---|---|---|
| 364 | `L ≤ n ≤ 21` | digits followed by `k` zeros |
| 386 | `0 < n ≤ 21` | decimal point after digit `n` |
| 414 | `−6 < n ≤ 0` | `0.`, then `−n` zeros, then digits |
| 435 | otherwise | first digit, optional point and tail, `e`, sign and digits of `abs(n−1)` |

[Fixed.lean](../../ref/wasm/Fixed.lean) covers the copies, stores and
fills. [Scientific.lean](../../ref/wasm/Scientific.lean) copies the
significand before reusing scratch for the exponent (at most three
digits), then returns through the end of function 13. The late PC
lemmas index a suffix of the same checked body to bound kernel reduction
depth. [Pieces.lean](../../ref/wasm/Pieces.lean) joins adjacent spans
and their store logs across both uses of scratch.

[Layout.lean](../../ref/wasm/Layout.lean) proves the unsigned bytes
equal [draft `Flight.toStringPos`](../../laws/_flight.ilk.lean) and
have length at most 24. `gateCases` proves every finite nonzero input
either misses the gate or satisfies `Exact`. With the sign and special
paths, [Quote.formatNumber](../../ref/wasm/NumberNode.lean) proves
`Flight.numberText` for every 64-bit word. It requires a caller, the
literal, pair and power tables, `p ≥ 65536`, `p+25 ≤ pages*65536` and
`p+25 < 2^32`. It returns the end pointer `q` with `q−p ≤ 25`. Every
store lies in `[11776,11808)` or `[p,q)`; all other memory is unchanged.

**Layout control.** Byte 3421 changes the PC 407 constant from −6 to −5.
The mutant prints `1e-6` and `-1e-6` in place of `0.000001` and
`-0.000001`. The controls `1e-7`, `1e-5`, `1e20` and `1e21` agree.
The [driver](../../ref/wasm/prove.py) requires both these Node traces
and rejection at `Decimal.layoutLimit`.

## Checked exported string roots

[Quote.stringStream](../../ref/wasm/Root.lean) proves the exported sequence on a
fresh instance: `prepare` (58 fuel), host upload at 65536, `start` (58 fuel),
then `next` and `out` through the first zero. For every unsigned i32 chunk
argument (zero normalizes to one), the positive pieces read before buffer
reuse concatenate to the [draft `Flight.encode`](../../laws/_flight.ilk.lean).
The [trace](../../ref/wasm/Array.lean) requires an in-bounds read and the actual
returned state at each link. It does not assert fixed-size pieces.

**Domain.** `Flight.WellFormed a`, one node, root tag 4, and
`B + R + 6*L + 122 ≤ 2^32`, where `B = floor((65536 + a.length + 79)/16)*16`,
`R = (Flight.textRows a).length` and `L = Flight.fieldA a 0`. This sufficient
bound allows the whole text row to stay buffered before the two-byte `0:`
prefix and the `6*L+120` model reservation. It applies even to a reference
because `next` reserves before classification. The checked tables must occupy
`[256,512)` initially. As for arrays, execution assumes successful required
growth and enough engine stack.

**Upload and loads.** `Quote.rootFacts` derives the header, heap bound, slice
bound and WTF-8 validity from the domain. `Quote.slice` works at any in-range
node in a `Flat.Domain` layout with matching count and arena length, the arena
uploaded before the output base, and `fieldB + fieldA ≤ heapBytes`. The upper
four bytes of the 64-bit offset must be zero, so the checked i32 load gives
the exact offset. The tag, length, address and bytes agree with the law,
including nonzero offsets, unused heap bytes and empty slices. `Quote.scanLoad`
and `Flat.fetch` connect these facts to the instructions in both passes.

**IDs and progress.** A text root emits row 1. `Quote.scanResume` preserves
global 6 at any scan index, whether the scan continues or saves its cursor,
returns a piece, and restarts at PC 9. `Quote.switchModel` checks the reset to zero
before the second traversal; the reference increments back to 1. An inline
root skips the text row and keeps ID zero. The model cut preserves the ID and
cursor through the newline. Each yield consumes a stage: scan, model value,
then newline, with no return to an earlier stage. `Flat.Trace` decreases its
remaining positive-piece count at every resumption. See also the
[multi-node ID proof](#checked-mixed-flat-arrays).

**Rejection control.** Changing byte 705 from 0 to 1 fails the reset step in
`Quote.switchRoute` (the segment underlying `switchModel`). On a 1024-byte slice at heap offset 6, Node still emits
row 1 but refers to `$2` instead of `$1`. The [receipt](../../ref/results/wasm-lit.json)
checks chunks 0, 1031, 1032 and `0xffffffff`, covering both cuts, only the
scan cut, only the model cut and neither. Piece lengths alone would miss it.

## Checked string segments and examples

[Quote.lean](../../ref/wasm/Quote.lean) uses function 7 (`$hex`, 56 bytes at offset
1331), function 8 (`$textrow`) and function 9
(`$quote`, 500 bytes at offset 1723). The [driver](../../ref/wasm/prove.py) checks signatures
and locals, extracts active data at `[256,512)` in segment order and records the body hashes.
Lean checks all three complete decoded bodies against generated instruction lists. The
standalone examples invoke the decoded bodies directly.

**Text classification.** [Quote.classify](../../ref/wasm/Classify.lean) proves the
return from function 8 (318 bytes at offset 1396) equals the i32 Boolean for
[`Flight.isTextRow`](../../laws/_flight.ilk.lean). It supplies finite fuel, an empty
store log and the original memory, globals and pages. The call starts at operand
height zero with a nonempty caller continuation. The input must satisfy `Flight.wtf8Ok`,
match `len` and memory at `src`, and satisfy `len < 2^31` and
`src + len ≤ pages*65536 ≤ 2^32` in natural arithmetic. No output reservation or
table contents are needed. This sufficient length bound keeps the `i+16` test and
unit accumulation representable. It does not assert failure above the bound.

[Text.lean](../../ref/wasm/Text.lean) proves `units ≤ len ≤ 3*units` by re-encoding
the decoded code points. Below 1024 bytes the result is false. At 3072 bytes or
more the unit threshold is guaranteed, but surrogate detection still runs. In the
middle, a block contributes 16 minus the popcount of signed lanes below −64
(`80..BF`) plus the popcount of unsigned lanes at least `F0`. This byte sum equals
`Flight.units` over the complete input; individual blocks need not be valid strings.
The scalar tail counts the same way. A block with any `ED` gets an inner scan:
`ED 80..9F` passes and `ED A0..BF` returns false immediately. The next byte is
checked against the whole slice even in lane 15. `Safe` supplies the lookahead.
`Quote.textLaw` identifies the absence of those surrogate triples with
`Flight.wellFormed`, including when an earlier block ended mid-character.

**Hexadecimal fields.** [Quote.formatHex](../../ref/wasm/Hex.lean) proves the
internal call through return for `1 ≤ x ≤ 0xffffffff` (unsigned). The checked
`(35 - clz(x)) >> 2` equals the length of `Flight.hex x`, from one to eight
digits. The loop stores low nibbles first at decreasing addresses; induction
against `Flight.hexAux` gives the forward lowercase bytes and non-wrapping end
pointer. The caller is nonempty at operand height zero, the tables match
`[256,512)`, `512 ≤ pos` and `pos+8 < pages*65536 ≤ 2^32`. Zero is excluded:
the width calculation would reserve no digits although the loop stores one.
Text lengths are positive by classification; IDs are incremented before formatting.

**Text emission.** [Emit.lean](../../ref/wasm/Emit.lean) proves the following
segments of `next` on the checked module. Each supplies finite fuel, the returned
cursor, exact bytes, a log with every store inside the emitted interval, and
unchanged memory outside that interval. Both passes require a valid WTF-8 tag-4
slice classified as text, the checked tables, `pos ≥ 512`, at most 65536 pages
and `id+1 < 2^32` in natural arithmetic. Reservations require a cached limit no
higher than current memory and successful growth when needed.

- `Quote.emitRow` starts at pass-zero PC 36 with source and byte length in locals.
  For an in-range node, those bytes must match `strOf`, `len` must equal both
  `fieldA` and the slice length, `len < 2^31`, and the source must be readable
  and end at or before `pos`. The call requests `len+32` bytes; `$ensure` adds
  16, so `pos+len+48 ≤ 2^32` is required. The proof covers cache hit, refresh
  and growth, increments global 6, formats the ID, stores `:T`, formats the
  byte length, then uses the [comma and payload proof](../../ref/wasm/Row.lean).
  At PC 80 the bytes are exactly the next `Flight.textRowsGo` fragment, with
  at least 16 bytes of headroom remaining. No pre-existing header is assumed.
- `Quote.emitReference` starts at pass-one PC 253 **after** separator handling,
  with arbitrary stack-depth global. The offset field must be readable, the
  computed i32 source must hold the matching readable slice, `len < 2^31`
  and `pos+11 < pages*65536`. It reclassifies the string, increments global 6
  and writes `"$` followed by the lowercase ID and closing quote. It reaches
  PC 348 with the bytes and updated ID of `Flight.scalar`. At depth zero,
  `Quote.reserveReference` starts at PC 137, including the larger string
  reservation `pos+6*len+120 ≤ 2^32`, with the source ending by `pos`.
  This bound implies both the classifier length and reference output bounds.

The incoming ID is a parameter in each segment. The [string-root](#checked-exported-string-roots)
and [mixed-array](#checked-mixed-flat-arrays) proofs supply it across both passes,
including reset and resumptions.

**Symbolic segments.** `Quote.enterQuote` starts in `next` at PC 137, tag 4, depth zero,
with a valid cached limit, at most 65,536 pages and `pos + 6*len + 120 ≤ 2^32`.
For valid WTF-8 with `Flight.isTextRow = false`, it composes `Flat.stringReserve`,
the offset load, the full `$textrow` decision and the leading-dollar test through `call 9`.
The offset field must be readable. PC 290 reads one byte even at length zero. For
`src ≤ pos`, the **post-reservation** bound implies `src+1 ≤ pages*65536` even if the
empty slice starts at the old memory end. `Quote.emptyDollar` proves the length guard
suppresses the extra dollar for every loaded word, without a zero-padding assumption.

With an arbitrary continuation, `Quote.beginLoop` checks the opening two-byte store
(`"` and `$`) and cursor arithmetic in 15 steps. `Quote.cutover` proves the next six
steps select PC 69 for fewer than 16 bytes, PC 21 otherwise, for ordered cursors with
distance below `2^31` (signed comparison). `Quote.speculative` checks six more steps
to PC 27 given readable and writable 16-byte ranges: the entire vector is copied before
any escape test.

**Symbolic SIMD and loop.** [Scan.lean](../../ref/wasm/Scan.lean) proves for every `v128`
that bit `i` is set exactly for an unsigned lane below 32, quote, backslash or `0xED`.
`Quote.scanPath` checks PCs 27–68: a zero mask advances 16 and returns to PC 15
(30 steps); otherwise `ctz` skips precisely the clear prefix and reaches PC 69
(32 steps). [Window.lean](../../ref/wasm/Window.lean) relates each loaded lane to the
source memory, proves the speculative 16-byte write and preserves the unconsumed input.
This part applies to arbitrary bytes. A flagged `0xED` needs scalar inspection, not
necessarily escaping.

[Quote.quoteWtf](../../ref/wasm/Loop.lean) proves an internal call from function 9
entry to its caller with the exact bytes of `Flight.quote` (optionally prepending one
dollar to the input) and the non-wrapping end pointer. Its domain is:

- Any `Flight.wtf8Ok` byte list of length `len`, present at `src`, with `src + len ≤ dst`,
  `512 ≤ dst` and the checked tables at `[256,512)`. There is no 1024-byte cutoff
  inside `$quote`. The caller supplies a Boolean dollar flag and a nonempty continuation
  at operand height zero.
- `dst + 6*len + 119 ≤ pages*65536`, `pages ≤ 65536`, in natural arithmetic. This
  reservation implies `len < 2^31`; the loop maintains `src + remaining = stop`,
  `stop ≤ dst`, `remaining < 2^31` and room for `6*remaining + 2` at the moving cursor.
  The signed cutover therefore agrees with natural subtraction on every iteration.

[Wtf.lean](../../ref/wasm/Wtf.lean) connects byte progress to the [package laws](../../laws/_flight.ilk.lean).
`wtf8Ok` requires code points through U+10FFFF, exact re-encoding and no split
high/low pair. `Quote.lawBytes` uses the first two conditions to prove that the byte
renderer agrees with `concatMap escapeCp (cps a)`. Only the original list needs
`wtf8Ok`: `Safe` requires two `80..BF` continuations after each `ED` and survives
dropping **any** byte count. Thus a clear SIMD prefix can end inside a character
without decoding a continuation as a new code point. Even at lane 15 an `ED` stops
the prefix before the lead byte; the scalar path reads the intact triple.

[Scalar.lean](../../ref/wasm/Scalar.lean) checks the table lookup, one-byte copy,
two-byte escape and six-byte `\u00xx` paths. The eager lookup at `384 + byte` can
read through address 639; a nonempty memory has at least one 65536-byte page, and
the non-ASCII result is discarded. [ED.lean](../../ref/wasm/ED.lean) checks the
three-byte copy for `ED 80..9F xx` and six-byte `\udxxx` for `ED A0..BF xx`.
Kernel reduction checks the hex digits for all 2048 surrogate values. The first
digit overwrites byte four of the initial four-byte store.

`Quote.loopRun` inducts on twice the
remaining byte count plus one at PC 15 (zero extra at PC 69). A first-lane escape
reduces the rank even when `ctz` skips nothing. Every input byte contributes at least
one output byte, so even a speculative store that gets overwritten lies inside the final
output interval. The theorem supplies finite fuel and a store log, bounds **every**
store by that interval and preserves every byte outside it. It does not give a closed
form for total fuel or a unique log formula.

`Quote.inlineWtf` composes the checked reservation, leading-dollar decision and
return to `next` PC 295 against `Flight.scalar` for depth-zero tag 4 and any non-text
string fitting the reservation, including long strings with lone surrogates.
It assumes the fetched length and bytes at the computed i32 source match the root
string in the law arena, with the source ending at or before `pos`. `Quote.modelValue`
supplies that mapping from `Quote.rootSlice`. The reservation implies the classifier's length
bound. The caller needs successful growth
and sufficient engine stack.

**Finite evidence against the [draft laws](../../laws/_flight.ilk.lean).** Kernel reduction
compares every returned byte, end pointer and ordered store address/width with `Flight.quote`
and explicit logs at fixed addresses. Cases include all single ASCII bytes, both sides of
`ED 9F BF` / `ED A0 80`, lengths 15/16/17, a backslash first encountered in each SIMD lane,
and `ED BF BF` starting in lane 15. Four well-formed examples additionally check
`prepare`, upload, `start(4096)`, `next`, `out` and final zero against `Flight.encode`:
empty, dollar then quote, the split surrogate, and an object sharing the dollar/quote
slice between key and value. The object log includes the traversal stack stores.

The [receipt](../../ref/results/wasm-lit.json) includes 268 Node streams at chunks 1 and
`0xffffffff`, probing UTF-16 counts, the 1024/3072-byte shortcuts, lone surrogates,
1023 NULs and repeated ASCII cycles at 1023/1024 bytes. Boundary probes split
¢, €, 😀, U+D7FF, U+D800 and U+DFFF at every internal byte across offset 16.
Full-block probes place U+D7FF, U+D800 and U+DFFF in every ED lane with counting
enabled and disabled. Changing byte 1399 from a 1024 shortcut to 1025 fails both
Node chunks. `Quote.threshold` checks that after six instructions on 1024 ASCII
bytes the original is scanning at PC 9; Lean verifies the mutant instead returned
zero and rejects the original witness on it. Lean rejects byte 2048 changing the
escape prefix and byte 1759 raising the SIMD threshold to 17. The latter still emits
correct bytes but replaces the block store with scalar stores; both changed observations
are checked separately. Changing `ctz` to `clz` at byte 1901 skips a last-lane quote;
the mutant emits the unescaped byte and fails `Quote.lastLane`. Raising the surrogate
threshold from `A0` to `A1` at byte 2083 fails `Quote.surrogate`: Lean checks the
mutant emits raw `ED A0 80` between quotes instead of `\ud800`.

Changing byte 1334 from 35 to 34 fails `Quote.hexBoundary`. For input 16 at
position 512, Lean checks the mutant writes `10` starting at 511 and returns
513 instead of writing at 512 and returning 514. Six additional Node streams
use arrays of 256 text strings sharing one 4095- or 4096-byte slice. They check
IDs across `f`/`10` and `ff`/`100`, lengths across `fff`/`1000`, and exact
concatenation through zero at chunks 1, 65536 and `0xffffffff` (513, 17 and 1
nonempty pieces respectively). These are finite exported-stream checks.

## Design

- **Interface.** `prepare(len)` returns where the host writes the arena (65536). `start(chunk)` reads its header: 0, or 1 for a bad one.
  Each `next()` returns n and leaves n bytes at `out()`: at least `chunk` bytes, except the last piece, and 0 at the end. `number(bits)` is there for tests.
  The host copies each piece out before the next call.
- **Two forward passes, one stack.** Pass 0 scans the string nodes and writes the text rows (a flat scan, since keys have their own tag). Pass 1
  writes row 0 from the nodes in order, with a 64-level stack of (values left, kind, first). This is the reference's `pieces`, in the same order.
- **Streaming at node granularity.** A piece ends after the node that takes it to `chunk` bytes. Before each node the module makes room for that
  node's worst case: 6 bytes per string byte plus 104, or the string itself for a text row. It grows its memory when needed, so a single
  huge token makes one large piece. React does the same: a text row is one chunk.
- **Memory.** Tables (11 KB), the stack and scratch are at fixed addresses. The arena is at 64 KiB, and the output follows the arena. Memory grows to the largest
  arena plus output and never shrinks.
- **Preconditions.** The module trusts that the arena is well-formed, which `js/flight.mjs` guarantees by building it. On any other input it still stays inside
  its own memory (WebAssembly's bounds checks) and every loop ends, because each step moves forward.

## Speed against React's own encoder (tosh, 2026-12-11, [wasm-bench.json](../../ref/results/wasm-bench.json))

Same engine: Node 26.13.0 (V8), React 19.3.0-canary-b5cdbc46 `renderToReadableStream` (server.edge), production. Each row ran in a fresh process:
warmed up, then 1.5 s of runs, and the median run is shown. `wasm` is the whole JavaScript path: value → `js/flight.mjs` builds the arena → the module →
16 KiB pieces copied out. `module` is the module alone on a prebuilt arena. Before timing, each process checked that its bytes equal React's.
**tosh was shared**: the load average was 15.7–15.9 on 8 threads (other lanes' jobs). Absolute numbers are low, and A/B repeats of one row
moved by up to 20%. Compare the rows with each other, not with another machine. Command: `ref/wasm/evidence.sh` (its last step).

| workload | values | output | React MB/s | wasm MB/s | wasm ÷ React | module MB/s | first byte, React / wasm | peak RSS added, React / wasm |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| products: 2,000 product cards | 34,974 | 771 KB | 71.4 | 85.4 | 1.20 | 253 | 10.8 / 6.0 ms | 182 / 24 MB |
| doubles: 100,000 full-precision doubles | 100,001 | 2.08 MB | 144.3 | 137.0 | 0.95 | 124 | 14.4 / 3.1 ms | 77 / 2 MB |
| ints: 100,000 integers below 2^40 | 100,001 | 1.33 MB | 105.6 | 136.9 | 1.30 | 263 | 12.6 / 4.5 ms | 78 / 3 MB |
| escapes: 20,000 short strings full of escapes | 20,001 | 794 KB | 69.8 | 74.7 | 1.07 | 298 | 11.4 / 8.3 ms | 60 / 7 MB |
| text: 200 long strings (text rows) | 201 | 1.07 MB | 658.4 | 729.0 | 1.11 | 1,374 | 1.4 / 0.9 ms | 103 / 93 MB |
| prose: 20,000 ASCII sentences | 20,001 | 3.61 MB | 319.3 | 406.6 | 1.27 | 694 | 11.3 / 6.5 ms | 54 / 23 MB |
| deep: 2,000 chains 60 deep | 122,001 | 489 KB | 3.6 | 13.5 | 3.75 | 119 | 134.8 / 33.6 ms | 322 / 81 MB |
| wide: one object of 20,000 keys | 20,001 | 362 KB | 24.4 | 24.1 | 0.99 | 184 | 14.8 / 13.6 ms | 10 / 112 MB |

Values per second are in the JSON file (`values_per_s`). Values are the JavaScript values of the tree: containers and leaves, not keys.

- **Through JavaScript it is faster than React on 6 of the 8 workloads (1.07 to 3.75 times), and even on `doubles` and `wide` (0.95 and 0.99,
  within this host's noise).** The biggest gain is on deep nesting, where React's per-value overhead is greatest.
- **The module alone is 1.3 to 33 times React's speed.** On the full path most of the time goes to building the arena in JavaScript: walking the
  value, encoding strings and deduplicating keys. On `wide`, 20,000 distinct keys cost a Map entry each, and the arena's memory shows in the peak
  RSS. The host is where the next speed comes from, not the machine code.
- **Numbers run at V8's speed.** `doubles` is Schubfach in WebAssembly against V8's own `JSON.stringify` in C++ (its fast-dtoa, a Grisu variant with a bignum fallback, as
  far as this lane knows: not checked in V8's source today). The module alone is
  slower than the full path there (124 vs 137 MB/s) because it hands out the whole 2 MB at once instead of 16 KiB pieces.
- **The first byte comes sooner**: 0.9 to 34 ms, and React's 1.4 to 135 ms. It includes building the whole arena, which the format needs.
- **Peak memory** is the process's RSS high-water mark after the runs, minus before. It is rough: it holds V8's heap growth and the module's memory,
  which never shrinks.

**Module size**: 13,903 bytes (12,208 gzip, 11,643 brotli). Of that, 9,872 bytes are Schubfach's table, which compresses badly. With the JavaScript host,
23,231 bytes (15,865 gzip). React's encoder files, `react-server-dom-webpack-server.edge.production.js` and `react.react-server.production.js`, are
146,732 bytes (30,301 gzip).

## Numbers: Schubfach, as on AArch64

The AArch64 lane chose R. Giulietti's Schubfach, the JDK's `DoubleToDecimal`, with one change for ECMA-262: the shortening step is tried from two
digits, not three (`ref/schubfach.py` on lane/flight-a64). The algorithm uses one 126-bit constant per decimal exponent, three products
rounded to odd, no search and no fallback. It uses fixed-size integer arithmetic only, and that is what a proof of `ShortestRule` can follow.
**The same choice is right here**, and this module does what that lane does: the same constants, the same steps, a tables generator written
again from the paper, not copied. A mathematical proof could be shared; each target needs its own machine-code link. What WebAssembly changes:

- **No 64 × 64 → 128-bit multiply.** `i64.mul_wide_u` belongs to the wide-arithmetic proposal, not to the standard yet. `umulh` is four 32 × 32 products,
  and each number needs seven of them: two per rounded product, plus one to divide by ten. Even so, the module formats numbers about as fast as V8's own
  `JSON.stringify` (the speed table below).
- **The table is most of the module**: 9,872 of 13,903 bytes (617 × 16). A smaller table would cost multiplications for every number; the
  module is still a tenth of React's encoder in bytes.
- **An integer below 2^53 skips Schubfach**: its digits are the integer's. Every integer below 2^53 is a double, and its neighbours are at most 1
  away, so no shorter decimal rounds to it. Ids, counts and timestamps take this path. It is one more case a proof has to cover: the
  integer is exact, and Number::toString writes it whole because n ≤ 16 ≤ 21.
- **Digits** come two at a time from a 200-byte table. The divisions by 100 are multiply-shifts, and one 64-bit division splits a 17-digit value. Trailing
  zeros are removed from the text, not by dividing.

Rejected: Ryu (bigger tables, the same 128-bit products), Grisu (needs a slow fallback for about 0.5% of values), V8's own
`Number.prototype.toString` through an import (not machine code, and one boundary crossing per number), and float tricks
(`x · 10^d` and a round-trip test), which are fast on short decimals but correct only by testing, not by an argument.

## SIMD: measured, kept where it paid

Two places, each A/B-tested against the scalar module in the same session on tosh (`ref/wasm/ab.sh`; the speed table's `wasm-arena` rows are the module alone):

| change | workload | scalar | SIMD |
|---|---|---|---|
| `$textrow`: 16 bytes at a time, look for 0xED and count UTF-16 units with `i8x16.bitmask` + `i32.popcnt` | text (long strings) | 235–238 MB/s | 1,502–1,692 MB/s |
| `$quote`: store 16 bytes, move past those that need no escape (`<0x20`, `"`, `\`, 0xED) | prose (ASCII) | 321–375 MB/s | 775–1,062 MB/s |
| both | products | 163–195 MB/s | 219–237 MB/s |
| both | escapes (an escape every few bytes) | 240–243 MB/s | 221–286 MB/s: no clear change |

Both stay. The escape-heavy case neither gains nor loses beyond noise. Numbers and structure have nothing to vectorise. For a proof, SIMD adds
10 instructions of the `fd` prefix to model. Each is a lane-wise byte operation or a bitmask, so the Lean model treats a `v128` as 16 bytes.

## Instructions used (what [task-flight-wasm-model](../../../../.tasks/task-flight-wasm-model.md) must cover)

`python3 proto/flight.ilk/ref/wasm/ops.py --md` prints this list from the listing: 83 distinct instructions, 1,681 in all, in 14 functions.

| class | instructions (times used) |
|---|---|
| alu | `i32.clz` (1), `i32.ctz` (1), `i32.popcnt` (2), `i32.add` (80), `i32.sub` (33), `i32.mul` (2), `i32.and` (15), `i32.or` (8), `i32.shl` (13), `i32.shr_u` (5), `i64.add` (26), `i64.sub` (6), `i64.mul` (14), `i64.div_u` (1), `i64.and` (9), `i64.or` (2), `i64.shl` (11), `i64.shr_s` (3), `i64.shr_u` (15), `f64.trunc` (1) |
| cmp | `i32.eqz` (8), `i32.eq` (14), `i32.ne` (7), `i32.lt_s` (3), `i32.lt_u` (10), `i32.gt_s` (2), `i32.gt_u` (2), `i32.le_s` (4), `i32.ge_s` (1), `i32.ge_u` (11), `i64.eqz` (3), `i64.ne` (3), `i64.lt_s` (4), `i64.gt_u` (1), `i64.le_u` (5), `i64.ge_u` (3), `f64.eq` (1), `f64.lt` (1) |
| const | `i32.const` (235), `i64.const` (76), `f64.const` (1) |
| conv | `i32.wrap_i64` (10), `i64.extend_i32_s` (3), `i64.extend_i32_u` (14), `i64.trunc_f64_u` (1), `f64.reinterpret_i64` (1) |
| ctl | `unreachable` (1), `block` (18), `loop` (11), `if` (51), `else` (8), `end` (94), `br` (20), `br_if` (14), `br_table` (1), `return` (20), `call` (38) |
| mem | `i32.load` (9), `i64.load` (3), `i32.load8_u` (23), `i32.load16_u` (4), `i32.store` (4), `i32.store8` (25), `i32.store16` (12), `memory.size` (2), `memory.grow` (1), `memory.copy` (2), `memory.fill` (2) |
| simd | `v128.load` (2), `v128.store` (1), `v128.const` (7), `i8x16.eq` (4), `i8x16.lt_s` (1), `i8x16.lt_u` (1), `i8x16.ge_u` (1), `v128.or` (3), `v128.any_true` (1), `i8x16.bitmask` (3) |
| var | `select` (10), `local.get` (416), `local.set` (137), `global.get` (37), `global.set` (22) |

Four floating-point instructions sit on the integer fast path: `f64.reinterpret_i64`, `f64.lt`, `f64.eq`, `f64.trunc`, plus `i64.trunc_f64_u` and one
`f64.const`. They are deterministic for the values that reach them (positive, finite, not NaN), so the model needs no NaN sets for them. A model
that left floats out entirely could instead admit an integer-only test (the exponent and the low mantissa bits), at a cost the bench would show.
