/-! # `tick`: the definitions every law of the package uses (draft, 2026-12-11)

`tick` is an HTTP/1.1 server. A browser that opens `GET /` gets a page whose HTML never ends: once a second the server
sends one more chunk, a `<script>` that shows the current time and the number of clients being served. Anything else
gets a fixed 404. The decisions behind every number and byte here, with their reasons, are in `../README.md`.

This file only defines. The laws are in `parse`, `render`, `slots` and `loop` (`*.ilk.lean` beside it). Every number is
a mathematical `Nat`; bytes are `UInt8`. Verdicts are numbers with names (`pending` ... `drop`), because a package
defines no new types (ilk/lean/SUBSET.md). -/

namespace Tick
open IlkLean.Linux

/-! ## Fixed sizes -/

/-- At most this many clients at once, waiting for their request or being served. -/
def N : Nat := 65536
/-- A request (request line and header section) longer than this many bytes gets the 404. -/
def R : Nat := 16384
/-- A client that has not finished its request by the `A`-th tick after it connected is closed. -/
def A : Nat := 5
/-- Each read asks for at most this many bytes. -/
def RB : Nat := 4096
/-- Each epoll_wait asks for at most this many events. -/
def E : Nat := 64
/-- After one listener event, at most this many accept4 calls. -/
def B : Nat := 64
/-- The ports the server listens on, one listening socket each. One client address reaches about 17,000 connections to one
port (Linux's ephemeral ports, 32768-60999, less those in TIME_WAIT), so a load generator spreads over these. -/
def ports : List Nat := (List.range 8).map fun i => 8080 + i
/-- The most calls between two epoll_waits, with `p` listeners: `2B` per listener event (accept4, each followed by
epoll_ctl or close), 3 per client event (read, send, close), and for the timer `2 + 2N` (read, clock_gettime, then a
send and a close per slot). -/
def wakeMax (p : Nat) : Nat := 2 * B * p + 3 * E + 2 + 2 * N

/-! ## Byte constants -/

def cr : UInt8 := 13
def lf : UInt8 := 10
def crlf : Bytes := [cr, lf]

/-! ## Parse: which requests are served (RFC 9112 §2.1, §2.2, §3)

A request is read as it arrives, one byte at a time, into a small state `(k, h, n)`; nothing else of it is kept.
- `k`: how much of the only served request line, `GET / HTTP/1.1` CRLF, the request has matched: `0 ... 16`, or `17` once
  a byte differs (RFC 9112 §3: `method SP request-target SP HTTP-version CRLF`).
- `h`: where the header section's end is (RFC 9112 §2.1: the field lines end with an empty line). `0` inside a line,
  `1` after CR, `2` at the start of a line, `3` after CR at the start of a line, `4` the empty line ended,
  `5` a byte came after a request that will be served.
- `n`: bytes counted, up to `R`.
A CR not followed by LF is treated as a byte of the line (RFC 9112 §2.2 lets a recipient replace a bare CR with SP);
a bare LF ends nothing. -/

/-- The only request line served. -/
def reqLine : Bytes := ascii "GET / HTTP/1.1\r\n"

/-- The header-end scanner (`h`), for `h < 4`. -/
def scan (h : Nat) (b : UInt8) : Nat :=
  if b = cr then (if h = 2 then 3 else 1)
  else if b = lf ∧ h = 1 then 2
  else if b = lf ∧ h = 3 then 4
  else 0

def start : Nat × Nat × Nat := (0, 0, 0)

/-- One byte. Once the request has ended (`h = 4`) or reached `R` bytes, later bytes change nothing, except that the
first byte after a request to be served marks it `h = 5` (a client that sends more than one request is dropped). -/
def step (st : Nat × Nat × Nat) (b : UInt8) : Nat × Nat × Nat :=
  match st with
  | (k, h, n) =>
    if h = 4 then (if k = 16 then (k, 5, n) else st)
    else if h = 5 ∨ R ≤ n then st
    else (if k < 16 ∧ reqLine.getD k 0 = b then k + 1 else if k = 16 then 16 else 17, scan h b, n + 1)

/-- Every byte of `bs`, in order. -/
def feed (st : Nat × Nat × Nat) (bs : Bytes) : Nat × Nat × Nat := bs.foldl step st

/-! Verdicts. -/
def pending : Nat := 0    -- not decided yet: read more
def serve : Nat := 1      -- send `head`, then a chunk every tick
def notFound : Nat := 2   -- send `notFoundResponse`, then close
def drop : Nat := 3       -- close at once, sending nothing more

def verdict (st : Nat × Nat × Nat) : Nat :=
  match st with
  | (k, h, n) =>
    if h = 5 then drop
    else if h = 4 then (if k = 16 then serve else notFound)
    else if R ≤ n then notFound
    else pending

/-- The verdict on every byte a client has sent so far. -/
def classify (bs : Bytes) : Nat := verdict (feed start bs)

/-! ## Render: the bytes sent (RFC 9112 §6.1, §7.1)

The response to `GET /` is chunked (`Transfer-Encoding: chunked`) and never ends: no last chunk is ever sent. RFC 9112
§7.1: `chunk = chunk-size [ chunk-ext ] CRLF chunk-data CRLF`, `chunk-size = 1*HEXDIG`. Sizes are written in lowercase
hex without leading zeros, and no chunk extensions are sent. -/

def hexDigit (d : Nat) : UInt8 := (if d < 10 then 48 + d else 87 + d).toUInt8

/-- `n` in hex, most significant digit first; `fuel` digits at most. -/
def hexAux : Nat → Nat → Bytes
  | 0, _ => []
  | fuel + 1, n => if n < 16 then [hexDigit n] else hexAux fuel (n / 16) ++ [hexDigit (n % 16)]

/-- 16 digits cover every size below 2^64. -/
def hex (n : Nat) : Bytes := hexAux 16 n

/-- `n mod 10^w` in exactly `w` decimal digits, with leading zeros. -/
def dec : Nat → Nat → Bytes
  | 0, _ => []
  | w + 1, n => dec w (n / 10) ++ [(48 + n % 10).toUInt8]

def chunk (d : Bytes) : Bytes := hex d.length ++ crlf ++ d ++ crlf

/-- The page: the first chunk. `t(s, n)` shows Unix time `s` (seconds, as a decimal string) in the browser's own
locale, and the client count `n`, then removes the `<script>` that called it, so the page's DOM stays small. -/
def page : Bytes := ascii
  ("<!doctype html><meta charset=\"utf-8\"><title>tick</title>\n" ++
   "<p>time <b id=\"t\">-</b><br>clients <b id=\"n\">-</b></p>\n" ++
   "<script>function t(s,n){document.getElementById(\"t\").textContent=new Date(s*1000).toLocaleString();" ++
   "document.getElementById(\"n\").textContent=+n;document.currentScript.remove()}</script>\n")

/-- The response head to `GET /`, and the page as its first chunk. -/
def head : Bytes :=
  ascii ("HTTP/1.1 200 OK\r\n" ++
         "Content-Type: text/html; charset=utf-8\r\n" ++
         "Transfer-Encoding: chunked\r\n" ++
         "Cache-Control: no-store\r\n" ++
         "X-Content-Type-Options: nosniff\r\n" ++
         "\r\n") ++ chunk page

/-- The whole response to every other request. -/
def notFoundResponse : Bytes :=
  ascii ("HTTP/1.1 404 Not Found\r\n" ++
         "Content-Type: text/plain\r\n" ++
         "Content-Length: 10\r\n" ++
         "Connection: close\r\n" ++
         "\r\n" ++
         "not found\n")

/-- One update's script: the time (`t mod 10^10`, 10 digits) and the count (`c mod 10^5`, 5 digits; `c ≤ N < 10^5`) as
JavaScript strings, so every update has the same length. -/
def update (t c : Nat) : Bytes :=
  ascii "<script>t(\"" ++ dec 10 t ++ ascii "\",\"" ++ dec 5 c ++ ascii "\")</script>\n"

/-- The chunk sent to every client being served, at a tick with time `t` and `c` clients being served. -/
def render (t c : Nat) : Bytes := chunk (update t c)

/-- The first bytes a decided request gets. -/
def firstBytes (v : Nat) : Bytes := if v = serve then head else notFoundResponse

/-! ## The loop's view of a trace

`lsts`, `ep` and `tmr` are the listening sockets (one per port), the epoll instance and the timerfd that setup opened. The functions
below read what a law needs from the steps so far (`h`, oldest first); `f` is a client's fd. -/

/-- The client fds open after `h`. -/
def clients (lsts : List Nat) (ep tmr : Nat) (h : Trace) : List Nat :=
  (openAfter (lsts ++ [ep, tmr]) h).filter fun f => isConn h f

/-- Everything client f has sent that the server read, on its current connection. -/
def got (h : Trace) (f : Nat) : Bytes := readFrom f (connSteps h f)

def verdictOf (h : Trace) (f : Nat) : Nat := classify (got h f)

/-- Every send on the current connection was taken whole. -/
def allWhole (h : Trace) (f : Nat) : Bool :=
  (sendsTo f (connSteps h f)).all fun p =>
    match p.2 with
    | .ok n => n == p.1.length
    | _ => false

/-- A read on f returned end of stream, or an error other than EAGAIN. -/
def hungUp (h : Trace) (f : Nat) : Bool :=
  (connSteps h f).any fun s =>
    match s.call, s.ret with
    | .read g _, .bytes b => g == f && b.isEmpty
    | .read g _, .err e => g == f && e != eagain
    | _, _ => false

/-- Ticks since f connected: a tick is the clock_gettime that follows a timer read. -/
def age (h : Trace) (f : Nat) : Nat :=
  ((connSteps h f).filter fun s => match s.call with | .clockGettime => true | _ => false).length

/-- f was just accepted while `cap` clients were already open: the server must close it at once. -/
def overCap (cap : Nat) (lsts : List Nat) (ep tmr : Nat) (h : Trace) (f : Nat) : Bool :=
  (match h.getLast? with | some s => s.acceptedAs f | none => false) && cap < (clients lsts ep tmr h).length

/-- f is being served: it was sent `head` whole, every send since was whole, it has not hung up or sent more. -/
def served (h : Trace) (f : Nat) : Bool :=
  isConn h f && verdictOf h f == serve && !hungUp h f && allWhole h f &&
    (match sendsTo f (connSteps h f) with
     | (b, _) :: _ => b == head
     | [] => false)

/-- f must be closed before anything else is done with it, and before the next epoll_wait. -/
def mustClose (cap : Nat) (lsts : List Nat) (ep tmr : Nat) (h : Trace) (f : Nat) : Bool :=
  isConn h f &&
    (hungUp h f || verdictOf h f == drop || !allWhole h f || overCap cap lsts ep tmr h f ||
     (verdictOf h f == notFound && !(sendsTo f (connSteps h f)).isEmpty) ||
     (verdictOf h f == pending && A ≤ age h f))

/-- f's request is decided and its first bytes are not sent yet. -/
def owesFirst (cap : Nat) (lsts : List Nat) (ep tmr : Nat) (h : Trace) (f : Nat) : Bool :=
  isConn h f && !mustClose cap lsts ep tmr h f && (sendsTo f (connSteps h f)).isEmpty &&
    (verdictOf h f == serve || verdictOf h f == notFound)

/-- The last clock_gettime in the trace: the steps before it, its time, and the steps after it. -/
def lastClock : Trace → Option (Trace × Nat × Trace)
  | [] => none
  | s :: rest =>
    match lastClock rest with
    | some (b, t, a) => some (s :: b, t, a)
    | none =>
      match s.call, s.ret with
      | .clockGettime, .time t => some ([], t, rest)
      | _, _ => none

/-- How many clients this loop was serving at the moment of the last tick. -/
def tickCount (lsts : List Nat) (ep tmr : Nat) (before : Trace) : Nat :=
  ((clients lsts ep tmr before).filter fun f => served before f).length

/-- The count a chunk carries: its five digits (bytes 28 to 32 of `render t c`). -/
def countIn (b : Bytes) : Nat := ((b.drop 28).take 5).foldl (fun acc d => acc * 10 + (d.toNat - 48)) 0

/-- `b` is a chunk this tick may send: the tick's time, and a count the design allows given how many clients this loop
was serving (`shown mine c`; see "Designs" below). Every chunk of one tick is the same bytes: it is rendered once. -/
def tickChunkOk (shown : Nat → Nat → Bool) (lsts : List Nat) (ep tmr : Nat) (h : Trace) (b : Bytes) : Bool :=
  match lastClock h with
  | some (before, t, after) =>
    b == render t (countIn b) && shown (tickCount lsts ep tmr before) (countIn b) &&
    after.all fun s => match s.call with | .sendto g b' => !served before g || b' == b | _ => true
  | none => false

/-- f was being served at the last tick, still is, and has not been sent that tick's chunk. -/
def owesChunk (h : Trace) (f : Nat) : Bool :=
  match lastClock h with
  | some (before, _, after) => served before f && served h f && !(after.any fun s => !(sendsTo f [s]).isEmpty)
  | none => false

/-- The last step read the timer: a tick has begun, and clock_gettime must come next. -/
def ticking (tmr : Nat) (h : Trace) : Bool :=
  match h.getLast? with
  | some ⟨.read g _, .bytes b⟩ => g == tmr && b.length == 8
  | _ => false

/-- The last step accepted a client f: epoll_ctl (or, over the cap, close) must come next. -/
def justAccepted (h : Trace) : Option Nat :=
  match h.getLast? with
  | some ⟨.accept4 _, .ok f⟩ => some f
  | _ => none

/-- Something is owed to a client: a close, its first bytes, or this tick's chunk; or a tick has begun. -/
def busy (cap : Nat) (lsts : List Nat) (ep tmr : Nat) (h : Trace) : Bool :=
  ticking tmr h || (justAccepted h).isSome ||
    (clients lsts ep tmr h).any fun f => mustClose cap lsts ep tmr h f || owesFirst cap lsts ep tmr h f || owesChunk h f

/-- The last epoll_wait: the fds it reported, and the steps since. -/
def lastWake : Trace → Option (List Nat × Trace)
  | [] => none
  | s :: rest =>
    match lastWake rest with
    | some w => some w
    | none =>
      match s.call, s.ret with
      | .epollWait _ _, .events l => some (l, rest)
      | _, _ => none

/-- Every fd the last epoll_wait reported was attended to since: the timer read, the listener accepted from, each
client read from or closed. -/
def attended (lsts : List Nat) (h : Trace) : Bool :=
  match lastWake h with
  | none => true
  | some (l, after) => l.all fun x =>
      after.any fun s =>
        match s.call with
        | .read g _ => g == x
        | .accept4 l => x == l && lsts.contains l
        | .close g => g == x
        | _ => false

/-- The steps after the last epoll_wait call, whatever it returned; none if there was none. -/
def afterLastWait : Trace → Option Trace
  | [] => none
  | s :: rest =>
    match afterLastWait rest with
    | some t => some t
    | none => match s.call with | .epollWait _ _ => some rest | _ => none

/-- Calls since the last epoll_wait (or since the start). -/
def sinceWait (h : Trace) : Nat := ((afterLastWait h).getD h).length

/-- Accepts since the last epoll_wait. -/
def acceptsSinceWait (h : Trace) : Nat :=
  (((afterLastWait h).getD h).filter fun s => match s.call with | .accept4 _ => true | _ => false).length

/-! ## Designs

The loop law is stated for one event loop with its own listeners (one per port in `ports`), epoll instance and timer. Two numbers make it fit a
design with several such loops (one per core, each with its own `SO_REUSEPORT` listener on every port):
- `cap`: how many clients this loop may hold. One loop: `N`. With `k` loops: `N / k` each, so at most `N` in all.
- `shown`: the counts a chunk may carry, given how many clients this loop serves at the tick. One loop: exactly that
  number (`exact`). With `k` loops the count is the sum over the loops, which one loop cannot see in its own trace:
  `among k` allows its own count plus at most what the others can hold. The exact sum (each loop publishes its count
  in shared memory at its tick) is a law for that design to add; it is not written here.
A design that batches sends through io_uring makes a trace of submissions and completions, not of calls with results;
its loop law is not written here (IlkLean.Linux.Uring names what it would assume). The laws a client can observe
(`Wire`, `AtMostN` in loop.ilk.lean, and the conformance test) do not depend on the design. -/

def exact (mine c : Nat) : Bool := c == mine
def among (k mine c : Nat) : Bool := mine ≤ c && c ≤ mine + (N - N / k)

/-- The step `s` may come after the steps `h`. -/
def allowed (cap : Nat) (shown : Nat → Nat → Bool) (lsts : List Nat) (ep tmr : Nat) (h : Trace) (s : Step) : Bool :=
  -- a tick, once begun, reads the clock next
  if ticking tmr h then (match s.call with | .clockGettime => true | _ => false) else
  -- an accepted client is watched next, or closed at once when it is one too many
  match justAccepted h with
  | some f =>
    match s.call with
    | .epollAdd e g => e == ep && g == f && !overCap cap lsts ep tmr h f
    | .close g => g == f && overCap cap lsts ep tmr h f
    | _ => false
  | none =>
    sinceWait h < wakeMax lsts.length &&
    match s.call with
    | .epollWait e m => e == ep && m == E && !busy cap lsts ep tmr h && attended lsts h
    | .accept4 l => lsts.contains l && acceptsSinceWait h < B * lsts.length
    | .epollAdd _ _ => false
    | .read f m =>
      if f == tmr then m == 8 && !((clients lsts ep tmr h).any fun g => owesChunk h g)
      else m == RB && isConn h f && !mustClose cap lsts ep tmr h f
    | .sendto f b =>
      (owesFirst cap lsts ep tmr h f && b == firstBytes (verdictOf h f)) ||
      (owesChunk h f && tickChunkOk shown lsts ep tmr h b)
    | .close f => mustClose cap lsts ep tmr h f
    | .clockGettime => false
    | .other _ => false

/-- Every step of `tr` is allowed after the steps before it (`h`, oldest first). -/
def follows (cap : Nat) (shown : Nat → Nat → Bool) (lsts : List Nat) (ep tmr : Nat) (h : Trace) : Trace → Bool
  | [] => true
  | s :: tr => allowed cap shown lsts ep tmr h s && follows cap shown lsts ep tmr (h ++ [s]) tr

/-- What a client is owed on the wire, given its verdict and the ticks while it was served: a prefix of this is what
it may receive (K-wire). -/
def expected (v : Nat) (ticks : List (Nat × Nat)) : Bytes :=
  if v = serve then head ++ (ticks.map fun p => render p.1 p.2).flatten
  else if v = notFound then notFoundResponse
  else []

end Tick
