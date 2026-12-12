theorem changedCountOrSkipped_proof : changedCountOrSkipped := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> decide +kernel

-- A row may use any property established from the executed prefix. Unlike
-- visited, keep the setup and current watch list tied to this run.
abbrev Monitor := List Nat → Nat → Nat → Route

def Past (ls : List Nat) (ep tm : Nat) (tr : Trace) (s : State) : Prop :=
  ∃ o n, traceStart ls ep tm o ∧ prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) o tr s

def CheckpointAt (ls : List Nat) (ep tm : Nat) (tr : Trace) (i : Nat) (s : State) : Prop :=
  Past ls ep tm tr s ∧ contextAt s ∧ grid i s ∧ book (clients ls ep tm tr) i s ∧
    (∀ f, f < 43064 → historyAt f tr i s) ∧
    (∀ f, f ∈ clients ls ep tm tr ↔ isConn tr f = true)

theorem recover {ls ep tm tr i s} (past : Past ls ep tm tr s)
    (pc : s.pc = pcAt i) (hi : i < 324) : CheckpointAt ls ep tm tr i s := by
  have ⟨o,n,start,run'⟩ := past
  have nd := start.2.1
  have active := (startIndex rows137to324 classifyTrap (fun _ ↦ True.intro) start.1.1.1 run').2
  have k := (prefixSafety_proof ep n _ _ o tr s start.1.1.1.1 run').1
  refine ⟨past,active.1,locate active.2 pc hi,
    locate (atBook ls ep tm n _ o tr s nd start.1.1 run').1 pc hi,
    fun g hg ↦ locate (observed nd start.1 run' hg) pc hi,
    fun g ↦ (generations_proof ls ep tm tr g nd k).2.1⟩

def Audit (R : Monitor) (i : Nat) : Prop :=
  ∀ ls ep tm tr s, s.pc = pcAt i → CheckpointAt ls ep tm tr i s →
    R ls ep tm tr i s → Hop (R ls ep tm) tr s

theorem inductPast {P : Trace → State → Prop} {ls ep tm o} (start : traceStart ls ep tm o)
    (step' : ∀ tr s, Past ls ep tm tr s → P tr s →
      ∀ more t, prefixRun ep 1 (openAfter (ls ++ [ep,tm]) tr) (watchTrace ep (tm :: ls) tr) s more t →
        P (tr ++ more) t) :
    ∀ n j h s tr t, prefixRun ep j (ls ++ [ep,tm]) (tm :: ls) o h s → P h s →
      prefixRun ep n (openAfter (ls ++ [ep,tm]) h) (watchTrace ep (tm :: ls) h) s tr t →
      P (h ++ tr) t
  | 0, _, _, _, _, _, _, prev, run' => by
    have ⟨e,r⟩ := run'
    cases e
    cases r
    simp only [List.append_nil,prev]
  | n+1, j, h, s, tr, t, past, prev, run' => by
    have ⟨u,move⟩ := run'
    have next := step' h s ⟨o,j,start,past⟩ prev
    cases move with
    | inl inner =>
      have one : prefixRun ep 1 (openAfter (ls ++ [ep,tm]) h) (watchTrace ep (tm :: ls) h) s [] u :=
        ⟨u,.inl ⟨inner.1,rfl,rfl⟩⟩
      have p := extendRun ep j _ _ _ _ _ past [] u one
      have v := next _ _ one
      simp only [List.append_nil] at p v
      refine inductPast start step' n _ _ _ _ _ p v inner.2
    | inr outer =>
      have ⟨ev,tail,e,svc',rest⟩ := outer
      cases e
      have one : prefixRun ep 1 (openAfter (ls ++ [ep,tm]) h) (watchTrace ep (tm :: ls) h) s [ev] u :=
        ⟨u,.inr ⟨ev,[],rfl,svc',rfl,rfl⟩⟩
      have p := extendRun ep j _ _ _ _ _ past [ev] u one
      have last := inductPast start step' n _ _ _ tail t p (next _ _ one)
        (by simp only [snocOpen,watchTrace,List.foldl_append,List.foldl_cons,List.foldl_nil]; refine rest)
      simp only [List.append_assoc,List.singleton_append] at last
      refine last

theorem audited {R : Monitor} (rows : interval (Audit R) 137 324)
    (init : ∀ ls ep tm o, traceStart ls ep tm o → R ls ep tm [] 137 o)
    {ls ep tm tr t} (past : Past ls ep tm tr t) : Located (R ls ep tm tr) t := by
  have ⟨o,n,start,run'⟩ := past
  refine inductPast (P := fun h s => Located (R ls ep tm h) s) start ?_ n 0 [] o tr t ⟨rfl,rfl⟩
    ⟨137,by decide +kernel,start.1.1.1.1,init _ _ _ _ start⟩ run'
  refine fun h s seen loc more u one ↦ ?_
  have ⟨i,range,pc,v⟩ := loc
  have ⟨cpu,os⟩ := rows i range.1 range.2 _ _ _ _ _ pc (recover seen pc range.2) v
  have ⟨z,move⟩ := one
  cases move with
  | inl a =>
    have ⟨inner,e,r⟩ := a
    cases e
    cases r
    simp only [List.append_nil]
    refine cpu _ inner
  | inr a =>
    have ⟨ev,tail,e,svc',nil,r⟩ := a
    cases e
    cases nil
    cases r
    refine os _ _ _ _ svc'

theorem decodeCount (sec c : Nat) (small : c ≤ 43000) : countIn (render sec c) = c := by
  have shape : ((render sec c).drop 28).take 5 = dec 5 c := by
    simp only [render,chunk,tick.render.Proof.update_length]
    refine rfl
  have digit : ∀ n : Nat, (48 + n % 10).toUInt8.toNat - 48 = n % 10 := by
    refine fun n ↦ ?_
    refine Eq.trans (congrArg (fun x : Nat => x - 48)
      (show (48 + n % 10).toUInt8.toNat = (48 + n % 10) % 256 from rfl)) (by omega)
  simp only [countIn,shape,show (5 : Nat) = Nat.succ 4 from rfl,dec,List.nil_append,
    List.cons_append,List.foldl_cons,List.foldl_nil,digit]
  omega

def offered (f : Nat) (a : Trace) : Bool := a.any (fun ev => !(sendsTo f [ev]).isEmpty)
def paid (tr : Trace) : Prop :=
  ∀ h sec a, lastClock tr = some (h,sec,a) → ∀ f, served h f = true → offered f a = true

theorem noDebt {tr} (p : paid tr) (f : Nat) : owesChunk tr f = false := by
  cases e : lastClock tr with
  | none => simp only [owesChunk,e]
  | some x =>
    have ⟨h,sec,a⟩ := x
    cases b : served h f with
    | false => simp only [owesChunk,e,b,Bool.false_and]
    | true =>
      have y := p _ _ _ e f b
      simp only [offered] at y
      simp only [owesChunk,e,y,Bool.not_true,Bool.and_false]

theorem appendClock (sec : Nat) : ∀ h : Trace,
    lastClock (h ++ [⟨.clockGettime,.time sec⟩]) = some (h,sec,[])
  | [] => rfl
  | e :: h => by simp only [List.cons_append,lastClock,appendClock sec h]

theorem sinceClock (ev : IlkLean.Linux.Step) (ne : ev.call ≠ .clockGettime) : ∀ h : Trace,
    lastClock (h ++ [ev]) = (lastClock h).map (fun x => (x.1,x.2.1,x.2.2 ++ [ev]))
  | [] => by cases ev; simp only [lastClock,List.nil_append]; split <;> first | refine rfl | refine False.elim (ne rfl)
  | e :: h => by
    simp only [List.cons_append,lastClock,sinceClock ev ne h]
    cases a : lastClock h with
    | some x => refine rfl
    | none =>
      cases e with
      | mk call ret => cases call <;> cases ret <;> refine rfl

theorem paidStep {ev : IlkLean.Linux.Step} {tr} (p : paid tr) (ne : ev.call ≠ .clockGettime) :
    paid (tr ++ [ev]) := by
  refine fun h sec a e f yes ↦ ?_
  simp only [sinceClock ev ne] at e
  cases c : lastClock tr with
  | none => simp only [c,Option.map] at e; cases e
  | some x =>
    have ⟨b,t,l⟩ := x
    simp only [c,Option.map,Option.some.injEq,Prod.mk.injEq] at e
    have ⟨r,s,u⟩ := e
    cases r
    cases s
    cases u
    have seen := p _ _ _ c f yes
    simp only [offered] at seen
    simp only [offered,List.any_append,seen,Bool.true_or]

def uniform (b : Bytes) (ev : IlkLean.Linux.Step) : Bool :=
  match ev.call with
  | .sendto _ bytes => bytes == b
  | _ => true

def frontier (h tr a : Trace) (cur : Nat) : Prop :=
  (∀ f, f < cur → served h f = true → offered f a = true) ∧
  ∀ f, cur ≤ f → served h f = served tr f ∧ offered f a = false

def scanAt (ls : List Nat) (ep tm : Nat) (tr : Trace) (m : Mem) (cur high : Nat) : Prop :=
  ∃ h sec a, lastClock tr = some (h,sec,a) ∧
    (∀ g, served h g = true → g < high) ∧ tickCount ls ep tm h ≤ 43000 ∧
    (∀ s : State, s.mem = m → payload s 268436544 47 = render sec (tickCount ls ep tm h)) ∧
    a.all (uniform (render sec (tickCount ls ep tm h))) = true ∧ frontier h tr a cur

theorem scanEnd {ls ep tm tr m high} (inv : scanAt ls ep tm tr m high high) : paid tr := by
  have ⟨b,t,l,last,top,_,_,_,fwd,_⟩ := inv
  refine fun h sec a e f yes ↦ ?_
  cases Option.some.inj (last.symm.trans e)
  refine fwd f (top f yes) yes

theorem scanSkip {ls ep tm tr m cur high} (inv : scanAt ls ep tm tr m cur high)
    (no : served tr cur ≠ true) : scanAt ls ep tm tr m (cur+1) high := by
  have ⟨h,t,l,last,top,bd,buf,all,fwd,back⟩ := inv
  refine ⟨h,t,l,last,top,bd,buf,all,fun f lt yes ↦ ?_,fun f ge ↦ back f (by omega)⟩
  refine (Decidable.em (f = cur)).elim (fun e ↦ ?_) (fun ne ↦ fwd f (by omega) yes)
  cases e
  refine False.elim (no ((back cur (by omega)).1.symm.trans yes))

theorem scanStore {ls ep tm tr m cur high} (inv : scanAt ls ep tm tr m cur high)
    {p : BitVec 64} (lo : 268443648 ≤ p.toNat) (hi : p.toNat + 4 ≤ 2^64) (w : BitVec 32) :
    scanAt ls ep tm tr (write32 m p w) cur high := by
  have ⟨h,t,l,last,top,bd,buf,all,rest⟩ := inv
  refine ⟨h,t,l,last,top,bd,fun s e ↦ ?_,all,rest⟩
  refine Eq.trans ?_ (buf (s.setMem m) rfl)
  refine List.map_congr_left fun i mem ↦ ?_
  have lt := List.mem_range.mp mem
  have addr : 268436544 + i < 2^64 := by omega
  simp only [State.byteAt,addr,↓reduceIte,e,mem_set]
  have miss : 4 ≤ (BitVec.ofNat 64 (268436544+i) - p).toNat := by
    simp only [BitVec.toNat_sub,BitVec.toNat_ofNat,Nat.mod_eq_of_lt addr]
    omega
  simp only [write32_other m p _ w miss]

theorem servedLive {tr f} (yes : served tr f = true) : isConn tr f = true := by
  simp only [served,Bool.and_eq_true] at yes
  refine yes.1.1.1.1

theorem sameServed {tr f ev} (no : ev.acceptedAs f = false) (stay : ev.closes f = false)
    (rd : received f ev = []) (wr : sent f ev = []) (end' : ended f ev = false) :
    served (tr ++ [ev]) f = served tr f := by
  have eq : isConn (tr ++ [ev]) f = isConn tr f := by
    simp only [snocConn,no,stay,Bool.not_false,Bool.and_true,Bool.false_or]
  cases live : isConn tr f with
  | false => simp only [served,eq,live,Bool.false_and]
  | true =>
    simp only [pageEq (eq.trans live),pageEq live,snocStory live ev no,activePage,evolve,
      rd,wr,end',Bool.or_false,List.append_nil]
    refine rfl

theorem scanClose {ls ep tm tr m cur high} (inv : scanAt ls ep tm tr m cur high)
    {ev : IlkLean.Linux.Step} {g} (call : ev.call = .close g) (lt : g < cur) :
    scanAt ls ep tm (tr ++ [ev]) m cur high := by
  have ⟨h,t,l,last,top,bd,buf,all,fwd,back⟩ := inv
  have ne : ev.call ≠ .clockGettime := fun e ↦ by cases call.symm.trans e
  refine ⟨h,t,l ++ [ev],?_,top,bd,buf,?_,fun f hlt yes ↦ ?_,fun f ge ↦ ?_⟩
  · simp only [sinceClock ev ne,last,Option.map]
  · simp only [List.all_append,all,List.all_cons,List.all_nil,uniform,call,Bool.and_true]
  · have seen := fwd f hlt yes
    simp only [offered] at seen
    simp only [offered,List.any_append,seen,Bool.true_or]
  · have ⟨same,unpaid⟩ := back f ge
    refine ⟨same.trans (Eq.symm (sameServed ?_ ?_ ?_ ?_ ?_)),?_⟩
    · simp only [Step.acceptedAs,call]
    · simp only [Step.closes,call,neqBool (show g ≠ f from by omega)]
    · simp only [received,call]
    · simp only [sent,call]
    · simp only [ended,call]
    · simp only [offered] at unpaid
      simp only [offered,List.any_append,unpaid]
      simp only [List.any_cons,List.any_nil,sendsTo,call]; refine rfl

-- Use the concrete byte decision rather than the classical lawful BEq instance.
theorem selfBytes : ∀ b : Bytes, (b == b) = true
  | [] => rfl
  | x :: xs => by
    have t : (x == x) = true := decide_eq_true (Eq.refl x)
    refine Eq.trans (show (x :: xs == x :: xs) = ((x == x) && (xs == xs)) from rfl) ?_
    simp only [t,selfBytes xs,Bool.and_true]

theorem scanSend {ls ep tm tr m cur high b} (inv : scanAt ls ep tm tr m cur high)
    (data : ∀ s : State, s.mem = m → b = payload s 268436544 47) (s : State) (mem : s.mem = m)
    (yes : served tr cur = true) :
    owesChunk tr cur = true ∧ tickChunkOk exact ls ep tm tr b = true ∧
    ∀ ev : IlkLean.Linux.Step, ev.call = .sendto cur b →
      scanAt ls ep tm (tr ++ [ev]) m (cur+1) high := by
  have ⟨h,t,l,last,top,bd,buf,all,fwd,back⟩ := inv
  have eq := (data s mem).trans (buf s mem)
  have ⟨same,unpaid⟩ := back cur (by omega)
  have old := same.trans yes
  refine ⟨?_,?_,fun ev call ↦ ?_⟩
  · simp only [offered] at unpaid
    simp only [owesChunk,last,old,yes,unpaid]; refine rfl
  · simp only [tickChunkOk,last,eq,decodeCount t _ bd,exact,selfBytes,selfNat,Bool.true_and]
    refine List.all_eq_true.mpr fun e he ↦ ?_
    have body := List.all_eq_true.mp all e he
    cases c : e.call <;> simp only [uniform,c] at body <;> simp only [body,Bool.or_true]
  · have ne : ev.call ≠ .clockGettime := fun e ↦ by cases call.symm.trans e
    refine ⟨h,t,l ++ [ev],?_,top,bd,buf,?_,fun f lt give ↦ ?_,fun f ge ↦ ?_⟩
    · simp only [sinceClock ev ne,last,Option.map]
    · simp only [List.all_append,all,List.all_cons,List.all_nil,uniform,call,eq,selfBytes,Bool.and_true]
    · refine (Decidable.em (cur = f)).elim (fun hit ↦ ?_) (fun miss ↦ ?_)
      · simp only [offered,List.any_append,List.any_cons,List.any_nil,sendsTo,call,hit,selfNat,↓reduceIte,
          List.isEmpty_cons,Bool.not_false,Bool.true_or,Bool.or_true]
      · have seen := fwd f (by omega) give
        simp only [offered] at seen
        simp only [offered,List.any_append,seen,Bool.true_or]
    · have ⟨still,unsent⟩ := back f (by omega)
      have diff := neqBool (show cur ≠ f from by omega)
      refine ⟨still.trans (Eq.symm (sameServed ?_ ?_ ?_ ?_ ?_)),?_⟩
      · simp only [Step.acceptedAs,call]
      · simp only [Step.closes,call]
      · simp only [received,call]
      · simp only [sent,call,diff,Bool.false_eq_true,↓reduceIte]
      · simp only [ended,call]
      · simp only [offered] at unsent
        simp only [offered,List.any_append,unsent]
        simp only [List.any_cons,List.any_nil,sendsTo,call,diff,
          Bool.false_eq_true,↓reduceIte]; refine rfl

def timeOf (m : Mem) : Nat := (seconds m 268436496#64).toNat
def countOf (m : Mem) : Nat := (read32 m 268436480#64).toNat

def stamped (tr : Trace) (m : Mem) : Prop :=
  ∃ h, tr = h ++ [⟨.clockGettime,.time (timeOf m)⟩]

def counted (ls : List Nat) (ep tm : Nat) (tr : Trace) (high time count : Nat) : Prop :=
  ∃ h, lastClock tr = some (h,time,[]) ∧ (∀ g, served h g = true → g < high) ∧
    count = tickCount ls ep tm h ∧ tickCount ls ep tm h ≤ 43000 ∧ frontier h tr [] 0

theorem clockStamp {s t fs ws ev} (os : svc fs ws s ev t)
    (trail : Trail s) (pc : s.pc = pcAt 280) (arena : s.getX 27#5 = 268435456#64) (h : Trace) :
    stamped (h ++ [ev]) t.mem := by
  have ⟨_,bx,_,_,nr,clock,ptr,_⟩ :=
    blockAt (start := 277) (n := 3) trail pc (by decide +kernel) (by decide +kernel) clockArgs_proof
  have call : request s = .clockGettime := by simp only [request,nr,clock]; refine rfl
  have base : s.getX 27 = 268435456#64 := arena
  have addr : s.getX 1 = 268436496#64 := by simp only [ptr,bx,base]; refine rfl
  have k := os.2.2.1
  have c := os.2.1.trans call
  cases ev with
  | mk x r =>
    cases c
    cases r <;> first
      | (have eq := (loadedClock_proof fs ws s _ t.mem call k).1
         simp only [addr] at eq
         refine ⟨h,?_⟩
         simp only [timeOf,eq])
      | (simp only [kernelReply,call] at k; cases k.2)

theorem tickInputs {ls ep tm tr s t} (seen : Past ls ep tm tr s)
    (pc : s.pc = pcAt 284) (sp : 269496320 ≤ s.sp.toNat)
    (tbl : (s.xn 0).toNat = 268443648) (out : (s.xn 1).toNat = 268436480)
    (count : (s.xn 2).toNat ≤ 43064) (call : boundary s t 0x9400009d)
    (stamp : stamped tr s.mem) :
    counted ls ep tm tr (t.getX 25#5).toNat (timeOf t.mem) (countOf t.mem) := by
  have ⟨o,n,start,run'⟩ := seen
  have ⟨h,sec,e,same,_,pages,done⟩ := servingSnapshot_proof ls ep tm n _ o tr s start.2.1 start.1 run' pc
  have ⟨top,bd,_⟩ := countLive_proof ls ep tm n _ o tr s start.2.1 start.1.1 run' pc
  have cap := (liveBalance_proof ls ep tm n _ o tr s start.2.1 start.1.1 run').1
  have progress := countProgress_proof s sp tbl out count
  simp only [boundary,bodyRun,pc] at call
  have ⟨k,log,ret⟩ := call
  have ⟨_,_,_,regs,fp,_⟩ := progress.2 k t log ret
  have gotCount := (done.2 k t log ret).2.2.2.2
  simp only [wordAt_eq t 268436480 (by decide +kernel)] at gotCount
  have high : t.getX 25#5 = s.getX 25#5 := regs 25 (by omega) (by omega)
  have framed : ∀ a, 268436496 ≤ a → a ≤ 268436500 → read32 t.mem (BitVec.ofNat 64 a) =
      read32 s.mem (BitVec.ofNat 64 a) := by
    refine fun a lo hi ↦ ?_
    have sz : a + 4 ≤ 2^64 := by omega
    have eq : ∀ i, a ≤ i → t.byteAt i = s.byteAt i := fun i ge ↦ fp.2.2 i (fun inside ↦ by
      simp only [tick.slots.within] at inside; omega)
    simp only [← wordAt_eq _ _ sz,State.wordAt,eq a (by omega),eq (a+1) (by omega),
      eq (a+2) (by omega),eq (a+3) (by omega)]
  have keep : timeOf t.mem = timeOf s.mem := by
    have lo := framed 268436496 (by omega) (by omega)
    have hi := framed 268436500 (by omega) (by omega)
    have eq := congr (congrArg (fun x : BitVec 32 => fun y : BitVec 32 => x ++ y) hi) lo
    refine congrArg BitVec.toNat eq
  have ⟨prior,last⟩ := stamp
  have clocks := (appendClock sec h).symm.trans ((congrArg lastClock (e.symm.trans last)).trans (appendClock _ prior))
  have time := congrArg (fun x : Trace × Nat × Trace => x.2.1) (Option.some.inj clocks)
  have bound : tickCount ls ep tm h ≤ 43000 :=
    Nat.le_trans (Nat.le_of_eq (congrArg List.length pages.symm)) (Nat.le_trans bd cap)
  have kernel := (prefixSafety_proof ep n _ _ o tr s start.1.1.1.1 run').1
  refine ⟨h,?_,fun g yes ↦ ?_,gotCount,bound,fun f lt ↦ False.elim (by omega),fun f _ ↦ ⟨?_,rfl⟩⟩
  · simp only [e,appendClock,keep,← show sec = timeOf s.mem from time]
  · simp only [high]
    refine top _ ((generations_proof ls ep tm tr g start.2.1 kernel).2.1.mpr ?_)
    simp only [e,snocConn,Step.acceptedAs,Step.closes,Bool.false_or,Bool.not_false,Bool.and_true]
    refine servedLive yes
  · simp only [e]
    refine (sameServed rfl rfl rfl rfl rfl).symm

theorem tickOutput {ls ep tm tr s t} (pc : s.pc = pcAt 289) (sp : 269496320 ≤ s.sp.toNat)
    (lit : literals s) (dest : (s.xn 0).toNat = 268436544) (call : boundary s t 0x9400006f)
    (input : counted ls ep tm tr (s.getX 25#5).toNat (s.getX 1#5).toNat (s.getX 2#5).toNat) :
    scanAt ls ep tm tr t.mem 0 (t.getX 25#5).toNat := by
  have done := renderProgress_proof s sp lit.2.1 dest
  simp only [boundary,bodyRun,pc] at call
  have ⟨k,log,r⟩ := call
  have ⟨_,_,_,regs,_,data,_⟩ := done.2 k t log r
  have ⟨h,last,top,count,bd,front⟩ := input
  have high : t.getX 25#5 = s.getX 25#5 := regs 25 (by omega) (by omega)
  simp only [high]
  refine ⟨h,_,[],last,top,bd,fun u eq ↦ ?_,rfl,front⟩
  have buf : payload t 268436544 47 = render (s.getX 1#5).toNat (s.getX 2#5).toNat :=
    (payloadBytes t _ _).symm.trans data
  simp only [count] at buf
  simp only [← buf,payload,State.byteAt,eq]

theorem noSendWrite {s t fs ws ev f b} (os : svc fs ws s ev t) (call : request s = .sendto f b) :
    t.mem = s.mem := by
  have k := os.2.2.1
  cases r : ev.ret <;> simp only [kernelReply,call,r] at k <;> first | refine k.2 | refine k.2.2.2

theorem noCloseWrite {s t fs ws ev f} (os : svc fs ws s ev t) (call : request s = .close f) :
    t.mem = s.mem := by
  have k := os.2.2.1
  cases r : ev.ret <;> simp only [kernelReply,call,r] at k <;> first | refine k.2 | refine k.2.2.2

theorem chunkDue {ls ep tm tr s} (cp : CheckpointAt ls ep tm tr 315 s)
    (pc : s.pc = pcAt 315)
    (scan : scanAt ls ep tm tr s.mem (s.getX 16#5).toNat (s.getX 25#5).toNat) :
    let f := (s.getX 16#5).toNat
    ∃ b, request s = .sendto f b ∧ owesChunk tr f = true ∧ tickChunkOk exact ls ep tm tr b = true ∧
      ∀ ev : IlkLean.Linux.Step, ev.call = .sendto f b →
        scanAt ls ep tm (tr ++ [ev]) s.mem (f+1) (s.getX 25#5).toNat := by
  have ⟨_,ctx,_,old,hist,members⟩ := cp
  have ⟨_,arena,_,_,_,trail⟩ := ctx
  simp only [book315] at old
  have ⟨balance,_,_,member,_⟩ := old
  have live := (members _).mp member
  have obs := hist _ (balance.2.2.1 _ member)
  simp only [claim315] at obs
  have ⟨fd,_,_,focus⟩ := obs live
  have ⟨_,v,two⟩ := focus True.intro
  have yes := (validPage v live).mp two
  have ⟨_,bx,_,⟨_,nr,_,ptr,len,fl,z4,z5⟩,_⟩ :=
    blockAt (start := 308) (n := 7) trail pc (by decide +kernel) (by decide +kernel) chunkPath_proof
  have base : s.getX 27 = 268435456#64 := arena
  have p : (s.getX 1).toNat = 268436544 := by simp only [ptr,bx,base]; refine rfl
  have arg : (s.getX 0).toNat = (s.getX 16#5).toNat := fd
  have tag : (s.getX 8).toNat = 206 := (congrArg BitVec.toNat nr).trans rfl
  have flags : (s.getX 3).toNat = 16448 := (congrArg BitVec.toNat fl).trans rfl
  have n : (s.getX 2).toNat = 47 := (congrArg BitVec.toNat len).trans rfl
  refine ⟨payload s 268436544 47,?_,scanSend scan ?_ s rfl yes⟩
  · simp only [request,tag,flags,z4,z5,p,n,arg,↓reduceIte,and_true]
  · refine fun u e ↦ ?_
    simp only [payload,State.byteAt,e]
