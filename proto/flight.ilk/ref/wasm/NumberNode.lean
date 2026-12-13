namespace Quote
open IlkLean.Wasm Lit Next Flat

-- Special cases and fast integers are handled by the shorter paths.
def Direct (b : Decimal.Bits) := (∃ x, Decimal.Exact b x) ∨ b = 0 ∨ b = 0x8000000000000000 ∨
  b = 0x7ff0000000000000 ∨ b = 0xfff0000000000000 ∨
  (Flight.expOf b.toNat = 2047 ∧ Flight.fracOf b.toNat ≠ 0)

def NumberRoom (s : State) (p : Word) := s.frames ≠ [] ∧ 65536 ≤ p.toNat ∧
  p.toNat+25 ≤ s.pages*65536 ∧ p.toNat+25 < 2^32

def Formatted (s : State) (p : Word) (b : Decimal.Bits) :=
  Decimal.Prints s (Decimal.entry s p b) p (Flight.numberText b.toNat) ∧ (Flight.numberText b.toNat).length ≤ 25

theorem specialCopy (s : State) (p src len : Word) (b : Decimal.Bits) (f : Nat) (frame : Frame)
    (room : NumberRoom s p) (lit : holds s.mem 288 litTable)
    (range : 288 ≤ src.toNat ∧ src.toNat+len.toNat ≤ 347 ∧ len.toNat ≤ 12)
    (size : len.toNat = (Flight.numberText b.toNat).length)
    (bytes : ∀ i : Fin len.toNat, Flight.byteAt litTable (src.toNat-288+i.val) = Flight.byteAt (Flight.numberText b.toNat) i.val)
    (jump : Steps Decimal.code f (Decimal.entry s p b) (active { s with stack := [] } frame p src len 0))
    (ret : ∀ a : State, a.frames ≠ [] → Steps Decimal.code 1 (resume { a with stack := [] } frame p src len)
      { a with stack := [.i32 (p+len)],mem := moved a.mem p src len }) : Formatted s p b := by
  have ⟨frames,lo,space,limit⟩ := room
  have ok : fits s p src len = true := Bool.and_eq_true_iff.mpr ⟨decide_eq_true (by omega),decide_eq_true (by omega)⟩
  have copy : Steps Decimal.code 8 (active { s with stack := [] } frame p src len 0)
      (resume { s with stack := [] } frame p src len) (writes p len) := by
    refine fun fuel log => ?_
    refine internal Decimal.suffix Resume.prep Resume.beginFn Resume.address unused ensure nextFn
      { s with stack := [] } frame p src len fuel log ok
  have path := chain (chain jump copy) (ret s frames)
  simp only [List.nil_append,List.append_nil] at path
  have add : (p+len).toNat = p.toNat+len.toNat := Nat.mod_eq_of_lt (by omega : p.toNat+len.toNat < 2^32)
  refine ⟨⟨_,_,_,_,path,⟨by omega,?_⟩,?_,?_⟩,by omega⟩
  · refine fun i h => ?_
    have inside : p.toNat ≤ p.toNat+i ∧ p.toNat+i < p.toNat+len.toNat := ⟨by omega,by omega⟩
    have l : litTable.length = 59 := rfl
    have addr : src.toNat+i = 288+(src.toNat-288+i) := by omega
    simp only [moved,ite_eq_left inside,Nat.add_sub_cancel_left,addr,lit _ (by omega : src.toNat-288+i < litTable.length)]
    refine bytes ⟨i,by omega⟩
  · refine fun i _ out => ?_; simp only [moved,ite_eq_right (by omega : ¬ (p.toNat ≤ i ∧ i < p.toNat+len.toNat))]
  · refine fun w h => ?_
    cases Decidable.em (len.toNat = 0) with
    | inl z => simp only [writes,ite_eq_left z] at h; cases h
    | inr nz =>
      simp only [writes,ite_eq_right nz] at h; cases List.mem_singleton.mp h
      refine Or.inr ⟨Nat.le_refl _,Nat.le_of_eq add.symm⟩

theorem specialRet (p src len : Word) (b : Decimal.Bits) (pc : Nat) (ls : List Label)
    (site : pc = 16 ∨ pc = 26 ∨ pc = 32 ∨ pc = 45) (a : State) (frames : a.frames ≠ []) :
    Steps Decimal.code 1 (resume { a with stack := [] } (Decimal.retFrame p b pc ls) p src len)
      { a with stack := [.i32 (p+len)],mem := moved a.mem p src len } := by
  cases a with
  | mk stack fs globals mem pages =>
    cases fs with
    | nil => refine False.elim (frames rfl)
    | cons head tail =>
      refine single ?_
      cases site with
      | inl h => cases h; refine rfl
      | inr other => cases other with
        | inl h => cases h; refine rfl
        | inr last => cases last with
          | inl h => cases h; refine rfl
          | inr h => cases h; refine rfl

theorem zeroPrint (s : State) (p : Word) (room : NumberRoom s p) : Formatted s p 0 :=
  let pc := fun k st => Decimal.point s p 0 k st 0 0 [⟨55,0,0⟩]
  let o := writeBytes s.mem p.toNat 1 48
  by
    have ⟨frames,_,space,limit⟩ := room
    have jump : Steps Decimal.code 17 (Decimal.entry s p 0) (pc 49 [.i32 48,.i32 p]) := by
      refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    have store : step Decimal.code (pc 49 [.i32 48,.i32 p]) = if inBounds s p.toNat 1 then
        Outcome.next { pc 50 [] with mem := o } [⟨p.toNat,1⟩] else .trap "out of bounds store" := rfl
    have ret : Steps Decimal.code 4 { pc 50 [] with mem := o } { s with mem := o,stack := [.i32 (p+1)] } := by
      cases s with
      | mk stack fs globals mem pages => cases fs with
        | nil => refine False.elim (frames rfl)
        | cons head tail => refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    have ok : inBounds s p.toNat 1 = true := decide_eq_true (by omega)
    have path := chain (chain jump (single (Eq.trans store (ite_eq_left ok)))) ret
    have add : (p+1).toNat = p.toNat+1 := Nat.mod_eq_of_lt (by omega : p.toNat+1 < 2^32)
    have law : Flight.numberText (0 : Decimal.Bits).toNat = [48] := rfl
    simp only [Formatted,law]
    refine ⟨⟨_,_,_,_,path,?_,?_,?_⟩,by decide⟩
    · simp only [add]; refine singleton 48 ?_
      have hit : p.toNat ≤ p.toNat ∧ p.toNat < p.toNat+1 := ⟨by omega,by omega⟩
      simp only [o,writeBytes,ite_eq_left hit,Nat.sub_self]; refine rfl
    · refine fun i _ outside => ?_; simp only [o,writeBytes,ite_eq_right (by omega : ¬ (p.toNat ≤ i ∧ i < p.toNat+1))]
    · refine fun a h => ?_; cases List.mem_singleton.mp h; refine Or.inr ⟨Nat.le_refl _,Nat.le_of_eq add.symm⟩

theorem nanPrint (s : State) (p : Word) (b : Decimal.Bits) (room : NumberRoom s p)
    (lit : holds s.mem 288 litTable) (e : Flight.expOf b.toNat = 2047) (h : Flight.fracOf b.toNat ≠ 0) :
    Formatted s p b :=
  let a := Decimal.point s p b 7 [.i32 (boolI32 (irel .geU (Decimal.mag b) Decimal.inf))]
  let t := Decimal.point s p b 11 [.i32 (boolI32 (irel .ne (Decimal.mag b) Decimal.inf))] 0 0 [⟨34,0,0⟩]
  by
    have law : Flight.numberText b.toNat = Flight.numberText 0x7ff8000000000000 := by
      simp only [Flight.numberText,ite_eq_left e,ite_eq_left h]; refine rfl
    refine specialCopy s p 313 6 b 16 (Decimal.retFrame p b 16 [⟨18,0,0⟩,⟨34,0,0⟩]) room lit
      (by decide) (by simp only [law]; refine rfl) (by simp only [law]; decide +kernel) ?_
      (specialRet _ _ _ _ _ _ (Or.inl rfl))
    have f := Decimal.fields b
    have hi : Decimal.inf.toNat = 0x7ff0000000000000 := rfl
    have ge : irel .geU (Decimal.mag b) Decimal.inf = true := by simp only [irel]; refine decide_eq_true (by omega)
    have ne : irel .ne (Decimal.mag b) Decimal.inf = true := by
      simp only [irel]; refine decide_eq_true ?_; refine fun eq => ?_
      have bad := congrArg BitVec.toNat eq; omega
    have x : Steps Decimal.code 7 (Decimal.entry s p b) a := by
      refine quiet _ _ _ _ ?_; refine fun fuel log => ?_; refine rfl
    have y : Steps Decimal.code 4 a t := by
      simp only [a,ge]; refine quiet _ _ _ _ ?_; refine fun fuel log => ?_; refine rfl
    refine chain (chain x y) ?_
    simp only [t,ne]; refine quiet _ 5 _ _ ?_; refine fun fuel log => ?_; refine rfl

theorem directNumber (s : State) (p : Word) (b : Decimal.Bits) (room : NumberRoom s p)
    (lit : holds s.mem 288 litTable) (digits : Decimal.Table s.mem) (covered : Direct b) : Formatted s p b := by
  cases covered with
  | inl int =>
    have ⟨x,ok⟩ := int
    have ⟨frame,lo,space,limit⟩ := room
    refine ⟨Decimal.exactPrint s p b x ok digits frame (by omega) (by omega) (by omega),?_⟩
    have ⟨low,_,eq⟩ := ok
    have frac : Flight.fracOf b.toNat < 2^52 := Nat.mod_lt _ (by decide)
    simp only [Flight.mantOf,ite_eq_right (by omega : Flight.expOf b.toNat ≠ 0)] at eq
    have den : 0 < 2^(1075-Flight.expOf b.toNat) := Nat.pow_pos (by decide)
    have nz : 0 < x := Nat.pos_of_mul_pos_right (by omega : 0 < x*2^(1075-Flight.expOf b.toNat))
    have cap : x < 10^17 := by have le := Nat.mul_le_mul_left x den; omega
    have len : (Flight.dec x).length ≤ 17 := (Decimal.width 17 x 400 cap (by decide) nz).2.2
    simp only [Decimal.integerLaw b x ok,List.length_append]
    cases Decidable.em (Flight.signOf b.toNat = 1) with
    | inl h => simp only [ite_eq_left h,List.length_singleton]; omega
    | inr h => simp only [ite_eq_right h,List.length_nil]; omega
  | inr special => cases special with
    | inl z => cases z; refine zeroPrint s p room
    | inr rest => cases rest with
      | inl z =>
        cases z
        refine specialCopy s p 342 5 _ 19 (Decimal.retFrame p 0x8000000000000000 45 [⟨47,0,0⟩,⟨55,0,0⟩]) room lit
          (by decide) rfl (by decide +kernel) ?_ (specialRet _ _ _ _ _ _ (by decide))
        refine quiet _ _ _ _ ?_; refine fun fuel log => ?_; refine rfl
      | inr inf => cases inf with
        | inl pos =>
          cases pos
          refine specialCopy s p 319 11 _ 20 (Decimal.retFrame p 0x7ff0000000000000 32 [⟨34,0,0⟩]) room lit
            (by decide) rfl (by decide +kernel) ?_ (specialRet _ _ _ _ _ _ (by decide))
          refine quiet _ _ _ _ ?_; refine fun fuel log => ?_; refine rfl
        | inr last => cases last with
          | inl neg =>
            cases neg
            refine specialCopy s p 330 12 _ 20 (Decimal.retFrame p 0xfff0000000000000 26 [⟨28,0,0⟩,⟨34,0,0⟩]) room lit
              (by decide) rfl (by decide +kernel) ?_ (specialRet _ _ _ _ _ _ (by decide))
            refine quiet _ _ _ _ ?_; refine fun fuel log => ?_; refine rfl
          | inr nan => refine nanPrint s p b room lit nan.1 nan.2

-- All bit patterns, including signed zero and every NaN payload.
theorem formatNumber (s : State) (p : Word) (b : Decimal.Bits) (room : NumberRoom s p)
    (lit : holds s.mem 288 litTable) (tablesOk : Decimal.Table s.mem ∧ Decimal.Powers s.mem) : Formatted s p b := by
  have direct := directNumber s p b room lit tablesOk.1
  cases Decidable.em (Flight.expOf b.toNat = 2047) with
  | inl special =>
    refine direct (Or.inr (Or.inr (Or.inr ?_)))
    cases Decidable.em (Flight.fracOf b.toNat = 0) with
    | inr nan => refine Or.inr (Or.inr ⟨special,nan⟩)
    | inl inf =>
      simp only [Flight.expOf] at special
      simp only [Flight.fracOf] at inf
      cases Nat.lt_or_ge b.toNat (2^63) with
      | inl pos => refine Or.inl (BitVec.eq_of_toNat_eq (by omega : b.toNat = 9218868437227405312))
      | inr neg => refine Or.inr (Or.inl (BitVec.eq_of_toNat_eq (by omega : b.toNat = 18442240474082181120)))
  | inr finite =>
    have fin : Flight.expOf b.toNat < 2047 := by simp only [Flight.expOf] at finite ⊢; omega
    cases Nat.eq_zero_or_pos (Flight.mantOf b.toNat) with
    | inl zero =>
      refine direct (Or.inr ?_)
      cases Decidable.em (Flight.expOf b.toNat = 0) with
      | inl sub =>
        simp only [Flight.mantOf,ite_eq_left sub,Flight.fracOf] at zero
        simp only [Flight.expOf] at sub
        cases Nat.lt_or_ge b.toNat (2^63) with
        | inl pos => refine Or.inl (BitVec.eq_of_toNat_eq (by omega : b.toNat = 0))
        | inr neg => refine Or.inr (Or.inl (BitVec.eq_of_toNat_eq (by omega : b.toNat = 9223372036854775808)))
      | inr normal => simp only [Flight.mantOf,ite_eq_right normal] at zero; refine False.elim (by omega)
    | inr nz =>
      cases Decimal.gateCases b fin nz with
      | inr exactInt => refine direct (Or.inl exactInt)
      | inl miss =>
        have ⟨frames,above,space,cap⟩ := room
        refine Decimal.signedFallback s p b fin nz miss tablesOk.1 tablesOk.2 frames (by omega) space cap

end Quote
