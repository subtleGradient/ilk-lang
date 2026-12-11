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
HOOK (task-tick-a64): `law_aarch64` binds `st` and `st'` to the slot's bytes and `bs` to the read buffer. -/
def Functional (st : Nat × Nat × Nat) (bs : Bytes) (st' : Nat × Nat × Nat) : Prop := st' = feed st bs

/-- Total, and split any way: the verdict on a client's bytes depends on the bytes alone, not on how reads cut them. -/
def SplitInvariant (f : Nat × Nat × Nat → Bytes → Nat × Nat × Nat) : Prop :=
  ∀ st a b, f st (a ++ b) = f (f st a) b

/-- Decided by `R` bytes: a client cannot keep the parser undecided past `R` bytes. -/
def DecidedBy (cls : Bytes → Nat) : Prop := ∀ bs, R ≤ bs.length → cls bs ≠ pending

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
