-- A witness for the *past*, so row proofs can reuse the already checked
-- reachable bounds without a premise about future calls or responses.
def visited (h : Trace) (t : State) : Prop :=
  ∃ ls ep tm n ws s, (ls ++ [ep,tm]).Nodup ∧ serviceStart s tm ∧
    prefixRun ep n (ls ++ [ep,tm]) ws s h t

def checkpoint (i : Nat) (g : Nat) (h : Trace) (s : State) : Prop :=
  visited h s ∧ contextAt s ∧ grid i s ∧ tails h i s ∧
  ∃ cs, book cs i s ∧ (isConn h g = true ↔ g ∈ cs)

def Line (R : Nat → Route) (i : Nat) : Prop :=
  ∀ (s : State) g tr, s.pc = pcAt i → g < 43064 → checkpoint i g tr s →
    R g tr i s → Hop (R g) tr s

def watchTrace (ep : Nat) (ws : List Nat) (tr : Trace) := tr.foldl (watchAfter ep) ws

theorem extendRun (ep : Nat) : ∀ n fs ws s h t, prefixRun ep n fs ws s h t →
    ∀ more u, prefixRun ep 1 (openAfter fs h) (watchTrace ep ws h) t more u →
      prefixRun ep (n+1) fs ws s (h ++ more) u
  | 0, _, _, _, _, _, run', _, _, step' => by
    have ⟨e,r⟩ := run'
    cases e
    cases r
    refine step'
  | n+1, fs, ws, s, h, t, run', more, u, step' => by
    have ⟨v,move⟩ := run'
    refine ⟨v,?_⟩
    cases move with
    | inl cpu => refine .inl ⟨cpu.1,extendRun ep n _ _ _ _ _ cpu.2 _ _ step'⟩
    | inr os =>
      have ⟨ev,tail,e,svc',rest⟩ := os
      cases e
      refine .inr ⟨ev,tail ++ more,rfl,svc',extendRun ep n _ _ _ _ _ rest _ _ step'⟩

theorem walkHistory {R} (lines : interval (Line R) 137 324)
    {ls ep tm ws origin g} (nd : (ls ++ [ep,tm]).Nodup) (start : serviceStart origin tm)
    (small : g < 43064) :
    ∀ n j h s tr t, prefixRun ep j (ls ++ [ep,tm]) ws origin h s → Located (R g h) s →
      prefixRun ep n (openAfter (ls ++ [ep,tm]) h) (watchTrace ep ws h) s tr t →
      Located (R g (h ++ tr)) t
  | 0, _, _, _, _, _, _, loc, run' => by
    have ⟨e,r⟩ := run'
    cases e
    cases r
    simp only [List.append_nil,loc]
  | n+1, j, h, s, tr, t, past, loc, run' => by
    have ⟨i,range,pc,prev⟩ := loc
    have active := (startIndex rows137to324 classifyTrap (fun _ ↦ True.intro) start.1.1 past).2
    have k := (prefixSafety_proof ep j _ ws origin h s start.1.1.1 past).1
    have cp : checkpoint i g h s :=
      ⟨⟨ls,ep,tm,j,ws,origin,nd,start,past⟩,active.1,locate active.2 pc range.2,
        locate (atTails ls ep tm j ws origin h s nd start.1 past) pc range.2,
        clients ls ep tm h,locate (atBook ls ep tm j ws origin h s nd start.1 past).1 pc range.2,
        (generations_proof ls ep tm h g nd k).2.1.symm⟩
    have ⟨cpu,os⟩ := lines _ range.1 range.2 s g h pc small cp prev
    have ⟨u,move⟩ := run'
    cases move with
    | inl inner =>
      have p := extendRun ep j _ _ _ _ _ past [] u ⟨u,.inl ⟨inner.1,rfl,rfl⟩⟩
      simp only [List.append_nil] at p
      refine walkHistory lines nd start small n _ _ _ _ _ p (cpu _ inner.1) inner.2
    | inr outer =>
      have ⟨ev,tail,e,svc',rest⟩ := outer
      cases e
      have p := extendRun ep j _ _ _ _ _ past [ev] u ⟨u,.inr ⟨ev,[],rfl,svc',rfl,rfl⟩⟩
      have last := walkHistory lines nd start small n _ _ _ tail t p (os _ _ _ _ svc')
        (by simp only [snocOpen,watchTrace,List.foldl_append,List.foldl_cons,List.foldl_nil]; refine rest)
      simp only [List.append_assoc,List.singleton_append] at last
      refine last

theorem slotExt {s t : State} {g} (small : g < 43064)
    (frame : ∀ a, 268443648+16*g ≤ a → a < 268443648+16*g+16 → t.byteAt a = s.byteAt a) :
    slot t.mem g = slot s.mem g := by
  have same : ∀ off, off ≤ 12 → field t.mem g off = field s.mem g off :=
    fun off ho ↦ fieldFrame (s := s) (t := t) small ho (fun i hi ↦ frame _ (by omega) (by omega))
  have mode : slotMode t.mem g = slotMode s.mem g := congrArg BitVec.toNat (same 0 (by omega))
  simp only [slot,mode,same 4 (by omega),same 12 (by omega)]

theorem kernelSlot {s t : State} {g n} (small : g < 43064)
    (outside : ∀ i : BitVec 64, i.toNat < (s.getX 1).toNat ∨ (s.getX 1).toNat + n ≤ i.toNat →
      t.mem i = s.mem i) (bound : (s.getX 1).toNat + n ≤ 268443648) :
    slot t.mem g = slot s.mem g := by
  refine slotExt small fun a lo hi ↦ ?_
  have lt : a < 2^64 := by omega
  simp only [State.byteAt,lt,↓reduceIte]
  refine outside _ (.inr ?_)
  simp only [BitVec.toNat_ofNat,Nat.mod_eq_of_lt lt]
  omega

theorem replySlot {s t : State} {g fs ws ev} (small : g < 43064)
    (shape : osShape (s.getX 1).toNat (request s)) (os : svc fs ws s ev t) :
    slot t.mem g = slot s.mem g := by
  have k := os.2.2.1
  cases c : request s <;> cases r : ev.ret <;>
    simp only [kernelReply,c,r,kernelStep,osShape,Bool.and_eq_true,decide_eq_true_eq] at k shape <;> first
    | refine False.elim shape
    | refine False.elim k.2
    | refine False.elim (Bool.false_ne_true k.1)
    | refine congrArg (fun m ↦ slot m g) k.2
    | refine congrArg (fun m ↦ slot m g) k.2.2.2
    | refine congrArg (fun m ↦ slot m g) k.2.2
    | refine kernelSlot small k.2.2.2.1 (by omega)
    | refine kernelSlot small k.2.1 (by omega)
    | refine kernelSlot small k.2.2.1 (by omega)

theorem storeMiss {g : Nat} {m : Mem} {p : BitVec 64} {w : BitVec 32} (small : g < 43064)
    (bound : p.toNat + 4 ≤ 2^64)
    (miss : p.toNat + 4 ≤ 268443648 + 16*g ∨ 268443648 + 16*g + 16 ≤ p.toNat) :
    slot (write32 m p w) g = slot m g := by
  have same : ∀ off, off ≤ 12 → field (write32 m p w) g off = field m g off :=
    fun off ho ↦ read32_write32_off _ _ _ _ bound (by omega) (by omega)
  have mode : slotMode (write32 m p w) g = slotMode m g := congrArg BitVec.toNat (same 0 (by omega))
  simp only [slot,mode,same 4 (by omega),same 12 (by omega)]

-- Split the census at the first fd not yet processed by the current tick.
def lagAt (f cursor : Nat) : Nat := if f < cursor then 0 else 1

theorem stepLag {f n : Nat} (ne : f ≠ n) : lagAt f (n+1) = lagAt f n := by
  simp only [lagAt]
  split <;> split <;> first | refine rfl | omega

theorem tickValid {d a} (ok : valid d a 0) (f sec : Nat) :
    valid d (evolve a f ⟨.clockGettime,.time sec⟩) 1 := by
  simp only [evolve,received,ended,sent,ticked,Bool.or_false,List.append_nil,↓reduceIte]
  cases ok with
  | inl h =>
    have ⟨⟨one,st,bound,age,clean'⟩,v⟩ := h
    refine .inl ⟨⟨one,st,bound,congrArg Nat.succ age,clean'⟩,v⟩
  | inr h => refine .inr h

theorem ageStore {d a} (ok : valid d a 1) (one : d.1 = 1) :
    a.2.2.2 = d.2.2 + 1 ∧ a.2.2.2 ≤ 5 ∧
    (a.2.2.2 < 5 → valid (d.1,d.2.1,a.2.2.2) a 0) := by
  cases ok with
  | inl h =>
    have ⟨⟨_,st,bound,age,clean'⟩,v⟩ := h
    refine ⟨age,by omega,fun lt ↦ .inl ⟨⟨one,st,lt,rfl,clean'⟩,v⟩⟩
  | inr h => have bad : 1 = 2 := one.symm.trans h.1; cases bad

theorem promotePage {d a} (wait : reading d a 0) (yes : verdict a.1 = serve) :
    activePage (a.1,a.2.1,a.2.2.1 ++ [(Tick.head,.ok Tick.head.length)],a.2.2.2) = true :=
  (sendPage _ _ _).mpr ⟨rfl,.inr ⟨wait.2.2.2.2.2,rfl,yes,wait.2.2.2.2.1⟩⟩

theorem ageWrite {m : Mem} {p : BitVec 64} {g a} {w : BitVec 32}
    (hg : g < 43064) (addr : p.toNat = 268443648 + 16*g + 12)
    (v : valid (slot m g) a 1) (one : slotMode m g = 1)
    (num : w.toNat = (field m g 12).toNat + 1) (young : w.toNat < 5) :
    valid (slot (write32 m p w) g) a 0 := by
  have ⟨age',_,next⟩ := ageStore v one
  have eq : w.toNat = a.2.2.2 := num.trans age'.symm
  have mode : slotMode (write32 m p w) g = slotMode m g :=
    congrArg BitVec.toNat (read32_write32_off m p w _ (by omega) (by omega) (by omega))
  have st : field (write32 m p w) g 4 = field m g 4 :=
    read32_write32_off m p w _ (by omega) (by omega) (by omega)
  have age'' : field (write32 m p w) g 12 = w := read32_write32_at _ _ _ _ addr
  simp only [slot,mode,st,age'',eq]
  simp only [eq] at young
  refine next young

theorem wholeChunk {d a} (ok : valid d a 1) (two : d.1 = 2) (b : Bytes) :
    valid d (a.1,a.2.1,a.2.2.1 ++ [(b,.ok b.length)],a.2.2.2) 0 := by
  cases ok with
  | inl h => have bad : 1 = 2 := h.1.1.symm.trans two; cases bad
  | inr h => refine .inr ⟨two,(sendPage _ _ _).mpr ⟨rfl,.inl h.2⟩⟩

theorem oldLive {g tr ev} (after : isConn (tr ++ [ev]) g = true)
    (old : ev.acceptedAs g = false) : isConn tr g = true ∧ ev.closes g = false := by
  simp only [snocConn,old,Bool.false_or,Bool.and_eq_true,Bool.not_eq_true'] at after
  refine after

theorem sameStory {g tr ev} (after : isConn (tr ++ [ev]) g = true)
    (old : ev.acceptedAs g = false) (r : received g ev = []) (w : sent g ev = [])
    (e : ended g ev = false) (clock : ticked ev = false) :
    isConn tr g = true ∧ story (tr ++ [ev]) g = story tr g := by
  have live := (oldLive after old).1
  refine ⟨live,?_⟩
  simp only [snocStory live ev old,evolve,r,w,e,clock,Bool.or_false,List.append_nil,
    Bool.false_eq_true,↓reduceIte]
  refine rfl

theorem readOther {tr g ev f n d lag} (after : isConn (tr ++ [ev]) g = true)
    (call : ev.call = .read f n) (miss : f ≠ g) (ok : valid d (story tr g) lag) :
    valid d (story (tr ++ [ev]) g) lag := by
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,call]
  have ⟨_,same⟩ := sameStory after no
    (by cases r : ev.ret <;> simp only [received,call,r,neqBool miss,Bool.false_eq_true,↓reduceIte])
    (by simp only [sent,call])
    (by cases r : ev.ret <;> simp only [ended,call,r,neqBool miss,Bool.false_and])
    (by simp only [ticked,call])
  simp only [same]; refine ok

theorem sendOther {tr g ev f b d lag} (after : isConn (tr ++ [ev]) g = true)
    (call : ev.call = .sendto f b) (miss : f ≠ g) (ok : valid d (story tr g) lag) :
    valid d (story (tr ++ [ev]) g) lag := by
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,call]
  have ⟨_,same⟩ := sameStory after no (by simp only [received,call])
    (by simp only [sent,call,neqBool miss,Bool.false_eq_true,↓reduceIte])
    (by simp only [ended,call]) (by simp only [ticked,call])
  simp only [same]; refine ok

def incoming (d : Slot) (a : History) (tr : Trace) (g : Nat) (m : Mem) (n : Nat) : Prop :=
  d.1 = 1 ∧ d.2.2 < 5 ∧ a.2.2.2 = d.2.2 ∧ clean a ∧
    (∀ u : State, u.mem = m → a.1 = feed d.2.1 (payload u 268439552 n)) ∧
    ∀ u : State, u.mem = m → ∃ h, tr = h ++ [⟨.read g 4096,.bytes (payload u 268439552 n)⟩] ∧
      isConn h g = true ∧ d.2.1 = feed start (got h g) ∧ verdictOf h g = pending ∧ d.2.2 = age h g

def readResult (d : Slot) (a : History) (tr : Trace) (g : Nat) (m : Mem) (x : BitVec 64) (again parse : Prop) : Prop :=
  (again → valid d a 0) ∧
  (parse → 0 < x.toNat → x.toNat ≤ 4096 → incoming d a tr g m x.toNat)

theorem clientRead {s t : State} {fs ws ev tr g} (os : svc fs ws s ev t)
    (call : request s = .read g 4096) (p : (s.getX 1).toNat = 268439552)
    (live : isConn tr g = true) (ok : valid (slot s.mem g) (story tr g) 0) :
    readResult (slot s.mem g) (story (tr ++ [ev]) g) (tr ++ [ev]) g t.mem (t.getX 0#5)
      (((t.getX 0#5 + 11#64).setWidth 32) = 0#32) (slotMode s.mem g ≠ 2) := by
  have c := os.2.1.trans call
  have k := os.2.2.1
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have x : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  simp only [readResult,snocStory live ev no,x,evolve,received,ended,sent,ticked,c,selfNat,
    Bool.true_and,List.append_nil,Bool.false_eq_true,↓reduceIte]
  cases r : ev.ret <;> simp only [kernelReply,call,r,kernelStep,decide_eq_true_eq,p] at k
  · cases k.1
  · have len := k.1
    have bound := Nat.lt_of_le_of_lt len (show 4096 < 2^64 by decide +kernel)
    simp only [resultX,BitVec.toNat_ofNat,Nat.mod_eq_of_lt bound,selfNat,↓reduceIte,Bool.true_and]
    refine ⟨fun bad ↦ False.elim ?_,fun wait pos _ ↦ ?_⟩
    · have num := congrArg BitVec.toNat bad
      simp only [BitVec.toNat_setWidth,BitVec.toNat_add,BitVec.toNat_ofNat,BitVec.reduceToNat] at num
      omega
    · cases ok with
      | inr page => refine False.elim (wait page.1)
      | inl a =>
        have ⟨⟨one,st,young,age',clean'⟩,pending'⟩ := a
        refine ⟨one,young,age',⟨?_,clean'.2⟩,fun u eq ↦ ?_,fun u eq ↦ ⟨tr,?_,live,st,pending',age'.symm⟩⟩
        · simp only [clean'.1,Bool.false_or,List.isEmpty_eq_false_iff]
          refine List.ne_nil_of_length_pos pos
        · have data := k.2.2
          simp only [payload,State.byteAt,mem_set] at data
          simp only [payload,State.byteAt,eq,data,st]
        · have data := k.2.2
          simp only [payload,State.byteAt,mem_set] at data
          simp only [payload,State.byteAt,eq,data]
          cases ev
          simp only at c r
          cases c
          cases r
          refine rfl
  · cases k.1
  · cases k.1
  · have ⟨lo,hi,_⟩ := k.2
    refine ⟨fun again ↦ ?_,fun _ pos len ↦ False.elim ?_⟩
    · have num := congrArg BitVec.toNat again
      simp only [resultX,BitVec.toNat_setWidth,BitVec.toNat_add,BitVec.toNat_neg,BitVec.toNat_ofNat,BitVec.reduceToNat] at num
      have eq : ∀ e, ev.ret = .err e → e = 11 := by
        refine fun e same ↦ ?_
        have ne := Ret.err.inj (same.symm.trans r)
        omega
      simp only [eq _ r,eagain,show (11 != (11 : Nat)) = false from rfl,Bool.and_false,Bool.or_false]
      refine ok
    · simp only [resultX,BitVec.toNat_neg,BitVec.toNat_ofNat] at len
      omega

theorem sendFull {s t : State} {fs ws ev g b} (os : svc fs ws s ev t)
    (call : request s = .sendto g b) (bound : b.length ≤ 449)
    (full : (t.getX 0#5).toNat = b.length) : ev.ret = .ok b.length := by
  have k := os.2.2.1
  have x : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  cases r : ev.ret <;> simp only [kernelReply,call,r,kernelStep,decide_eq_true_eq] at k
  · have le := k.1
    simp only [x,r,resultX,BitVec.toNat_ofNat] at full
    refine congrArg Ret.ok (by omega)
  · cases k.1
  · cases k.1
  · cases k.1
  · have ⟨lo,hi,_⟩ := k.2
    simp only [x,r,resultX,BitVec.toNat_neg,BitVec.toNat_ofNat] at full
    refine False.elim (by omega)

theorem updatedSend {s t : State} {fs ws ev g b tr} (os : svc fs ws s ev t)
    (live : isConn tr g = true) (call : request s = .sendto g b)
    (full : ev.ret = .ok b.length) :
    let a := story tr g
    story (tr ++ [ev]) g = (a.1,a.2.1,a.2.2.1 ++ [(b,.ok b.length)],a.2.2.2) := by
  have c := os.2.1.trans call
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  simp only [snocStory live ev no,evolve,c,received,sent,ticked,ended,selfNat,full,
    Bool.or_false,↓reduceIte,Bool.false_eq_true]
  refine rfl

theorem testEQ (x y : BitVec 32) :
    (conditionHolds 0#4 (addWithCarry x (~~~y) true).2 = true) = (x.toNat = y.toNat) := by
  simp only [sub_flags32,cond_eq_mk,decide_eq_true_eq]
  refine propext ⟨congrArg BitVec.toNat,BitVec.eq_of_toNat_eq⟩

theorem testNE (x y : BitVec 32) :
    (conditionHolds 1#4 (addWithCarry x (~~~y) true).2 = true) = (x.toNat ≠ y.toNat) := by
  simp only [sub_flags32,cond_ne_mk,decide_eq_false_iff_not]
  refine propext ⟨fun ne eq ↦ ne (BitVec.eq_of_toNat_eq eq),fun ne eq ↦ ne (congrArg BitVec.toNat eq)⟩

theorem testAge (x : BitVec 32) :
    (conditionHolds 3#4 (addWithCarry x (~~~5#32) true).2 = true) = (x.toNat < 5) := by
  have cc : ∀ flags : Flags, conditionHolds 3#4 flags = !flags.c := fun _ ↦ rfl
  simp only [cc,Bool.not_eq_true',sub_flags32,decide_eq_false_iff_not,BitVec.reduceToNat]
  refine propext ⟨Nat.lt_of_not_ge,Nat.not_le_of_lt⟩

theorem modeLoaded {m : Mem} {p : BitVec 64} {g}
    (ptr : p.toNat = 268443648 + 16*g) :
    (((read32 m p).setWidth 64).setWidth 32).toNat = slotMode m g := by
  simp only [slotMode,← eq_ofNat_of_toNat ptr,BitVec.toNat_setWidth]
  omega

theorem readField {m : Mem} {p : BitVec 64} {g off}
    (ptr : p.toNat = 268443648 + 16*g + off) : read32 m p = field m g off := by
  simp only [field,← eq_ofNat_of_toNat ptr]

def atCount : Prop :=
  ∀ ls ep tm n ws s tr t, (ls ++ [ep,tm]).Nodup → serviceStart s tm →
    prefixRun ep n (ls ++ [ep,tm]) ws s tr t → t.pc = pcAt 284 →
    ∀ g, g < 43064 → isConn tr g = true → valid (slot t.mem g) (story tr g) 1

theorem init4 {g tr m} {p : BitVec 64} (hg : g < 43064) (addr : p.toNat = 268443648 + 16*g + 4)
    (v : blank tr g ∧ slotMode m g = 1) :
    blank tr g ∧ slotMode (write32 m p 0) g = 1 ∧ field (write32 m p 0) g 4 = 0 :=
  ⟨v.1,(congrArg BitVec.toNat (read32_write32_off m p 0 _ (by omega) (by omega) (by omega))).trans v.2,
    read32_write32_at _ _ _ _ addr⟩

theorem init8 {g tr m} {p : BitVec 64} (hg : g < 43064) (addr : p.toNat = 268443648 + 16*g + 8)
    (v : blank tr g ∧ slotMode m g = 1 ∧ field m g 4 = 0) :
    blank tr g ∧ slotMode (write32 m p 0) g = 1 ∧ field (write32 m p 0) g 4 = 0 := by
  have mode : slotMode (write32 m p 0) g = slotMode m g :=
    congrArg BitVec.toNat (read32_write32_off m p 0 _ (by omega) (by omega) (by omega))
  have parser : field (write32 m p 0) g 4 = field m g 4 :=
    read32_write32_off m p 0 _ (by omega) (by omega) (by omega)
  refine ⟨v.1,mode.trans v.2.1,parser.trans v.2.2⟩

theorem init12 {g tr m} {p : BitVec 64} (hg : g < 43064) (addr : p.toNat = 268443648 + 16*g + 12)
    (v : blank tr g ∧ slotMode m g = 1 ∧ field m g 4 = 0) :
    valid (slot (write32 m p 0) g) (story tr g) 0 := by
  have mode : slotMode (write32 m p 0) g = slotMode m g :=
    congrArg BitVec.toNat (read32_write32_off m p 0 _ (by omega) (by omega) (by omega))
  have parser : field (write32 m p 0) g 4 = field m g 4 :=
    read32_write32_off m p 0 _ (by omega) (by omega) (by omega)
  have age' : field (write32 m p 0) g 12 = 0 := read32_write32_at _ _ _ _ addr
  have ⟨⟨empty,z,no,open'⟩,one,start'⟩ := v
  simp only [slot,story,mode,parser,age',empty,z,no,open',one,start']
  refine .inl ⟨⟨rfl,rfl,by decide +kernel,rfl,rfl,rfl⟩,rfl⟩

theorem snapshotFrom (history : atCount) : servingSnapshot := by
  refine fun ls ep tm n ws s tr t nd setup run' pc ↦ ?_
  have ⟨before,sec,last,same,effects⟩ := countClock_proof ls ep tm n ws s tr t nd setup.1 run' pc
  have here := locate (atBook ls ep tm n ws s tr t nd setup.1 run').1 pc (by omega)
  simp only [book284] at here
  have small := here.1.2.2.1
  have ok := history ls ep tm n ws s tr t nd setup run' pc
  have live : ∀ f, f ∈ clients ls ep tm tr → isConn tr f = true :=
    fun _ mem ↦ (List.mem_filter.mp mem).2
  have pages := pagesOf (s := t) small live (fun f mem ↦ ok f (small _ mem) (live _ mem))
  have eq : modeClients t (clients ls ep tm tr) = (clients ls ep tm before).filter (served before) := by
    refine pages.trans ?_
    simp only [same]
    refine List.filter_congr fun f mem ↦ (effects f mem).2.1
  have done := (countLive_proof ls ep tm n ws s tr t nd setup.1 run' pc).2.2
  refine ⟨before,sec,last,same,fun f mem ↦ ?_,eq,done.1,fun k u log ret ↦ ?_⟩
  · have now : f ∈ clients ls ep tm tr := by simp only [same]; refine mem
    have v := ok _ (small _ now) (live _ now)
    have ⟨age',page,bytes⟩ := effects f mem
    have iff := validPage v (live _ now)
    simp only [page] at iff
    refine ⟨fun one ↦ ?_,iff⟩
    have w := validWaiting v one
    refine ⟨?_,w⟩
    simp only [waitingAt,verdictOf,age',bytes] at w
    refine ⟨w.1,w.2.1,w.2.2.1,Nat.succ.inj w.2.2.2⟩
  · have ⟨mapped',next,stack,regs,result⟩ := done.2 k u log ret
    refine ⟨mapped',next,stack,regs,result.trans (congrArg List.length eq)⟩
