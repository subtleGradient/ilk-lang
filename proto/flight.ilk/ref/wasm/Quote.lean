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

def unused : Func := ⟨[],[],[],[]⟩
def text : Func :=
  ⟨[.i32,.i32],[.i32],[.i32,.i32,.i32,.i32,.v128,.i32],(decodeBody textrowBytes).getD []⟩
def rest : Module := ⟨[],[unused,text,fn],65536⟩
def encoder := Resume.actual rest unused

open Flat Next

def guardBody : List Instr :=
  [.localGet 1,.i32Const 1024,.iRel .w32 .ltU,.if_ .empty 6 6,.i32Const 0,.ret,.end_]
def guardCheck := sameBody (text.body.take 7) guardBody
def guarded : Module :=
  ⟨[],[unused,{ text with body := guardBody ++ text.body.drop 7 },fn],65536⟩

theorem guardBinding : encoder = Resume.code guarded unused := by
  have h : text.body.take 7 = guardBody := (guardCheck.get (by decide +kernel)).down
  have eq : guardBody ++ text.body.drop 7 = text.body := by
    simp only [← h,List.take_append_drop]
  simp only [encoder,Resume.binding,guarded,eq,rest]

def source (l : Layout) (mem : Mem) (p : Word) : Word :=
  65552 + 16 * total l + BitVec.ofNat 32 (readBytes mem (p.toNat+8) 4)

def headWord (mem : Mem) (src : Word) := BitVec.ofNat 32 (readBytes mem src.toNat 1)
def extra (len c : Word) := boolI32 (irel .ne len 0) &&& boolI32 (irel .eq c 36)
def activeQuote (s : State) (pos i p len src : Word) (t : Tail) : State :=
  { s with stack := [], frames := [
    ⟨9,0,[.i32 pos,.i32 src,.i32 len,.i32 (extra len (headWord s.mem src)),
      .i32 0,.i32 0,.i32 0,.i32 0,.v128 0,.i32 0],[],0,1⟩,
    frame 295 pos 4 (.i32 i) (.i32 p) (.i32 len) (.i32 src) (.i32 t.2.2.2.2.1)
      (.i32 t.2.2.2.2.2) (⟨297,0,0⟩ :: arms.drop 6)] }

-- The empty string also executes the load at 290. Require an accessible byte,
-- but no particular value there: the length guard masks it out.
theorem dispatch (l : Layout) (mem : Mem) (saved pos i p len : Word) (t : Tail)
    (short : len.toNat < 1024) (node : p.toNat+8+4 ≤ l.1*65536)
    (head : (source l mem p).toNat+1 ≤ l.1*65536) :
    let s := world l mem saved 0
    Steps encoder 40 (atPC s pos i (stringLocals p 4 len t) 154)
      (activeQuote s pos i p len (source l mem p) t) :=
  let s := world l mem saved 0
  let src := source l mem p
  let before := stringLocals p 4 len t
  let after : Tail := (p,4,len,src,t.2.2.2.2)
  let labels := arms.drop 6
  let branch := (⟨297,0,0⟩ : Label) :: labels
  let M := Resume.code guarded unused
  let args := [Val.i32 (boolI32 (irel .ne len 0)),.i32 len,.i32 src,.i32 pos]
  by
    have a : Steps M 15 (atPC s pos i before 154)
        (atPC s pos i before 255 labels [.i32 p,.i32 (65552 + 16 * total l)]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have b : step M (atPC s pos i before 255 labels [.i32 p,.i32 (65552 + 16 * total l)]) =
        if inBounds s (p.toNat+8) 4 then Outcome.next (atPC s pos i before 256 labels
          [.i32 (BitVec.ofNat 32 (readBytes mem (p.toNat+8) 4)),.i32 (65552 + 16 * total l)]) []
        else .trap "out of bounds load" := rfl
    have c : Steps M 8 (atPC s pos i before 256 labels
          [.i32 (BitVec.ofNat 32 (readBytes mem (p.toNat+8) 4)),.i32 (65552 + 16 * total l)])
        { s with stack := [.i32 (boolI32 (decide (len.toNat < 1024)))], frames := [
          ⟨8,3,[.i32 src,.i32 len,.i32 0,.i32 0,.i32 0,.i32 0,.v128 0,.i32 0],[],0,1⟩,
          ⟨5,261,.i32 pos :: .i32 i :: locals after,labels,0,1⟩] } := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    simp only [decide_eq_true short] at c
    have d : Steps M 11
        { s with stack := [.i32 (boolI32 true)], frames := [
          ⟨8,3,[.i32 src,.i32 len,.i32 0,.i32 0,.i32 0,.i32 0,.v128 0,.i32 0],[],0,1⟩,
          ⟨5,261,.i32 pos :: .i32 i :: locals after,labels,0,1⟩] }
        (atPC s pos i after 290 branch (.i32 src :: args)) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have e : step M (atPC s pos i after 290 branch (.i32 src :: args)) =
        if inBounds s src.toNat 1 then Outcome.next
          (atPC s pos i after 291 branch (.i32 (headWord mem src) :: args)) []
        else .trap "out of bounds load" := rfl
    have f : Steps M 4 (atPC s pos i after 291 branch (.i32 (headWord mem src) :: args))
        (activeQuote s pos i p len src t) := by
      refine quiet _ _ _ _ ?_
      refine fun fuel log => ?_
      refine rfl
    have nb : inBounds s (p.toNat+8) 4 = true := decide_eq_true node
    have hb : inBounds s src.toNat 1 = true := decide_eq_true head
    simp only [guardBinding]
    refine chain (chain (chain a (single (Eq.trans b (ite_eq_left nb)))) c)
      (chain (chain d (single (Eq.trans e (ite_eq_left hb)))) f)

def layoutAfter (l : Layout) (goal : Nat) : Layout :=
  if goal ≤ (cap l).toNat then l else
  (nextPages l goal,total l,base l,cached (nextPages l goal),chunk l)

theorem enterQuote (l : Layout) (mem : Mem) (saved pos i p len : Word) (t : Tail)
    (short : len.toNat < 1024) (node : p.toNat+8+4 ≤ l.1*65536)
    (head : (source l mem p).toNat+1 ≤ l.1*65536)
    (max : l.1 ≤ 65536) (valid : (cap l).toNat ≤ l.1*65536)
    (fits : pos.toNat + len.toNat*6 + 120 ≤ 2^32) :
    let goal := pos.toNat + len.toNat*6 + 120
    let v := layoutAfter l goal
    Steps encoder (40 + (ensureCost l.1 (cap l) goal + 28))
      (atPC (world l mem saved 0) pos i (stringLocals p 4 len t) 137)
      (activeQuote (world v mem saved 0) pos i p len (source l mem p) t) ∧
    goal ≤ v.1*65536 ∧ l.1 ≤ v.1 ∧ v.1 ≤ 65536 :=
  let goal := pos.toNat + len.toNat*6 + 120
  let v := layoutAfter l goal
  by
    have h := stringReserve rest unused (world l mem saved 0) pos (cap l) 0 i p 4 len t
      (Or.inl rfl) max valid fits
    have eq : ensured (world l mem saved 0) 0 (cap l) goal = world v mem saved 0 ∧
        source v mem p = source l mem p := by
      cases Decidable.em (goal ≤ (cap l).toNat) with
      | inl hit =>
        simp only [v,ensured,layoutAfter,ite_eq_left hit]
        refine ⟨rfl,True.intro⟩
      | inr miss =>
        simp only [v,ensured,layoutAfter,ite_eq_right miss]
        refine ⟨rfl,rfl⟩
    have mono : l.1 ≤ v.1 := Nat.le_trans h.2.2.1 (Nat.le_of_eq (congrArg State.pages eq.1))
    have a := h.1
    have b := h.2.1
    have c := h.2.2.2.1
    have post : ensured (world l mem saved 0) 0 (cap l) (pos.toNat + len.toNat*6 + 120) =
        world v mem saved 0 := eq.1
    simp only [post] at a b c
    have bigger := Nat.mul_le_mul_right 65536 mono
    have d := dispatch v mem saved pos i p len t short (Nat.le_trans node bigger)
      (by simp only [eq.2]; refine Nat.le_trans head bigger)
    simp only [eq.2] at d
    refine ⟨chain a d,b,mono,c⟩

abbrev Vec := BitVec 128
def spaces : Vec := 0x20202020202020202020202020202020
def quotes : Vec := 0x22222222222222222222222222222222
def slashes : Vec := 0x5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c
def eds : Vec := 0xedededededededededededededededed

def opening : List Instr :=
  [.localGet 0,.i32Const 9250,.store .i32_16 0,.localGet 0,.i32Const 1,.iBin .w32 .add,
   .localGet 3,.iBin .w32 .add,.localSet 0,.localGet 1,.localGet 2,.iBin .w32 .add,
   .localSet 4,.block .empty 211,.loop .empty,.localGet 4,.localGet 1,.iBin .w32 .sub,
   .i32Const 16,.iRel .w32 .geS,.if_ .empty 68 68,.localGet 1,.load .v128 0,.localSet 8,
   .localGet 0,.localGet 8,.store .v128 0,
   .localGet 8,.v128Const spaces,.vRel .ltU,.localGet 8,.v128Const quotes,.vRel .eq,.vOr,
   .localGet 8,.v128Const slashes,.vRel .eq,.localGet 8,.v128Const eds,.vRel .eq,.vOr,.vOr,
   .vBitmask,.localSet 9,.localGet 9,.iEqz .w32,.if_ .empty 56 56,
   .localGet 0,.i32Const 16,.iBin .w32 .add,.localSet 0,
   .localGet 1,.i32Const 16,.iBin .w32 .add,.localSet 1,.br 2,.end_,
   .localGet 9,.iUn .w32 .ctz,.localSet 9,
   .localGet 0,.localGet 9,.iBin .w32 .add,.localSet 0,
   .localGet 1,.localGet 9,.iBin .w32 .add,.localSet 1,.end_]
def openingCheck := sameBody (fn.body.take 69) opening
def scan := Resume.code ⟨[],[unused,text,{ fn with body := opening ++ fn.body.drop 69 }],65536⟩ unused

theorem scanBinding : encoder = scan := by
  have h : fn.body.take 69 = opening := (openingCheck.get (by decide +kernel)).down
  have eq : opening ++ fn.body.drop 69 = fn.body := by
    simp only [← h,List.take_append_drop]
  simp only [encoder,Resume.binding,scan,eq,rest]

def loopLabels : List Label := [⟨14,0,0⟩,⟨212,0,0⟩]
def fastLabels : List Label := ⟨69,0,0⟩ :: loopLabels
def loopState (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (pc : Nat) (labels : List Label := loopLabels) (stack : List Val := []) : State :=
  { s with stack := stack, frames := ⟨9,pc,[.i32 dst,.i32 src,.i32 t.1,.i32 t.2.1,.i32 stop,
    .i32 t.2.2.1,.i32 t.2.2.2.1,.i32 t.2.2.2.2.1,.v128 v,.i32 t.2.2.2.2.2],labels,0,1⟩ :: s.frames }

def entry (s : State) (dst src len dollar : Word) (pc : Nat) (stack : List Val := []) : State :=
  { s with stack := stack, frames := ⟨9,pc,[.i32 dst,.i32 src,.i32 len,.i32 dollar,
    .i32 0,.i32 0,.i32 0,.i32 0,.v128 0,.i32 0],[],0,1⟩ :: s.frames }

theorem beginLoop (s : State) (dst src len dollar : Word) (room : dst.toNat+2 ≤ s.pages*65536) :
    Steps encoder 15 (entry s dst src len dollar 0)
      (loopState { s with mem := writeBytes s.mem dst.toNat 2 9250 }
        (dst+1+dollar) src (src+len) (len,dollar,0,0,0,0) 0 15) [⟨dst.toNat,2⟩] := by
  have a : Steps scan 2 (entry s dst src len dollar 0)
      (entry s dst src len dollar 2 [.i32 9250,.i32 dst]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have b : step scan (entry s dst src len dollar 2 [.i32 9250,.i32 dst]) =
      if inBounds s dst.toNat 2 then Outcome.next
        (entry { s with mem := writeBytes s.mem dst.toNat 2 9250 } dst src len dollar 3)
        [⟨dst.toNat,2⟩] else .trap "out of bounds store" := rfl
  have c : ∀ u : State, Steps scan 12 (entry u dst src len dollar 3)
      (loopState u (dst+1+dollar) src (src+len) (len,dollar,0,0,0,0) 0 15) := by
    refine fun u => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have ok : inBounds s dst.toNat 2 = true := decide_eq_true room
  simp only [scanBinding]
  refine chain (chain a (single (Eq.trans b (ite_eq_left ok)))) (c _)

theorem cutover (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (ordered : src.toNat ≤ stop.toNat) (small : stop.toNat-src.toNat < 2^31) :
    Steps encoder 6 (loopState s dst src stop t v 15)
      (if 16 ≤ stop.toNat-src.toNat then loopState s dst src stop t v 21 fastLabels
       else loopState s dst src stop t v 69) := by
  have diff : (stop-src).toNat = stop.toNat-src.toNat := by
    simp only [BitVec.toNat_sub]
    omega
  have narrow : 2*(stop-src).toNat < 2^32 := by omega
  have sixteen : (16 : Word).toInt = 16 := rfl
  have test : Steps scan 5 (loopState s dst src stop t v 15)
      (loopState s dst src stop t v 20 loopLabels [.i32 (boolI32 (irel .geS (stop-src) 16))]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  simp only [irel,BitVec.toInt_eq_toNat_of_lt narrow,sixteen,diff] at test
  simp only [scanBinding]
  cases Decidable.em (16 ≤ stop.toNat-src.toNat) with
  | inl yes =>
    have h : (↑(stop.toNat-src.toNat) : Int) ≥ 16 := by omega
    simp only [decide_eq_true h] at test
    simp only [ite_eq_left yes]
    refine chain test (single rfl)
  | inr no =>
    have h : ¬ ((↑(stop.toNat-src.toNat) : Int) ≥ 16) := by omega
    simp only [decide_eq_false h] at test
    simp only [ite_eq_right no]
    refine chain test (single rfl)

def blockWord (s : State) (src : Word) := BitVec.ofNat 128 (readBytes s.mem src.toNat 16)

theorem speculative (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (input : src.toNat+16 ≤ s.pages*65536) (output : dst.toNat+16 ≤ s.pages*65536) :
    let w := blockWord s src
    Steps encoder 6 (loopState s dst src stop t v 21 fastLabels)
      (loopState { s with mem := writeBytes s.mem dst.toNat 16 w.toNat }
        dst src stop t w 27 fastLabels) [⟨dst.toNat,16⟩] :=
  let w := blockWord s src
  by
    have a : step scan (loopState s dst src stop t v 22 fastLabels [.i32 src]) =
        if inBounds s src.toNat 16 then Outcome.next
          (loopState s dst src stop t v 23 fastLabels [.v128 w]) []
        else .trap "out of bounds load" := rfl
    have b : Steps scan 3 (loopState s dst src stop t v 23 fastLabels [.v128 w])
        (loopState s dst src stop t w 26 fastLabels [.v128 w,.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have c : step scan (loopState s dst src stop t w 26 fastLabels [.v128 w,.i32 dst]) =
        if inBounds s dst.toNat 16 then Outcome.next
          (loopState { s with mem := writeBytes s.mem dst.toNat 16 w.toNat }
            dst src stop t w 27 fastLabels) [⟨dst.toNat,16⟩]
        else .trap "out of bounds store" := rfl
    have x : inBounds s src.toNat 16 = true := decide_eq_true input
    have y : inBounds s dst.toNat 16 = true := decide_eq_true output
    simp only [scanBinding]
    have load : Steps scan 1 (loopState s dst src stop t v 21 fastLabels)
        (loopState s dst src stop t v 22 fastLabels [.i32 src]) := single rfl
    refine chain load (chain (single (Eq.trans a (ite_eq_left x)))
      (chain b (single (Eq.trans c (ite_eq_left y)))))

-- Short fixtures use one byte for both length fields, with zero upper bytes.
def arena (b : Row) : Row :=
  let n := b.length.toUInt8
  [70,76,84,49,1,0,0,0,n,0,0,0,0,0,0,0,4,0,0,0,n,0,0,0,0,0,0,0,0,0,0,0] ++ b

def exported (a : Row) (stores : Nat → List (Nat × Nat)) : Bool :=
  let expected := Flight.encode a
  let size := BitVec.ofNat 32 a.length
  let base := (Flat.outputBase size).toNat
  Flight.wellFormedArena a &&
  match invoke encoder 0 [.i32 size] (Resume.fresh (memory [])) 58 with
  | (.done [.i32 65536] s, []) =>
    match invoke encoder 1 [.i32 4096] { s with mem := Flat.writeArena s.mem a } 58 with
    | (.done [.i32 0] t, []) =>
      match invoke encoder 5 [] t 1600 with
      | (.done [.i32 n] u, log) =>
        n.toNat == expected.length &&
        log.map (fun w => (w.addr,w.len)) == stores base &&
        match invoke encoder 2 [] u 4 with
        | (.done [.i32 addr] v, []) =>
          addr.toNat == base &&
          (List.range expected.length).all (fun j => (v.mem (base+j)).toNat == Flight.byteAt expected j) &&
          match invoke encoder 5 [] v 17 with
          | (.done [.i32 0] _, []) => true
          | _ => false
        | _ => false
      | _ => false
    | _ => false
  | _ => false

def stream (b : Row) (writes : List (Nat × Nat)) :=
  exported (arena b) (fun base => [(base,2)] ++ writes.map (fun w => (base+2+w.1,w.2)) ++
    [(base+(Flight.encode (arena b)).length-1,1)])

theorem rootEmpty : stream [] [(0,2),(1,1)] = true := by decide +kernel
theorem rootDollar : stream [36,34] [(0,2),(2,1),(3,2),(5,1)] = true := by decide +kernel
theorem rootSIMD : stream (List.replicate 15 65 ++ [237,191,191])
    [(0,2),(1,16),(16,4),(19,1),(20,1),(21,1),(22,1)] = true := by decide +kernel

-- Same heap slice as key and value. Only the value doubles the leading dollar.
def object : Row :=
  [70,76,84,49,3,0,0,0,2,0,0,0,0,0,0,0,
   6,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,
   8,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,
   4,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,36,34]

theorem keyValue : exported object (fun b =>
    [(b,2),(b+2,1),(11264,4),(11268,2),(11269,1),
     (b+3,2),(b+4,1),(b+5,2),(b+7,1),(b+8,1),
     (b+9,2),(b+11,1),(b+12,2),(b+14,1),(11264,4),(b+15,1),(b+16,1)]) = true := by decide +kernel

end Quote
