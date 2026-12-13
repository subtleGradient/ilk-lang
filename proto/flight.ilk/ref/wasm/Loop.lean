namespace Quote
open IlkLean.Wasm Lit Next Flat

def simple (c : Nat) := c < 128 ∧ codeAt c ≠ 117
def body (a : Row) := Flight.concatMap Flight.escapeCp (Flight.cps a)
def width (c : Nat) : Word := if codeAt c = 0 then 1 else 2
def payload (c : Nat) := if codeAt c = 0 then byte c else pair (codeAt c)

-- Finite table agreement, lifted below to arbitrary lists and addresses.
theorem agreement : ∀ j : Fin 128,
    let c := j.val
    (special c = false → Flight.escapeCp c = [c.toUInt8]) ∧
    (codeAt c ≠ 117 →
      direct (byte c) (codeAt c) = (if codeAt c = 0 then 1 else 0) ∧
      (Flight.escapeCp c).length = (width c).toNat ∧
      ∀ i : Fin 2, i.val < (width c).toNat →
        ((payload c).toNat / 2^(8*i.val)) % 256 = Flight.byteAt (Flight.escapeCp c) i.val) := by
  decide +kernel

theorem consBody (x : UInt8) (xs : Row) (h : x.toNat < 128) :
    body (x :: xs) = Flight.escapeCp x.toNat ++ body xs := by
  simp only [body,Flight.cps,List.length_cons,Flight.points,ite_eq_left h,Flight.concatMap]

theorem renderAscii (x : UInt8) (xs : Row) (h : x.toNat < 128) :
    render (x::xs) = Flight.escapeCp x.toNat ++ render xs := by
  simp only [renderOne x xs (by omega),ite_eq_left h]

theorem clearByte (x : UInt8) (xs : Row) (clear : special x.toNat = false) :
    render (x::xs) = x :: render xs := by
  cases Nat.lt_or_ge x.toNat 128 with
  | inl h =>
    have cast : x.toNat.toUInt8 = x := UInt8.toNat_inj.mp (Nat.mod_eq_of_lt x.toBitVec.isLt)
    have e : Flight.escapeCp x.toNat = [x] :=
      Eq.trans ((agreement ⟨x.toNat,h⟩).1 clear) (congrArg (fun y => [y]) cast)
    simp only [renderAscii x xs h,e,List.cons_append,List.nil_append]
  | inr hi =>
    have ne : x.toNat ≠ 237 := by
      refine fun eq => ?_
      simp only [eq] at clear
      cases clear
    simp only [renderOne x xs ne,ite_eq_right (Nat.not_lt_of_ge hi)]

theorem prefixBody (a : Row) (k : Nat) (bound : k ≤ a.length)
    (clear : ∀ j, j < k → special (Flight.byteAt a j) = false) :
    render a = a.take k ++ render (a.drop k) := by
  refine Nat.rec (motive := fun i => ∀ b : Row, i ≤ b.length →
    (∀ j, j < i → special (Flight.byteAt b j) = false) →
    render b = b.take i ++ render (b.drop i)) (fun _ _ _ => rfl) ?_ k a bound clear
  refine fun i ih b enough good => ?_
  cases b with
  | nil => simp only [List.length_nil] at enough; omega
  | cons x xs =>
    have rest := ih xs (Nat.le_of_succ_le_succ enough)
      (by refine fun j hj => ?_; refine good (j+1) (Nat.succ_lt_succ hj))
    simp only [clearByte x xs (good 0 (Nat.succ_pos _)),List.take_succ_cons,List.drop_succ_cons]
    refine congrArg (List.cons x) rest

def Ready (s : State) (dst src stop : Word) (a : Row) :=
  Window s.pages dst src stop a.length ∧ 512 ≤ dst.toNat ∧ tables s.mem ∧
  holds s.mem src.toNat a ∧ Safe a

theorem residual (s u : State) (dst src stop d p : Word) (a : Row) (k width : Nat)
    (ready : Ready s dst src stop a) (post : Window u.pages d p stop (a.length-k))
    (dest : dst.toNat ≤ d.toNat) (start : p.toNat = src.toNat+k)
    (keep : FrameOK s.mem u.mem dst.toNat width) : Ready u d p stop (a.drop k) := by
  have ⟨⟨len,sep,_⟩,base,table,read,valid⟩ := ready
  refine ⟨by simp only [List.length_drop]; refine post,by omega,?_,?_,?_⟩
  · refine fun j hj => ?_
    have size : quoteTable.length = 256 := by decide +kernel
    simp only [keep (256+j) (Or.inl (by omega))]
    refine table j hj
  · refine fun j hj => ?_
    simp only [List.length_drop] at hj
    have addr : p.toNat+j = src.toNat+(k+j) := by omega
    simp only [addr,keep (src.toNat+(k+j)) (Or.inl (by omega)),Flight.byteAt,List.getD,
      List.getElem?_drop]
    refine read (k+j) (by omega)
  · refine dropSafe a k valid

-- The loop ends immediately before the closing quote. The stronger lower bound
-- on the emitted length absorbs even the last speculative block into the row.
def Run (s : State) (dst stop : Word) (a : Row) (start : State) :=
  ∃ (fuel : Nat) (log : List Store) (mem : Mem) (endPos : Word) (t : Tail) (v : Vec),
    Steps encoder fuel start (loopState { s with mem := mem } endPos stop stop t v 212 []) log ∧
    Span mem dst.toNat endPos.toNat (render a) ∧
    dst.toNat+a.length ≤ endPos.toNat ∧ endPos.toNat ≤ dst.toNat+6*a.length ∧
    FrameOK s.mem mem dst.toNat (endPos.toNat-dst.toNat) ∧
    Covers dst.toNat (endPos.toNat-dst.toNat) log

theorem prepend (s : State) (dst stop d : Word) (a b out : Row)
    (start mid : State) (mem : Mem) (fuel width : Nat) (log : List Store)
    (step : Steps encoder fuel start mid log)
    (span : Span mem dst.toNat d.toNat out) (law : render a = out ++ render b)
    (lo : dst.toNat+a.length ≤ d.toNat+b.length)
    (hi : d.toNat+6*b.length ≤ dst.toNat+6*a.length)
    (fit : dst.toNat+width ≤ d.toNat+b.length)
    (frame : FrameOK s.mem mem dst.toNat width) (logs : Covers dst.toNat width log)
    (tail : Run { s with mem := mem } d stop b mid) :
    Run s dst stop a start := by
  have ⟨f,l,m,q,t,v,path,bytes,lower,upper,keep,stores⟩ := tail
  have len := span.1
  have freeze : Span m dst.toNat d.toNat out := by
    refine transfer span ?_
    refine fun x _ h => ?_
    refine keep x (Or.inl h)
  refine ⟨f+fuel,log++l,m,q,t,v,chain step path,?_,by omega,by omega,?_,?_⟩
  · simp only [law]
    refine joinSpan freeze bytes
  · refine fun x h => ?_
    refine Eq.trans (keep x (by omega)) (frame x (by omega))
  · refine fun w h => ?_
    cases List.mem_append.mp h with
    | inl e => have ⟨a1,a2⟩ := logs w e; and_intros <;> omega
    | inr e => have ⟨a1,a2⟩ := stores w e; and_intros <;> omega

theorem scalarPath (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (c : Nat)
    (more : src.toNat < stop.toNat) (input : stop.toNat ≤ s.pages*65536)
    (size : 512 ≤ s.pages*65536) (table : tables s.mem)
    (value : (s.mem src.toNat).toNat = c) (ok : simple c) (room : dst.toNat+2 ≤ s.pages*65536) :
    ∃ f, Steps encoder f (loopState s dst src stop t v 69)
      (loopState (put s dst (width c).toNat (payload c).toNat) (dst+width c) (src+1) stop
        (current t (byte c) (codeAt c)) v 15) [⟨dst.toNat,(width c).toNat⟩] := by
  have a := fetchByte s dst src stop t v c more input size table value ok.1
  have test : direct (byte c) (codeAt c) = (if codeAt c = 0 then 1 else 0) :=
    ((agreement ⟨c,ok.1⟩).2 ok.2).1
  simp only [test] at a
  have finish : ∀ e : Word, e ≠ 117 →
      Steps encoder 21 (loopState s dst src stop t v 69)
        (loopState s dst src stop (current t (byte c) e) v 90 loopLabels [.i32 (if e = 0 then 1 else 0)]) →
      let w : Word := if e = 0 then 1 else 2
      ∃ f, Steps encoder f (loopState s dst src stop t v 69)
        (loopState (put s dst w.toNat (if e = 0 then byte c else pair e).toNat) (dst+w) (src+1) stop
          (current t (byte c) e) v 15) [⟨dst.toNat,w.toNat⟩] := by
    refine fun e short path => ?_
    cases Decidable.em (e = 0) with
    | inl z =>
      cases z
      have both := chain path (plainByte s dst src stop t v (byte c) (by omega))
      refine ⟨_,both⟩
    | inr nz =>
      simp only [ite_eq_right nz] at path ⊢
      have both := chain path (escapePair s dst src stop t v (byte c) e nz short room)
      refine ⟨_,both⟩
  refine finish _ ok.2 a

theorem scalarSpan (s : State) (dst : Word) (c : Nat) (ok : simple c)
    (next : (dst+width c).toNat = dst.toNat+(width c).toNat) :
    Span (put s dst (width c).toNat (payload c).toNat).mem dst.toNat (dst+width c).toNat
      (Flight.escapeCp c) := by
  have facts : (Flight.escapeCp c).length = (width c).toNat ∧
      ∀ i : Fin 2, i.val < (width c).toNat →
        ((payload c).toNat / 2^(8*i.val)) % 256 = Flight.byteAt (Flight.escapeCp c) i.val :=
    ((agreement ⟨c,ok.1⟩).2 ok.2).2
  have len : (Flight.escapeCp c).length = (width c).toNat := facts.1
  refine ⟨by omega,fun j h => ?_⟩
  have lim : (width c).toNat ≤ 2 := by
    simp only [width]
    split <;> decide +kernel
  have inside : dst.toNat ≤ dst.toNat+j ∧ dst.toNat+j < dst.toNat+(width c).toNat :=
    ⟨Nat.le_add_right _ _,Nat.add_lt_add_left (by omega) _⟩
  have val : (put s dst (width c).toNat (payload c).toNat).mem (dst.toNat+j) =
      BitVec.ofNat 8 ((payload c).toNat / 2^(8*(dst.toNat+j-dst.toNat))) := ite_eq_left inside
  simp only [val,Nat.add_sub_cancel_left]
  refine facts.2 ⟨j,by omega⟩ (Nat.lt_of_lt_of_eq h len)

theorem oneStore (dst n : Nat) : Covers dst n [⟨dst,n⟩] := by
  refine fun w h => ?_
  have eq := List.mem_singleton.mp h
  cases eq
  refine ⟨Nat.le_refl _,Nat.le_refl _⟩

-- A scalar continuation is strictly cheaper in the induction order. Even
-- when ctz returns zero we cannot repeat the same speculative store forever.
def rank (a : Row) (loop : Bool) := 2*a.length + (if loop then 1 else 0)
def IH (bound : Nat) := ∀ (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (a : Row) (loop : Bool), rank a loop < bound → Ready s dst src stop a →
    Run s dst stop a (loopState s dst src stop t v (if loop then 15 else 69))

theorem shortMore (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (x : UInt8) (xs : Row) (ready : Ready s dst src stop (x::xs))
    (ih : IH (rank (x::xs) false)) (ok : simple x.toNat) :
    Run s dst stop (x::xs) (loopState s dst src stop t v 69) :=
  let c := x.toNat
  let u := put s dst (width c).toNat (payload c).toNat
  by
    have ⟨w,base,tab,read,_⟩ := ready
    have ⟨len,sep,_,room,_⟩ := w
    have val : (s.mem src.toNat).toNat = c := read 0 (Nat.succ_pos _)
    have one : (1 : Word).toNat = 1 := rfl
    have bound : 1 ≤ (width c).toNat ∧ (width c).toNat ≤ 2 := by
      simp only [width]
      split <;> decide +kernel
    simp only [List.length_cons] at len room
    have ⟨f,path⟩ := scalarPath s dst src stop t v c (by omega) (by omega) (by omega)
      tab val ok (by omega)
    have ⟨post,d,p⟩ := slide _ _ _ _ (x::xs).length 1 (width c) w
      (by simp only [one,List.length_cons]; omega) (by omega)
    have keep : FrameOK s.mem u.mem dst.toNat (width c).toNat := storeFrame _ _ _ _
    have r : Ready u (dst+width c) (src+1) stop xs :=
      residual s u dst src stop _ _ (x::xs) 1 _ ready post (by omega) p keep
    have tail := ih u (dst+width c) (src+1) stop (current t (byte c) (codeAt c)) v xs true
      (by simp only [rank,List.length_cons,Bool.false_eq_true,ite_true,ite_false]; omega) r
    have span := scalarSpan s dst c ok d
    refine prepend s dst stop _ (x::xs) xs _ _ _ _ _ _ _ path span (renderAscii x xs ok.1)
      (by simp only [List.length_cons]; omega) (by simp only [List.length_cons]; omega)
      (by omega) keep (oneStore _ _) tail

def hexByte (c : Word) (i : Nat) :=
  if i = 5 then (digit (loNibble c)).toNat % 256
  else if i = 4 then (digit (hiNibble c)).toNat % 256
  else 808482140 / 2^(8*i) % 256

theorem hexAgreement : ∀ j : Fin 128, codeAt j.val = 117 →
    let c := byte j.val
    direct c 117 = 0 ∧ (hiNibble c).toNat < 16 ∧ (loNibble c).toNat < 16 ∧
    (Flight.escapeCp j.val).length = 6 ∧
    ∀ i : Fin 6, hexByte c i.val = Flight.byteAt (Flight.escapeCp j.val) i.val := by decide +kernel

theorem hexWritten (mem : Mem) (a : Nat) (c : Word) (j : Nat) (lt : j < 6) :
    (hexOut mem a c (a+j)).toNat = hexByte c j := by
  cases Decidable.em (j = 5) with
  | inl h =>
    cases h
    have inside : a+5 ≤ a+5 ∧ a+5 < a+5+1 := by and_intros <;> omega
    simp only [hexOut,writeBytes,ite_eq_left inside,Nat.sub_self,hexByte,ite_true,
      Nat.mul_zero,Nat.pow_zero,Nat.div_one]
    refine rfl
  | inr no =>
    have keep := storeFrame (hexHigh mem a c) (a+5) 1 (digit (loNibble c)).toNat (a+j)
      (Or.inl (by omega))
    simp only [hexOut,keep,hexByte,ite_eq_right no]
    cases Decidable.em (j = 4) with
    | inl h =>
      cases h
      have inside : a+4 ≤ a+4 ∧ a+4 < a+4+1 := by and_intros <;> omega
      simp only [hexHigh,writeBytes,ite_eq_left inside,Nat.sub_self,ite_true,
        Nat.mul_zero,Nat.pow_zero,Nat.div_one]
      refine rfl
    | inr low =>
      have freeze := storeFrame (hexHead mem a) (a+4) 1 (digit (hiNibble c)).toNat (a+j)
        (Or.inl (by omega))
      have inHead : a ≤ a+j ∧ a+j < a+4 := by and_intros <;> omega
      simp only [hexHigh,freeze,ite_eq_right low]
      simp only [hexHead,writeBytes,ite_eq_left inHead,Nat.add_sub_cancel_left]
      refine rfl

theorem hexCovers (a : Nat) : Covers a 6 (hexLog a) := by
  refine fun w h => ?_
  simp only [hexLog,List.mem_cons,List.not_mem_nil,or_false] at h
  cases h with
  | inl e => cases e; and_intros <;> simp <;> omega
  | inr e =>
    cases e with
    | inl e => cases e; and_intros <;> simp <;> omega
    | inr e => cases e; and_intros <;> simp <;> omega

theorem asciiMore (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (x : UInt8) (xs : Row) (small : x.toNat < 128) (ready : Ready s dst src stop (x::xs))
    (ih : IH (rank (x::xs) false)) :
    Run s dst stop (x::xs) (loopState s dst src stop t v 69) :=
  let c := byte x.toNat
  let u := { s with mem := hexOut s.mem dst.toNat c }
  by
    have ⟨w,base,tab,read,_⟩ := ready
    cases Decidable.em (codeAt x.toNat = 117) with
    | inr no => refine shortMore s dst src stop t v x xs ready ih ⟨small,no⟩
    | inl yes =>
      have facts : direct c 117 = 0 ∧ (hiNibble c).toNat < 16 ∧ (loNibble c).toNat < 16 ∧
          (Flight.escapeCp x.toNat).length = 6 ∧
          ∀ i : Fin 6, hexByte c i.val = Flight.byteAt (Flight.escapeCp x.toNat) i.val :=
        hexAgreement ⟨x.toNat,small⟩ yes
      have ⟨len,sep,_,room,_⟩ := w
      simp only [List.length_cons] at len room
      have val : (s.mem src.toNat).toNat = x.toNat := read 0 (Nat.succ_pos _)
      have load := fetchByte s dst src stop t v x.toNat (by omega) (by omega) (by omega) tab val small
      have test : direct (byte x.toNat) 117 = 0 := facts.1
      simp only [yes,test] at load
      have path := chain load (hexPath s dst src stop t v c facts.2.1 facts.2.2.1 base tab (by omega))
      have six : (6 : Word).toNat = 6 := rfl
      have ⟨post,d,p⟩ := slide _ _ _ _ (x::xs).length 1 6 w (Nat.succ_le_succ (Nat.zero_le _)) (by decide)
      have keep := (hexKeep s.mem dst.toNat c base tab).2.2
      have r : Ready u (dst+6) (src+1) stop xs :=
        residual s u dst src stop _ _ (x::xs) 1 _ ready post (by omega) p keep
      have tail := ih u (dst+6) (src+1) stop (current t c 117) v xs true
        (by simp only [rank,List.length_cons,Bool.false_eq_true,ite_true,ite_false]; omega) r
      have span : Span u.mem dst.toNat (dst+6).toNat (Flight.escapeCp x.toNat) := by
        have length : (Flight.escapeCp x.toNat).length = 6 := facts.2.2.2.1
        refine ⟨by omega,fun j h => ?_⟩
        refine Eq.trans (hexWritten s.mem dst.toNat c j (by omega)) (facts.2.2.2.2 ⟨j,by omega⟩)
      refine prepend s dst stop _ (x::xs) xs _ _ _ _ _ _ _ path span (renderAscii x xs small)
        (by simp only [List.length_cons]; omega) (by simp only [List.length_cons]; omega)
        (by omega) keep (hexCovers _) tail

theorem highMore (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (x : UInt8) (xs : Row) (high : 128 ≤ x.toNat) (ne : x.toNat ≠ 237)
    (ready : Ready s dst src stop (x::xs)) (ih : IH (rank (x::xs) false)) :
    Run s dst stop (x::xs) (loopState s dst src stop t v 69) :=
  let c := byte x.toNat
  let u := put s dst 1 c.toNat
  by
    have ⟨w,base,tab,read,_⟩ := ready
    have ⟨len,sep,_,room,_⟩ := w
    simp only [List.length_cons] at len room
    have lim : x.toNat < 256 := x.toBitVec.isLt
    have eq : (byte x.toNat).toNat = x.toNat := Nat.mod_eq_of_lt (by omega : x.toNat < 2^32)
    have test : byte x.toNat ≠ 237 := by
      refine fun h => ?_
      simp only [h] at eq
      refine ne eq.symm
    have load := fetchAny s dst src stop t v x.toNat (by omega) (by omega) (by omega)
      tab (read 0 (Nat.succ_pos _)) lim
    simp only [selected,ite_eq_right (Nat.not_lt_of_ge high),direct,irel,decide_eq_true test] at load
    have path := chain load (plainByte s dst src stop t v c (by omega))
    have one : (1 : Word).toNat = 1 := rfl
    have ⟨post,d,p⟩ := slide _ _ _ _ (x::xs).length 1 1 w (Nat.succ_le_succ (Nat.zero_le _)) (by decide)
    have keep : FrameOK s.mem u.mem dst.toNat 1 := storeFrame _ _ _ _
    have r : Ready u (dst+1) (src+1) stop xs :=
      residual s u dst src stop _ _ (x::xs) 1 _ ready post (by omega) p keep
    have tail := ih u (dst+1) (src+1) stop (current t c 0) v xs true
      (by simp only [rank,List.length_cons,Bool.false_eq_true,ite_true,ite_false]; omega) r
    have span : Span u.mem dst.toNat (dst+1).toNat [x] := by
      simp only [d,one]
      refine singleton x (Eq.trans (writtenAt s.mem dst.toNat 1 (byte x.toNat).toNat 0 (by decide)) ?_)
      simp only [eq,Nat.mul_zero,Nat.pow_zero,Nat.div_one,Nat.mod_eq_of_lt lim]
    have law := (literalByte x high ne xs ready.2.2.2.2.2).2
    refine prepend s dst stop _ (x::xs) xs _ _ _ _ _ _ _ path span law
      (by simp only [List.length_cons]; omega) (by simp only [List.length_cons]; omega)
      (by omega) keep (oneStore _ _) tail

theorem edMore (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (x y z : UInt8) (xs : Row) (ed : x.toNat = 237)
    (ready : Ready s dst src stop (x::y::z::xs)) (ih : IH (rank (x::y::z::xs) false)) :
    Run s dst stop (x::y::z::xs) (loopState s dst src stop t v 69) := by
  have ⟨w,base,tab,read,safe⟩ := ready
  have ⟨len,sep,_,room,_⟩ := w
  have ⟨hy,hz⟩ := safe.1 ed
  simp only [List.length_cons] at len room
  have lead : (s.mem src.toNat).toNat = x.toNat := read 0 (by simp)
  have ⟨f,m,k,l,log,path,lo,hi,bytes,keep,stores⟩ :=
    emitED s dst src stop t v y z (by omega) sep base tab (by omega) (Eq.trans lead ed)
      (read 1 (by simp)) (read 2 (by simp)) hy hz
  have three : (3 : Word).toNat = 3 := rfl
  have ⟨post,d,p⟩ := slide _ _ _ _ (x::y::z::xs).length 3 k w
    (by simp only [three,List.length_cons]; omega) (by omega)
  have r : Ready { s with mem := m } (dst+k) (src+3) stop xs :=
    residual s { s with mem := m } dst src stop _ _ (x::y::z::xs) 3 _ ready post (by omega) p keep
  have tail := ih _ (dst+k) (src+3) stop l v xs true
    (by simp only [rank,List.length_cons,Bool.false_eq_true,ite_true,ite_false]; omega) r
  have span : Span m dst.toNat (dst+k).toNat (triple y z) := by simp only [d]; refine bytes
  have law : render (x::y::z::xs) = triple y z ++ render xs := by simp only [render,ite_eq_left ed]
  refine prepend s dst stop _ (x::y::z::xs) xs _ _ _ _ _ _ _ path span law
    (by simp only [List.length_cons]; omega) (by simp only [List.length_cons]; omega)
    (by omega) keep stores tail

theorem scalarMore (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (x : UInt8) (xs : Row) (ready : Ready s dst src stop (x::xs))
    (ih : IH (rank (x::xs) false)) :
    Run s dst stop (x::xs) (loopState s dst src stop t v 69) := by
  cases Nat.lt_or_ge x.toNat 128 with
  | inl small => refine asciiMore s dst src stop t v x xs small ready ih
  | inr high =>
    cases Decidable.em (x.toNat = 237) with
    | inr ne => refine highMore s dst src stop t v x xs high ne ready ih
    | inl ed =>
      have more := ready.2.2.2.2.1 ed
      cases xs with
      | nil => cases more
      | cons y ys =>
        cases ys with
        | nil => cases more
        | cons z zs => refine edMore s dst src stop t v x y z zs ed ready ih

theorem scalarDone (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (w : Window s.pages dst src stop 0) :
    Run s dst stop [] (loopState s dst src stop t v 69) := by
  have eq : src = stop := BitVec.eq_of_toNat_eq w.1
  cases eq
  have a : Steps scan 3 (loopState s dst src src t v 69)
      (loopState s dst src src t v 72 loopLabels [.i32 (boolI32 (decide (src.toNat ≥ src.toNat)))]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  simp only [decide_eq_true (Nat.le_refl src.toNat)] at a
  have b : Steps scan 1 (loopState s dst src src t v 72 loopLabels [.i32 1])
      (loopState s dst src src t v 212 []) := single rfl
  have path : Steps encoder 4 (loopState s dst src src t v 69)
      (loopState s dst src src t v 212 []) := by
    simp only [scanBinding]
    refine chain a b
  refine ⟨4,[],s.mem,dst,t,v,path,⟨rfl,fun j h => ?_⟩,Nat.le_refl _,Nat.le_refl _,
    fun _ _ => rfl,fun _ h => ?_⟩
  · refine False.elim (Nat.not_lt_zero j h)
  · cases h

theorem route (s : State) (dst src stop : Word) (t : Tail) (v : Vec) :
    let k := advanceBy v
    ∃ (b : Bool) (u : Tail), (b = true → k.toNat = 16) ∧
      scanned s dst src stop t v =
        loopState s (dst+k) (src+k) stop u v (if b then 15 else 69) := by
  cases Decidable.em (mask v = 0) with
  | inl z =>
    simp only [scanned,advanceBy,ite_eq_left z]
    refine ⟨true,masked t 0,?_,rfl⟩
    refine fun _ => ?_
    refine rfl
  | inr nz =>
    simp only [scanned,ite_eq_right nz]
    refine ⟨false,masked t (advanceBy v),?_,rfl⟩
    refine fun h => ?_
    cases h

theorem blockMore (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (a : Row) (ready : Ready s dst src stop a) (many : 16 ≤ a.length)
    (ih : IH (rank a true)) :
    Run s dst stop a (loopState s dst src stop t v 15) :=
  let u := copied s dst src
  let vec := blockWord s src
  let k := advanceBy vec
  by
    have ⟨w,_,_,read,_⟩ := ready
    have ⟨len,sep,small,room,_⟩ := w
    have enter := cutover s dst src stop t v (by omega) (by omega)
    simp only [ite_eq_left (by omega : 16 ≤ stop.toNat-src.toNat)] at enter
    have store := speculative s dst src stop t v (by omega) (by omega)
    have path := chain (chain enter store) (scanPath u dst src stop t vec)
    have ⟨b,t',full,eq⟩ := route u dst src stop t vec
    have ⟨bytes,frame,post,d,p,_⟩ := blockProgress s dst src stop a.length w many
    have limit : k.toNat ≤ a.length := Nat.le_trans (earliest vec).1 many
    have dest : (dst+k).toNat = dst.toNat+k.toNat := d
    have r := residual s u dst src stop (dst+k) (src+k) a k.toNat 16 ready post (by omega) p frame
    have less : rank (a.drop k.toNat) b < rank a true := by
      cases b with
      | false => simp only [rank,List.length_drop,Bool.false_eq_true,ite_true,ite_false]; omega
      | true =>
        have step : k.toNat = 16 := full rfl
        simp only [rank,List.length_drop,ite_true]
        omega
    have tail := ih u (dst+k) (src+k) stop t' vec _ b less r
    have span : Span u.mem dst.toNat (dst+k).toNat (a.take k.toNat) := by
      refine ⟨?_,fun j h => ?_⟩
      · simp only [List.length_take,Nat.min_eq_left limit]
        refine d.symm
      · simp only [List.length_take,Nat.min_eq_left limit] at h
        have keep : u.mem (dst.toNat+j) = s.mem (src.toNat+j) := (bytes j h).1
        simp only [keep,Flight.byteAt,List.getD,List.getElem?_take,h,ite_true]
        refine read j (by omega)
    have law := prefixBody a k.toNat limit (by
      refine fun j h => ?_
      have e := (bytes j h).2
      simp only [read j (by omega)] at e
      refine e)
    have path' : Steps encoder (scanCost vec + (6+6)) (loopState s dst src stop t v 15)
        (loopState u (dst+k) (src+k) stop t' vec (if b then 15 else 69)) [⟨dst.toNat,16⟩] := by
      have e : scanned u dst src stop t vec =
          loopState u (dst+k) (src+k) stop t' vec (if b then 15 else 69) := eq
      simp only [e] at path
      refine path
    refine prepend s dst stop (dst+k) a _ _ _ _ _ _ _ _ path' span law
      (by simp only [List.length_drop]; omega) (by simp only [List.length_drop]; omega)
      (by simp only [List.length_drop]; omega) frame (oneStore _ _) tail

theorem loopRun (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (a : Row) (ready : Ready s dst src stop a) :
    Run s dst stop a (loopState s dst src stop t v 15) := by
  have all : ∀ n, IH n := by
    refine Nat.rec (motive := IH) ?_ ?_
    · refine fun _ _ _ _ _ _ _ _ lt _ => ?_
      refine False.elim (Nat.not_lt_zero _ lt)
    refine fun n ih u d p q locals vec bs mode lt ok => ?_
    have prev : IH (rank bs mode) := by
      refine fun x y z e l v' a' m h r => ?_
      refine ih x y z e l v' a' m (by omega) r
    cases mode with
    | false =>
      cases bs with
      | nil => refine scalarDone u d p q locals vec ok.1
      | cons x xs => refine scalarMore u d p q locals vec x xs ok prev
    | true =>
      cases Decidable.em (16 ≤ bs.length) with
      | inl many => refine blockMore u d p q locals vec bs ok many prev
      | inr few =>
        have ⟨len,_,small,_⟩ := ok.1
        have step := cutover u d p q locals vec (by omega) (by omega)
        simp only [ite_eq_right (by omega : ¬ 16 ≤ q.toNat-p.toNat)] at step
        have h : rank bs false < rank bs true := Nat.lt_succ_self _
        have ⟨f,l,m,e,t',v',path,out⟩ := prev u d p q locals vec bs false h ok
        refine ⟨f+6,l,m,e,t',v',chain step path,out⟩
  refine all (rank a true+1) s dst src stop t v a true (Nat.lt_succ_self _) ready

def dollarWord (b : Bool) : Word := if b then 1 else 0
def lead (b : Bool) : Row := if b then [34,36] else [34]
def startPos (dst : Word) (b : Bool) := dst+1+dollarWord b
def opened (s : State) (dst : Word) := put s dst 2 9250

theorem header (s : State) (dst : Word) (b : Bool) (room : dst.toNat+2 < 2^32) :
    Span (opened s dst).mem dst.toNat (startPos dst b).toNat (lead b) := by
  have one : (1 : Word).toNat = 1 := rfl
  have zero : (0 : Word).toNat = 0 := rfl
  have left : (opened s dst).mem dst.toNat = 34 := by
    have inside : dst.toNat ≤ dst.toNat ∧ dst.toNat < dst.toNat+2 := by and_intros <;> omega
    simp only [opened,put,writeBytes,ite_eq_left inside,Nat.sub_self]
    refine rfl
  have right : (opened s dst).mem (dst.toNat+1) = 36 := by
    have inside : dst.toNat ≤ dst.toNat+1 ∧ dst.toNat+1 < dst.toNat+2 := by and_intros <;> omega
    simp only [opened,put,writeBytes,ite_eq_left inside,Nat.add_sub_cancel_left]
    refine rfl
  have firstByte : Span (opened s dst).mem dst.toNat (dst.toNat+1) [34] :=
    singleton 34 (congrArg BitVec.toNat left)
  cases b with
  | false =>
    have eq : (startPos dst false).toNat = dst.toNat+1 := by
      simp only [startPos,dollarWord,Bool.false_eq_true,ite_false,BitVec.toNat_add,one,zero]
      omega
    simp only [eq]
    refine firstByte
  | true =>
    have eq : (startPos dst true).toNat = dst.toNat+1+1 := by
      simp only [startPos,dollarWord,ite_true,BitVec.toNat_add,one]
      omega
    simp only [eq]
    refine joinSpan firstByte (singleton 36 (congrArg BitVec.toNat right))

theorem endLoop (s : State) (dst stop : Word) (t : Tail) (v : Vec)
    (caller : s.frames ≠ []) (room : dst.toNat+1 ≤ s.pages*65536) :
    Steps encoder 7 (loopState s dst stop stop t v 212 [])
      { put s dst 1 34 with stack := [.i32 (dst+1)] } [⟨dst.toNat,1⟩] := by
  have a : Steps scan 2 (loopState s dst stop stop t v 212 [])
      (loopState s dst stop stop t v 214 [] [.i32 34,.i32 dst]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have b : step scan (loopState s dst stop stop t v 214 [] [.i32 34,.i32 dst]) =
      if inBounds s dst.toNat 1 then Outcome.next
        (loopState (put s dst 1 34) dst stop stop t v 215 []) [⟨dst.toNat,1⟩]
      else .trap "out of bounds store" := rfl
  have ok : inBounds s dst.toNat 1 = true := decide_eq_true room
  have c : ∀ u : State, u.frames ≠ [] → Steps scan 4 (loopState u dst stop stop t v 215 [])
      { u with stack := [.i32 (dst+1)] } := by
    refine fun u h => ?_
    cases u with
    | mk stack frames globals mem pages =>
      cases frames with
      | nil => refine False.elim (h rfl)
      | cons fr fs =>
        refine quiet _ _ _ _ ?_
        refine fun f log => ?_
        refine rfl
  simp only [scanBinding]
  have both := chain (chain a (single (Eq.trans b (ite_eq_left ok)))) (c (put s dst 1 34) caller)
  refine both

def Quoted (s : State) (dst : Word) (expected : Row) (start : State) :=
  ∃ (fuel : Nat) (log : List Store) (mem : Mem) (q : Word),
    Steps encoder fuel start { s with mem := mem, stack := [.i32 q] } log ∧
    Span mem dst.toNat q.toNat expected ∧
    FrameOK s.mem mem dst.toNat expected.length ∧ Covers dst.toNat expected.length log

theorem quoteWtf (s : State) (dst src len : Word) (a : Row) (b : Bool)
    (caller : s.frames ≠ []) (table : tables s.mem) (base : 512 ≤ dst.toNat)
    (input : holds s.mem src.toNat a) (size : len.toNat = a.length) (valid : Flight.wtf8Ok a = true)
    (before : src.toNat+len.toNat ≤ dst.toNat)
    (reserved : dst.toNat+len.toNat*6+120 ≤ s.pages*65536) (max : s.pages ≤ 65536) :
    Quoted s dst (Flight.quote (if b then 36::a else a))
      (entry s dst src len (dollarWord b) 0) :=
  let d := startPos dst b
  let u := opened s dst
  let stop := src+len
  by
    have ⟨safe,agree⟩ := lawBytes a valid
    have flag : (dollarWord b).toNat ≤ 1 := by cases b <;> decide +kernel
    have leadSpan : Span u.mem dst.toNat d.toNat (lead b) := header s dst b (by omega)
    have off : dst.toNat+1 ≤ d.toNat ∧ d.toNat ≤ dst.toNat+2 := by
      have eq := leadSpan.1
      have lim : 1 ≤ (lead b).length ∧ (lead b).length ≤ 2 := by cases b <;> decide +kernel
      and_intros <;> omega
    have keep : FrameOK s.mem u.mem dst.toNat 2 := storeFrame _ _ _ _
    have w : Window s.pages d src stop len.toNat := (initialWindow _ _ _ _ _ before flag reserved max).1
    have ready : Ready u d src stop a := by
      refine ⟨?_,by omega,?_,?_,safe⟩
      · simp only [← size]
        refine w
      · refine fun j h => ?_
        have count : quoteTable.length = 256 := by decide +kernel
        simp only [keep (256+j) (Or.inl (by omega))]
        refine table j h
      · refine fun j h => ?_
        simp only [keep (src.toNat+j) (Or.inl (by omega))]
        refine input j h
    have ⟨f,l,m,q,t,v,path,bytes,lo,hi,frame,writes⟩ :=
      loopRun u d src stop (len,dollarWord b,0,0,0,0) 0 a ready
    have law : render a = body a := agree
    simp only [law] at bytes
    have openStep := beginLoop s dst src len (dollarWord b) (by omega)
    have closeStep := endLoop { u with mem := m } q stop t v caller
      (by refine (by omega : q.toNat+1 ≤ s.pages*65536))
    have steps := chain (chain openStep path) closeStep
    have finish : (q+1).toNat = q.toNat+1 := by
      have one : (1 : Word).toNat = 1 := rfl
      simp only [BitVec.toNat_add,one]
      omega
    have last : FrameOK m (writeBytes m q.toNat 1 34) q.toNat 1 := storeFrame _ _ _ _
    have expected : Flight.quote (if b then 36::a else a) = (lead b ++ body a) ++ [34] := by
      cases b with
      | false => refine rfl
      | true =>
        have dollar := consBody 36 a (by decide)
        have eq : Flight.quote (36::a) = [34] ++ body (36::a) ++ [34] := rfl
        simp only [ite_true,eq,dollar]
        refine rfl
    have span : Span (writeBytes m q.toNat 1 34) dst.toNat (q+1).toNat
        (Flight.quote (if b then 36::a else a)) := by
      have prefixSpan : Span m dst.toNat d.toNat (lead b) :=
        transfer leadSpan (by refine fun x _ h => ?_; refine frame x (Or.inl h))
      have old := transfer (joinSpan prefixSpan bytes)
        (new := writeBytes m q.toNat 1 34) (by refine fun x _ h => ?_; refine last x (Or.inl h))
      have endByte : (writeBytes m q.toNat 1 34 q.toNat).toNat = 34 := by
        have inside : q.toNat ≤ q.toNat ∧ q.toNat < q.toNat+1 := by and_intros <;> omega
        simp only [writeBytes,ite_eq_left inside,Nat.sub_self]
        refine rfl
      simp only [expected,finish]
      refine joinSpan old (singleton 34 endByte)
    have length := span.1
    refine ⟨_,_,_,_,steps,span,?_,?_⟩
    · refine fun x h => ?_
      refine Eq.trans (last x (by omega)) (Eq.trans (frame x (by omega)) (keep x (by omega)))
    · refine fun store h => ?_
      cases List.mem_append.mp h with
      | inl left =>
        cases List.mem_append.mp left with
        | inl first =>
          have ⟨a1,a2⟩ := oneStore _ _ store first
          and_intros <;> omega
        | inr middle =>
          have ⟨a1,a2⟩ := writes store middle
          and_intros <;> omega
      | inr final =>
        have ⟨a1,a2⟩ := oneStore _ _ store final
        and_intros <;> omega

theorem dollarTest (mem : Mem) (src len : Word) (a : Row)
    (input : holds mem src.toNat a) (size : len.toNat = a.length) :
    extra len (headWord mem src) = dollarWord (a.head? == some 36) := by
  cases a with
  | nil =>
    have z : len = 0 := BitVec.eq_of_toNat_eq size
    cases z
    refine emptyDollar _
  | cons x xs =>
    have nz : len ≠ 0 := by
      refine fun h => ?_
      cases h
      have z : (0 : Word).toNat = 0 := rfl
      simp only [List.length_cons,z] at size
      omega
    have read : (mem src.toNat).toNat = x.toNat := input 0 (Nat.succ_pos _)
    have head : headWord mem src = byte x.toNat := by
      simp only [headWord,byte,readBytes,Nat.mul_zero,Nat.add_zero,read]
    have law : ∀ y : Fin 256, (boolI32 true &&& boolI32 (irel .eq (byte y.val) 36)) =
        dollarWord (some y.val.toUInt8 == some 36) := by decide +kernel
    have test : irel .ne len 0 = true := decide_eq_true nz
    simp only [extra,head,test]
    have cast : x.toNat.toUInt8 = x := UInt8.toNat_inj.mp (Nat.mod_eq_of_lt x.toBitVec.isLt)
    have h : (boolI32 true &&& boolI32 (irel .eq (byte x.toNat) 36)) =
        dollarWord (some x.toNat.toUInt8 == some 36) := law ⟨x.toNat,x.toBitVec.isLt⟩
    simp only [cast] at h
    refine h

theorem unitsBound (a : Row) (valid : Flight.wtf8Ok a = true) : Flight.units a ≤ a.length := by
  have count : ∀ ps : List Nat, ∀ n : Nat,
      ps.foldl (fun k c => k + (if c ≥ 65536 then 2 else 1)) n ≤ n+(Flight.concatMap Flight.utf8 ps).length := by
    refine List.rec (motive := fun ps : List Nat => ∀ n : Nat,
      ps.foldl (fun k c => k + (if c ≥ 65536 then 2 else 1)) n ≤ n+(Flight.concatMap Flight.utf8 ps).length)
      (fun _ => Nat.le_refl _) ?_
    refine fun x xs ih n => ?_
    have width : (if x ≥ 65536 then 2 else 1) ≤ (Flight.utf8 x).length := by
      simp only [Flight.utf8]
      split
      · simp only [ite_eq_right (by omega : ¬ x < 128),ite_eq_right (by omega : ¬ x < 2048),
          ite_eq_right (by omega : ¬ x < 65536),List.length_cons,List.length_nil]
        decide
      · simp only [ite_eq_left (by omega : x < 65536)]
        split
        · simp
        · split <;> simp
    simp only [List.foldl_cons,Flight.concatMap,List.length_append]
    refine Nat.le_trans (ih _) (by omega)
  simp only [Flight.wtf8Ok,Bool.and_eq_true,beq_iff_eq] at valid
  have h := count (Flight.cps a) 0
  simp only [valid.1.2,Nat.zero_add] at h
  refine h

theorem inlineLaw (a : Row) (id : Nat) (tag : Flight.tagOf a 0 = 4)
    (valid : Flight.wtf8Ok (Flight.strOf a 0) = true) (short : (Flight.strOf a 0).length < 1024) :
    let bs := Flight.strOf a 0
    Flight.scalar a 0 id = (Flight.quote (if bs.head? == some 36 then 36::bs else bs),id) := by
  have skip : Flight.isTextRow (Flight.strOf a 0) = false := by
    have few : Flight.units (Flight.strOf a 0) < 1024 := Nat.lt_of_le_of_lt (unitsBound _ valid) short
    have test : decide (1024 ≤ Flight.units (Flight.strOf a 0)) = false :=
      decide_eq_false (Nat.not_le_of_gt few)
    refine congrArg (fun b => b && Flight.wellFormed (Flight.strOf a 0)) test
  simp only [Flight.scalar,tag,skip]
  cases (Flight.strOf a 0).head? == some 36 <;> refine rfl

def suspended (s : State) (pos i p len src : Word) (t : Tail) : State :=
  { s with frames := [frame 295 pos 4 (.i32 i) (.i32 p) (.i32 len) (.i32 src)
    (.i32 t.2.2.2.2.1) (.i32 t.2.2.2.2.2) (⟨297,0,0⟩ :: arms.drop 6)] }

-- From the fetched root through the actual return to next at PC 295.
theorem inlineWtf (l : Layout) (mem : Mem) (saved pos i p len : Word) (t : Tail) (a : Row)
    (tag : Flight.tagOf a 0 = 4) (valid : Flight.wtf8Ok (Flight.strOf a 0) = true)
    (input : holds mem (source l mem p).toNat (Flight.strOf a 0))
    (size : len.toNat = (Flight.strOf a 0).length) (short : len.toNat < 1024)
    (node : p.toNat+8+4 ≤ l.1*65536) (before : (source l mem p).toNat+len.toNat ≤ pos.toNat)
    (max : l.1 ≤ 65536) (cache : (cap l).toNat ≤ l.1*65536)
    (table : tables mem) (base : 512 ≤ pos.toNat) (fits : pos.toNat+len.toNat*6+120 ≤ 2^32) :
    let v := layoutAfter l (pos.toNat+len.toNat*6+120)
    Quoted (suspended (world v mem saved 0) pos i p len (source l mem p) t)
      pos (Flight.scalar a 0 0).1 (atPC (world l mem saved 0) pos i (stringLocals p 4 len t) 137) :=
  let v := layoutAfter l (pos.toNat+len.toNat*6+120)
  let s := world v mem saved 0
  let src := source l mem p
  let u := suspended s pos i p len src t
  let bs := Flight.strOf a 0
  by
    have ⟨enter,space,_,bound⟩ := enterQuote l mem saved pos i p len t short node
      (by omega) max cache fits
    have active : activeQuote s pos i p len src t =
        entry u pos src len (dollarWord (bs.head? == some 36)) 0 := by
      have test : extra len (headWord s.mem src) = dollarWord (bs.head? == some 36) :=
        dollarTest mem src len bs input size
      simp only [activeQuote,test]
      refine rfl
    have call := quoteWtf u pos src len bs (bs.head? == some 36) (List.cons_ne_nil _ _)
      table base input size valid before space bound
    have ⟨fuel,log,out,q,path,span,keep,covers⟩ := call
    have law := inlineLaw a 0 tag valid (by omega)
    have composed := chain enter (active.symm ▸ path : Steps encoder fuel (activeQuote s pos i p len src t)
      { u with mem := out,stack := [.i32 q] } log)
    simp only [law]
    refine ⟨_,log,out,q,composed,span,keep,covers⟩

end Quote
