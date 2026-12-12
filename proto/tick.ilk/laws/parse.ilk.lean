-- status: UNRATIFIED
/-! # The laws of `tick:parse` (draft, 2026-12-11)

The parse cell reads request bytes as they arrive and keeps only the state `(k, h, n)` of `Tick.step` (`_tick.ilk.lean`);
its verdict is `Tick.verdict`. It makes no system call. Served: exactly `GET / HTTP/1.1` CRLF, any header section, the
empty line, and nothing after, in at most `R` bytes. Everything else that ends its header section, or reaches `R` bytes,
gets the 404; a byte after a request to be served gets a close.

Sources: the user's words in `.tasks/task-tick.md` (rank 3: “it is total over every byte sequence any client sends”),
RFC 9112 §2.1, §2.2, §3 (quoted in `../README.md`), and the decisions in the README. No reference code outside this
package exists: these laws, the README and `../ref/tick_ref.py` are the agents' own (RATIFY.md, "No rank 1 or 2?").

Closed laws (`def NAME : Prop`) are proved now, about the definitions themselves. The shapes (`def Name (...) : Prop`)
are what a proof about the machine-code cell will instantiate. -/

open IlkLean.Linux Tick

/-! ## Shapes, for the cell -/

/-- Functional law of the cell: given the state before and the bytes of one read, it leaves the state `feed` gives.
`law_aarch64` (`parse.aarch64.ilk.lean`) binds `st` and `st'` to the slot's state word and `bs` to the read buffer. -/
def Functional (st : Nat × Nat × Nat) (bs : Bytes) (st' : Nat × Nat × Nat) : Prop := st' = feed st bs

/-- Total, and split any way: the verdict on a client's bytes depends on the bytes alone, not on how reads cut them. -/
def SplitInvariant (f : Nat × Nat × Nat → Bytes → Nat × Nat × Nat) : Prop :=
  ∀ st a b, f st (a ++ b) = f (f st a) b

/-- Decided by `R` bytes: a client cannot keep the parser undecided past `R` bytes. -/
def DecidedBy (cls : Bytes → Nat) : Prop := ∀ bs, R ≤ bs.length → cls bs ≠ pending

/-! ## The cell: shapes over one run (bound to a machine in `parse.<tier>.ilk.lean`)

The cell gets the address `stA` of the parse state (one u32 of a client's slot), the address `vA` of a u32 for the
verdict, and `len` bytes at `buf`: what one read returned. It compares the request line with `tbl`, its own 16 bytes
of constant data (`reqLine`). Addresses are natural numbers; `word a` is the u32 at `a`, `mem a` the byte at `a`. -/

abbrev within (a base len : Nat) : Prop := base ≤ a ∧ a < base + len
abbrev disjoint (b₁ n₁ b₂ n₂ : Nat) : Prop := b₁ + n₁ ≤ b₂ ∨ b₂ + n₂ ≤ b₁

/-- The `n` bytes at address `a`, as the laws write byte strings. -/
def bytesAt (mem : Nat → BitVec 8) (a n : Nat) : Bytes :=
  ((List.range n).map fun i => mem (a + i)).map UInt8.ofBitVec

/-- The parse state `(k, h, n)` as the u32 a slot keeps: `k` in bits 0–7, `h` in bits 8–15, `n` in bits 16–31. -/
def stOf (w : BitVec 32) : Nat × Nat × Nat := (w.toNat % 256, w.toNat / 256 % 256, w.toNat / 65536)

/-- No buffer runs past the end of the address space, and the state and the verdict are different words. Nothing is
asked of `buf`: it may be empty, and it may overlap either output, because every byte is read before anything is
written. -/
def pre (stA vA buf len tbl : Nat) : Prop :=
  stA + 4 ≤ 2 ^ 64 ∧ vA + 4 ≤ 2 ^ 64 ∧ buf + len ≤ 2 ^ 64 ∧ tbl + 16 ≤ 2 ^ 64 ∧ disjoint stA 4 vA 4

/-- Functional law: the state word after the run is `feed` of the state word before it over the bytes of `buf` as
they were before it, and the verdict word is `verdict` of that state. For every u32 as a state and every byte. -/
def functional (stA vA buf len : Nat) (word₀ word₁ : Nat → BitVec 32) (mem₀ : Nat → BitVec 8) : Prop :=
  Functional (stOf (word₀ stA)) (bytesAt mem₀ buf len) (stOf (word₁ stA)) ∧
  (word₁ vA).toNat = verdict (stOf (word₁ stA))

/-- Footprint law: the run reads only the state word, the bytes of `buf` and the cell's own constant data, writes
only the state word and the verdict word, and leaves every other byte of memory as it was. So a request byte is read
and goes nowhere: the two words written are a state and a verdict (`functional`), never a copy. -/
def footprint (stA vA buf len tbl : Nat) (reads writes : Nat → Prop) (mem₀ mem₁ : Nat → BitVec 8) : Prop :=
  (∀ a, reads a → within a stA 4 ∨ within a buf len ∨ within a tbl 16) ∧
  (∀ a, writes a → within a stA 4 ∨ within a vA 4) ∧
  (∀ a, ¬ within a stA 4 → ¬ within a vA 4 → mem₁ a = mem₀ a)

/-- How little of a request the state can hold. From a state as the server makes them (`k ≤ 17`, `h ≤ 5`, `n ≤ R`,
the start state among them), `feed` stays in that range whatever bytes come: at most 18 · 6 · 16385 states, and
what each field records is a position (in the request line, in the line endings, in the count), not a byte. -/
def feed_small : Prop :=
  ∀ (bs : Bytes) (k h n : Nat), k ≤ 17 → h ≤ 5 → n ≤ R →
    (feed (k, h, n) bs).1 ≤ 17 ∧ (feed (k, h, n) bs).2.1 ≤ 5 ∧ (feed (k, h, n) bs).2.2 ≤ R

/-! ## Closed laws (proved in `../impl/aarch64/parse.ilk.lean`) -/

/-- Reading in pieces is reading whole. -/
def split_any_way : Prop := SplitInvariant feed

/-- The state is a function of the bytes alone, and the verdict is one of four. -/
def verdict_range : Prop := ∀ st, verdict st ≤ 3

/-! ## Worked examples, each a closed law -/

def ex_served : Prop :=
  classify (ascii "GET / HTTP/1.1\r\nHost: localhost:8080\r\nAccept: text/html\r\n\r\n") = serve

def ex_served_bare : Prop := classify (ascii "GET / HTTP/1.1\r\n\r\n") = serve

/-- A bare CR inside a field line is a byte of the line (RFC 9112 §2.2: replace it with SP). -/
def ex_bare_cr : Prop := classify (ascii "GET / HTTP/1.1\r\nA: b\rc\r\n\r\n") = serve

def ex_unfinished : Prop := classify (ascii "GET / HTTP/1.1\r\nHost: x\r\n") = pending

/-- A bare LF ends nothing: such a request is never decided, so its client is closed at the `A`-th tick. -/
def ex_bare_lf : Prop := classify (ascii "GET / HTTP/1.1\n\n") = pending

def ex_other_target : Prop := classify (ascii "GET /favicon.ico HTTP/1.1\r\nHost: x\r\n\r\n") = notFound

/-- HTTP/1.0 is not served: RFC 9112 §6.1 forbids chunked responses to it. -/
def ex_http10 : Prop := classify (ascii "GET / HTTP/1.0\r\n\r\n") = notFound

/-- Methods are case-sensitive (RFC 9112 §3.1). -/
def ex_lower_method : Prop := classify (ascii "get / HTTP/1.1\r\n\r\n") = notFound

def ex_query : Prop := classify (ascii "GET /?a=1 HTTP/1.1\r\n\r\n") = notFound

def ex_empty_lines : Prop := classify (ascii "\r\n\r\n") = notFound

def ex_pipelined : Prop := classify (ascii "GET / HTTP/1.1\r\n\r\nGET / HTTP/1.1\r\n\r\n") = drop

def ex_after_404 : Prop := classify (ascii "POST / HTTP/1.1\r\n\r\nbody") = notFound

def ex_nothing : Prop := classify [] = pending

/-- Binary bytes with no empty line: undecided until `R` bytes. -/
def ex_binary : Prop := classify [0, 255, 13, 0, 10, 13, 13, 10, 0] = pending

/-- A request of `pad + 23` bytes: the request line, one field line of `pad` bytes of value, and the empty line. -/
def longReq (pad : Nat) : Bytes :=
  reqLine ++ ascii "X: " ++ List.replicate pad 97 ++ crlf ++ crlf

/-- The limit, at its edge: a request of exactly `R` bytes is served, one byte longer is not, and `R` bytes with no end
are decided (the 404) while `R - 1` are not. A shape, not a closed law: Lean's kernel cannot evaluate 16384 steps
within its recursion limit, so `../ref/conform.py` (on the wire) and `../ref/xcheck.py` (Lean against the reference)
test it, and the general `DecidedBy classify` is left to prove. -/
def Limit (cls : Bytes → Nat) : Prop :=
  (longReq (R - 23)).length = R ∧ cls (longReq (R - 23)) = serve ∧ cls (longReq (R - 22)) = notFound ∧
  cls (List.replicate R 97) = notFound ∧ cls (List.replicate (R - 1) 97) = pending
