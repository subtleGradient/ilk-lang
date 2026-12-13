namespace Decimal
open IlkLean.Wasm Lit Flat

-- Only locals 0, 5 and 19..21 change during layout. Keep the other
-- locals as an arbitrary list, exposing the fixed indices to reduction.
def fixed (f : Frame) (i : Nat) := f.locals.getD i (.i32 0)
def layoutFrame (f : Frame) (p k d len n : Word) (pc : Nat) (ls : List Label := []) : Frame :=
  ⟨13,pc,[.i32 p,fixed f 1,fixed f 2,fixed f 3,fixed f 4,.i32 k,fixed f 6,fixed f 7,fixed f 8,fixed f 9,
    fixed f 10,fixed f 11,fixed f 12,fixed f 13,fixed f 14,fixed f 15,fixed f 16,fixed f 17,fixed f 18,
    .i32 d,.i32 len,.i32 n,fixed f 22],ls,0,1⟩
def fmt (s : State) (f : Frame) (p k d len n : Word) (pc : Nat) (ls : List Label := []) (st : List Val := []) :=
  { s with frames := layoutFrame f p k d len n pc ls :: s.frames,stack := st }
def trimLabels : List Label := [⟨331,0,0⟩,⟨352,0,0⟩]

abbrev iw := BitVec.ofInt 32

theorem lastDec (x : Nat) (nz : 0 < x) (cap : x < 10^17) :
    Flight.dec x = (if x < 10 then [] else Flight.dec (x/10)) ++ [digit (x%10)] := by
  have step : ∀ f, Flight.decAux (f+1) x = if x < 10 then [digit x] else Flight.decAux f (x/10) ++ [digit (x%10)] := by
    refine fun f => ?_; refine rfl
  refine Eq.trans (step 399) ?_
  cases Nat.lt_or_ge x 10 with
  | inl lt => simp only [ite_eq_left lt,Nat.mod_eq_of_lt lt]; refine rfl
  | inr ge =>
    have eq := (width 17 (x/10) 399 (by omega) (by decide) (by omega)).1
    simp only [ite_eq_right (Nat.not_lt_of_ge ge)]
    refine congrArg (· ++ [digit (x%10)]) eq.symm

theorem lastRead (m : Mem) (d : Word) (x : Nat) (nz : 0 < x) (cap : x < 10^17)
    (src : holds m d.toNat (Flight.dec x)) :
    readBytes m (d.toNat+((Flight.dec x).length-1)) 1 = 48+x%10 := by
  have eq := lastDec x nz cap
  simp only [eq,List.length_append,List.length_singleton,Nat.add_sub_cancel] at src ⊢
  have last : ∀ ys : Bytes, holds m d.toNat (ys ++ [digit (x%10)]) → readBytes m (d.toNat+ys.length) 1 = 48+x%10 := by
    refine fun ys h => ?_
    have b := h ys.length (by simp only [List.length_append,List.length_singleton]; omega)
    have val : (digit (x%10)).toNat = 48+x%10 := Nat.mod_eq_of_lt (by omega : 48+x%10 < 256)
    simp only [Flight.byteAt,List.getD,List.getElem?_append_right (Nat.le_refl _),Nat.sub_self] at b
    simp only [readBytes,Nat.mul_zero,Nat.add_zero]; refine Eq.trans b val
  refine last _ src

theorem trimTest (s : State) (f : Frame) (p k d len : Word) (x : Nat) (nz : 0 < x) (cap : x < 10^17)
    (src : holds s.mem d.toNat (Flight.dec x)) (size : len.toNat = (Flight.dec x).length)
    (space : d.toNat+len.toNat ≤ 11808) (page : 1 ≤ s.pages) :
    Steps code 8 (fmt s f p k d len 0 332 trimLabels)
      (fmt s f p k d len 0 340 trimLabels [.i32 (boolI32 (decide (x%10 ≠ 0)))]) :=
  let a := d+(len-1)
  let atPc := fun pc w => fmt s f p k d len 0 pc trimLabels [.i32 w]
  by
    have one : (1 : Word).toNat = 1 := rfl
    have lower : 1 ≤ (Flight.dec x).length := (width 17 x 400 cap (by decide) nz).2.1
    have addr : a.toNat = d.toNat+((Flight.dec x).length-1) := by simp only [a,BitVec.toNat_add,BitVec.toNat_sub,one]; omega
    have init : Steps code 5 (fmt s f p k d len 0 332 trimLabels) (atPc 337 a) := by
      refine Flat.quiet _ _ _ _ ?_; refine fun fuel log => ?_; refine rfl
    have load : step code (atPc 337 a) = if inBounds s (a.toNat+0) 1 then
        Outcome.next (atPc 338 (w (readBytes s.mem (a.toNat+0) 1))) [] else .trap "out of bounds load" := rfl
    have ok : inBounds s (a.toNat+0) 1 = true := decide_eq_true (by omega)
    simp only [ite_eq_left ok] at load
    simp only [Nat.add_zero,addr,lastRead _ _ _ nz cap src] at load
    have test : irel .ne (w (48+x%10)) 48 = decide (x%10 ≠ 0) := by
      have eq : w (48+x%10) = 48 ↔ x%10 = 0 := by
        refine ⟨fun h => ?_,fun h => ?_⟩
        · have t := congrArg BitVec.toNat h; simp only [w,BitVec.toNat_ofNat,show (48 : Word).toNat = 48 from rfl] at t; omega
        · simp only [h]; refine rfl
      simp only [irel,ne_eq,eq]
    simp only [← test]
    refine chain (chain init (single load)) (Flat.quiet _ 2 _ _ ?_); refine fun fuel log => ?_; refine rfl

def Bare (s start : State) (f : Frame) (p d : Word) (sp : Nat × Int) :=
  let bs := Flight.dec sp.1
  let n := sp.2+(bs.length : Int)
  ∃ fuel, Steps code fuel start (fmt s f p (iw sp.2) d (w bs.length) (iw n) 356) ∧
    holds s.mem d.toNat bs ∧ 1 ≤ bs.length ∧ bs.length ≤ 17 ∧ d.toNat+bs.length ≤ 11808 ∧
    -324 ≤ sp.2 ∧ sp.2 ≤ 311

theorem wordPlus (k : Int) (a : Nat) : iw k + w a = iw (k+a) := by
  simp only [iw,w,BitVec.ofInt_add,BitVec.ofInt_natCast]

theorem trimLoop (fuel x : Nat) (s : State) (f : Frame) (p d : Word) (k : Int)
    (nz : 0 < x) (cap : x < 10^17) (budget : x < 10^fuel) (src : holds s.mem d.toNat (Flight.dec x))
    (space : d.toNat+(Flight.dec x).length ≤ 11808) (page : 1 ≤ s.pages) (low : -324 ≤ k) (high : k+fuel ≤ 312) :
    Bare s (fmt s f p (iw k) d (w (Flight.dec x).length) 0 332 trimLabels) f p d (Flight.stripZeros fuel x k) := by
  refine Nat.rec (motive := fun i => ∀ y : Nat, ∀ q : Int, 0 < y → y < 10^17 → y < 10^i → holds s.mem d.toNat (Flight.dec y) →
    d.toNat+(Flight.dec y).length ≤ 11808 → -324 ≤ q → q+i ≤ 312 →
    Bare s (fmt s f p (iw q) d (w (Flight.dec y).length) 0 332 trimLabels) f p d (Flight.stripZeros i y q))
    ?_ ?_ fuel x k nz cap budget src space low high
  · refine fun y q h _ small => ?_; simp only [Nat.pow_zero] at small; refine False.elim (by omega)
  refine fun i ih y q pos small size bytes room lo hi => ?_
  have len := (width 17 y 400 small (by decide) pos).2
  have val : (w (Flight.dec y).length).toNat = (Flight.dec y).length := Nat.mod_eq_of_lt (by omega)
  have test := trimTest s f p (iw q) d _ y pos small bytes val (by omega) page
  cases Decidable.em (y%10 = 0) with
  | inr ne =>
    simp only [decide_eq_true ne] at test
    simp only [Flight.stripZeros,ite_eq_right (by omega : ¬ (y%10 = 0 ∧ y > 0)),Bare]
    refine ⟨_,chain test (Flat.quiet _ 5 _ _ ?_),bytes,len.1,len.2,room,lo,by omega⟩
    simp only [← wordPlus]; refine fun rem log => ?_; refine rfl
  | inl eq =>
    have rep := lastDec y pos small
    simp only [ite_eq_right (by omega : ¬ y < 10)] at rep
    have decLen : (Flight.dec y).length = (Flight.dec (y/10)).length+1 := by simp only [rep,List.length_append,List.length_singleton]
    have before : holds s.mem d.toNat (Flight.dec (y/10)) := by
      refine fun j lt => ?_
      simp only [rep] at bytes
      have b := bytes j (by simp only [List.length_append]; omega)
      simp only [Flight.byteAt,List.getD,List.getElem?_append_left lt] at b ⊢; refine b
    simp only [Nat.pow_succ] at size
    have tail := ih (y/10) (q+1) (by omega) (by omega) (by omega) before (by omega) (by omega) (by omega)
    have ⟨cost,path,post⟩ := tail
    simp only [decide_eq_false (not_not_intro eq)] at test
    simp only [Flight.stripZeros,ite_eq_left (And.intro eq pos)]
    refine ⟨_,chain (chain test (Flat.quiet _ 11 _ _ ?_)) path,post⟩
    have sub : w (Flight.dec (y/10)).length = w (Flight.dec y).length-1 := by
      refine BitVec.eq_of_toNat_eq ?_; simp only [BitVec.toNat_sub,val,w,BitVec.toNat_ofNat,show (1 : Word).toNat = 1 from rfl]; omega
    have add : iw (q+1) = iw q+1 := (wordPlus q 1).symm
    simp only [sub,add]; refine fun rem log => ?_; refine rfl


theorem writeDigits (s : State) (v : Bits) (fit : FitsDigits v) (tab : Table s.mem) (page : 1 ≤ s.pages)
    (frame : s.frames ≠ []) : Done s (regs s v 11808 0 0 0 0 0) 11808 (Flight.dec v.toNat) := by
  have size : (Flight.dec v.toNat).length ≤ 17 := (width 17 v.toNat 400 fit.2 (by decide) fit.1).2.2
  refine digits _ _ _ fit.2 ⟨tab,page,frame,?_,Nat.le_refl _⟩
  have endNat : (11808 : Word).toNat = 11808 := rfl; omega

def Trimmed (s start : State) (p : Word) (sn : Nat × Int) :=
  ∃ cost m f d k log, Steps code cost start (fmt {s with mem := m} f p (iw k) d (w (Flight.dec sn.1).length) (iw sn.2) 356) log ∧
    (∀ i, i < 11776 ∨ 11808 ≤ i → m i = s.mem i) ∧
    (∀ a, a ∈ log → 11776 ≤ a.addr ∧ a.addr+a.len ≤ 11808) ∧
    holds m d.toNat (Flight.dec sn.1) ∧ 1 ≤ (Flight.dec sn.1).length ∧ (Flight.dec sn.1).length ≤ 17 ∧
    d.toNat+(Flight.dec sn.1).length ≤ 11808 ∧ -324 ≤ k ∧ k ≤ 311 ∧ sn.2 = k+(Flight.dec sn.1).length

theorem trimCall (s : State) (f : Frame) (p : Word) (v : Bits) (k : Int) (fit : FitsDigits v)
    (tab : Table s.mem) (page : 1 ≤ s.pages) (lo : -324 ≤ k) (hi : k ≤ 292) (reg : fixed f 15 = .i64 v) :
    Trimmed s (fmt s f p (iw k) 0 0 0 322) p (normalize v.toNat k) :=
  let next := fmt s f p (iw k) 0 0 0 325
  by
    have pre : Steps code 3 (fmt s f p (iw k) 0 0 0 322) (regs next v 11808 0 0 0 0 0) := by
      simp only [next,fmt,layoutFrame,reg]; refine Flat.quiet _ _ _ _ ?_; refine fun fuel log => ?_; refine rfl
    have ⟨_,m,d,log,run,⟨size,bytes⟩,keep,stores⟩ := writeDigits next v fit tab page (by refine fun h => ?_; cases h)
    have len : 1 ≤ (Flight.dec v.toNat).length ∧ (Flight.dec v.toNat).length ≤ 17 := (width 17 v.toNat 400 fit.2 (by decide) fit.1).2
    have stop : (11808 : Word).toNat = 11808 := rfl
    have count : w (Flight.dec v.toNat).length = 11808-d := by
      refine BitVec.eq_of_toNat_eq ?_; simp only [BitVec.toNat_sub,w,BitVec.toNat_ofNat,stop]; omega
    have loop := trimLoop 20 v.toNat {s with mem := m} f p d k fit.1 fit.2 (by have h := fit.2; omega) bytes (by omega) page lo (by omega)
    have ⟨_,path,bs,h,l,r,a,b⟩ := loop
    have setup : Steps code 7 {next with mem := m,stack := [.i32 d]}
        (fmt {s with mem := m} f p (iw k) d (w (Flight.dec v.toNat).length) 0 332 trimLabels) := by
      simp only [count]; refine Flat.quiet _ _ _ _ ?_; refine fun fuel hist => ?_; refine rfl
    refine ⟨_,m,f,d,(Flight.stripZeros 20 v.toNat k).2,_,chain (chain (chain pre run) setup) path,?_,?_,bs,h,l,r,a,b,rfl⟩
    · refine fun i outside => ?_; refine keep i (by omega)
    · simp only [List.nil_append,List.append_nil]; refine fun x hx => ?_; have ok := stores x hx; and_intros <;> omega

theorem recoverWord (x : Word) : iw x.toInt = x := by
  refine BitVec.eq_of_toNat_eq ?_
  simp only [iw,BitVec.toNat_ofInt,BitVec.toInt]; split <;> omega

theorem reachedTrim (s start : State) (p : Word) (b : Bits) (m : Nat) (e : Int) (lo : -1074 ≤ e) (hi : e ≤ 971)
    (tab : Table s.mem) (page : 1 ≤ s.pages) (atSel : Reached s p b m e start) : Trimmed s start p (Flight.shortest m e) := by
  have ⟨⟨_,cb,left,u,t,path⟩,fit,eq⟩ := atSel
  have scale := of_decide_eq_true (scaleRange e (asymmetric m e) lo hi)

  have ⟨_,o,g,d,k,log,run,post⟩ := trimCall s (sel (pickedFrame p b m e) 322 [] cb left (middleV m e) (lowerV m e) (upperV m e) (coefficient m e) (wide m &&& 1) u t) p (coefficient m e) (exponent m e) fit tab page scale.1 scale.2.1 rfl
  simp only [exponent,recoverWord] at run
  simp only [eq]; refine ⟨_,o,g,d,k,_,chain path run,post⟩


def place (len n : Int) : Nat := if len ≤ n ∧ n ≤ 21 then 364 else if 0 < n ∧ n ≤ 21 then 386 else if -6 < n ∧ n ≤ 0 then 414 else 435
def branches (pc : Nat) : List Label := if pc = 364 then [⟨378,0,0⟩] else if pc = 386 then [⟨406,0,0⟩] else if pc = 414 then [⟨435,0,0⟩] else []

theorem layoutLimit (s : State) (f : Frame) (p k d len n : Word) :
    Steps code 2 (fmt s f p k d len n 406) (fmt s f p k d len n 408 [] [.i32 (-6),.i32 n]) := by
  refine Flat.quiet _ _ _ _ ?_; refine fun rem log => ?_; refine rfl

theorem signedWord (n : Int) (lo : -400 ≤ n) (hi : n ≤ 400) : (iw n).toInt = n := by
  simp only [BitVec.toInt,iw,BitVec.toNat_ofInt]; split <;> omega

theorem bothTests (a b : Prop) [Decidable a] [Decidable b] :
    boolI32 (decide a) &&& boolI32 (decide b) = boolI32 (decide (a ∧ b)) := by
  cases Decidable.em a with
  | inl h => simp only [h,true_and]; cases decide b <;> refine rfl
  | inr h => simp only [decide_eq_false h,decide_eq_false (by refine fun bad => ?_; refine h bad.1 : ¬ (a ∧ b))]; cases decide b <;> refine rfl

theorem dispatch (s : State) (f : Frame) (p k d : Word) (len : Nat) (n : Int)
    (cap : len ≤ 17) (lo : -400 ≤ n) (hi : n ≤ 400) :
    let pc := place len n
    ∃ cost, Steps code cost (fmt s f p k d (w len) (iw n) 356) (fmt s f p k d (w len) (iw n) pc (branches pc)) :=
  let atPc := fun i => fmt s f p k d (w len) (iw n) i
  let test := fun i b => fmt s f p k d (w len) (iw n) i [] [.i32 (boolI32 b)]
  by
    have ln : (w len).toInt = len := signedWord len (by omega) (by omega)
    have val := signedWord n lo hi
    have a : Steps code 7 (atPc 356) (test 363 (decide ((w len).toInt ≤ (iw n).toInt ∧ (iw n).toInt ≤ 21))) := by
      simp only [test,← bothTests]
      refine Flat.quiet _ _ _ _ ?_; refine fun rem log => ?_; refine rfl
    simp only [ln,val] at a
    cases Decidable.em ((len : Int) ≤ n ∧ n ≤ 21) with
    | inl yes => simp only [place,ite_eq_left yes,decide_eq_true yes] at a ⊢; refine ⟨_,chain a (single rfl)⟩
    | inr no =>
      simp only [place,ite_eq_right no,decide_eq_false no] at a ⊢
      have b : Steps code 8 (test 363 false) (test 385 (decide (0 < (iw n).toInt ∧ (iw n).toInt ≤ 21))) := by
        simp only [test,← bothTests]; refine Flat.quiet _ _ _ _ ?_; refine fun rem log => ?_; refine rfl
      simp only [val] at b
      cases Decidable.em (0 < n ∧ n ≤ 21) with
      | inl yes => simp only [ite_eq_left yes,decide_eq_true yes] at b ⊢; refine ⟨_,chain (chain a b) (single rfl)⟩
      | inr neg =>
        simp only [ite_eq_right neg,decide_eq_false neg] at b ⊢
        have c := chain (chain (chain a b) (single (rfl : step code (test 385 false) = Outcome.next (atPc 406) []))) (layoutLimit s f p k d (w len) (iw n))
        have endTest : Steps code 5 (fmt s f p k d (w len) (iw n) 408 [] [.i32 (-6),.i32 (iw n)]) (test 413 (decide (-6 < (iw n).toInt ∧ (iw n).toInt ≤ 0))) := by
          simp only [test,← bothTests]; refine Flat.quiet _ _ _ _ ?_; refine fun rem log => ?_; refine rfl
        simp only [val] at endTest
        cases Decidable.em (-6 < n ∧ n ≤ 0) with
        | inl yes => simp only [ite_eq_left yes,decide_eq_true yes] at endTest ⊢; refine ⟨_,chain (chain c endTest) (single rfl)⟩
        | inr sci => simp only [ite_eq_right sci,decide_eq_false sci] at endTest ⊢; refine ⟨_,chain (chain c endTest) (single rfl)⟩

end Decimal
