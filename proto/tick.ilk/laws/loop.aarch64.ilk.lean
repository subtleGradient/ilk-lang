-- @calls parse render slots
/-! Draft Linux/AArch64 binding. Word numbers are zero-based ELF instruction indices (entry 0x4000e8).
Only the loop, [137,324), is executable in this environment. A fetch outside it fails, not a successful stop.
`svc #0` is an OS boundary, not a pure instruction. The pure cell model still faults on it. -/
open IlkLean.A64 IlkLean.Linux Tick

def pcAt (i : Nat) : BitVec 64 := BitVec.ofNat 64 (0x4000e8 + 4 * i)
def loopEnv : Env := ⟨pcAt 137, Cell.TickLoopAarch64.words, allowAll⟩

-- K-regs on normal Linux arm64 syscall return. K-mem is separate: new memory must be
-- justified by the particular call, not by this register update.
def resume (s : State) (result : BitVec 64) (m : Mem) : State :=
  ((s.setX 0 result).setMem m).next

def atTrap (s : State) : Prop := fetch loopEnv s.pc = some 0xd4000001

-- Invalid ABI shapes are observable (.other), never filtered out by a successful
-- execution premise. AArch64 epoll_event has stride 16, data at byte 8.
def payload (s : State) (p n : Nat) : Bytes :=
  (List.range n).map fun i => UInt8.ofNat (s.byteAt (p + i)).toNat

def request (s : State) : Call :=
  let nr := (s.getX 8).toNat
  let a := (s.getX 0).toNat
  let b := (s.getX 1).toNat
  let c := (s.getX 2).toNat
  let d := (s.getX 3).toNat
  match nr with
  | 22 => if d = 4294967295 ∧ s.getX 4 = 0 ∧ s.getX 5 = 8 then .epollWait a c else .other nr
  | 21 => if b = 1 ∧ s.wordAt d = 8193 ∧ (s.wordAt (d + 8)).toNat = c ∧ s.wordAt (d + 12) = 0
          then .epollAdd a c else .other nr
  | 242 => if b = 0 ∧ c = 0 ∧ d = 526336 then .accept4 a else .other nr
  | 63 => .read a c
  | 206 => if d = 16448 ∧ s.getX 4 = 0 ∧ s.getX 5 = 0 then .sendto a (payload s b c) else .other nr
  | 57 => .close a
  | 113 => if a = 0 then .clockGettime else .other nr
  | _ => .other nr

def resultX : Ret → BitVec 64
  | .ok n => BitVec.ofNat 64 n
  | .err e => -(BitVec.ofNat 64 e)
  | .events fs => BitVec.ofNat 64 fs.length
  | .bytes bs => BitVec.ofNat 64 bs.length
  | .time _ => 0

-- Additional Linux assumptions for this deployment. No constraint here on
-- when the program may call, what buffers it supplies or how it handles a result.
def kernelReply (fds watched : List Nat) (s : State) (r : Ret) (m : Mem) : Prop :=
  let p := (s.getX 1).toNat
  let sameOutside := fun n => ∀ i : BitVec 64, i.toNat < p ∨ p + n ≤ i.toNat → m i = s.mem i
  kernelStep fds ⟨request s, r⟩ = true ∧
  match request s, r with
  | .other _, _ => True
  | .accept4 _, .ok f => f < 43064 ∧ m = s.mem
  | .read _ _, .bytes bs => sameOutside bs.length ∧ payload (s.setMem m) p bs.length = bs
  | .epollWait _ _, .events fs =>
    fs.Nodup ∧ (∀ f, f ∈ fs → f ∈ watched) ∧ sameOutside (16 * fs.length) ∧
    (∀ i f, fs[i]? = some f → (read32 m (BitVec.ofNat 64 (p + 16 * i + 8))).toNat = f)
  | .clockGettime, .time sec =>
    sec < 2 ^ 63 ∧ sameOutside 16 ∧
    (read32 m (BitVec.ofNat 64 p)).toNat + 2 ^ 32 * (read32 m (BitVec.ofNat 64 (p + 4))).toNat = sec
  | .clockGettime, _ => False
  | _, .err e => 0 < e ∧ e ≤ 4095 ∧ m = s.mem
  | _, _ => m = s.mem

def svc (fds watched : List Nat) (s : State) (ev : IlkLean.Linux.Step) (t : State) : Prop :=
  atTrap s ∧ ev.call = request s ∧ kernelReply fds watched s ev.ret t.mem ∧
  t = resume s (resultX ev.ret) t.mem

-- The entire send ABI, including MSG_DONTWAIT | MSG_NOSIGNAL. No constraint on the
-- return register: even an unexpected value must not cause a retry.
def sendArgs (s : State) (fd buf size : BitVec 64) : Prop :=
  atTrap s ∧ s.getX 8 = 206 ∧ s.getX 0 = fd ∧ s.getX 1 = buf ∧ s.getX 2 = size ∧
  s.getX 3 = 16448 ∧ s.getX 4 = 0 ∧ s.getX 5 = 0

def closeArgs (s : State) (fd : BitVec 64) : Prop :=
  atTrap s ∧ s.getX 8#5 = 57 ∧ s.getX 0#5 = fd

-- No intervening system call, memory access, or fault.
def quietTo (n : Nat) (s : State) (post : State → Prop) : Prop :=
  Runs loopEnv (fun e => e.acc = none) n s post

-- The short-send path must reach close of this same fd, not epoll_pwait or another
-- send, and the whole-send path must advance. The pre-state is arbitrary at entry
-- to the chunk block; this local law does not assert reachability or chunk contents.
def chunkPath : Prop :=
  ∀ s : State, quietTo 7 (s.setPC (pcAt 308)) fun t =>
    sendArgs t (s.getX 16#5) (s.getX 27#5 + 1088#64) 47#64 ∧ t.mem = s.mem ∧
    ∀ r : BitVec 64,
      (r ≠ 47#64 → quietTo 4 (resume t r t.mem) fun u => closeArgs u (s.getX 16#5) ∧ u.mem = s.mem) ∧
      (r = 47#64 → quietTo 2 (resume t r t.mem) fun u => u.pc = pcAt 291 ∧ u.mem = s.mem)

def headPath : Prop :=
  ∀ s : State, quietTo 7 (s.setPC (pcAt 191)) fun t =>
    sendArgs t (s.getX 28#5) 0x400804#64 449#64 ∧ t.mem = s.mem ∧
    ∀ r : BitVec 64,
      (r ≠ 449#64 → quietTo 4 (resume t r t.mem) fun u => closeArgs u (s.getX 28#5) ∧ u.mem = s.mem) ∧
      (r = 449#64 → quietTo 2 (resume t r t.mem) fun u => u.pc = pcAt 201 ∧ u.mem = s.mem)

def notFoundPath : Prop :=
  ∀ s : State, quietTo 7 (s.setPC (pcAt 206)) fun t =>
    sendArgs t (s.getX 28#5) 0x4009c8#64 101#64 ∧ t.mem = s.mem ∧
    ∀ r : BitVec 64, quietTo 3 (resume t r t.mem) fun u => closeArgs u (s.getX 28#5) ∧ u.mem = s.mem

def waitArgs : Prop :=
  ∀ s : State, quietTo 7 (s.setPC (pcAt 137)) fun t =>
    atTrap t ∧ t.getX 8 = 22 ∧ t.getX 0 = s.getX 19#5 ∧ t.getX 1 = s.getX 27#5 ∧
    t.getX 2 = 64 ∧ t.getX 3 = 4294967295 ∧ t.getX 4 = 0 ∧ t.getX 5 = 8 ∧ t.mem = s.mem

def readArgs : Prop :=
  ∀ s : State, quietTo 4 (s.setPC (pcAt 167)) fun t =>
    atTrap t ∧ t.getX 8 = 63 ∧ t.getX 0 = s.getX 28#5 ∧ t.getX 1 = s.getX 27#5 + 4096#64 ∧
    t.getX 2 = 4096 ∧ t.mem = s.mem

def timerArgs : Prop :=
  ∀ s : State, quietTo 4 (s.setPC (pcAt 270)) fun t =>
    atTrap t ∧ t.getX 8 = 63 ∧ t.getX 0 = s.getX 20#5 ∧ t.getX 1 = s.getX 27#5 + 1024#64 ∧
    t.getX 2 = 8 ∧ t.mem = s.mem ∧ t.getX 0 = t.getX 20#5

def clockArgs : Prop :=
  ∀ s : State, quietTo 3 (s.setPC (pcAt 277)) fun t =>
    atTrap t ∧ t.getX 8 = 113 ∧ t.getX 0 = 0 ∧ t.getX 1 = s.getX 27#5 + 1040#64 ∧ t.mem = s.mem

-- Static edge audit. Every possible direct branch stays inside this loop and
-- lands on a block boundary (never inside a syscall argument sequence).
-- The four non-SVC holes are explicitly named, not silently treated as NOPs.
def targetOk (i : Nat) (disp : Int) : Bool :=
  [137,149,204,215,217,224,226,267,270,291,308,318].contains (Int.ofNat i + disp)

def edgeOk (i : Nat) (w : BitVec 32) : Bool :=
  let next := decide (i + 1 < 324)
  match decode w with
  | .b imm => targetOk i imm.toInt
  | .bCond imm _ => next && targetOk i imm.toInt
  | .ret _ => false
  | .unsupported _ => next &&
    (if w == 0xd4000001 then [144,171,198,213,219,235,252,268,274,280,315,320].contains i
     else (i == 183 && w == 0x94000090) || (i == 284 && w == 0x9400009d) ||
          (i == 286 && w == 0xf9420b61) || (i == 289 && w == 0x9400006f))
  | _ => next

def directEdges : Prop :=
  Cell.TickLoopAarch64.words.length = 187 ∧
  (Cell.TickLoopAarch64.words.zipIdx 137).all (fun p => edgeOk p.2 p.1) = true

-- Any pure instruction stretch preserves both base pointers. Does not infer
-- the address of a load merely from the value of its base register.
def arenaBases : Prop :=
  ∀ n s t log, run loopEnv n s = .ok (t, log) →
    t.getX 26 = s.getX 26 ∧ t.getX 27 = s.getX 27

def oneWord (store : Bool) (addr : BitVec 64) (e : Event) : Prop :=
  e.acc = none ∨ e.acc = some ⟨store, addr, 4⟩

def acceptArgs : Prop :=
  ∀ s : State, Runs loopEnv (oneWord false (s.getX 27#5 + 1176#64)) 6 (s.setPC (pcAt 229)) fun t =>
    atTrap t ∧ t.getX 8 = 242 ∧ t.getX 0 = s.getX 15#5 ∧ t.getX 1 = 0 ∧ t.getX 2 = 0 ∧
    t.getX 3 = (read32 s.mem (s.getX 27#5 + 1176#64)).setWidth 64 ∧ t.mem = s.mem

def addArgs : Prop :=
  ∀ s : State, Runs loopEnv (oneWord true (s.getX 27#5 + 1240#64)) 8 (s.setPC (pcAt 244)) fun t =>
    atTrap t ∧ t.getX 8 = 21 ∧ t.getX 0 = s.getX 19#5 ∧ t.getX 1 = 1 ∧ t.getX 2 = s.getX 0#5 ∧
    t.getX 3 = s.getX 27#5 + 1232#64 ∧ t.getX 14 = s.getX 0#5 ∧
    t.mem = write32 s.mem (s.getX 27#5 + 1240#64) ((s.getX 0#5).setWidth 32)

def overflowClose : Prop :=
  ∀ s : State, quietTo 1 (s.setPC (pcAt 267)) fun t =>
    closeArgs t (s.getX 0#5) ∧ t.mem = s.mem ∧
    ∀ r : BitVec 64, quietTo 1 (resume t r t.mem) fun u => u.pc = pcAt 226 ∧ u.getX 24 = s.getX 24

def freeTick : Prop :=
  ∀ s : State, Runs loopEnv (oneWord true (s.getX 12#5)) 3 (s.setPC (pcAt 321)) fun u =>
    u.pc = pcAt 291 ∧ u.mem = write32 s.mem (s.getX 12#5) 0#32 ∧
    u.getX 24#5 = (s.getW 24#5 - 1#32).setWidth 64

def freeClient : Prop :=
  ∀ s : State, Runs loopEnv (oneWord true (s.getX 26#5 + (s.getX 28#5 <<< 4))) 4
    (s.setPC (pcAt 220)) fun u =>
    u.pc = pcAt 149 ∧ u.mem = write32 s.mem (s.getX 26#5 + (s.getX 28#5 <<< 4)) 0#32 ∧
    u.getX 24#5 = (s.getW 24#5 - 1#32).setWidth 64

-- Start after the accept error branch. Check the cap independently of K-nofile.
def capFull : Prop :=
  ∀ s : State, 43000 ≤ (s.getX 24#5).toNat →
    quietTo 4 (s.setPC (pcAt 238)) fun t => closeArgs t (s.getX 0#5) ∧ t.getX 24#5 = s.getX 24#5

def capSpace : Prop :=
  ∀ s : State, (s.getX 24#5).toNat < 43000 → (s.getX 0#5).toNat < 43064 →
    quietTo 6 (s.setPC (pcAt 238)) fun t =>
      t.pc = pcAt 244 ∧ t.getX 0#5 = s.getX 0#5 ∧ t.getX 24#5 = s.getX 24#5

def slotWrites (p : BitVec 64) (e : Event) : Prop :=
  e.acc = none ∨ e.acc = some ⟨true, p, 4⟩ ∨ e.acc = some ⟨true, p + 4#64, 4⟩ ∨
  e.acc = some ⟨true, p + 8#64, 4⟩ ∨ e.acc = some ⟨true, p + 12#64, 4⟩

def allocSlot : Prop :=
  ∀ s : State,
    let p := s.getX 26#5 + (s.getX 14#5 <<< 4)
    Runs loopEnv (slotWrites p) 9 (s.setPC (pcAt 253)) fun t =>
      t.pc = pcAt 262 ∧ t.getX 24#5 = s.getX 24#5 + 1#64 ∧
      t.mem = write32 (write32 (write32 (write32 s.mem p 1#32)
        (p + 4#64) 0#32) (p + 8#64) 0#32) (p + 12#64) 0#32

def countArgs : Prop :=
  ∀ s : State, quietTo 3 (s.setPC (pcAt 281)) fun t =>
    t.pc = pcAt 284 ∧ t.getX 0#5 = s.getX 26#5 ∧ t.getX 1#5 = s.getX 27#5 + 1024#64 ∧
    t.getX 2#5 = s.getX 25#5 ∧ t.mem = s.mem ∧ t.getX 25#5 = s.getX 25#5

def tableFits : Prop :=
  ∀ f : Nat, f < 43064 → 8192 + 16 * f + 16 ≤ 1060864

-- Lift the register proof through the actual syscall relation. Quantifying
-- over replies alone would be vacuous if no short reply were possible, so
-- also construct the EAGAIN transition for every entry state.
def slowDrop : Prop :=
  ∀ (s : State) (fds watched : List Nat),
    quietTo 7 (s.setPC (pcAt 308)) fun t =>
      let fd := (s.getX 16).toNat
      let bytes := payload s (s.getX 27 + 1088).toNat 47
      request t = .sendto fd bytes ∧
      (∃ u, svc fds watched t ⟨.sendto fd bytes, .err 11⟩ u) ∧
      ∀ ev u, svc fds watched t ev u → resultX ev.ret ≠ 47#64 →
        quietTo 4 u fun v => atTrap v ∧ request v = .close fd ∧ v.mem = s.mem

/-! Control projection. The three calls and one LDR X are not admitted by the
pure ISA model. For this projection only, havoc *every* register and memory at
each of the four sites on return. Returning to the next word is a boundary
obligation, not a proof of the call. No assumption about x8 even at those sites.
Likewise allow arbitrary kernel memory and result on return from a trap. -/
def externalWord (w : BitVec 32) : Bool :=
  [0x94000090, 0x9400009d, 0x9400006f, 0xf9420b61].contains w

def controlStep (s t : State) : Prop :=
  (∃ a, IlkLean.A64.step loopEnv s = .ok (t, a)) ∨
  ((atTrap s ∨ ∃ w, fetch loopEnv s.pc = some w ∧ externalWord w = true) ∧ t.pc = s.pc + 4)

def reachablePC : Nat → State → Prop
  | 0, s => s.pc = pcAt 137
  | n + 1, t => ∃ s, reachablePC n s ∧ controlStep s t

def syscallNumber (x : BitVec 64) : Bool :=
  [22, 21, 242, 63, 206, 57, 113].contains x

-- Check at the trap, not after a hypothetical return from exit.
def noExit : Prop :=
  ∀ n s, reachablePC n s →
    (fetch loopEnv s.pc).isSome = true ∧ (atTrap s → syscallNumber (s.getX 8) = true)

-- Even with arbitrary values returned by the external boundaries there is
-- no path into a send that bypasses the nonblocking flag setup.
def nonblockingSend : Prop :=
  ∀ n s, reachablePC n s → atTrap s → s.getX 8 = 206 → s.getX 3 = 16448

def trapReturn : Prop :=
  ∀ fds watched s ev t, svc fds watched s ev t →
    controlStep s t ∧ kernelStep fds ev = true ∧ t.getX 26 = s.getX 26 ∧ t.getX 27 = s.getX 27

-- No stuck pure instruction in the total-memory model. At an external
-- boundary we prove that it is identified, not that it returns.
def controlProgress : Prop :=
  ∀ n s, reachablePC n s →
    (∃ t a, IlkLean.A64.step loopEnv s = .ok (t, a)) ∨
    atTrap s ∨ ∃ w, fetch loopEnv s.pc = some w ∧ externalWord w = true

-- Exact-word extensions, not general BL/LDR decoders. A completed call must
-- exhibit a first return from the embedded body; existence is a separate goal.
def bodyRun (s t : State) (delta : BitVec 64) (body : List (BitVec 32)) : Prop :=
  let base := s.pc + delta
  ∃ k log, Returns ⟨base, body, allowAll⟩ ((s.setX 30 (s.pc + 4)).setPC base) k t log

def seconds (m : Mem) (p : BitVec 64) : BitVec 64 :=
  read32 m (p + 4) ++ read32 m p

def boundary (s t : State) (w : BitVec 32) : Prop :=
  match w with
  | 0x94000090 => bodyRun s t (4 * 144) Cell.TickLoopAarch64.parseBody
  | 0x9400009d => bodyRun s t (4 * 157) Cell.TickLoopAarch64.slotsBody
  | 0x9400006f => bodyRun s t (4 * 111) Cell.TickLoopAarch64.renderBody
  | 0xf9420b61 => t = (s.setX 1 (seconds s.mem (s.getX 27#5 + 1040#64))).next
  | _ => False

def internalStep (s t : State) : Prop :=
  (∃ a, IlkLean.A64.step loopEnv s = .ok (t, a)) ∨
  ∃ w, fetch loopEnv s.pc = some w ∧ boundary s t w

def watchAfter (ep : Nat) (ws : List Nat) (ev : IlkLean.Linux.Step) : List Nat :=
  match ev.call, ev.ret with
  | .epollAdd e f, .ok 0 => if e = ep then f :: ws else ws
  | .close f, _ => ws.filter (fun g => g != f)
  | _, _ => ws

-- One unit per loop instruction (one completed BL counts as one). No
-- obligations on which calls occur, what bytes they send, or client count.
def prefixRun (ep : Nat) : Nat → List Nat → List Nat → State → Trace → State → Prop
  | 0, _, _, s, tr, t => tr = [] ∧ t = s
  | n + 1, fs, ws, s, tr, t =>
    ∃ u, (internalStep s u ∧ prefixRun ep n fs ws u tr t) ∨
      ∃ ev rest, tr = ev :: rest ∧ svc fs ws s ev u ∧
        prefixRun ep n (stepOpen fs ev) (watchAfter ep ws ev) u rest t

def prefixSafety : Prop :=
  ∀ ep n fs ws s tr t, s.pc = pcAt 137 → prefixRun ep n fs ws s tr t →
    kernelOk fs tr = true ∧ (fetch loopEnv t.pc).isSome = true ∧
    (atTrap t → syscallNumber (t.getX 8) = true ∧ (t.getX 8 = 206 → t.getX 3 = 16448))

def parseArgs : Prop :=
  ∀ s : State, quietTo 4 (s.setPC (pcAt 179)) fun t =>
    t.pc = pcAt 183 ∧ t.getX 0#5 = s.getX 12#5 + 4#64 ∧ t.getX 1#5 = s.getX 12#5 + 8#64 ∧
    t.getX 2#5 = s.getX 27#5 + 4096#64 ∧ t.getX 3#5 = s.getX 0#5 ∧ t.mem = s.mem

def promote : Prop :=
  ∀ s : State, Runs loopEnv (oneWord true (s.getX 12#5)) 3 (s.setPC (pcAt 201)) fun t =>
    t.pc = pcAt 149 ∧ t.mem = write32 s.mem (s.getX 12#5) 2#32 ∧ t.getX 24#5 = s.getX 24#5

def renderArgs : Prop :=
  ∀ s : State, quietTo 1 (s.setPC (pcAt 285)) fun u =>
    fetch loopEnv u.pc = some 0xf9420b61 ∧
    ∀ v, boundary u v 0xf9420b61 →
    Runs loopEnv (oneWord false (s.getX 27#5 + 1024#64)) 2 v fun t =>
      t.pc = pcAt 289 ∧ t.getX 0#5 = s.getX 27#5 + 1088#64 ∧
      t.getX 1#5 = seconds s.mem (s.getX 27#5 + 1040#64) ∧
      t.getX 2#5 = (read32 s.mem (s.getX 27#5 + 1024#64)).setWidth 64 ∧ t.mem = s.mem

def loadedClock : Prop :=
  ∀ fs ws s sec m, request s = .clockGettime → kernelReply fs ws s (.time sec) m →
    (seconds m (s.getX 1)).toNat = sec ∧ sec < 2 ^ 63

def highWater : Prop :=
  ∀ s : State, (s.getX 14#5).toNat < 43064 → (s.getX 25#5).toNat ≤ 43064 →
    ∃ n, quietTo n (s.setPC (pcAt 262)) fun t =>
      t.pc = pcAt 226 ∧ t.mem = s.mem ∧ t.getX 24#5 = s.getX 24#5 ∧
      (t.getX 25#5).toNat = max (s.getX 25#5).toNat ((s.getX 14#5).toNat + 1) ∧
      (t.getX 25#5).toNat ≤ 43064

-- Entry witness and universal first-call check. No premise about correctness
-- of the request, validity of the trace or the availability of a reply.
def firstWait : Prop :=
  ∀ (s : State) (lsts : List Nat) (tmr : Nat),
    let ep := (s.getX 19).toNat
    let fs := lsts ++ [ep, tmr]
    let ws := tmr :: lsts
    ∃ t, prefixRun ep 7 fs ws (s.setPC (pcAt 137)) [] t ∧ atTrap t ∧
      request t = .epollWait ep 64 ∧ t.getX 1 = s.getX 27 ∧
      (∃ u, svc fs ws t ⟨.epollWait ep 64, .err 4⟩ u) ∧
      ∀ ev u, svc fs ws t ev u →
        prefixRun ep 8 fs ws (s.setPC (pcAt 137)) [ev] u ∧
        follows 43000 exact lsts ep tmr [] [ev] = true

-- Byte permissions, not a filter on successful execution. Only actual ELF
-- contents may be read as literals; page rounding gives no extra permission.
def writable (a : Nat) : Prop := 0x10000000 ≤ a ∧ a < 269496320
def readable (a : Nat) : Prop := writable a ∨ (0x4000e8 ≤ a ∧ a < 0x400a30)
def mapped (log : List Access) : Prop :=
  (∀ a, loaded log a → readable a) ∧ (∀ a, stored log a → writable a)

def callEntry (s : State) (site target : Nat) : State :=
  (s.setX 30#5 (pcAt (site + 1))).setPC (pcAt target)

-- Require existence and the result of *every* first return. Q includes the
-- exact frame, which is stronger than just staying within the two mappings.
def completes (s : State) (site target : Nat) (body : List (BitVec 32))
    (Q : State → List Access → Prop) : Prop :=
  let entry := callEntry s site target
  let env : Env := ⟨pcAt target, body, allowAll⟩
  (∃ k t log, Returns env entry k t log ∧ internalStep (s.setPC (pcAt site)) t) ∧
  ∀ k t log, Returns env entry k t log →
    mapped log ∧ t.pc = pcAt (site + 1) ∧ t.sp = s.sp ∧
    (∀ r, 19 ≤ r → r ≤ 28 → t.xn r = s.xn r) ∧ Q t log

def parseImage (s : State) : Prop :=
  ∀ i, i < 16 → s.byteAt (0x400718 + i) =
    (Cell.TickLoopAarch64.parseBody.getD (69 + i / 4) 0).extractLsb' (8 * (i % 4)) 8

def renderImage (s : State) : Prop :=
  ∀ j, j < 12 → s.wordAt (0x40079c + 4 * j) = Cell.TickLoopAarch64.renderBody.getD (29 + j) 0

def parseProgress : Prop :=
  ∀ (s : State) (fd : Nat), 269496320 ≤ s.sp.toNat → parseImage s → fd < 43064 →
    (s.xn 0).toNat = 268443652 + 16 * fd → (s.xn 1).toNat = 268443656 + 16 * fd →
    (s.xn 2).toNat = 268439552 → (s.xn 3).toNat ≤ 4096 →
    completes s 183 327 Cell.TickLoopAarch64.parseBody fun t log =>
      tick.parse.footprint (s.xn 0).toNat (s.xn 1).toNat (s.xn 2).toNat (s.xn 3).toNat
        0x400718 (loaded log) (stored log) s.byteAt t.byteAt ∧
      tick.parse.functional (s.xn 0).toNat (s.xn 1).toNat (s.xn 2).toNat (s.xn 3).toNat
        s.wordAt t.wordAt s.byteAt

def countProgress : Prop :=
  ∀ s : State, 269496320 ≤ s.sp.toNat → (s.xn 0).toNat = 268443648 →
    (s.xn 1).toNat = 268436480 → (s.xn 2).toNat ≤ 43064 →
    completes s 284 441 Cell.TickLoopAarch64.slotsBody fun t log =>
      tick.slots.footprint 268443648 268436480 (s.xn 2).toNat (loaded log) (stored log) s.byteAt t.byteAt ∧
      tick.slots.functional 268443648 268436480 (s.xn 2).toNat s.wordAt t.wordAt

def renderProgress : Prop :=
  ∀ s : State, 269496320 ≤ s.sp.toNat → renderImage s → (s.xn 0).toNat = 268436544 →
    completes s 289 400 Cell.TickLoopAarch64.renderBody fun t log =>
      tick.render.footprint 268436544 0x40079c (loaded log) (stored log) s.byteAt t.byteAt ∧
      tick.render.functional 268436544 (s.xn 1).toNat (s.xn 2).toNat t.byteAt

-- The bases survive even a completed call on arguments outside its contract.
def prefixBases : Prop :=
  ∀ ep n fs ws s tr t, prefixRun ep n fs ws s tr t →
    t.getX 26 = s.getX 26 ∧ t.getX 27 = s.getX 27

-- Check raw registers, before request can classify malformed calls as other.
-- Require the null optional arguments too, so no second buffer is implicit.
def userBuffers (s : State) : Prop :=
  let p := (s.getX 1).toNat
  let n := (s.getX 2).toNat
  let d := (s.getX 3).toNat
  match (s.getX 8).toNat with
  | 22 => 0x10000000 ≤ p ∧ p + 16 * n ≤ 269496320 ∧ s.getX 4 = 0
  | 21 => 0x10000000 ≤ d ∧ d + 16 ≤ 269496320
  | 242 => p = 0 ∧ n = 0
  | 63 => 0x10000000 ≤ p ∧ p + n ≤ 269496320
  | 206 => s.getX 4 = 0 ∧ s.getX 5 = 0 ∧
      ((0x10000000 ≤ p ∧ p + n ≤ 269496320) ∨ (0x4000e8 ≤ p ∧ p + n ≤ 0x400a30))
  | 57 => True
  | 113 => 0x10000000 ≤ p ∧ p + 16 ≤ 269496320
  | _ => False

def secondsAccess : Prop :=
  ∀ ep n fs ws s tr t, s.getX 27 = 0x10000000 → prefixRun ep n fs ws s tr t →
    t.pc = pcAt 286 →
    (∀ i : Nat, i < 8 → writable ((t.getX 27).toNat + 1040 + i)) ∧
    ∃ u, internalStep t u ∧ u.pc = pcAt 287 ∧ u.mem = t.mem ∧ u.getX 1 = seconds t.mem 0x10000410

def kernelBuffers : Prop :=
  ∀ ep n fs ws s tr t, s.pc = pcAt 137 → s.getX 27 = 0x10000000 →
    prefixRun ep n fs ws s tr t → atTrap t → userBuffers t

def closeClientArgs : Prop :=
  ∀ s : State, quietTo 2 (s.setPC (pcAt 217)) fun t => closeArgs t (s.getX 28#5)

def closeTickArgs : Prop :=
  ∀ s : State, quietTo 2 (s.setPC (pcAt 318)) fun t => closeArgs t (s.getX 16#5)

def acceptIndex : Prop :=
  ∀ s : State, quietTo 4 (s.setPC (pcAt 229)) fun t => t.getX 9#5 = 294#64

def addIndex : Prop :=
  ∀ s : State, quietTo 2 (s.setPC (pcAt 244)) fun t => t.getX 9#5 = 310#64

def renderIndex : Prop :=
  ∀ s : State, quietTo 1 (s.setPC (pcAt 287)) fun t => t.getX 9#5 = 256#64

def arenaWord (s : State) (store : Bool) (addr : Nat) : Prop :=
  (∀ i, i < 4 → writable (addr + i)) ∧
  ∃ u, IlkLean.A64.step loopEnv s = .ok (u, some ⟨store, BitVec.ofNat 64 addr, 4⟩)

def fixedAccess : Prop :=
  ∀ ep n fs ws s tr t, s.pc = pcAt 137 → s.getX 27 = 0x10000000 →
    prefixRun ep n fs ws s tr t →
    (t.pc = pcAt 233 → arenaWord t false 268436632) ∧
    (t.pc = pcAt 246 → arenaWord t true 268436696) ∧
    (t.pc = pcAt 288 → arenaWord t false 268436480)

-- Even a malformed accept reply cannot get past the unsigned fd guard.
def prefixWater : Prop :=
  ∀ ep n fs ws s tr t, s.pc = pcAt 137 → s.getX 25 = 0 →
    prefixRun ep n fs ws s tr t →
    (t.getX 25).toNat ≤ 43064 ∧
    (t.pc = pcAt 244 → (t.getX 0).toNat < 43064) ∧
    (t.pc = pcAt 253 → (t.getX 14).toNat < 43064)

def prefixSP : Prop :=
  ∀ ep n fs ws s tr t, prefixRun ep n fs ws s tr t → t.sp = s.sp

def reachableCount : Prop :=
  ∀ ep n fs ws s tr t, s.pc = pcAt 137 → s.getX 25 = 0 →
    s.getX 26 = 268443648 → s.getX 27 = 268435456 → 269496320 ≤ s.sp.toNat →
    prefixRun ep n fs ws s tr t → t.pc = pcAt 284 →
    (t.xn 2).toNat = (t.xn 25).toNat ∧ (t.xn 2).toNat ≤ 43064 ∧
    completes t 284 441 Cell.TickLoopAarch64.slotsBody fun u log =>
      tick.slots.footprint 268443648 268436480 (t.xn 25).toNat (loaded log) (stored log) t.byteAt u.byteAt ∧
      tick.slots.functional 268443648 268436480 (t.xn 25).toNat t.wordAt u.wordAt

def reachableAllocation : Prop :=
  ∀ ep n fs ws s tr t, s.pc = pcAt 137 → s.getX 25 = 0 → s.getX 26 = 268443648 →
    prefixRun ep n fs ws s tr t → t.pc = pcAt 253 →
    let p := 268443648 + 16 * (t.getX 14).toNat
    Runs loopEnv (fun e => ∀ a, e.acc = some a →
      a.store = true ∧ p ≤ a.addr.toNat ∧ a.addr.toNat + a.bytes ≤ p + 16 ∧
      ∀ i, i < a.bytes → writable (a.addr.toNat + i)) 9 t fun u =>
        u.pc = pcAt 262 ∧ u.getX 24 = t.getX 24 + 1

def constantByte (a : Nat) : Prop :=
  (0x4000e8 ≤ a ∧ a < 0x400a30) ∨ (268436632 ≤ a ∧ a < 268436636) ∨
  (268436688 ≤ a ∧ a < 268436692) ∨ (268436700 ≤ a ∧ a < 268436704)

def unchanged (s t : State) : Prop :=
  ∀ a, constantByte a → t.byteAt a = s.byteAt a

def literals (s : State) : Prop :=
  parseImage s ∧ renderImage s ∧ s.wordAt 268436632 = 526336 ∧
  s.wordAt 268436688 = 8193 ∧ s.wordAt 268436700 = 0

def ready (s : State) : Prop :=
  s.pc = pcAt 137 ∧ s.getX 25 = 0 ∧ s.getX 26 = 268443648 ∧ s.getX 27 = 268435456 ∧
  269496320 ≤ s.sp.toNat ∧ literals s

-- No premise about which syscall the loop issues. Even the ADD data word
-- must match x2 before Linux's reply convention gives a frame.
def replyFrame : Prop :=
  ∀ ep n fs ws s tr t, s.pc = pcAt 137 → s.getX 25 = 0 → s.getX 27 = 268435456 →
    prefixRun ep n fs ws s tr t → literals t → atTrap t →
    (∀ nr, request t ≠ .other nr) ∧ ∀ ds watches ev u, svc ds watches t ev u → unchanged t u

def indexedAccess : Prop :=
  ∀ ep n fs ws s tr t, ready s → prefixRun ep n fs ws s tr t →
    unchanged s t ∧ literals t ∧
    ∀ u a, IlkLean.A64.step loopEnv t = .ok (u, some a) →
      ∀ i, i < a.bytes → writable (a.addr.toNat + i)

def reachableParse : Prop :=
  ∀ ep n fs ws s tr t, ready s → prefixRun ep n fs ws s tr t → t.pc = pcAt 183 →
    let fd := (t.xn 28).toNat
    fd < 43064 ∧ (t.xn 0).toNat = 268443652 + 16 * fd ∧ (t.xn 1).toNat = 268443656 + 16 * fd ∧
    (t.xn 2).toNat = 268439552 ∧ 0 < (t.xn 3).toNat ∧ (t.xn 3).toNat ≤ 4096 ∧
    completes t 183 327 Cell.TickLoopAarch64.parseBody fun u log =>
      tick.parse.footprint (t.xn 0).toNat (t.xn 1).toNat (t.xn 2).toNat (t.xn 3).toNat
        0x400718 (loaded log) (stored log) t.byteAt u.byteAt ∧
      tick.parse.functional (t.xn 0).toNat (t.xn 1).toNat (t.xn 2).toNat (t.xn 3).toNat
        t.wordAt u.wordAt t.byteAt

def reachableRender : Prop :=
  ∀ ep n fs ws s tr t, ready s → prefixRun ep n fs ws s tr t → t.pc = pcAt 289 →
    (t.xn 0).toNat = 268436544 ∧
    completes t 289 400 Cell.TickLoopAarch64.renderBody fun u log =>
      tick.render.footprint 268436544 0x40079c (loaded log) (stored log) t.byteAt u.byteAt ∧
      tick.render.functional 268436544 (t.xn 1).toNat (t.xn 2).toNat u.byteAt

-- Open generations are independent of epoll registration. A new accept
-- replaces all earlier history for that number; close retires even on errno.
def generations : Prop :=
  ∀ ls ep tm h f, (ls ++ [ep, tm]).Nodup → kernelOk (ls ++ [ep, tm]) h = true →
    let fs := openAfter (ls ++ [ep, tm]) h
    let cs := clients ls ep tm h
    cs.Nodup ∧ (f ∈ cs ↔ isConn h f = true) ∧
    (∀ l, f ∉ fs → clients ls ep tm (h ++ [⟨.accept4 l, .ok f⟩]) = f :: cs ∧
      afterAccept f (h ++ [⟨.accept4 l, .ok f⟩]) = some []) ∧
    (∀ r, clients ls ep tm (h ++ [⟨.close f, r⟩]) = cs.erase f)

def slotMode (m : Mem) (f : Nat) : Nat :=
  (read32 m (BitVec.ofNat 64 (268443648 + 16*f))).toNat

def vacantStart (s : State) : Prop :=
  ready s ∧ s.getX 24 = 0 ∧ ∀ f, f < 43064 → slotMode s.mem f = 0

def enrolled (m : Mem) (cs : List Nat) : Prop :=
  (∀ f, f ∈ cs → f < 43064) ∧
  ∀ f, f < 43064 → (f ∈ cs → slotMode m f = 1 ∨ slotMode m f = 2) ∧
    (f ∉ cs → slotMode m f = 0)

def settled (m : Mem) (x : Nat) (cs : List Nat) : Prop :=
  x = cs.length ∧ x ≤ 43000 ∧ enrolled m cs

-- Between accept and the mode store, the extra fd has no occupied slot.
-- After that store it is enrolled but x24 still lags until word 261.
def admitting (m : Mem) (x : Nat) (cs : List Nat) (f : Nat) : Prop :=
  ∃ old, cs = f :: old ∧ f < 43064 ∧ settled m x old

def retiring (m : Mem) (x : Nat) (cs : List Nat) (f : Nat) : Prop :=
  ∃ old, old.Nodup ∧ f ∈ old ∧ cs = old.erase f ∧ settled m x old

def modeTransitions : Prop :=
  ∀ m x cs f (p : BitVec 64), p.toNat = 268443648 + 16*f →
    (admitting m x cs f → x < 43000 → settled (write32 m p 1) (x+1) cs) ∧
    (settled m x cs → f ∈ cs → settled (write32 m p 2) x cs) ∧
    (retiring m x cs f → 0 < x ∧ x ≤ 43000 ∧ settled (write32 m p 0) (x-1) cs)

def accepted (m : Mem) (x : Nat) (cs : List Nat) (r : BitVec 64) : Prop :=
  ((r.setWidth 32).toInt < 0 ∧ settled m x cs) ∨
  (0 ≤ (r.setWidth 32).toInt ∧ admitting m x cs r.toNat)

def clearing (m : Mem) (x : Nat) (cs : List Nat) : Prop :=
  0 < x ∧ x ≤ 43000 ∧ settled m (x-1) cs

def balance (i : Nat) (s : State) (cs : List Nat) : Prop :=
  let x := (s.getX 24#5).toNat
  if i = 236 ∨ i = 237 then accepted s.mem x cs (s.getX 0#5)
  else if (238 ≤ i ∧ i ≤ 244) ∨ i = 267 ∨ i = 268 then admitting s.mem x cs (s.getX 0#5).toNat
  else if 245 ≤ i ∧ i ≤ 255 then admitting s.mem x cs (s.getX 14#5).toNat
  else if 256 ≤ i ∧ i ≤ 261 then settled s.mem (x+1) cs
  else if i = 220 ∨ i = 221 then retiring s.mem x cs (s.getX 28#5).toNat
  else if i = 321 then retiring s.mem x cs (s.getX 16#5).toNat
  else if i = 222 ∨ i = 322 then clearing s.mem x cs
  else settled s.mem x cs

def liveBalance : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep, tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep, tm]) ws s tr t →
    (t.getX 24#5).toNat ≤ 43000 ∧ AtMostN 43000 ls ep tm tr ∧
    ∀ i, 137 ≤ i → i < 324 → t.pc = pcAt i → balance i t (clients ls ep tm tr)

-- This counts mode 2 among the trace's live generations. Identifying those
-- generations with Tick.served additionally needs the parser/send invariant.
def modeClients (s : State) (cs : List Nat) : List Nat :=
  cs.filter (fun f => (s.wordAt (268443648 + 16*f)).toNat == 2)

def countLive : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep, tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep, tm]) ws s tr t → t.pc = pcAt 284 →
    let cs := clients ls ep tm tr
    (∀ f, f ∈ cs → f < (t.xn 25).toNat) ∧
    (modeClients t cs).length ≤ (t.xn 24).toNat ∧
    completes t 284 441 Cell.TickLoopAarch64.slotsBody fun u _ =>
      (u.wordAt 268436480).toNat = (modeClients t cs).length

-- The cap+1 allowance is only for the overflow close. An excess client
-- cannot be enrolled, and no intervening syscall may target another fd.
def excessClose : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep, tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep, tm]) ws s tr t → atTrap t →
    43000 < (clients ls ep tm tr).length →
    ∃ f old, clients ls ep tm tr = f :: old ∧ f ∉ old ∧ slotMode t.mem f = 0 ∧
      (t.xn 24).toNat = 43000 ∧ t.pc = pcAt 268 ∧ request t = .close f

-- Serving correspondence
def serviceStart (s : State) (tm : Nat) : Prop :=
  vacantStart s ∧ (s.getX 20#5).toNat = tm ∧ payload s 0x400804 449 = Tick.head

def field (m : Mem) (f off : Nat) : BitVec 32 :=
  read32 m (BitVec.ofNat 64 (268443648 + 16*f + off))

def waitingAt (m : Mem) (h : Trace) (f lag : Nat) : Prop :=
  tick.parse.stOf (field m f 4) = feed start (got h f) ∧ verdictOf h f = pending ∧
  (field m f 12).toNat < A ∧ age h f = (field m f 12).toNat + lag

-- A single generation, independently of the choice of chunk boundaries.
def generationIO : Prop :=
  ∀ h f, isConn h f = true →
    (∀ n bs, let u := h ++ [⟨.read f n,.bytes bs⟩]
             feed start (got u f) = feed (feed start (got h f)) bs ∧
             age u f = age h f ∧ hungUp u f = (hungUp h f || bs.isEmpty)) ∧
    (∀ sec, let u := h ++ [⟨.clockGettime,.time sec⟩]
            age u f = age h f + 1 ∧ served u f = served h f ∧ got u f = got h f) ∧
    (∀ b r, let u := h ++ [⟨.sendto f b,r⟩]
            served u f = true ↔ r = .ok b.length ∧ (served h f = true ∨
              (sendsTo f (connSteps h f) = [] ∧ b = Tick.head ∧
               verdictOf h f = serve ∧ hungUp h f = false)))

-- Local transfer across the actual parse BL. Its input may be any packed
-- state and any payload; the run supplies the register and address bounds.
def parseTransfer : Prop :=
  ∀ ep n fs ws s tr t, ready s → prefixRun ep n fs ws s tr t → t.pc = pcAt 183 →
    let f := (t.xn 28).toNat
    let bs := payload t 268439552 (t.xn 3).toNat
    let st := feed (tick.parse.stOf (field t.mem f 4)) bs
    completes t 183 327 Cell.TickLoopAarch64.parseBody fun u _ =>
      tick.parse.stOf (field u.mem f 4) = st ∧ (field u.mem f 8).toNat = verdict st ∧
      ∀ g, g < 43064 → field u.mem g 12 = field t.mem g 12 ∧
        (g ≠ f → field u.mem g 4 = field t.mem g 4)

-- The last read is a read of this generation, not a convenient byte
-- sequence postulated at the call. No parser-state hypothesis here.
def parseInput : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep, tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep, tm]) ws s tr t → t.pc = pcAt 183 →
    let f := (t.xn 28).toNat
    let bs := payload t 268439552 (t.xn 3).toNat
    ∃ h, tr = h ++ [⟨.read f 4096,.bytes bs⟩] ∧ isConn h f = true ∧
      feed start (got tr f) = feed (feed start (got h f)) bs ∧
      age tr f = age h f

def countClock : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep, tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep, tm]) ws s tr t → t.pc = pcAt 284 →
    ∃ h sec, tr = h ++ [⟨.clockGettime,.time sec⟩] ∧
      clients ls ep tm tr = clients ls ep tm h ∧
      ∀ f, f ∈ clients ls ep tm h → age tr f = age h f + 1 ∧
        served tr f = served h f ∧ got tr f = got h f

def ageBlock : Prop :=
  ∀ (s : State), s.getX 9#5 = 3 →
    let p := s.getX 12#5 + 12#64
    let w := ((read32 s.mem p).setWidth 64 + 1#64).setWidth 32
    (read32 s.mem p).toNat < A →
    Runs loopEnv (fun e => oneWord false p e ∨ oneWord true p e)
      5 (s.setPC (pcAt 302)) fun t =>
        t.pc = (if w.toNat < 5 then pcAt 291 else pcAt 307) ∧ t.mem = write32 s.mem p w

-- A waiting client's transition at the tick cursor. The age in memory
-- still describes the pre-clock trace; the machine advances it once.
def ageTransition : Prop :=
  ∀ (s : State) (h : Trace) (f sec : Nat),
    isConn h f = true → f < 43064 → waitingAt s.mem h f 0 →
    s.getX 9#5 = 3 → (s.getX 12#5).toNat = 268443648 + 16*f →
    let tr := h ++ [⟨.clockGettime,.time sec⟩]
    waitingAt s.mem tr f 1 ∧
    Runs loopEnv (fun e => oneWord false (s.getX 12#5 + 12#64) e ∨ oneWord true (s.getX 12#5 + 12#64) e)
      5 (s.setPC (pcAt 302)) fun t =>
        (field t.mem f 12).toNat = age tr f ∧
        (age tr f < A → t.pc = pcAt 291 ∧ waitingAt t.mem tr f 0) ∧
        (A ≤ age tr f → t.pc = pcAt 307 ∧ age tr f = A) ∧
        (∀ g, g < 43064 → g ≠ f → field t.mem g 12 = field s.mem g 12)

def dispatch (s : State) (f v : Nat) : Prop :=
  let target := if v = pending then 149 else if v = serve then 191 else if v = notFound then 206 else 217
  let fuel := if v = pending then 5 else if v = serve then 7 else 9
  Runs loopEnv (oneWord false (BitVec.ofNat 64 (268443648 + 16*f + 8))) fuel s fun t =>
    t.pc = pcAt target ∧ t.mem = s.mem ∧ (t.getX 28#5).toNat = f

def verdictPath : Prop :=
  ∀ (s : State) (f v : Nat), f < 43064 → (s.getX 28#5).toNat = f → s.getX 26#5 = 268443648#64 →
    (field s.mem f 8).toNat = v → v ≤ 3 → dispatch (s.setPC (pcAt 184)) f v

def parseDispatch : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep, tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep, tm]) ws s tr t → t.pc = pcAt 183 →
    let f := (t.xn 28).toNat
    let bs := payload t 268439552 (t.xn 3).toNat
    let v := verdict (feed (tick.parse.stOf (field t.mem f 4)) bs)
    completes t 183 327 Cell.TickLoopAarch64.parseBody fun u _ =>
      dispatch u f v ∧
      ∀ h, tr = h ++ [⟨.read f 4096,.bytes bs⟩] → isConn h f = true →
        tick.parse.stOf (field t.mem f 4) = feed start (got h f) →
        tick.parse.stOf (field u.mem f 4) = feed start (got tr f) ∧ v = verdictOf tr f

-- The trace changes at the syscall, not at the following mode store.
-- These are trace examples, not reachability claims about individual PCs.
def transientService : Prop :=
  let first := exTrace.take 7
  let extra := lateByte.take 9
  let slow := exTrace.take 10 ++ [⟨.sendto 6 (render 1765480000 1),.ok 46⟩]
  served (exTrace.take 6) 6 = false ∧ served first 6 = true ∧
  isConn extra 6 = true ∧ served extra 6 = false ∧
  isConn slow 6 = true ∧ served slow 6 = false ∧
  kernelOk [3,4,5] slow = true ∧ follows 43000 exact [3] 4 5 [] slow = true

-- The image supplies the bytes, not a premise on the send request.
def headerAtSend : Prop :=
  ∀ ep n fs ws s tr t, ready s → payload s 0x400804 449 = Tick.head →
    prefixRun ep n fs ws s tr t → t.pc = pcAt 198 →
    let f := (t.getX 0).toNat
    request t = .sendto f Tick.head ∧
    ∀ ds watches ev u, svc ds watches t ev u → isConn tr f = true →
      sendsTo f (connSteps tr f) = [] →
      (served (tr ++ [ev]) f = true ↔
        u.getX 0 = 449#64 ∧ verdictOf tr f = serve ∧ hungUp tr f = false)

-- Every actual allocation, including reuse and a failed epoll ADD.
def freshAllocation : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep, tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep, tm]) ws s tr t → t.pc = pcAt 253 →
    let f := (t.getX 14#5).toNat
    let p := t.getX 26#5 + (t.getX 14#5 <<< 4)
    isConn tr f = true ∧ got tr f = [] ∧ age tr f = 0 ∧
    sendsTo f (connSteps tr f) = [] ∧ hungUp tr f = false ∧
    Runs loopEnv (slotWrites p) 9 t fun u =>
      u.pc = pcAt 262 ∧ slotMode u.mem f = 1 ∧ waitingAt u.mem tr f 0 ∧
      ∀ g, g < 43064 → g ≠ f → ∀ off, off ≤ 12 → field u.mem g off = field t.mem g off

-- In particular, a timer read cannot change a client's parser history,
-- even when a stale client event is processed after a descriptor reuse.
def setupSurvives : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep, tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep, tm]) ws s tr t →
    t.getX 20#5 = s.getX 20#5 ∧
    (∀ f, f ∈ ls ++ [ep,tm] → f ∈ openAfter (ls ++ [ep,tm]) tr ∧ isConn tr f = false) ∧
    ((s.getX 20#5).toNat = tm → t.pc = pcAt 274 →
      request t = .read tm 8 ∧ ∀ f, f ∈ clients ls ep tm tr → f ≠ tm)

-- History induction
def parserHistory : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep,tm]).Nodup → serviceStart s tm →
    prefixRun ep n (ls ++ [ep,tm]) ws s tr t → t.pc = pcAt 183 →
    let f := (t.xn 28).toNat
    let bs := payload t 268439552 (t.xn 3).toNat
    ∃ h, tr = h ++ [⟨.read f 4096,.bytes bs⟩] ∧ isConn h f = true ∧
      slotMode t.mem f = 1 ∧ waitingAt t.mem h f 0 ∧
      feed start (got tr f) = feed (tick.parse.stOf (field t.mem f 4)) bs

-- On the pre-clock side age is current. The count call sees the same slots,
-- one clock later, before the scan has incremented any waiting client's age.
def servingSnapshot : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep, tm]).Nodup → serviceStart s tm →
    prefixRun ep n (ls ++ [ep, tm]) ws s tr t → t.pc = pcAt 284 →
    ∃ before sec, tr = before ++ [⟨.clockGettime, .time sec⟩] ∧
      clients ls ep tm tr = clients ls ep tm before ∧
      (∀ f, f ∈ clients ls ep tm before →
        (slotMode t.mem f = 1 → waitingAt t.mem before f 0 ∧ waitingAt t.mem tr f 1) ∧
        (slotMode t.mem f = 2 ↔ served before f = true)) ∧
      modeClients t (clients ls ep tm tr) = (clients ls ep tm before).filter (served before) ∧
      completes t 284 441 Cell.TickLoopAarch64.slotsBody fun u _ =>
        (u.wordAt 268436480).toNat = tickCount ls ep tm before

def waitingFrontier : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep, tm]).Nodup → serviceStart s tm →
    prefixRun ep n (ls ++ [ep, tm]) ws s tr t →
    ∀ f, f ∈ clients ls ep tm tr → slotMode t.mem f = 1 →
      ((t.pc = pcAt 137 ∨ t.pc = pcAt 149 ∨ t.pc = pcAt 171 ∨ t.pc = pcAt 280) →
        waitingAt t.mem tr f 0) ∧
      (t.pc = pcAt 291 → waitingAt t.mem tr f (if f < (t.getX 15#5).toNat then 0 else 1))

-- Trace refinement
-- The loop compares the low 32 bits of the listener offset. Linux fds fit
-- in a signed int; the setup limit here is smaller still.
def traceStart (ls : List Nat) (ep tm : Nat) (s : State) : Prop :=
  serviceStart s tm ∧ (ls ++ [ep,tm]).Nodup ∧
  (s.getX 19#5).toNat = ep ∧
  ls = (List.range 8).map (fun i => (s.getX 21#5).toNat + i) ∧
  (∀ f, f ∈ ls ++ [ep,tm] → f < 43064) ∧
  payload s 0x4009c8 101 = notFoundResponse

def exactScan : Prop :=
  ∀ ls ep tm s n tr t, traceStart ls ep tm s →
    prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) s tr t →
    (t.pc = pcAt 315 →
      let f := (t.getX 16#5).toNat
      ∃ b, request t = .sendto f b ∧ owesChunk tr f = true ∧
        tickChunkOk exact ls ep tm tr b = true) ∧
    ((t.pc = pcAt 144 ∨ t.pc = pcAt 274) → ∀ f, owesChunk tr f = false)

def changedCountOrSkipped : Prop :=
  let h := exTrace.take 10
  let changed := h ++ [⟨.sendto 6 (render 1765480000 2),.ok 47⟩]
  let skipped := h ++ [⟨.epollWait 4 64,.events [5]⟩]
  kernelOk [3,4,5] changed = true ∧ kernelOk [3,4,5] skipped = true ∧
  follows 43000 exact [3] 4 5 [] h = true ∧
  follows 43000 exact [3] 4 5 [] changed = false ∧
  follows 43000 exact [3] 4 5 [] skipped = false

def clientDuties : Prop :=
  ∀ ls ep tm s n tr t, traceStart ls ep tm s →
    prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) s tr t →
    (t.pc = pcAt 144 → ∀ f, f ∈ clients ls ep tm tr →
      mustClose 43000 ls ep tm tr f = false ∧ owesFirst 43000 ls ep tm tr f = false ∧
      owesChunk tr f = false) ∧
    (t.pc = pcAt 171 → let f := (t.getX 28#5).toNat
      request t = .read f RB ∧ f ≠ tm ∧ isConn tr f = true ∧ mustClose 43000 ls ep tm tr f = false) ∧
    (t.pc = pcAt 198 ∨ t.pc = pcAt 213 → let f := (t.getX 0).toNat
      owesFirst 43000 ls ep tm tr f = true ∧ request t = .sendto f (firstBytes (verdictOf tr f)))

def generationWire : Prop :=
  ∀ ls ep tm s n tr t, traceStart ls ep tm s →
    prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) s tr t →
    kernelOk (ls ++ [ep,tm]) tr = true ∧ ∀ f, Wire ls ep tm tr f

def immediateDuties : Prop :=
  ∀ ls ep tm s n tr t, traceStart ls ep tm s →
    prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) s tr t → atTrap t →
    (t.pc = pcAt 144 → request t = .epollWait ep E ∧ busy 43000 ls ep tm tr = false) ∧
    (t.pc = pcAt 274 → request t = .read tm 8 ∧ ∀ f, owesChunk tr f = false) ∧
    (ticking tm tr = true ↔ t.pc = pcAt 280) ∧
    ((justAccepted tr).isSome = true ↔ t.pc = pcAt 252 ∨ t.pc = pcAt 268) ∧
    (t.pc = pcAt 280 ∨ t.pc = pcAt 252 ∨ t.pc = pcAt 268 →
      ∀ r, allowed 43000 exact ls ep tm tr ⟨request t,r⟩ = true)

def closeDuties : Prop :=
  ∀ ls ep tm s n tr t, traceStart ls ep tm s →
    prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) s tr t →
    t.pc = pcAt 219 ∨ t.pc = pcAt 320 →
    request t = .close (t.getX 0).toNat ∧ mustClose 43000 ls ep tm tr (t.getX 0).toNat = true

-- The residual check only counts calls and examines wake attendance and
-- listener selection. It has no access to client verdicts or response bytes.
def wakeCheck (ls : List Nat) (_ep tm : Nat) (h : Trace) (ev : IlkLean.Linux.Step) : Bool :=
  if ticking tm h || (justAccepted h).isSome then true else
    sinceWait h < wakeMax ls.length &&
      match ev.call with
      | .epollWait _ _ => attended ls h
      | .accept4 l => ls.contains l && acceptsSinceWait h < B * ls.length
      | _ => true

def wakes (ls : List Nat) (ep tm : Nat) (h : Trace) : Trace → Bool
  | [] => true
  | ev :: rest => wakeCheck ls ep tm h ev && wakes ls ep tm (h ++ [ev]) rest

def traceReduction : Prop :=
  ∀ ls ep tm s n tr t, traceStart ls ep tm s →
    prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) s tr t →
    kernelOk (ls ++ [ep,tm]) tr = true ∧ (∀ f, Wire ls ep tm tr f) ∧
    follows 43000 exact ls ep tm [] tr = wakes ls ep tm [] tr

-- Wake accounting
def exactLoop : Prop :=
  ∀ ls ep tm s n tr t, traceStart ls ep tm s →
    prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) s tr t →
    kernelOk (ls ++ [ep,tm]) tr = true ∧ follows 43000 exact ls ep tm [] tr = true ∧
      (∀ f, Wire ls ep tm tr f) ∧ AtMostN 43000 ls ep tm tr

-- Total loop
-- Availability in the relation is distinct from Linux scheduling a return.
-- In particular a wait may stay pending. Require a real successor for every
-- permitted reply, not just for a chosen schedule of error replies.
def canResume (ep : Nat) (fs ws : List Nat) (s : State) : Prop :=
  (∃ r m, kernelReply fs ws s r m) ∧
  ∀ r m, kernelReply fs ws s r m →
    prefixRun ep 1 fs ws s [⟨request s,r⟩] (resume s (resultX r) m)

def loopProgress : Prop :=
  ∀ ep n fs ws o tr s, ready o → prefixRun ep n fs ws o tr s →
    let f := openAfter fs tr
    let w := tr.foldl (watchAfter ep) ws
    (atTrap s → userBuffers s ∧ (∀ nr, request s ≠ .other nr) ∧ canResume ep f w s) ∧
    (¬ atTrap s → ∃ u, internalStep s u) ∧
    ∃ more u, prefixRun ep 1 f w s more u ∧ prefixRun ep (n+1) fs ws o (tr ++ more) u

-- Data footprint at every cut of the run. BLs are single loop transitions,
-- but the permission check includes the entire first-return access log.
def arenaFrame (s t : State) : Prop :=
  ∀ a : BitVec 64, ¬ writable a.toNat → t.mem a = s.mem a

def bodyFootprint (s : State) (delta : BitVec 64) (body : List (BitVec 32)) : Prop :=
  let base := s.pc + delta
  ∀ k t log, Returns ⟨base,body,allowAll⟩ ((s.setX 30 (s.pc+4)).setPC base) k t log → mapped log

def externalFootprint (s : State) (w : BitVec 32) : Prop :=
  match w with
  | 0x94000090 => bodyFootprint s (4*144) Cell.TickLoopAarch64.parseBody
  | 0x9400009d => bodyFootprint s (4*157) Cell.TickLoopAarch64.slotsBody
  | 0x9400006f => bodyFootprint s (4*111) Cell.TickLoopAarch64.renderBody
  | 0xf9420b61 => ∀ i, i < 8 → writable ((s.getX 27).toNat + 1040 + i)
  | _ => False

def localFootprint (s : State) : Prop :=
  (∀ u a, IlkLean.A64.step loopEnv s = .ok (u,some a) →
    ∀ i, i < a.bytes → writable (a.addr.toNat+i)) ∧
  (∀ w, fetch loopEnv s.pc = some w → externalWord w = true → externalFootprint s w) ∧
  (atTrap s → userBuffers s) ∧
  (∀ u, internalStep s u → arenaFrame s u) ∧
  (∀ fs ws ev u, svc fs ws s ev u → arenaFrame s u)

def loopFootprint : Prop :=
  ∀ ls ep tm o n tr s, traceStart ls ep tm o →
    prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) o tr s →
    localFootprint s ∧ arenaFrame o s

def loopNonvacuous : Prop :=
  let ls := [5,6,7,8,9,10,11,12]
  let fs := ls ++ [3,4]
  let ws := 4 :: ls
  let first : Trace := [⟨.epollWait 3 64,.events [4]⟩]
  ∃ o s, traceStart ls 3 4 o ∧ prefixRun 3 8 fs ws o first s ∧
    ∀ k, ∃ more u, prefixRun 3 (8+k) fs ws o (first ++ more) u

-- No obligation on the scheduler, no implication from a completed run to
-- the existence of a syscall return. The extension uses the actual cut state.
def postSetupLoop : Prop :=
  loopNonvacuous ∧
  ∀ ls ep tm o n tr s, traceStart ls ep tm o →
    prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) o tr s →
    let fs := openAfter (ls ++ [ep,tm]) tr
    let ws := tr.foldl (watchAfter ep) (tm :: ls)
    kernelOk (ls ++ [ep,tm]) tr = true ∧ follows 43000 exact ls ep tm [] tr = true ∧
    (∀ f, Wire ls ep tm tr f) ∧ AtMostN 43000 ls ep tm tr ∧
    localFootprint s ∧ arenaFrame o s ∧ (fetch loopEnv s.pc).isSome = true ∧
    (atTrap s → (syscallNumber (s.getX 8) = true ∧ (s.getX 8 = 206 → s.getX 3 = 16448)) ∧
      (∀ nr, request s ≠ .other nr) ∧ canResume ep fs ws s) ∧
    (¬ atTrap s → ∃ u, internalStep s u) ∧
    ∀ k, ∃ more u, prefixRun ep (n+k) (ls ++ [ep,tm]) (tm :: ls) o (tr ++ more) u ∧
      prefixRun ep k fs ws s more u

-- Rank in loop transitions, not hardware instructions or elapsed time.
-- Within each cursor cycle the offsets decrease except at the increment.
-- A new region entered only after a syscall may start with fresh credit.
def rankAt (i : Nat) (s : State) : Nat :=
  let batch := 64 * (64 - (s.getX 23).toNat)
  let scan := 40 * (43064 - (s.getX 15).toNat)
  if i < 145 then 144-i
  else if i < 149 then 5000-i
  else if i < 155 then batch + (170-i)
  else if i < 172 then batch + (220-i)
  else if i < 224 then 6000-i
  else if i < 236 then batch + (260-i)
  else if i < 270 then 6000-i
  else if i < 275 then batch + (310-i)
  else if i < 281 then 6000-i
  else if i < 291 then 2000000-i
  else if i < 296 then scan + (5100-i)
  else scan + (5140-i)

def loopFuel (s : State) : Nat := rankAt ((s.pc.toNat - 0x4000e8)/4) s

def trapBound : Prop :=
  ∀ ep n fs ws o tr s, ready o → prefixRun ep n fs ws o tr s →
    loopFuel s ≤ 2000000 ∧
    (∀ t, internalStep s t → loopFuel t < loopFuel s) ∧
    (∀ k t, prefixRun ep k (openAfter fs tr) (tr.foldl (watchAfter ep) ws) s [] t →
      k + loopFuel t ≤ loopFuel s) ∧
    ∃ k t, k ≤ loopFuel s ∧ prefixRun ep k (openAfter fs tr) (tr.foldl (watchAfter ep) ws) s [] t ∧ atTrap t

def atWait (ep : Nat) (s : State) : Prop :=
  atTrap s ∧ request s = .epollWait ep E

-- Bounded universal execution tree. At the wait we need no readiness
-- assumption. Else a successor must exist and every successor must work.
def waitWithin (ep : Nat) : Nat → List Nat → List Nat → State → Prop
  | 0, _, _, s => atWait ep s
  | b+1, fs, ws, s => atWait ep s ∨
    ((∃ more t, prefixRun ep 1 fs ws s more t) ∧
      ∀ more t, prefixRun ep 1 fs ws s more t →
        waitWithin ep b (openAfter fs more) (more.foldl (watchAfter ep) ws) t)

def waitCeiling : Nat := 100000 * 2000001 + 2000000

def nextWaitBound : Prop :=
  ∀ ls ep tm o n h s, traceStart ls ep tm o →
    prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) o h s →
    let fs := openAfter (ls ++ [ep,tm]) h
    let ws := h.foldl (watchAfter ep) (tm :: ls)
    waitWithin ep waitCeiling fs ws s ∧
    (atWait ep s → ∀ ev t, svc fs ws s ev t →
      waitWithin ep waitCeiling (stepOpen fs ev) (watchAfter ep ws ev) t)

-- Process entry. The extractor checks the three program headers and every
-- byte of the shipped file. Fetch and data use the same word lists.
def imageWord (i : Nat) : BitVec 32 :=
  if i < 137 then Cell.TickLoopAarch64.entryWords.getD i 0
  else if i < 324 then Cell.TickLoopAarch64.words.getD (i-137) 0
  else if i < 327 then Cell.TickLoopAarch64.failureWords.getD (i-324) 0
  else if i < 400 then Cell.TickLoopAarch64.parseBody.getD (i-327) 0
  else if i < 441 then Cell.TickLoopAarch64.renderBody.getD (i-400) 0
  else if i < 455 then Cell.TickLoopAarch64.slotsBody.getD (i-441) 0
  else Cell.TickLoopAarch64.dataWords.getD (i-455) 0

def loadByte (a : Nat) : BitVec 8 :=
  let i := a - 0x4000e8
  (imageWord (i/4)).extractLsb' (8 * (i%4)) 8

def loadedMem (rest : Mem) : Mem := fun p =>
  if 0x4000e8 ≤ p.toNat ∧ p.toNat < 0x400a30 then loadByte p.toNat
  else if 268435456 ≤ p.toNat ∧ p.toNat < 269496320 then 0 else rest p

def processEntry (s : State) : Prop :=
  s.pc = pcAt 0 ∧ 269496320 ≤ s.sp.toNat ∧ ∃ rest, s.mem = loadedMem rest

def bootData (s : State) : Prop :=
  parseImage s ∧ renderImage s ∧ payload s 0x400804 449 = Tick.head ∧
  payload s 0x4009c8 101 = notFoundResponse ∧ ∀ f, f < 43064 → slotMode s.mem f = 0

def loaderBound : Prop :=
  (∃ s, processEntry s) ∧ ∀ s, processEntry s → bootData s

-- Successful Linux ABI script: number, integer args, arena input offset
-- and little-endian u32s, return. Standard descriptors 0..2 occupied,
-- no other inherited fds; new descriptors use the lowest free number.
def bootListeners : List Nat := [3,4,5,6,7,8,9,10]

def socketPlan (f : Nat) : List (Nat × List Nat × Nat × List Nat × Nat) :=
  let port := 8080 + (f-3)
  [(198,[2,526337,0],0,[],f),
   (208,[f,1,2,268436624,4],1168,[1],0),
   (208,[f,1,7,268436628,4],1172,[4096],0),
   (200,[f,268436608,16],1152,[2 + 65536 * (port/256 + 256*(port%256)),0,0,0],0),
   (201,[f,4096],0,[],0)]

def watchPlan (f : Nat) : Nat × List Nat × Nat × List Nat × Nat :=
  (21,[11,1,f,268436688],1232,[1,0,f,0],0)

def bootPlan (ns : Nat) : List (Nat × List Nat × Nat × List Nat × Nat) :=
  let delay := 1001000000 - ns
  [(261,[0,7,268436640,0],1184,[43064,0,43064,0],0)] ++
  bootListeners.flatMap socketPlan ++
  [(20,[524288],0,[],11),(85,[1,526336],0,[],12),(113,[0,268436496],0,[],0),
   (86,[12,0,268436656,0],1200,[1,0,0,0,if delay < 1000000000 then 0 else 1,0,
     if delay < 1000000000 then delay else delay - 1000000000,0],0)] ++
  (12 :: bootListeners).map watchPlan

def bootCall (ns k : Nat) := (bootPlan ns)[k]?.getD (0,[],0,[],0)

def argWords (s : State) (n : Nat) : List Nat :=
  (List.range n).map fun i => (s.xn i).toNat

def inputWords (s : State) (off n : Nat) : List Nat :=
  (List.range n).map fun i => (read32 s.mem (BitVec.ofNat 64 (268435456 + off + 4*i))).toNat

def bootABI (ns k : Nat) (s : State) : Prop :=
  let (nr,args,off,buf,_) := bootCall ns k
  k < (bootPlan ns).length ∧ (s.getX 8).toNat = nr ∧ argWords s args.length = args ∧
    off + 4*buf.length ≤ 1248 ∧ inputWords s off buf.length = buf

def putPair (m : Mem) (p v : BitVec 64) :=
  write32 (write32 m p (v.setWidth 32)) (p+4) (v.extractLsb' 32 32)

def bootClock (m : Mem) (sec ns : BitVec 64) :=
  putPair (putPair m 268436496#64 sec) 268436504#64 ns

def bootReturn (sec ns : BitVec 64) (k : Nat) (s : State) :=
  let c := bootCall ns.toNat k
  resume s (BitVec.ofNat 64 c.2.2.2.2) (if c.1 = 113 then bootClock s.mem sec ns else s.mem)

def bootAccess : Option Access → Prop
  | none => True
  | some a => 268436496 ≤ a.addr.toNat ∧ a.addr.toNat + a.bytes ≤ 268436704

def bootCPU (s t : State) : Prop :=
  ∃ i w a, (i < 137 ∨ 324 ≤ i ∧ i < 326) ∧ s.pc = pcAt i ∧ imageWord i = w ∧
    setupExec w s = .ok (t,a) ∧ bootAccess a

def bootTrap (s : State) : Prop :=
  ∃ i, i < 137 ∧ s.pc = pcAt i ∧ imageWord i = 0xd4000001

-- Failure means reaching exit_group(1), never an invented return.
def bootFailure (s : State) : Prop :=
  ∃ u v t, bootCPU s u ∧ u.pc = pcAt 324 ∧ bootCPU u v ∧ bootCPU v t ∧
    t.pc = pcAt 326 ∧ imageWord 326 = 0xd4000001 ∧ t.getX 8 = 94 ∧ t.getX 0 = 1

def bootOpened (ns k : Nat) : List Nat :=
  ((bootPlan ns).take k).filterMap fun c =>
    if [198,20,85].contains c.1 then some c.2.2.2.2 else none

def bootWatches (ns k : Nat) : List Nat :=
  ((bootPlan ns).take k).filterMap fun c => if c.1 = 21 then c.2.1[2]? else none

-- The success spine is mandatory at every call, as is every error branch
-- except for the K-clock assumption. Fuel counts the actual transitions.
def bootTree (sec ns : BitVec 64) : Nat → Nat → State → Prop
  | 0, k, s => k = (bootPlan ns.toNat).length ∧
      bootOpened ns.toNat k = bootListeners ++ [11,12] ∧
      bootWatches ns.toNat k = 12 :: bootListeners ∧ traceStart bootListeners 11 12 s
  | n+1, k, s =>
    (∃ t, bootCPU s t ∧ bootTree sec ns n k t) ∨
    (bootTrap s ∧ bootABI ns.toNat k s ∧
      ((bootCall ns.toNat k).1 ≠ 113 → ∀ err : BitVec 64, err.getLsbD 63 = true →
        bootFailure (resume s err s.mem)) ∧
      bootTree sec ns n (k+1) (bootReturn sec ns k s))

def setupBound : Prop :=
  loaderBound ∧ ∀ s, processEntry s → ∀ sec ns : BitVec 64, ns.toNat < 1000000000 →
    ∃ fuel, fuel ≤ 600 ∧ bootTree sec ns fuel 0 s

-- Project the successful execution and a concrete prlimit failure from
-- the same process entry. Use the resulting fd lists for the loop.
def bootRun (sec ns : BitVec 64) : Nat → Nat → State → State → Prop
  | 0, k, s, o => k = 54 ∧ o = s
  | n+1, k, s, o =>
    (∃ t, bootCPU s t ∧ bootRun sec ns n k t o) ∨
    (bootTrap s ∧ bootABI ns.toNat k s ∧ bootRun sec ns n (k+1) (bootReturn sec ns k s) o)

def denied : Nat → State → Prop
  | 0, s => bootTrap s ∧ bootABI 0 0 s ∧ bootFailure (resume s 0xffffffffffffffff s.mem)
  | n+1, s => ∃ t, bootCPU s t ∧ denied n t

def setupWitness : Prop :=
  ∃ s n o, processEntry s ∧ bootRun 0 0 n 0 s o ∧ traceStart bootListeners 11 12 o ∧
    (∃ j, denied j s) ∧
    ∀ k, ∃ tr t, prefixRun 11 k (bootOpened 0 54) (bootWatches 0 54) o tr t
