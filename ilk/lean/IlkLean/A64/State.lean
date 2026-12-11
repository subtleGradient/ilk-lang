-- ILK's AArch64 machine state. Definitions only; core Lean (Init) only.
--
-- What is modelled: X0-X30, SP, PC, the N Z C V flags, V0-V31 (128 bits each), FPCR and a byte-addressed
-- memory. FPSR (the cumulative floating-point flags) is not modelled.
-- Memory is a total function from address to byte, so two pointers to the same address always see the same
-- byte, whatever a law says about aliasing.
--
-- Footprints. Every instruction reports the data access it makes (`Access`: load or store, address, byte
-- count), and a run returns the list of them (Sem.lean). A footprint law is a statement about that list.
-- A run can also be given a policy, `Env.allow`: an access the policy refuses stops the run with a fault,
-- so "the run does not fault" is the same footprint in a form a test can execute and a proof can carry in
-- the run itself. `allowRegions` builds the policy from a list of declared regions.
namespace IlkLean.A64

-- PSTATE.N, PSTATE.Z, PSTATE.C, PSTATE.V
structure Flags where
  n : Bool
  z : Bool
  c : Bool
  v : Bool

-- Byte-addressed memory: every address has a byte.
abbrev Mem := BitVec 64 → BitVec 8

structure State where
  x    : Fin 31 → BitVec 64       -- X0-X30. Register number 31 is SP or the zero register, by instruction.
  sp   : BitVec 64
  pc   : BitVec 64
  nzcv : Flags
  v    : BitVec 5 → BitVec 128    -- V0-V31
  fpcr : BitVec 64                -- FPCR as MRS reads it. No admitted instruction writes it (Frame.lean: exec_fpcr).
  mem  : Mem

-- One data access by one instruction: `bytes` bytes starting at `addr` (address arithmetic wraps at 2^64).
structure Access where
  store : Bool
  addr  : BitVec 64
  bytes : Nat

-- Byte address `a` is one of the bytes of the access.
def Access.touches (acc : Access) (a : BitVec 64) : Prop :=
  (a - acc.addr).toNat < acc.bytes

-- The bytes a run loaded, and the bytes it stored, given the list of its accesses. Addresses are natural
-- numbers here, as laws write them; no number from 2^64 up is an address.
def loaded (log : List Access) (a : Nat) : Prop :=
  a < 2 ^ 64 ∧ ∃ acc, acc ∈ log ∧ acc.store = false ∧ acc.touches (BitVec.ofNat 64 a)

def stored (log : List Access) (a : Nat) : Prop :=
  a < 2 ^ 64 ∧ ∃ acc, acc ∈ log ∧ acc.store = true ∧ acc.touches (BitVec.ofNat 64 a)

-- A declared memory region: `size` bytes starting at `base`. Every region can be read; `writable` ones
-- can also be stored to.
structure Region where
  base     : BitVec 64
  size     : Nat
  writable : Bool

-- The `n` bytes at `a` lie inside the region. A region that would wrap past 2^64 covers nothing, so the
-- byte addresses a, a+1, ..., a+n-1 of a covered access never wrap either.
def Region.covers (r : Region) (a : BitVec 64) (n : Nat) : Bool :=
  decide (r.base.toNat ≤ a.toNat) && decide (a.toNat + n ≤ r.base.toNat + r.size) &&
    decide (r.base.toNat + r.size ≤ 2 ^ 64)

-- The policy of a list of regions: an access must lie wholly inside one region, a writable one for a store.
def allowRegions (rs : List Region) (acc : Access) : Bool :=
  rs.any (fun r => (r.writable || !acc.store) && r.covers acc.addr acc.bytes)

-- The policy that refuses nothing: the run only reports its accesses.
def allowAll (_ : Access) : Bool :=
  true

-- What stays fixed during a run: the cell's words (word i is at address base + 4 i) and the policy for
-- data accesses. Code is not in data memory: a cell cannot load or store its own words.
structure Env where
  base  : BitVec 64
  code  : List (BitVec 32)
  allow : Access → Bool

-- Why a run stopped.
inductive Fault where
  | fetch       (pc : BitVec 64)                     -- PC misaligned or outside the cell's words
  | unsupported (pc : BitVec 64) (word : BitVec 32)  -- not an admitted encoding
  | reserved    (pc : BitVec 64)                     -- an instruction value the decoder never produces
  | access      (pc : BitVec 64) (acc : Access)      -- a data access the policy refuses
  | spAlign     (pc sp : BitVec 64)                  -- SP used as a base while not 16-byte aligned
  | fpcr        (pc fpcr : BitVec 64)                -- floating-point arithmetic with an FPCR the model does not define

-- X{64}(r), read: register 31 reads as zero.
def State.getX (s : State) (r : BitVec 5) : BitVec 64 :=
  if h : r.toNat < 31 then s.x ⟨r.toNat, h⟩ else 0

-- "<Xn|SP>", read: register 31 is SP.
def State.getXSP (s : State) (r : BitVec 5) : BitVec 64 :=
  if h : r.toNat < 31 then s.x ⟨r.toNat, h⟩ else s.sp

-- X{32}(r), read: the low half.
def State.getW (s : State) (r : BitVec 5) : BitVec 32 :=
  (s.getX r).setWidth 32

-- "<Wn|WSP>", read.
def State.getWSP (s : State) (r : BitVec 5) : BitVec 32 :=
  (s.getXSP r).setWidth 32

-- X{64}(r) = val: a write to register 31 is discarded.
def State.setX (s : State) (r : BitVec 5) (val : BitVec 64) : State :=
  if r.toNat < 31 then { s with x := fun i => if i.val = r.toNat then val else s.x i } else s

-- "<Xd|SP>", write: register 31 is SP.
def State.setXSP (s : State) (r : BitVec 5) (val : BitVec 64) : State :=
  if r.toNat < 31 then { s with x := fun i => if i.val = r.toNat then val else s.x i }
  else { s with sp := val }

-- X{32}(r) = val: the upper half becomes zero.
def State.setW (s : State) (r : BitVec 5) (val : BitVec 32) : State :=
  s.setX r (val.setWidth 64)

def State.getV (s : State) (r : BitVec 5) : BitVec 128 :=
  s.v r

def State.setV (s : State) (r : BitVec 5) (val : BitVec 128) : State :=
  { s with v := fun i => if i = r then val else s.v i }

-- The next instruction in sequence.
def State.next (s : State) : State :=
  { s with pc := s.pc + 4 }

-- Little-endian memory access. The Arm ARM's Mem{}() accessor reads and writes bytes in address order
-- with the least significant byte first (data endianness is little: SCTLR_ELx.E0E = 0, as Linux and
-- macOS run user code).
def read32 (m : Mem) (a : BitVec 64) : BitVec 32 :=
  m (a + 3) ++ m (a + 2) ++ m (a + 1) ++ m a

def write8 (m : Mem) (a : BitVec 64) (b : BitVec 8) : Mem :=
  fun i => if i = a then b else m i

def write32 (m : Mem) (a : BitVec 64) (w : BitVec 32) : Mem :=
  write8 (write8 (write8 (write8 m a (w.extractLsb' 0 8)) (a + 1) (w.extractLsb' 8 8))
    (a + 2) (w.extractLsb' 16 8)) (a + 3) (w.extractLsb' 24 8)

-- The four 32-bit lanes of a vector register; lane 0 is the least significant ("Vn.4S").
def lane (v : BitVec 128) (i : Nat) : BitVec 32 :=
  v.extractLsb' (32 * i) 32

def ofLanes (l0 l1 l2 l3 : BitVec 32) : BitVec 128 :=
  l3 ++ l2 ++ l1 ++ l0

-- The 16 bytes at `a` as four lanes, lane 0 at the lowest address (what LD1 puts in one .4S register), and
-- the four lanes of a vector stored at `a`, `a + 4`, `a + 8`, `a + 12` (what ST1 writes from one).
def load4 (m : Mem) (a : BitVec 64) : BitVec 128 :=
  ofLanes (read32 m a) (read32 m (a + 4)) (read32 m (a + 8)) (read32 m (a + 12))

def store4 (m : Mem) (a : BitVec 64) (v : BitVec 128) : Mem :=
  write32 (write32 (write32 (write32 m a (lane v 0)) (a + 4) (lane v 1)) (a + 8) (lane v 2)) (a + 12) (lane v 3)

def map4 (f : BitVec 32 → BitVec 32) (a : BitVec 128) : BitVec 128 :=
  ofLanes (f (lane a 0)) (f (lane a 1)) (f (lane a 2)) (f (lane a 3))

def zip4 (f : BitVec 32 → BitVec 32 → BitVec 32) (a b : BitVec 128) : BitVec 128 :=
  ofLanes (f (lane a 0) (lane b 0)) (f (lane a 1) (lane b 1)) (f (lane a 2) (lane b 2))
    (f (lane a 3) (lane b 3))

-- Views of a state in the terms a law uses: register numbers and addresses as natural numbers.
-- No number from 2^64 up is an address: `byteAt` is 0 there, so nothing a run does can change it.
def State.xn (s : State) (r : Nat) : BitVec 64 :=            -- X<r>, for r = 0..30
  s.getX (BitVec.ofNat 5 r)

def State.dn (s : State) (r : Nat) : BitVec 64 :=            -- D<r>: the low half of V<r>, for r = 0..31
  (s.getV (BitVec.ofNat 5 r)).setWidth 64

def State.byteAt (s : State) (a : Nat) : BitVec 8 :=         -- the byte at address a
  if a < 2 ^ 64 then s.mem (BitVec.ofNat 64 a) else 0

def State.wordAt (s : State) (a : Nat) : BitVec 32 :=        -- the little-endian 32-bit word at a .. a+3
  s.byteAt (a + 3) ++ s.byteAt (a + 2) ++ s.byteAt (a + 1) ++ s.byteAt a

end IlkLean.A64
