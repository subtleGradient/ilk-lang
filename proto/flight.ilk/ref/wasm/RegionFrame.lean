namespace Quote
open IlkLean.Wasm Lit Flat

-- Derive protection of every byte outside the three writable regions
-- from membership of the actual stores, including overwritten stores.
def Allowed (a : Row) (len p n : Nat) :=
  (11264 ≤ p ∧ p+n ≤ 11776 ∧ p%8+n ≤ 6) ∨ (11776 ≤ p ∧ p+n ≤ 11808) ∨
  (alignedBase a ≤ p ∧ p+n ≤ alignedBase a+len)

theorem allowedWrite {a : Row} {len p n : Nat} {f : Frame} (ok : writable a len f p n = true) :
    Allowed a len p n := by
  simp only [writable] at ok; split at ok
  · simp only [Bool.or_eq_true,frameBytes,Bool.and_eq_true_iff,inside,decide_eq_true_eq] at ok
    cases ok with
    | inl frame => refine Or.inl ⟨frame.1.1,frame.1.2,frame.2⟩
    | inr out => refine Or.inr (Or.inr out)
  · refine Or.inr (Or.inr (of_decide_eq_true ok))
  · refine Or.inr (Or.inr (of_decide_eq_true ok))
  · refine Or.inr (Or.inr (of_decide_eq_true ok))
  · refine Or.inr (Or.inr (of_decide_eq_true ok))
  · refine Or.inr (Or.inl (of_decide_eq_true ok))
  · cases ok

def Logs (a : Row) (len : Nat) : Outcome → Prop
  | .next _ ws => ∀ w, w ∈ ws → Allowed a len w.addr w.len
  | _ => True

theorem blankLog (a : Row) (len : Nat) (s : State) : Logs a len (.next s []) := by
  refine fun _ h => ?_; cases h

theorem exitLog (a : Row) (len : Nat) (s : State) (f : Frame) (fs : List Frame) :
    Logs a len (leave s f fs) := by
  simp only [leave]; split
  · refine True.intro
  · cases fs with
    | nil => refine True.intro
    | cons _ _ => refine blankLog _ _ _

theorem logged (a : Row) (len : Nat) (s : State) (p n : Nat) (ok : Allowed a len p n) :
    Logs a len (.next s [⟨p,n⟩]) := by
  refine fun w h => ?_; cases List.mem_singleton.mp h; refine ok

theorem regionLogStep (M : Module) (a : Row) (len : Nat) (s : State) (ok : permitted M a len s = true) :
    Logs a len (step M s) := by
  simp only [step]
  repeat first
    | refine True.intro
    | refine blankLog _ _ _
    | refine exitLog _ _ _ _ _
    | (refine logged _ _ _ _ _ ?_; simp only [permitted, *] at ok
       first
       | refine allowedWrite ok
       | refine allowedWrite (Bool.and_eq_true_iff.mp ok).2
       | refine Or.inr (Or.inr (of_decide_eq_true (Bool.and_eq_true_iff.mp ok).2)))
    | split

theorem regionLogRun (M : Module) (a : Row) (len fuel : Nat) (s t : State) (prior final : List Store) (vs : List Val)
    (ok : runGo M fuel s prior = (.done vs t,final))
    (safe : ∀ i u log, runGo M i s prior = (.fuel u,log) → permitted M a len u = true)
    (prev : ∀ w, w ∈ prior → Allowed a len w.addr w.len) :
    ∀ w, w ∈ final → Allowed a len w.addr w.len := by
  refine Nat.rec (motive := fun k => ∀ v l, runGo M k v l = (.done vs t,final) →
    (∀ i u log, runGo M i v l = (.fuel u,log) → permitted M a len u = true) →
    (∀ w, w ∈ l → Allowed a len w.addr w.len) → ∀ w, w ∈ final → Allowed a len w.addr w.len)
    ?_ ?_ fuel s prior ok safe prev
  · refine fun _ _ h => ?_; cases h
  · refine fun k ih v l h path old => ?_
    cases e : step M v with
    | done _ _ => simp only [runGo,e] at h; cases h; refine old
    | trap _ => simp only [runGo,e] at h; cases h
    | invalid _ => simp only [runGo,e] at h; cases h
    | next u writes =>
      have fresh := regionLogStep M a len v (path 0 v l rfl)
      simp only [e,Logs] at fresh; simp only [runGo,e] at h
      refine ih u _ h ?_ ?_
      · refine fun i b ws pre => ?_; refine path (i+1) b ws ?_; simp only [runGo,e,pre]
      · refine fun w hw => ?_; cases List.mem_append.mp hw with
        | inl x => refine old w x
        | inr x => refine fresh w x

def Protected (a : Row) (len i : Nat) :=
  (i < 11264 ∨ 11776 ≤ i ∨ 6 ≤ i%8) ∧ (i < 11776 ∨ 11808 ≤ i) ∧
  (i < alignedBase a ∨ alignedBase a+len ≤ i)

def FrameLaw (a : Row) (len : Nat) (s t : State) (log : List Store) :=
  (∀ w, w ∈ log → Allowed a len w.addr w.len) ∧ ∀ i, Protected a len i → t.mem i = s.mem i

theorem regionFrame {M : Module} {a : Row} {len g fuel : Nat} {args : List Val} {s t : State} {ret : Word} {log : List Store}
    (safe : Confined M a len g args s) (run : Export M g args s fuel t ret log) : FrameLaw a len s t log := by
  have bound : ∀ w, w ∈ log → Allowed a len w.addr w.len := by
    have ok := run.1
    simp only [Confined,invoke] at safe ok
    cases e : M.funcs[g]? with
    | none => simp only [e] at ok; cases ok
    | some fn =>
      simp only [e] at safe ok
      refine regionLogRun M a len _ _ _ _ _ _ ok safe ?_
      refine fun _ h => ?_; cases h
  refine ⟨bound,fun i outside => ?_⟩
  refine run.2.2.1.2.2.2 i ?_
  refine fun w hw => ?_
  have valid := bound w hw
  simp only [Protected] at outside
  simp only [Allowed] at valid
  omega

-- Each yield protects even the suffix above that piece's own length.
-- Across the entire stream compare with the original, uploaded memory.
def Keeps (a : Row) (n : Nat) (m : Mem) (s : State) := ∀ i, Protected a n i → s.mem i = m i

def FramedTrace (M : Module) (a : Row) (addr : Word) (m : Mem) (bound : Nat) : Nat → State → Row → Prop
  | 0, s, bs => bs = [] ∧ ∃ t, Export M 5 [] s 17 t 0 [] ∧ FrameLaw a 0 s t [] ∧ Keeps a bound m t
  | n+1, s, bs => ∃ fuel t len log part rest,
      Export M 5 [] s fuel t len log ∧ FrameLaw a len.toNat s t log ∧ Keeps a bound m t ∧ 0 < len.toNat ∧
      Within t addr.toNat len.toNat ∧ Export M 2 [] (Resume.returned t len) 2 t addr [] ∧
      len.toNat = List.length part ∧ holds t.mem addr.toNat part ∧
      bs = part ++ rest ∧ FramedTrace M a addr m bound n (Resume.returned t addr) rest

theorem protectShorter (a : Row) (n k i : Nat) (le : n ≤ k) (out : Protected a k i) : Protected a n i := by
  refine ⟨out.1,out.2.1,?_⟩
  cases out.2.2 with
  | inl low => refine Or.inl low
  | inr high => refine Or.inr (Nat.le_trans (Nat.add_le_add_left le _) high)

theorem frameTrace (M : Module) (a : Row) (addr : Word) (m : Mem) (bound n : Nat) (s : State) (bs : Row)
    (trace : RegionTrace M a addr n s bs) (keep : Keeps a bound m s) (le : bs.length ≤ bound) :
    FramedTrace M a addr m bound n s bs := by
  refine Nat.rec (motive := fun k => ∀ u xs, RegionTrace M a addr k u xs → Keeps a bound m u → xs.length ≤ bound →
    FramedTrace M a addr m bound k u xs) ?_ ?_ n s bs trace keep le
  · refine fun u xs h same _ => ?_
    have ⟨empty,safe,t,call⟩ := h
    have frame := regionFrame safe call
    refine ⟨empty,t,call,frame,fun i out => ?_⟩
    refine Eq.trans (frame.2 i ?_) (same i out)
    refine protectShorter a _ _ _ (Nat.zero_le _) out
  · refine fun k ih u xs h same small => ?_
    have ⟨f,t,len,log,part,rest,call,safe,nz,room,read,_,size,bytes,eq,tail⟩ := h
    have frame := regionFrame safe call
    simp only [eq,List.length_append] at small
    have post : Keeps a bound m t := by
      refine fun i out => ?_; refine Eq.trans (frame.2 i ?_) (same i out)
      refine protectShorter a _ _ _ (Nat.le_trans (Nat.le_of_eq size) (Nat.le_trans (Nat.le_add_right _ _) small)) out
    refine ⟨f,t,len,log,part,rest,call,frame,post,nz,room,read,size,bytes,eq,ih _ _ tail post (Nat.le_trans (Nat.le_add_left _ _) small)⟩

theorem streamFrame (M : Module) (arg : Word) (a : Row) (ok : Regional M arg a) :
    let l := heapLayout a arg (Flight.nodeCount a)
    let uploaded := writeArena Decimal.mem a
    let started := passZero l uploaded
    ∃ n, FramedTrace M a (base l) uploaded (Flight.encode a).length (n+1)
      (Resume.returned started 0) (Flight.encode a) := by
  have ⟨_,_,_,n,h⟩ := ok
  refine ⟨n,frameTrace M a _ _ _ _ _ _ h ?_ (Nat.le_refl _)⟩
  refine fun _ _ => ?_; refine rfl

-- Expose read spans independently of the monitor's instruction match.
-- The only permission past the arena is one byte at its end, for the
-- eager first-character test of a zero-length string at next PC 290.
def ReadSpan (a : Row) (f : Frame) (p n : Nat) :=
  (65536 ≤ p ∧ p+n ≤ 65536+a.length) ∨
  (f.func = 5 ∧ f.pc = 290 ∧ f.locals[4]? = some (.i32 0) ∧ p = 65536+a.length ∧ n = 1) ∨
  (11264 ≤ p ∧ p+n ≤ 11776 ∧ p%8+n ≤ 6) ∨ (11776 ≤ p ∧ p+n ≤ 11808) ∨
  p+n ≤ 200 ∨ (256 ≤ p ∧ p+n ≤ 272) ∨ (288 ≤ p ∧ p+n ≤ 347) ∨
  (f.func = 9 ∧ f.pc = 77 ∧ 384 ≤ p ∧ p+n ≤ 640) ∨ (1024 ≤ p ∧ p+n ≤ 10896)

theorem heapRead (a : Row) (p n : Nat) (hit : inside (65536+Flight.heapBase a) (65536+a.length) p n = true) :
    65536 ≤ p ∧ p+n ≤ 65536+a.length := by
  simp only [inside,decide_eq_true_eq] at hit; refine ⟨Nat.le_trans (Nat.le_add_right _ _) hit.1,hit.2⟩

theorem readSpan (a : Row) (f : Frame) (p n : Nat) (size : Flight.heapBase a ≤ a.length)
    (ok : readable a f p n = true) : ReadSpan a f p n := by
  have lo : 16 ≤ Flight.heapBase a := Nat.le_add_right _ _
  simp only [readable] at ok
  split at ok
  · simp only [inside,decide_eq_true_eq] at ok; refine Or.inl ⟨ok.1,Nat.le_trans ok.2 (by omega)⟩
  · split at ok
    · cases Bool.or_eq_true_iff.mp ok with
      | inl hit => refine Or.inl (heapRead _ _ _ hit)
      | inr edge =>
        have ⟨⟨one,last⟩,zero⟩ := Bool.and_eq_true_iff.mp edge |>.imp_left Bool.and_eq_true_iff.mp
        refine Or.inr (Or.inl ⟨‹_›,eq_of_beq ‹_›,?_,eq_of_beq last,eq_of_beq one⟩)
        split at zero
        · simp only [eq_of_beq zero, *]
        · cases zero
    · simp only [frameBytes,inside,Bool.or_eq_true,Bool.and_eq_true_iff,decide_eq_true_eq] at ok
      cases ok with
      | inl stack => refine Or.inr (Or.inr (Or.inl ⟨stack.1.1,stack.1.2,stack.2⟩))
      | inr node => refine Or.inl ⟨Nat.le_trans (by decide : 65536 ≤ 65552) node.1,Nat.le_trans node.2 (Nat.add_le_add_left size _)⟩
  · cases Bool.or_eq_true_iff.mp ok with
    | inl lit => refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl (of_decide_eq_true lit)))))))
    | inr scr => refine Or.inr (Or.inr (Or.inr (Or.inl (of_decide_eq_true scr))))
  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl (of_decide_eq_true ok))))))
  · refine Or.inl (heapRead _ _ _ ok)
  · split at ok
    · have pc : f.pc = 77 := eq_of_beq ‹_›
      have fn : f.func = 9 := ‹_›
      refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl (⟨fn,pc,of_decide_eq_true ok⟩))))))))
    · cases Bool.or_eq_true_iff.mp ok with
      | inl heap => refine Or.inl (heapRead _ _ _ heap)
      | inr hex => refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl (of_decide_eq_true hex))))))
  · simp only [inside,decide_eq_true_eq] at ok; refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inl (ok.2)))))
  · cases Bool.or_eq_true_iff.mp ok with
    | inl tab => refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (of_decide_eq_true tab))))))))
    | inr scr => refine Or.inr (Or.inr (Or.inr (Or.inl (of_decide_eq_true scr))))
  · cases ok

theorem prefixReads {M : Module} {a : Row} {len g : Nat} {args : List Val} {s : State}
    (size : Flight.heapBase a ≤ a.length) (safe : Confined M a len g args s)
    (i : Nat) (u : State) (log : List Store) (pre : invoke M g args s i = (.fuel u,log))
    (f : Frame) (fs : List Frame) (fn : Func) (top : u.frames = f::fs) (body : M.funcs[f.func]? = some fn) :
    (∀ op off p xs, fn.body[f.pc]? = some (.load op off) → u.stack = .i32 p :: xs →
      ReadSpan a f (p.toNat+off) (loadSize op)) ∧
    (∀ n src dst xs, fn.body[f.pc]? = some .memoryCopy → u.stack = .i32 n :: .i32 src :: .i32 dst :: xs →
      ReadSpan a f src.toNat n.toNat) := by
  have ok := safe i u log pre
  refine ⟨?_,?_⟩
  · refine fun op off p xs inst stack => ?_
    simp only [permitted,top,body,inst,stack] at ok; refine readSpan a f _ _ size ok
  · refine fun n src dst xs inst stack => ?_
    simp only [permitted,top,body,inst,stack,Bool.and_eq_true_iff,Bool.or_eq_true] at ok
    cases ok.1 with
    | inl heap => refine Or.inl (heapRead _ _ _ heap.2)
    | inr lit => refine readSpan a f _ _ size lit.2

end Quote
