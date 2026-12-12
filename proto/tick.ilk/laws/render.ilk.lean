-- status: UNRATIFIED
/-! # The laws of `tick:render` (draft, 2026-12-11)

The render cell writes the chunk of one tick, `Tick.render t c` (`_tick.ilk.lean`): the time `t` and the count `c` in
fixed-width decimal inside a `<script>`, as one chunk of the chunked transfer coding (RFC 9112 §7.1). Its inputs are two
numbers, so by its type nothing a client sent can reach its output. It makes no system call. `head` and
`notFoundResponse` are constants: the server stores their bytes.

Sources: the user's words in `.tasks/task-tick.md` (rank 3: “A browser that opens it gets a page whose HTML never ends:
the server keeps flushing `<script>` chunks, so it can push any JavaScript to every client. First use: show every client
the current time and the number of connected clients.”), RFC 9112 §6.1 and §7.1, and the README's decisions. -/

open IlkLean.Linux Tick

/-! ## Shapes, for the cell -/

/-- Functional law: the 47 bytes the cell leaves in its buffer are `render t c`. `law_aarch64`
(`render.aarch64.ilk.lean`) binds `t` and `c` to the argument registers, each read as an unsigned 64-bit number, and
`out` to the buffer's bytes after the run. -/
def Functional (t c : Nat) (out : Bytes) : Prop := out = render t c

/-- A chunk as RFC 9112 §7.1 writes it: `chunk-size CRLF chunk-data CRLF`, the size in hex digits, no extension. -/
def IsChunk (bs : Bytes) : Prop := ∃ d : Bytes, d ≠ [] ∧ bs = hex d.length ++ crlf ++ d ++ crlf

/-! ## The cell: shapes over one run (bound to a machine in `render.<tier>.ilk.lean`)

The cell gets the address `out` of a 48-byte buffer and the two numbers. It builds the chunk from `tpl`, its own 48
bytes of constant data (`render 0 0` and a zero byte), which sit after its code. Addresses are natural numbers;
`mem a` is the byte at `a`. -/

abbrev within (a base len : Nat) : Prop := base ≤ a ∧ a < base + len

/-- The `n` bytes at address `a`, as the laws write byte strings. -/
def bytesAt (mem : Nat → BitVec 8) (a n : Nat) : Bytes :=
  ((List.range n).map fun i => mem (a + i)).map UInt8.ofBitVec

/-- Neither the buffer nor the cell's constant data runs past the end of the address space, and they do not overlap
(the cell's code is not writable anyway). -/
def pre (out tpl : Nat) : Prop := out + 48 ≤ 2 ^ 64 ∧ tpl + 48 ≤ 2 ^ 64 ∧ (out + 48 ≤ tpl ∨ tpl + 48 ≤ out)

/-- Functional law: after the run the first 47 bytes of `out` are `render t c`, and the 48th is zero. Nothing else
enters: `t` and `c` are two numbers, and no byte of memory as it was before the run appears in the statement. -/
def functional (out t c : Nat) (mem₁ : Nat → BitVec 8) : Prop :=
  Functional t c (bytesAt mem₁ out 47) ∧ mem₁ (out + 47) = 0#8

/-- Footprint law: the run reads only the cell's own constant data, writes only `out`, and leaves every other byte of
memory as it was. So no byte a client sent, wherever the server keeps it, is even read by this cell. -/
def footprint (out tpl : Nat) (reads writes : Nat → Prop) (mem₀ mem₁ : Nat → BitVec 8) : Prop :=
  (∀ a, reads a → within a tpl 48) ∧ (∀ a, writes a → within a out 48) ∧
  (∀ a, ¬ within a out 48 → mem₁ a = mem₀ a)

/-! ## Closed laws (proved in `../impl/aarch64/render.ilk.lean`) -/

/-- Every update has the same length: the 47 bytes of one chunk, whatever the time and count. -/
def render_length : Prop := ∀ t c, (render t c).length = 47

/-- Every update is one chunk. -/
def render_chunk : Prop := ∀ t c, IsChunk (render t c)

/-- The bytes of one update, exactly: at Unix time 1765480000 with 3 clients. -/
def ex_render : Prop :=
  render 1765480000 3 = ascii "29\r\n<script>t(\"1765480000\",\"00003\")</script>\n\r\n"

/-- Fixed width: the time is written mod 10^10, the count mod 10^5, with leading zeros. -/
def ex_render_wide : Prop :=
  render 12345678901 65536 = ascii "29\r\n<script>t(\"2345678901\",\"65536\")</script>\n\r\n" ∧
  render 0 0 = ascii "29\r\n<script>t(\"0000000000\",\"00000\")</script>\n\r\n"

/-- Hex chunk sizes: lowercase, no leading zeros (RFC 9112 §7.1, `chunk-size = 1*HEXDIG`). -/
def ex_hex : Prop :=
  hex 0 = ascii "0" ∧ hex 9 = ascii "9" ∧ hex 41 = ascii "29" ∧ hex 255 = ascii "ff" ∧ hex 4096 = ascii "1000"

/-- The head ends its header section with an empty line and then starts the page chunk; the page is one chunk of
`page.length` bytes. Every byte of every response is ASCII. -/
def ex_head : Prop :=
  head = ascii ("HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\nTransfer-Encoding: chunked\r\n" ++
                "Cache-Control: no-store\r\nX-Content-Type-Options: nosniff\r\n\r\n") ++ chunk page ∧
  hex page.length = ascii "129" ∧
  head.all (fun b => b < 128) = true ∧ notFoundResponse.all (fun b => b < 128) = true

/-- The 404 says its own length right: `Content-Length: 10` and ten bytes of content after the empty line. -/
def ex_not_found : Prop :=
  notFoundResponse.length = 101 ∧ notFoundResponse.drop 91 = ascii "not found\n"
