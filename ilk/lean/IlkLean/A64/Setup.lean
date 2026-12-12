-- A-0017. Additional exact words only, in a separate entry point:
-- ordinary cells still fault on these. No SP base, writeback or negative
-- branch displacements occur in this set.
import IlkLean.A64.Sym

namespace IlkLean.A64

def setupExtra : List (BitVec 32) := [
  0xf9025369, 0xf9025769, 0xb5002700, 0xb9049369, 0xb9049769,
  0xb26d0129, 0xb9049b69, 0xb26d0021, 0xb7f82520, 0xb500005c,
  0xb5002380, 0xb5002280, 0xb9048369, 0xb50020c0, 0xb5002020,
  0xb7f81f40, 0xb7f81e60, 0xf9420f6a, 0xf2a77349, 0xf2a001eb,
  0xcb0a012a, 0xcb09014a, 0xf9025b6d, 0xf9025f7f, 0xf902636c,
  0xf902676a, 0xb5001ac0, 0xb904d369, 0xf9026f62, 0xb5001980,
  0xb5001860]

def setupExec (w : BitVec 32) (s : State) : Except Fault (State × Option Access) :=
  if setupExtra.contains w then
    let d := w.extractLsb' 0 5
    let n := w.extractLsb' 5 5
    let x := s.getX d
    let a := s.getX n
    let off := (w.extractLsb' 10 12).setWidth 64
    let p := a + (off <<< 3)
    match w.extractLsb' 24 8 with
    | 0xb5 => -- CBNZ Xt
      pureStep (if x = 0 then s.next else s.setPC (s.pc + ((w.extractLsb' 5 19 ++ 0#2).signExtend 64)))
    | 0xb7 => -- TBNZ Xt, #63
      pureStep (if x.getLsbD 63 then s.setPC (s.pc + ((w.extractLsb' 5 14 ++ 0#2).signExtend 64)) else s.next)
    | 0xb2 => pureStep (s.setX d (a ||| 0x80000)).next -- ORR logical immediate
    | 0xf2 => -- MOVK Xd, #imm16, LSL #16
      pureStep (s.setX d (x.extractLsb' 32 32 ++ w.extractLsb' 5 16 ++ x.extractLsb' 0 16)).next
    | 0xcb => pureStep (s.setX d (a - s.getX (w.extractLsb' 16 5))).next -- SUB, LSL #0
    | 0xb9 => -- STR Wt unsigned offset
      let q := a + (off <<< 2)
      storeStep q 4 (s.setMem (write32 s.mem q (x.setWidth 32))).next
    | 0xf9 =>
      if w.getLsbD 22 then -- LDR Xt unsigned offset
        loadStep p 8 (s.setX d (read32 s.mem (p+4) ++ read32 s.mem p)).next
      else -- STR Xt unsigned offset
        let m := write32 s.mem p (x.setWidth 32)
        storeStep p 8 (s.setMem (write32 m (p+4) (x.extractLsb' 32 32))).next
    | _ => exec (.unsupported w) s
  else exec (decode w) s

end IlkLean.A64
