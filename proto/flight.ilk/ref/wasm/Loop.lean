namespace Quote
open IlkLean.Wasm Lit Next Flat

def simple (c : Nat) := c < 128 ∧ codeAt c ≠ 117
def Simple (a : Row) := ∀ j, j < a.length → simple (Flight.byteAt a j)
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

theorem prefixBody (a : Row) (k : Nat) (valid : Simple a) (bound : k ≤ a.length)
    (clear : ∀ j, j < k → special (Flight.byteAt a j) = false) :
    body a = a.take k ++ body (a.drop k) := by
  refine Nat.rec (motive := fun i => ∀ b : Row, Simple b → i ≤ b.length →
    (∀ j, j < i → special (Flight.byteAt b j) = false) →
    body b = b.take i ++ body (b.drop i)) (fun _ _ _ _ => rfl) ?_ k a valid bound clear
  refine fun i ih b ok enough good => ?_
  cases b with
  | nil => simp only [List.length_nil] at enough; omega
  | cons x xs =>
    have h : x.toNat < 128 := (ok 0 (Nat.succ_pos _)).1
    have cast : x.toNat.toUInt8 = x := by
      refine UInt8.toNat_inj.mp ?_
      refine Nat.mod_eq_of_lt x.toBitVec.isLt
    have e : Flight.escapeCp x.toNat = [x] :=
      Eq.trans ((agreement ⟨x.toNat,h⟩).1 (good 0 (Nat.succ_pos _))) (congrArg (fun y => [y]) cast)
    have tail : Simple xs := by
      refine fun j hj => ?_
      refine ok (j+1) (Nat.succ_lt_succ hj)
    have rest := ih xs tail (Nat.le_of_succ_le_succ enough)
      (by refine fun j hj => ?_; refine good (j+1) (Nat.succ_lt_succ hj))
    simp only [consBody x xs h,e,List.take_succ_cons,List.drop_succ_cons]
    refine congrArg (List.cons x) rest

def Ready (s : State) (dst src stop : Word) (a : Row) :=
  Window s.pages dst src stop a.length ∧ 512 ≤ dst.toNat ∧ tables s.mem ∧
  holds s.mem src.toNat a ∧ Simple a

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
  · refine fun j hj => ?_
    simp only [List.length_drop] at hj
    simp only [Flight.byteAt,List.getD,List.getElem?_drop]
    refine valid (k+j) (by omega)

def Covers (dst width : Nat) (writes : List Store) :=
  ∀ w, w ∈ writes → dst ≤ w.addr ∧ w.addr+w.len ≤ dst+width

-- The loop ends immediately before the closing quote. The stronger lower bound
-- on the emitted length absorbs even the last speculative block into the row.
def Run (s : State) (dst stop : Word) (a : Row) (start : State) :=
  ∃ (fuel : Nat) (log : List Store) (mem : Mem) (endPos : Word) (t : Tail) (v : Vec),
    Steps encoder fuel start (loopState { s with mem := mem } endPos stop stop t v 212 []) log ∧
    Span mem dst.toNat endPos.toNat (body a) ∧
    dst.toNat+a.length ≤ endPos.toNat ∧ endPos.toNat ≤ dst.toNat+6*a.length ∧
    FrameOK s.mem mem dst.toNat (endPos.toNat-dst.toNat) ∧
    Covers dst.toNat (endPos.toNat-dst.toNat) log

theorem prepend (s : State) (dst stop d : Word) (a b out : Row)
    (start mid : State) (mem : Mem) (fuel width : Nat) (log : List Store)
    (step : Steps encoder fuel start mid log)
    (span : Span mem dst.toNat d.toNat out) (law : body a = out ++ body b)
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

theorem scalarMore (s : State) (dst src stop : Word) (t : Tail) (v : Vec)
    (x : UInt8) (xs : Row) (ready : Ready s dst src stop (x::xs))
    (ih : IH (rank (x::xs) false)) :
    Run s dst stop (x::xs) (loopState s dst src stop t v 69) :=
  let c := x.toNat
  let u := put s dst (width c).toNat (payload c).toNat
  by
    have ⟨w,base,tab,read,valid⟩ := ready
    have ⟨len,sep,_,room,_⟩ := w
    have ok : simple c := valid 0 (Nat.succ_pos _)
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
    refine prepend s dst stop _ (x::xs) xs _ _ _ _ _ _ _ path span (consBody x xs ok.1)
      (by simp only [List.length_cons]; omega) (by simp only [List.length_cons]; omega)
      (by omega) keep (oneStore _ _) tail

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
    have ⟨w,_,_,read,valid⟩ := ready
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
    have law := prefixBody a k.toNat valid limit (by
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

end Quote
