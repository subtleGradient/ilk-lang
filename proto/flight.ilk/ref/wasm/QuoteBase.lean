namespace Quote
open IlkLean.Wasm Lit
abbrev Row := IlkLean.Linux.Bytes

def fn : Func :=
  ⟨[.i32,.i32,.i32,.i32],[.i32],[.i32,.i32,.i32,.i32,.v128,.i32],(decodeBody quoteBytes).getD []⟩

def machine : Module := ⟨[],List.replicate 9 ⟨[],[],[],[]⟩ ++ [fn],65536⟩

def memory (input : Row) : Mem := fun x =>
  if 256 ≤ x ∧ x < 512 then (quoteTable.getD (x-256) 0).toBitVec
  else if 65536 ≤ x ∧ x < 65536+input.length then (input.getD (x-65536) 0).toBitVec else 0

def check (input : Row) (dollar : Bool) (writes : List (Nat × Nat)) (fuel : Nat)
    (expected : Row := Flight.quote (if dollar then 36 :: input else input)) : Bool :=
  match invoke machine 9 [.i32 66048,.i32 65536,.i32 (BitVec.ofNat 32 input.length),
      .i32 (if dollar then 1 else 0)] ⟨[],[],[],memory input,2⟩ fuel with
  | (.done [.i32 result] s, log) =>
    result.toNat == 66048 + expected.length &&
    (List.range expected.length).all (fun j => (s.mem (66048+j)).toNat == Flight.byteAt expected j) &&
    log.map (fun w => (w.addr,w.len)) == writes.map (fun w => (66048+w.1,w.2))
  | _ => false

theorem empty : check [] false [(0,2),(1,1)] 40 = true := by decide +kernel
theorem shortEscape : check [34] false [(0,2),(1,2),(3,1)] 100 = true := by decide +kernel
theorem control : check [31] false [(0,2),(1,4),(5,1),(6,1),(7,1)] 100 = true := by decide +kernel
theorem block16 : check (List.replicate 16 65) false [(0,2),(1,16),(17,1)] 900 = true := by decide +kernel

def singleLog (c : UInt8) : List (Nat × Nat) :=
  match (Flight.escapeCp c.toNat).length with
  | 1 => [(0,2),(1,1),(2,1)]
  | 2 => [(0,2),(1,2),(3,1)]
  | _ => [(0,2),(1,4),(5,1),(6,1),(7,1)]

theorem ascii : ∀ c : Fin 128,
    check [c.val.toUInt8] false (singleLog c.val.toUInt8) 100 = true := by decide +kernel

theorem dollar : check [36,97] true [(0,2),(2,1),(3,1),(4,1)] 128 = true := by decide +kernel
theorem ordinaryED : check [237,159,191] false [(0,2),(1,1),(2,2),(4,1)] 120 = true := by decide +kernel
theorem surrogate : check [237,160,128] false [(0,2),(1,4),(4,1),(5,1),(6,1),(7,1)] 140 = true := by decide +kernel
theorem tail15 : check (List.replicate 15 65) false
    ((0,2) :: (List.range 16).map (fun j => (j+1,1))) 700 = true := by decide +kernel
theorem tail17 : check (List.replicate 17 65) false [(0,2),(1,16),(17,1),(18,1)] 160 = true := by decide +kernel
theorem lastLane : check (List.replicate 15 65 ++ [34]) false
    [(0,2),(1,16),(16,2),(18,1)] 160 = true := by decide +kernel
theorem firstLane : check (34 :: List.replicate 16 65) false
    [(0,2),(1,16),(1,2),(3,16),(19,1)] 200 = true := by decide +kernel

-- Every possible first mask bit, including scalar overwrite of a speculative store.
def laneLog (j : Nat) : List (Nat × Nat) :=
  [(0,2),(1,16),(1+j,2)] ++ (List.range (16-j)).map (fun k => (3+j+k,1))

theorem lanes : ∀ j : Fin 16,
    check (List.replicate j.val 65 ++ [92] ++ List.replicate (15-j.val) 65)
      false (laneLog j.val) 900 = true := by decide +kernel

theorem splitED : check (List.replicate 15 65 ++ [237,191,191]) false
    [(0,2),(1,16),(16,4),(19,1),(20,1),(21,1),(22,1)] 240 = true := by decide +kernel

def unused : Func := ⟨[.i64],[.i32],[],(decodeBody wrapperBytes).getD []⟩
def hexFn : Func := ⟨[.i32,.i32],[.i32],[.i32],(decodeBody hexBytes).getD []⟩
def text : Func :=
  ⟨[.i32,.i32],[.i32],[.i32,.i32,.i32,.i32,.v128,.i32],(decodeBody textrowBytes).getD []⟩
end Quote
