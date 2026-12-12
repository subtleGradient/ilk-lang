
-- A wake has a queue of unconsumed event words. An untouched reported
-- descriptor is either still queued or in hand. Closing a client counts
-- as touching it even if the fd is reused before its event is consumed.
def touches (ls : List Nat) (f : Nat) (ev : IlkLean.Linux.Step) : Bool :=
  match ev.call with
  | .read g _ => g == f
  | .accept4 l => f == l && ls.contains l
  | .close g => g == f
  | _ => false

def pendingEvents (ls : List Nat) (tm : Nat) (tr : Trace) (hand : Option Nat) (q : List Nat) : Prop :=
  ∀ batch a, lastWake tr = some (batch,a) → ∀ f, f ∈ batch → a.any (touches ls f) ≠ true →
    (f ∈ q ∨ hand = some f) ∧ (f = tm ∨ f ∈ ls ∨ isConn tr f = true)

def accepts (ev : IlkLean.Linux.Step) : Bool :=
  match ev.call with
  | .accept4 _ => true
  | _ => false

def notWait (ev : IlkLean.Linux.Step) : Prop :=
  ∀ e n, ev.call ≠ .epollWait e n

theorem lastReport (ev : IlkLean.Linux.Step) (ne : notWait ev) : ∀ tr : Trace,
    lastWake (tr ++ [ev]) = (lastWake tr).map (fun p => (p.1,p.2 ++ [ev]))
  | [] => by
    cases ev with
    | mk c r => cases c <;> first | refine rfl | refine False.elim (ne _ _ rfl)
  | e :: tr => by
    simp only [List.cons_append,lastWake,lastReport ev ne tr]
    cases a : lastWake tr with
    | some x => refine rfl
    | none =>
      cases e with
      | mk c r => cases c <;> cases r <;> refine rfl

theorem waitSuffix (ev : IlkLean.Linux.Step) (ne : notWait ev) : ∀ tr : Trace,
    afterLastWait (tr ++ [ev]) = (afterLastWait tr).map (fun a => a ++ [ev])
  | [] => by cases c : ev.call <;> simp only [List.nil_append,afterLastWait,c] <;>
      first | refine rfl | refine False.elim (ne _ _ c)
  | e :: tr => by
    simp only [List.cons_append,afterLastWait,waitSuffix ev ne tr]
    cases a : afterLastWait tr with
    | some x => refine rfl
    | none => cases e.call <;> refine rfl

theorem sinceNext {ev : IlkLean.Linux.Step} (ne : notWait ev) (tr : Trace) :
    sinceWait (tr ++ [ev]) = sinceWait tr + 1 ∧
    acceptsSinceWait (tr ++ [ev]) = acceptsSinceWait tr + (if accepts ev then 1 else 0) := by
  have suffix : (afterLastWait (tr ++ [ev])).getD (tr ++ [ev]) = (afterLastWait tr).getD tr ++ [ev] := by
    simp only [waitSuffix ev ne]
    cases afterLastWait tr <;> refine rfl
  have single : ([ev].filter accepts).length = (if accepts ev then 1 else 0) := by
    simp only [List.filter_cons,List.filter_nil]
    cases accepts ev <;> refine rfl
  simp only [sinceWait,acceptsSinceWait,suffix,List.filter_append,List.length_append,
    List.length_cons,List.length_nil]
  refine ⟨True.intro,congrArg (fun x => ((afterLastWait tr).getD tr |>.filter accepts).length + x) single⟩

theorem attendNext {ls tm tr hand q ev} (prev : pendingEvents ls tm tr hand q)
    (ne : notWait ev) (hit : ∀ f, hand = some f → touches ls f ev = true) :
    pendingEvents ls tm (tr ++ [ev]) none q := by
  refine fun batch a last f mem no ↦ ?_
  simp only [lastReport ev ne] at last
  cases c : lastWake tr with
  | none => simp only [c,Option.map] at last; cases last
  | some p =>
    have ⟨l,r⟩ := p
    simp only [c,Option.map,Option.some.injEq,Prod.mk.injEq] at last
    have ⟨e,u⟩ := last
    cases e
    cases u
    simp only [ne_eq,List.any_append,List.any_cons,List.any_nil,Bool.or_false,Bool.or_eq_true] at no
    have ⟨pos,kind⟩ := prev _ _ c f mem (fun yes ↦ no (.inl yes))
    refine ⟨.inl (pos.elim (fun x ↦ x) (fun x ↦ False.elim (no (.inr (hit f x))))),?_⟩
    refine kind.elim Or.inl (fun rest ↦ .inr (rest.elim Or.inl (fun live ↦ .inr ?_)))
    have stays : ev.closes f = false := by
      cases call : ev.call <;> simp only [Step.closes,call]
      refine Bool.eq_false_iff.mpr fun yes ↦ no (.inr ?_)
      simp only [touches,call,yes]
    simp only [snocConn,live,stays,Bool.not_false,Bool.and_true,Bool.or_true]

theorem completeWake {ls tm tr} (prev : pendingEvents ls tm tr none []) : attended ls tr = true := by
  cases last : lastWake tr with
  | none => simp only [attended,last]
  | some x =>
    have ⟨l,a⟩ := x
    simp only [attended,last]
    refine List.all_eq_true.mpr fun f mem ↦ Decidable.byContradiction fun no ↦ ?_
    have impossible := (prev _ _ last f mem no).1
    cases impossible with
    | inl h => cases h
    | inr h => cases h

def slotsLeft (ls q : List Nat) : Nat := 64 * (q.filter fun f => ls.contains f).length

def workLeft (tm : Nat) (q : List Nat) : Nat :=
  128 * q.length + (if tm ∈ q then 87000 else 0)

def eventWord (m : Mem) (i : Nat) : Nat := (read32 m (BitVec.ofNat 64 (268435464 + 16*i))).toNat

def queue (ls : List Nat) (tm : Nat) (tr : Trace) (m : Mem) (n i : Nat) (hand : Option Nat)
    (calls quota : Nat) : Prop :=
  ∃ q : List Nat, q.Nodup ∧ i + q.length = n ∧ n ≤ 64 ∧
    (∀ j f, q[j]? = some f → eventWord m (i+j) = f) ∧ pendingEvents ls tm tr hand q ∧
    sinceWait tr + calls + workLeft tm q ≤ 100000 ∧
    acceptsSinceWait tr + quota + slotsLeft ls q ≤ 64 * ls.length

theorem queuePay {ls tm tr m n i hand c d} (prev : queue ls tm tr m n i hand c d)
    {u v} (hc : u ≤ c) (hd : v ≤ d) : queue ls tm tr m n i hand u v := by
  have ⟨q,nd,size,cap,data,due,calls,quota⟩ := prev
  refine ⟨q,nd,size,cap,data,due,by omega,by omega⟩

theorem queueEnd {ls tm tr m n} (prev : queue ls tm tr m n n none 0 0) :
    attended ls tr = true ∧ sinceWait tr ≤ 100000 := by
  have ⟨q,_,size,_,_,due,calls,_⟩ := prev
  have nil := List.eq_nil_of_length_eq_zero (show q.length = 0 from by omega)
  cases nil
  refine ⟨completeWake due,by omega⟩

theorem queueSkip {ls tm tr m n i f c d} (prev : queue ls tm tr m n i (some f) c d)
    (other : f ≠ tm) (client : f ∉ ls) (dead : isConn tr f ≠ true) :
    queue ls tm tr m n i none 0 0 := by
  have ⟨q,nd,size,cap,data,due,calls,quota⟩ := prev
  refine ⟨q,nd,size,cap,data,?_,by omega,by omega⟩
  refine fun l a last g mem no ↦ ?_
  have ⟨pos,kind⟩ := due l a last g mem no
  refine ⟨.inl (pos.elim (fun p ↦ p) (fun hit ↦ ?_)),kind⟩
  cases Option.some.inj hit
  refine False.elim (kind.elim other (fun k ↦ k.elim client dead))

theorem workCost (tm f : Nat) (q : List Nat) (ne : f ∉ q) :
    (if f = tm then 87000 else 128) + workLeft tm q ≤ workLeft tm (f :: q) := by
  refine (Decidable.em (f = tm)).elim (fun hit ↦ ?_) (fun miss ↦ ?_)
  · cases hit
    simp only [workLeft,List.length_cons,ne,↓reduceIte,List.mem_cons,true_or]; omega
  · have eq : tm ∈ f :: q ↔ tm ∈ q := by simp only [List.mem_cons,Ne.symm miss,false_or]
    simp only [workLeft,List.length_cons,miss,↓reduceIte,eq]; omega

theorem slotCost (ls : List Nat) (f : Nat) (q : List Nat) :
    (if f ∈ ls then 64 else 0) + slotsLeft ls q ≤ slotsLeft ls (f :: q) := by
  simp only [slotsLeft,List.filter_cons]
  refine (Decidable.em (f ∈ ls)).elim (fun p ↦ ?_) (fun p ↦ ?_)
  · have e := List.contains_iff_mem.mpr p
    simp only [p,e,↓reduceIte,List.length_cons]; omega
  · have e : ls.contains f ≠ true := fun h ↦ p (List.contains_iff_mem.mp h)
    simp only [p,e,Bool.false_eq_true,↓reduceIte]; omega

theorem queueLoad {ls tm tr m n i} (prev : queue ls tm tr m n i none 0 0) (lt : i < n) :
    let f := eventWord m i
    queue ls tm tr m n (i+1) (some f) (if f = tm then 87000 else 128)
      (if f ∈ ls then 64 else 0) := by
  have ⟨q,nd,size,cap,data,due,calls,quota⟩ := prev
  cases q with
  | nil => simp only [List.length_nil] at size; refine False.elim (by omega)
  | cons f q =>
    have eq : eventWord m i = f := data 0 f rfl
    cases eq
    simp only [List.nodup_cons] at nd
    simp only [List.length_cons] at size
    refine ⟨q,nd.2,by omega,cap,fun j g h ↦ ?_,?_,?_,?_⟩
    · have step' := data (j+1) g h
      simp only [show i+1+j = i+(j+1) from by omega]; refine step'
    · refine fun l a last g mem no ↦ ?_
      have ⟨pos,kind⟩ := due _ _ last g mem no
      refine ⟨?_,kind⟩
      cases pos with
      | inr h => cases h
      | inl h => refine (List.mem_cons.mp h).elim (fun e ↦ .inr (congrArg some e.symm)) Or.inl
    · simp only [Nat.add_assoc]
      refine Nat.le_trans (Nat.add_le_add_left (workCost tm (eventWord m i) q nd.1) _) calls
    · simp only [Nat.add_assoc]
      refine Nat.le_trans (Nat.add_le_add_left (slotCost ls (eventWord m i) q) _) quota

def eventFrame (m m' : Mem) : Prop := ∀ i, i < 64 → eventWord m' i = eventWord m i

theorem queueFrame {ls tm tr m n i hand c d m'} (prev : queue ls tm tr m n i hand c d)
    (same : eventFrame m m') : queue ls tm tr m' n i hand c d := by
  have ⟨q,nd,size,cap,data,due,calls,quota⟩ := prev
  refine ⟨q,nd,size,cap,fun j f h ↦ ?_,due,calls,quota⟩
  have ⟨lt,_⟩ := List.getElem?_eq_some_iff.mp h
  refine (same (i+j) (by omega)).trans (data _ _ h)

theorem eventStore {m : Mem} {p : BitVec 64} {w : BitVec 32}
    (lo : 268436480 ≤ p.toNat) (hi : p.toNat + 4 ≤ 2^64) : eventFrame m (write32 m p w) := by
  refine fun i lt ↦ congrArg BitVec.toNat (read32_write32_off m p w _ hi (by omega) (by omega))

theorem eventBytes {s t : State} (same : ∀ a, 268435456 ≤ a → a < 268436480 → t.byteAt a = s.byteAt a) :
    eventFrame s.mem t.mem := by
  refine fun i lt ↦ ?_
  have sz : 268435464 + 16*i + 4 ≤ 2^64 := by omega
  have atWord : ∀ j, j < 4 → t.byteAt (268435464 + 16*i + j) = s.byteAt (268435464 + 16*i + j) :=
    fun _ _ ↦ same _ (by omega) (by omega)
  simp only [eventWord,← wordAt_eq _ _ sz,State.wordAt,atWord 1 (by omega),atWord 2 (by omega),
    atWord 3 (by omega),show t.byteAt (268435464+16*i) = s.byteAt (268435464+16*i) from atWord 0 (by omega)]

theorem eventSvc {s t fs ws ev} (os : svc fs ws s ev t) (ne : notWait ev)
    (shape : osShape (s.getX 1).toNat (request s)) : eventFrame s.mem t.mem := by
  have k := os.2.2.1
  have c := os.2.1
  refine eventBytes fun a lo hi ↦ ?_
  have small : a < 2^64 := by omega
  simp only [State.byteAt,small,↓reduceIte]
  have addr : (BitVec.ofNat 64 a).toNat = a := by simp only [BitVec.toNat_ofNat,Nat.mod_eq_of_lt small]
  cases call : request s <;> cases r : ev.ret <;>
    simp only [kernelReply,call,r,osShape] at k shape <;> first
    | refine False.elim shape
    | refine False.elim (ne _ _ (c.trans call))
    | refine congrFun k.2 _
    | refine congrFun k.2.2.2 _
    | refine congrFun k.2.2 _
    | refine False.elim k.2
    | refine k.2.1 _ (.inl (by omega))
    | refine k.2.2.1 _ (.inl (by omega))

theorem queueStep {ls tm tr s t fs ws ev n i hand c d} (os : svc fs ws s ev t)
    (shape : osShape (s.getX 1).toNat (request s)) (ne : notWait ev)
    (prev : queue ls tm tr s.mem n i hand c d) (hit : ∀ f, hand = some f → touches ls f ev = true)
    {u v} (calls : u+1 ≤ c) (quota : v + (if accepts ev then 1 else 0) ≤ d) :
    queue ls tm (tr ++ [ev]) t.mem n i none u v := by
  have ⟨q,nd,size,cap,data,due,a,b⟩ := queueFrame prev (eventSvc os ne shape)
  have ⟨cost,adds⟩ := sinceNext ne tr
  refine ⟨q,nd,size,cap,data,attendNext due ne hit,by omega,by omega⟩

def watchOK (ls : List Nat) (ep tm : Nat) (tr : Trace) : Prop :=
  ∀ f, f ∈ watchTrace ep (tm :: ls) tr → f = tm ∨ f ∈ ls ∨ isConn tr f = true

theorem splitLast : ∀ (e : IlkLean.Linux.Step) (xs : Trace), ∃ h ev, e :: xs = h ++ [ev]
  | e, [] => ⟨[],e,rfl⟩
  | e, x :: xs => by
    have ⟨h,ev,eq⟩ := splitLast x xs
    refine ⟨e :: h,ev,congrArg (List.cons e) eq⟩

theorem acceptedLive {tr f} (yes : justAccepted tr = some f) : isConn tr f = true := by
  cases tr with
  | nil => cases yes
  | cons e xs =>
    have ⟨h,ev,eq⟩ := splitLast e xs
    simp only [eq,snocAccepted] at yes
    simp only [eq,snocConn]
    cases ev with
    | mk c r =>
      cases c <;> cases r <;> cases yes
      simp only [Step.acceptedAs,selfNat,Bool.true_or]

theorem watchStep {ls ep tm tr ev} (prev : watchOK ls ep tm tr)
    (ok : allowed 43000 exact ls ep tm tr ev = true) : watchOK ls ep tm (tr ++ [ev]) := by
  refine fun f mem ↦ ?_
  simp only [watchTrace,List.foldl_append,List.foldl_cons,List.foldl_nil] at mem
  have keep : f ∈ watchTrace ep (tm :: ls) tr → ev.closes f = false →
      f = tm ∨ f ∈ ls ∨ isConn (tr ++ [ev]) f = true := by
    refine fun old ne ↦ (prev _ old).elim Or.inl (fun k ↦ .inr (k.elim Or.inl (fun live ↦ .inr ?_)))
    simp only [snocConn,live,ne,Bool.not_false,Bool.and_true,Bool.or_true]
  cases ev with
  | mk c r =>
    cases c with
    | close g =>
      simp only [watchAfter] at mem
      have ⟨old,ne⟩ := List.mem_filter.mp mem
      refine keep old ?_
      simp only [Step.closes,neqBool (Ne.symm (bne_iff_ne.mp ne))]
    | epollAdd e g =>
      cases r with
      | ok n =>
        cases n with
        | succ n => refine keep mem rfl
        | zero =>
          simp only [watchAfter] at mem
          split at mem
          · refine (List.mem_cons.mp mem).elim (fun eq ↦ ?_) (fun h ↦ keep h rfl)
            cases eq
            simp only [allowed] at ok
            split at ok
            · cases ok
            cases h : justAccepted tr with
            | none => simp only [h,Bool.and_false] at ok; cases ok
            | some x =>
              simp only [h,Bool.and_eq_true,beq_iff_eq] at ok
              cases ok.1.2
              refine .inr (.inr ?_)
              simp only [snocConn,Step.acceptedAs,Step.closes,acceptedLive h]; refine rfl
          · refine keep mem rfl
      | _ => refine keep mem rfl
    | _ => refine keep mem rfl

theorem selectedLimit : ∀ (q ls : List Nat), q.Nodup →
    ∀ pool : List Nat, (∀ f, f ∈ q → f ∈ ls → f ∈ pool) →
      (q.filter (fun f ↦ ls.contains f)).length ≤ pool.length
  | [], _, _, _, _ => Nat.zero_le _
  | f :: q, ls, nd, pool, sub => by
    have ⟨ne,tail⟩ := List.nodup_cons.mp nd
    simp only [List.filter_cons,List.contains_iff_mem]
    split
    · have size := eraseSize f pool (sub f List.mem_cons_self ‹_›)
      have less := selectedLimit q ls tail (pool.erase f) (fun g h y ↦
        (eraseOther (show g ≠ f from fun e ↦ ne (e ▸ h)) _).mpr (sub g (List.mem_cons_of_mem _ h) y))
      simp only [List.length_cons]; omega
    · refine selectedLimit q ls tail pool (fun g h ↦ sub g (List.mem_cons_of_mem _ h))

theorem waitReset (e n r) : ∀ h : Trace, afterLastWait (h ++ [⟨.epollWait e n,r⟩]) = some []
  | [] => rfl
  | _ :: h => by simp only [List.cons_append,afterLastWait,waitReset e n r h]

theorem reportReset (e n q) : ∀ h : Trace, lastWake (h ++ [⟨.epollWait e n,.events q⟩]) = some (q,[])
  | [] => rfl
  | _ :: h => by simp only [List.cons_append,lastWake,reportReset e n q h]

theorem failedWait (e n err) : ∀ h : Trace,
    lastWake (h ++ [⟨.epollWait e n,.err err⟩]) =
      (lastWake h).map (fun p ↦ (p.1,p.2 ++ [⟨.epollWait e n,.err err⟩]))
  | [] => rfl
  | x :: h => by
    simp only [List.cons_append,lastWake,failedWait e n err h]
    cases lastWake h with
    | some x => refine rfl
    | none => cases x with | mk c r => cases c <;> cases r <;> refine rfl

def finished (ls : List Nat) (tr : Trace) : Prop := attended ls tr = true ∧ sinceWait tr ≤ 100000

def returned (ls : List Nat) (tm : Nat) (tr : Trace) (m : Mem) (x : BitVec 64) : Prop :=
  (0 ≤ (x.setWidth 32).toInt → queue ls tm tr m x.toNat 0 none 0 0) ∧
  (conditionHolds 13#4 (addWithCarry (x.setWidth 32) 0xffffffff#32 true).2 = true → finished ls tr)

theorem receiveWake {ls ep tm tr s t ev fs}
    (prev : finished ls tr) (watch : watchOK ls ep tm tr)
    (os : svc fs (watchTrace ep (tm :: ls) tr) s ev t) (call : request s = .epollWait ep E)
    (buf : (s.getX 1).toNat = 268435456) : returned ls tm (tr ++ [ev]) t.mem (t.getX 0#5) := by
  have k := os.2.2.1
  have eq : ev = ⟨.epollWait ep E,ev.ret⟩ := by
    have c := os.2.1.trans call
    cases ev; cases c; refine rfl
  have x : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State ↦ u.getX 0#5) os.2.2.2).trans rfl
  have lift : tr ++ [ev] = tr ++ [⟨.epollWait ep E,ev.ret⟩] := congrArg (fun z ↦ tr ++ [z]) eq
  simp only [x,lift]
  cases r : ev.ret with
  | events q =>
    simp only [kernelReply,call,r,kernelStep,Bool.and_eq_true,decide_eq_true_eq,buf,E] at k
    have ⟨⟨⟨lo,hi⟩,_⟩,nd,watched,_,data⟩ := k
    have pos := toInt_cases32 ((resultX (.events q)).setWidth 32)
    simp only [resultX,BitVec.toNat_setWidth,BitVec.toNat_ofNat] at pos
    refine ⟨fun _ ↦ ?_,fun le ↦ False.elim (positiveNotLE (by simp only [resultX]; omega) le)⟩
    refine ⟨q,nd,?_,?_,?_,?_,?_,?_⟩
    · simp only [resultX,BitVec.toNat_ofNat]; omega
    · simp only [resultX,BitVec.toNat_ofNat]; omega
    · refine fun j f h ↦ ?_
      simp only [eventWord,Nat.zero_add,show 268435464 + 16*j = 268435456 + 16*j + 8 from by omega]
      refine data j f h
    · refine fun l a last f mem _ ↦ ?_
      simp only [reportReset,Option.some.injEq,Prod.mk.injEq] at last
      have inQ := last.1.symm ▸ mem
      refine ⟨.inl inQ,(watch f (watched f inQ)).elim Or.inl (fun p ↦ .inr (p.elim Or.inl (fun live ↦ .inr ?_)))⟩
      simp only [snocConn,Step.closes,Step.acceptedAs,live]; refine rfl
    · simp only [sinceWait,waitReset,Option.getD_some,List.length_nil,workLeft]
      split <;> omega
    · have lim := selectedLimit q ls nd ls (fun _ _ p ↦ p)
      simp only [acceptsSinceWait,waitReset,Option.getD_some,List.filter_nil,List.length_nil,slotsLeft]; omega
  | err e =>
    simp only [kernelReply,call,r] at k
    have neg := errnoBound e 0 k.2.1 k.2.2.1
    refine ⟨fun ge ↦ False.elim ?_,fun _ ↦ ⟨?_,?_⟩⟩
    · have b := neg ge
      have lo := k.2.1
      have hi := k.2.2.1
      simp only [resultX,BitVec.toNat_neg,BitVec.toNat_ofNat] at b; omega
    · have yes := prev.1
      simp only [attended,failedWait]
      cases h : lastWake tr with
      | none => refine rfl
      | some p =>
        have ⟨l,a⟩ := p
        simp only [attended,h] at yes
        simp only [Option.map,List.any_append,List.any_cons,List.any_nil,Bool.or_false]
        refine yes
    · simp only [sinceWait,waitReset,Option.getD_some,List.length_nil]; omega
  | _ => simp only [kernelReply,call,r,kernelStep] at k; cases k.1

theorem listenerTest {ls ep tm tr s} (seen : Past ls ep tm tr s)
    (small : (s.getX 10#5).toNat < 2^32) :
    (((s.getX 10#5 - s.getX 21#5).setWidth 32).toNat < 8 ↔ (s.getX 10#5).toNat ∈ ls) := by
  have ⟨o,n,start,run'⟩ := seen
  have base : s.getX 21#5 = o.getX 21#5 := setupRegister 21 (by omega) (by omega)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) start run'
  have list := start.2.2.2.1
  have low : (o.getX 21#5).toNat < 43064 := by
    refine start.2.2.2.2.1 _ (List.mem_append_left _ ?_)
    simp only [list]
    refine List.mem_map.mpr ⟨0,List.mem_range.mpr (by omega),rfl⟩
  simp only [base,list,List.mem_map,List.mem_range,BitVec.toNat_setWidth,BitVec.toNat_sub]
  refine ⟨fun lt ↦ ⟨(s.getX 10#5).toNat - (o.getX 21#5).toNat,by omega,by omega⟩,fun h ↦ ?_⟩
  cases h with
  | intro j p => have ⟨lt,eq⟩ := p; omega

theorem underEight (x : BitVec 32) :
    (conditionHolds 3#4 (addWithCarry x (~~~8#32) true).2 = true) = (x.toNat < 8) := by
  have cc : ∀ flags : Flags, conditionHolds 3#4 flags = !flags.c := fun _ ↦ rfl
  simp only [cc,Bool.not_eq_true',sub_flags32,decide_eq_false_iff_not,BitVec.reduceToNat]
  refine propext ⟨Nat.lt_of_not_ge,Nat.not_le_of_lt⟩

theorem eventLoad {s : State} (arena : s.getX 27#5 = 268435456#64)
    (idx : (s.getX 11#5).toNat = 4 * (s.getX 23#5).toNat + 2) :
    ((read32 s.mem (s.getX 27#5 + (s.getX 11#5 <<< 2))).setWidth 64).toNat =
      eventWord s.mem (s.getX 23#5).toNat := by
  have addr : s.getX 27#5 + (s.getX 11#5 <<< 2) =
      BitVec.ofNat 64 (268435464 + 16*(s.getX 23#5).toNat) := by
    refine BitVec.eq_of_toNat_eq ?_
    simp only [arena,BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,BitVec.reduceToNat,
      BitVec.toNat_ofNat,Nat.reducePow]; omega
  simp only [addr,eventWord,BitVec.toNat_setWidth]
  refine Nat.mod_eq_of_lt (Nat.lt_trans (BitVec.isLt _) (by decide +kernel))

theorem carryHand {ls tm tr m n i f c d} (prev : queue ls tm tr m n i none c d) :
    queue ls tm tr m n i (some f) c d := by
  have ⟨q,nd,size,cap,data,due,calls,quota⟩ := prev
  refine ⟨q,nd,size,cap,data,?_,calls,quota⟩
  refine fun l a last g mem no ↦ ?_
  have ⟨pos,kind⟩ := due l a last g mem no
  refine ⟨.inl (pos.elim (fun p ↦ p) (fun hit ↦ by cases hit)),kind⟩

theorem acceptCall {ls ep tm tr s} (seen : Past ls ep tm tr s) (pc : s.pc = pcAt 235)
    (trap : atTrap s) : request s = .accept4 (s.getX 0).toNat := by
  have ⟨_,ctx,_,old,_⟩ := recover seen pc (by omega)
  have ⟨_,arena,_,lit,water,trail⟩ := ctx
  simp only [book235] at old
  have nr : (s.getX 8).toNat = 242 := old.2.2
  have shape := classifyTrap s trail water arena lit trap
  simp only [request,nr] at shape
  simp only [request,nr]
  split at shape <;> first | refine False.elim shape | (simp only [‹_ ∧ _ ∧ _›,and_true,↓reduceIte])

theorem wakeLimit {ls : List Nat} {tr} (cost : sinceWait tr ≤ 100000) :
    decide (sinceWait tr < wakeMax ls.length) = true := by
  refine decide_eq_true ?_
  simp only [wakeMax,B,E,N]; omega
