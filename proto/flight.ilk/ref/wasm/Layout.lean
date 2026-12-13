namespace Decimal
open IlkLean.Wasm Lit Flat


theorem render (s : State) (f : Frame) (p d : Word) (x : Nat) (k n : Int) (src : Source s d (Flight.dec x))
    (room : Room s p) (tab : Table s.mem) (lo : -324 ≤ k) (hi : k ≤ 311) (eq : n = k+(Flight.dec x).length) :
    let bs := Flight.dec x
    let pc := place bs.length n
    Prints s (fmt s f p (iw k) d (w bs.length) (iw n) pc (branches pc)) p (Flight.toStringPos x n) ∧
      (Flight.toStringPos x n).length ≤ 24 := by
  have ⟨_,nz,cap,_⟩ := src
  have size : (w (Flight.dec x).length).toNat = (Flight.dec x).length := Nat.mod_eq_of_lt (by omega)
  simp only [place,Flight.toStringPos]
  cases Decidable.em (((Flight.dec x).length : Int) ≤ n ∧ n ≤ 21) with
  | inl yes =>
    have count : (iw k).toNat = (n-(Flight.dec x).length).toNat := by simp only [iw,BitVec.toNat_ofInt]; omega
    have run := integral s f p d _ (iw k) (iw n) _ src size (by omega) room
    simp only [count] at run
    simp only [ite_eq_left yes,List.length_append,(zeroBytes _).1]
    refine ⟨run,by omega⟩
  | inr no =>
    simp only [ite_eq_right no]
    cases Decidable.em (0 < n ∧ n ≤ 21) with
    | inl yes =>
      have count : (iw n).toNat = n.toNat := by simp only [iw,BitVec.toNat_ofInt]; omega
      have lt : (iw n).toNat < (w (Flight.dec x).length).toNat := by
        refine Nat.lt_of_not_ge ?_; refine fun bad => ?_; refine no ⟨by omega,yes.2⟩
      have run := fixedDot s f p d _ (iw k) (iw n) _ src size lt room
      simp only [count] at run
      simp only [ite_eq_left yes,List.length_append,List.length_take,List.length_drop,List.length_singleton]
      refine ⟨run,by omega⟩
    | inr other =>
      simp only [ite_eq_right other]
      cases Decidable.em (-6 < n ∧ n ≤ 0) with
      | inl yes =>
        have count : (0-iw n).toNat = (-n).toNat := by
          simp only [BitVec.toNat_sub,show (0 : Word).toNat = 0 from rfl,iw,BitVec.toNat_ofInt]; omega
        have run := leading s f p d _ (iw k) (iw n) _ src size (by omega) room
        simp only [count] at run
        simp only [ite_eq_left yes,List.length_append,List.length_cons,List.length_nil,(zeroBytes _).1]
        refine ⟨run,by omega⟩
      | inr sci =>
        have ne : n ≠ 1 := by refine fun h => ?_; refine other ⟨by omega,by omega⟩
        have run := scientific s f p d _ (iw k) n _ src size room tab ne (by omega) (by omega)
        have length : (Flight.dec (n-1).natAbs).length ≤ 3 := (width 3 (n-1).natAbs 400 (by omega) (by decide) (by omega)).2.2
        simp only [ite_eq_right sci]
        refine ⟨run,?_⟩
        split <;> split <;> simp only [List.length_append,List.length_take,List.length_drop,List.length_singleton] <;> omega

theorem printTrimmed (s start : State) (p : Word) (sn : Nat × Int) (room : Room s p) (tab : Table s.mem)
    (trim : Trimmed s start p sn) : Prints s start p (Flight.toStringPos sn.1 sn.2) ∧ (Flight.toStringPos sn.1 sn.2).length ≤ 24 := by
  have ⟨_,m,f,d,k,log,pre,keep,stores,bytes,nz,cap,stop,lo,hi,eq⟩ := trim
  have pairs := tableKeep s.mem m tab (by refine fun i h => ?_; refine keep i (Or.inl (by omega)))
  have ⟨_,branch⟩ := dispatch {s with mem := m} f p (iw k) d (Flight.dec sn.1).length sn.2 cap (by omega) (by omega)
  have ⟨⟨_,o,q,_,path,span,same,safe⟩,len⟩ := render {s with mem := m} f p d sn.1 k sn.2 ⟨bytes,nz,cap,stop⟩ room pairs lo hi eq
  refine ⟨⟨_,o,q,_,chain pre (chain branch path),span,?_,?_⟩,len⟩
  · refine fun i away out => ?_; refine Eq.trans (same i away out) (keep i away)
  · simp only [List.nil_append]; refine fun w h => ?_; cases List.mem_append.mp h with
    | inl early => refine Or.inl (stores w early)
    | inr late => refine safe w late

theorem fallbackPrint (s : State) (p : Word) (b : Bits) (finiteBits : Flight.expOf b.toNat < 2047)
    (nz : 0 < Flight.mantOf b.toNat) (miss : gate (mag b) = 0) (room : Room s p) (tab : Table s.mem) (powers : Powers s.mem) :
    let sn := Flight.shortest (Flight.mantOf b.toNat) (Flight.exp2Of b.toNat)
    Prints s (point s p b 67 []) p (Flight.toStringPos sn.1 sn.2) ∧ (Flight.toStringPos sn.1 sn.2).length ≤ 24 := by
  have ⟨_,above,space,_⟩ := room
  have page : 1 ≤ s.pages := by omega
  have range : -1074 ≤ Flight.exp2Of b.toNat ∧ Flight.exp2Of b.toNat ≤ 971 := by
    simp only [Flight.exp2Of]; split <;> and_intros <;> omega
  refine printTrimmed _ _ _ _ room tab (reachedTrim _ _ _ _ _ _ range.1 range.2 tab page
    (fallbackSelection s p b finiteBits nz miss page powers))


theorem signedFallback (s : State) (p : Word) (b : Bits) (fin : Flight.expOf b.toNat < 2047)
    (nz : 0 < Flight.mantOf b.toNat) (miss : gate (mag b) = 0) (tab : Table s.mem) (powers : Powers s.mem)
    (frames : s.frames ≠ []) (above : 11808 ≤ p.toNat) (space : p.toNat+25 ≤ s.pages*65536) (cap : p.toNat+25 < 2^32) :
    Prints s (entry s p b) p (Flight.numberText b.toNat) ∧ (Flight.numberText b.toNat).length ≤ 25 := by
  have ok : inBounds s p.toNat 1 = true := decide_eq_true (by omega)
  have ne := Nat.ne_of_gt nz
  simp only [Flight.numberText,ite_eq_right (Nat.ne_of_lt fin),ite_eq_right ne]
  cases Decidable.em (Flight.signOf b.toNat = 1) with
  | inr pos =>
    have ⟨⟨n,o,q,log,path,out⟩,len⟩ := fallbackPrint s p b fin nz miss ⟨frames,above,by omega,by omega⟩ tab powers
    simp only [ite_eq_right pos,List.nil_append]
    refine ⟨⟨n+15,o,q,log,?_,out⟩,by omega⟩
    refine fun fuel priorLog => ?_
    have beginRun := finite s p b (fuel+n) priorLog fin ne ok
    simp only [signed,ite_eq_right pos] at beginRun
    simp only [← Nat.add_assoc]; refine Eq.trans beginRun (path fuel priorLog)
  | inl neg =>
    have next : (p+1).toNat = p.toNat+1 := by simp only [BitVec.toNat_add,show (1 : Word).toNat = 1 from rfl]; omega
    have keep : ∀ i, i < 10896 → writeBytes s.mem p.toNat 1 45 i = s.mem i := by
      refine fun i lt => ?_; refine keepByte _ _ _ _ (by omega)
    have ⟨⟨n,o,q,log,path,out⟩,len⟩ := fallbackPrint {s with mem := writeBytes s.mem p.toNat 1 45} (p+1) b fin nz miss
      ⟨frames,by omega,(by omega : (p+1).toNat+24 ≤ s.pages*65536),by omega⟩
      (tableKeep _ _ tab (by refine fun i lt => ?_; refine keep i (by omega))) (powersKeep _ _ powers keep)
    simp only [ite_eq_left neg,List.cons_append,List.nil_append,List.length_cons]
    refine ⟨⟨n+23,o,q,_,?_,minusOutput _ _ _ _ _ _ above (by omega) out⟩,by omega⟩
    refine fun fuel priorLog => ?_
    have beginRun := finite s p b (fuel+n) priorLog fin ne ok
    simp only [signed,ite_eq_left neg] at beginRun
    simp only [← Nat.add_assoc]
    refine Eq.trans beginRun (Eq.trans (path fuel (priorLog ++ [⟨p.toNat,1⟩])) ?_)
    simp only [List.append_assoc,List.cons_append,List.nil_append]

theorem gateCases (b : Bits) (fin : Flight.expOf b.toNat < 2047) (nz : 0 < Flight.mantOf b.toNat) :
    gate (mag b) = 0 ∨ ∃ x, Exact b x := by
  cases lt : f64Lt (mag b) 0x4340000000000000 with
  | false => simp only [gate,lt]; refine Or.inl (by cases f64Eq (f64Trunc (mag b)) (mag b) <;> refine rfl)
  | true =>
    cases same : f64Eq (f64Trunc (mag b)) (mag b) with
    | false => simp only [gate,lt,same]; refine Or.inl rfl
    | true =>
      have ⟨e,_,sign⟩ := layout b
      have upper : f64Key (mag b) < f64Key 0x4340000000000000 := of_decide_eq_true (Bool.and_eq_true_iff.mp lt).2
      have key : f64Key (f64Trunc (mag b)) = f64Key (mag b) := of_decide_eq_true (Bool.and_eq_true_iff.mp same).2
      have max : f64Key 0x4340000000000000 = 4845873199050653696 := rfl
      have magLt : (mag b).toNat < 2^63 := by simp only [magNat]; omega
      have keyEq : f64Key (mag b) = ((mag b).toNat : Int) := by
        simp only [f64Key,sign,Bool.false_eq_true,ite_false,f64Mag,Nat.mod_eq_of_lt magLt]
      simp only [max,keyEq] at upper key
      have fieldsEq := fields b
      have hi : Flight.expOf b.toNat ≤ 1075 := by omega
      have no : f64IsNaN (mag b) = false := by
        simp only [f64IsNaN,e,decide_eq_false (Nat.ne_of_lt fin),Bool.false_and]
      simp only [f64Trunc,no,Bool.false_eq_true,ite_false,e,sign] at key
      cases Nat.lt_or_ge (Flight.expOf b.toNat) 1023 with
      | inl lt =>
        simp only [ite_eq_left lt,show f64Key (BitVec.ofNat 64 0) = 0 from rfl] at key
        simp only [Flight.mantOf,ite_eq_left (by omega : Flight.expOf b.toNat = 0)] at nz
        refine False.elim (by omega)
      | inr ge =>
        refine Or.inr ?_
        have div : 2^(1075-Flight.expOf b.toNat) ∣ 2^52 := Nat.pow_dvd_pow 2 (by omega)
        have all : 2^(1075-Flight.expOf b.toNat) ∣ (mag b).toNat := by
          cases Nat.eq_or_lt_of_le hi with
          | inl last => simp only [last,Nat.sub_self,Nat.pow_zero]; refine Nat.one_dvd _
          | inr small =>
            have u := Nat.div_mul_le_self (mag b).toNat (2^(1075-Flight.expOf b.toNat))
            have fact : ∀ x : Nat, x ≤ (mag b).toNat → f64Key (wide x) = x := by
              refine fun x le => ?_; simp only [f64Key,f64Mag,f64Sign,wide,BitVec.toNat_ofNat,decide_eq_false (by omega : ¬ x%2^64 ≥ 2^63),Bool.false_eq_true,ite_false]; omega
            simp only [ite_eq_right (Nat.not_lt_of_ge ge),ite_eq_right (Nat.not_le_of_lt small),fact _ u] at key
            refine ⟨_,Eq.trans (Int.ofNat_inj.mp key).symm (Nat.mul_comm _ _)⟩
        simp only [fields] at all
        have frac := (Nat.dvd_add_iff_right (Nat.dvd_mul_left_of_dvd div (Flight.expOf b.toNat))).mpr all
        have ⟨x,h⟩ := Nat.dvd_add frac div
        refine ⟨x,ge,hi,?_⟩
        simp only [Flight.mantOf,ite_eq_right (by omega : Flight.expOf b.toNat ≠ 0)]; refine Eq.trans h (Nat.mul_comm _ _)

end Decimal
