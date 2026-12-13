namespace Quote
open IlkLean.Wasm Lit
def rest : Module := ⟨flightTypes,[hexFn,text,fn] ++ Decimal.numeric,65536⟩
def encoder := Resume.actual rest unused

open Flat Next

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

abbrev Vec := BitVec 128
def spaces : Vec := 0x20202020202020202020202020202020
def quotes : Vec := 0x22222222222222222222222222222222
def slashes : Vec := 0x5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c
def eds : Vec := 0xedededededededededededededededed

def bodyCheck := sameBody fn.body quoteBody
def scan := Resume.code ⟨flightTypes,[hexFn,text,{ fn with body := quoteBody }] ++ Decimal.numeric,65536⟩ unused

theorem scanBinding : encoder = scan := by
  have h : fn.body = quoteBody := (bodyCheck.get (by decide +kernel)).down
  simp only [encoder,Resume.binding,scan,← h,rest]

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
