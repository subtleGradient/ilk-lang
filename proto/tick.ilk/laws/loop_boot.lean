
def entryExample : State :=
  ⟨fun _ => 0,269496320,pcAt 0,⟨false,false,false,false⟩,fun _ => 0,0,loadedMem (fun _ => 0)⟩

theorem entryOK : processEntry entryExample := ⟨rfl,by decide +kernel,fun _ => 0,rfl⟩

theorem loadTable : parseImage entryExample := by
  have all : (List.range 16).all (fun i =>
    entryExample.byteAt (0x400718+i) ==
      (Cell.TickLoopAarch64.parseBody.getD (69+i/4) 0).extractLsb' (8*(i%4)) 8) = true := by decide +kernel
  refine fun i hi ↦ beq_iff_eq.mp (List.all_eq_true.mp all i (List.mem_range.mpr hi))

theorem loadTemplate : renderImage entryExample := by
  have all : (List.range 12).all (fun i =>
    entryExample.wordAt (0x40079c+4*i) == Cell.TickLoopAarch64.renderBody.getD (29+i) 0) = true := by decide +kernel
  refine fun i hi ↦ beq_iff_eq.mp (List.all_eq_true.mp all i (List.mem_range.mpr hi))

theorem loadHead : payload entryExample 0x400804 449 = Tick.head := by decide +kernel
theorem load404 : payload entryExample 0x4009c8 101 = notFoundResponse := by decide +kernel

def cleanImage (s : State) : Prop :=
  (∀ a, 0x4000e8 ≤ a → a < 0x400a30 → s.byteAt a = entryExample.byteAt a) ∧
  (∀ a, 268443648 ≤ a → a < 269496320 → s.byteAt a = 0)

theorem cleanEntry {s} (h : processEntry s) : cleanImage s := by
  have ⟨_,_,m,eq⟩ := h
  refine ⟨fun a lo hi ↦ ?_,fun a lo hi ↦ ?_⟩
  · have small : a < 2^64 := by omega
    simp only [byteAt_eq _ _ small,eq,entryExample,loadedMem,BitVec.toNat_ofNat,
      Nat.mod_eq_of_lt small,lo,hi,and_self,↓reduceIte]
  · have small : a < 2^64 := by omega
    have w : 268435456 ≤ a := by omega
    have ne : ¬ a < 0x400a30 := by omega
    simp only [byteAt_eq _ _ small,eq,loadedMem,BitVec.toNat_ofNat,Nat.mod_eq_of_lt small,
      ne,and_false,w,hi,and_self,↓reduceIte]

theorem cleanPayload {s} (h : cleanImage s) (p n : Nat) (lo : 0x4000e8 ≤ p)
    (hi : p+n ≤ 0x400a30) : payload s p n = payload entryExample p n := by
  refine List.map_congr_left (fun i mem ↦ ?_)
  have lt := List.mem_range.mp mem
  simp only [h.1 (p+i) (by omega) (by omega)]

theorem cleanData {s} (h : cleanImage s) : bootData s := by
  refine ⟨fun i hi ↦ (h.1 _ (by omega) (by omega)).trans (loadTable i hi),
    fun j hj ↦ ?_,(cleanPayload h _ _ (by omega) (by omega)).trans loadHead,
    (cleanPayload h _ _ (by omega) (by omega)).trans load404,fun f hf ↦ ?_⟩
  · have same : ∀ a, 0x40079c ≤ a → a ≤ 0x40079c + 47 → s.byteAt a = entryExample.byteAt a :=
      fun a lo hi ↦ h.1 a (by omega) (by omega)
    refine Eq.trans ?_ (loadTemplate j hj)
    simp only [State.wordAt,same (0x40079c+4*j) (by omega) (by omega),
      same (0x40079c+4*j+1) (by omega) (by omega),same (0x40079c+4*j+2) (by omega) (by omega),
      same (0x40079c+4*j+3) (by omega) (by omega)]
  · have z : ∀ i, i < 4 → s.byteAt (268443648+16*f+i) = 0 :=
      fun i hi ↦ h.2 _ (by omega) (by omega)
    have word := wordAt_eq s (268443648+16*f) (by omega)
    simp only [slotMode,← word,State.wordAt,z 1 (by omega),z 2 (by omega),z 3 (by omega),
      show s.byteAt (268443648+16*f) = 0 from z 0 (by omega)]
    refine rfl

theorem loaderBound_proof : loaderBound :=
  ⟨⟨entryExample,entryOK⟩,fun _ h ↦ cleanData (cleanEntry h)⟩

def builds (sec ns : BitVec 64) (n k : Nat) (s : State) :=
  ∃ fuel, fuel ≤ n ∧ bootTree sec ns fuel k s

theorem bootPure {sec ns n k s t} (cpu : bootCPU s t) (tail : builds sec ns n k t) :
    builds sec ns (n+1) k s := by
  have ⟨j,le,tree⟩ := tail
  refine ⟨j+1,Nat.succ_le_succ le,?_⟩
  simp only [bootTree]
  refine .inl ⟨t,cpu,tree⟩

theorem bootOS {sec ns n k s} (trap : bootTrap s) (abi : bootABI ns.toNat k s)
    (bad : (bootCall ns.toNat k).1 ≠ 113 → ∀ err : BitVec 64, err.getLsbD 63 = true →
      bootFailure (resume s err s.mem))
    (tail : builds sec ns n (k+1) (bootReturn sec ns k s)) :
    builds sec ns (n+1) k s := by
  have ⟨j,le,tree⟩ := tail
  refine ⟨j+1,Nat.succ_le_succ le,?_⟩
  simp only [bootTree]
  refine .inr ⟨trap,abi,bad,tree⟩

theorem exitPath {s u} (edge : bootCPU s u) (pc : u.pc = pcAt 324) : bootFailure s := by
  refine ⟨u,(u.setX 0 1).next,(((u.setX 0 1).next).setX 8 94).next,edge,pc,
    ⟨324,0xd2800020,none,by decide +kernel,pc,rfl,rfl,True.intro⟩,
    ⟨325,0xd2800bc8,none,by decide +kernel,?_,rfl,rfl,True.intro⟩,?_,rfl,rfl,rfl⟩
  · simp only [pc_set,pc]; refine rfl
  · simp only [pc_set,pc]; refine rfl

theorem bootNegative {e : BitVec 64} (neg : e.getLsbD 63 = true) : e ≠ 0 := by
  refine fun eq ↦ ?_
  cases eq
  cases neg

def bootClean (m : Mem) : Prop :=
  ∀ a : BitVec 64, a.toNat < 268436496 ∨ 268436704 ≤ a.toNat →
    (0x4000e8 ≤ a.toNat ∧ a.toNat < 0x400a30 ∨ 268443648 ≤ a.toNat ∧ a.toNat < 269496320) →
    m a = entryExample.mem a

theorem freshClean (m : Mem) : bootClean (loadedMem m) := by
  refine fun a _ region ↦ ?_
  cases region with
  | inl im => simp only [entryExample,loadedMem,im,and_self,↓reduceIte]
  | inr ram =>
    have lo : 268435456 ≤ a.toNat := by omega
    have ne : ¬ a.toNat < 0x400a30 := by omega
    simp only [entryExample,loadedMem,ne,and_false,lo,ram.2,and_self,↓reduceIte]

theorem storeClean {m p v} (prev : bootClean m) (lo : 268436496 ≤ BitVec.toNat (w := 64) p)
    (hi : p.toNat + 4 ≤ 268436704) : bootClean (write32 m p v) := by
  refine fun a far zone ↦ (write32_other m p a v ?_).trans (prev a far zone)
  have bound := a.isLt
  simp only [BitVec.toNat_sub]; omega

theorem pairClean {m p v} (prev : bootClean m) (lo : 268436496 ≤ BitVec.toNat (w := 64) p)
    (hi : p.toNat + 8 ≤ 268436704) : bootClean (putPair m p v) := by
  refine storeClean (storeClean prev lo (by omega)) ?_ ?_ <;>
    simp only [BitVec.toNat_add,BitVec.reduceToNat] <;> omega

theorem bootPreserved {s : State} (ok : bootClean s.mem) : bootData s := by
  have same : ∀ a, (0x4000e8 ≤ a ∧ a < 0x400a30 ∨ 268443648 ≤ a ∧ a < 269496320) →
      s.byteAt a = entryExample.byteAt a := by
    refine fun a zone ↦ ?_
    have small : a < 2^64 := by omega
    simp only [byteAt_eq _ _ small]
    refine ok _ ?_ ?_ <;> simp only [BitVec.toNat_ofNat,Nat.mod_eq_of_lt small] <;> omega
  refine cleanData ⟨fun a lo hi ↦ same a (.inl ⟨lo,hi⟩),fun a lo hi ↦
    (same a (.inr ⟨lo,hi⟩)).trans ((cleanEntry entryOK).2 a lo hi)⟩

def nanosLeft (ns : BitVec 64) := 1000000000#64 - ns + 1000000#64
def armSec (ns : BitVec 64) := BitVec.ofNat 64 (if 1001000000 - ns.toNat < 1000000000 then 0 else 1)
def armNs (ns : BitVec 64) := BitVec.ofNat 64 (if 1001000000 - ns.toNat < 1000000000
  then 1001000000 - ns.toNat else 1001000000 - ns.toNat - 1000000000)
def clockTest (ns : BitVec 64) :=
  conditionHolds 11#4 (addWithCarry (nanosLeft ns) (~~~1000000000#64) true).2

theorem rawDelay (a b ns : BitVec 64) (hi : ns.toNat < a.toNat)
    (fit : a.toNat + b.toNat < 2^64) :
    (a - ns + b).toNat = a.toNat + b.toNat - ns.toNat := by
  have le : ns ≤ a := BitVec.le_def.mpr (Nat.le_of_lt hi)
  simp only [BitVec.toNat_add,BitVec.toNat_sub_of_le le,
    Nat.mod_eq_of_lt (show a.toNat - ns.toNat + b.toNat < 2^64 by omega)]
  omega

theorem splitClock (ns : BitVec 64) (hi : ns.toNat < 1000000000) :
    (clockTest ns = true → nanosLeft ns = armNs ns ∧ 0#64 = armSec ns) ∧
    (¬ clockTest ns = true → nanosLeft ns - 1000000000#64 = armNs ns ∧ 1#64 = armSec ns) := by
  have raw : (nanosLeft ns).toNat = 1001000000 - ns.toNat :=
    rawDelay 1000000000 1000000 ns hi (by decide +kernel)
  have small := toInt_cases (nanosLeft ns)
  have test : (clockTest ns = true) = (1001000000 - ns.toNat < 1000000000) := by
    simp only [clockTest,cmp_lt,show (1000000000#64).toInt = 1000000000 from rfl]
    refine propext ⟨fun h ↦ by omega,fun h ↦ by omega⟩
  simp only [test]
  refine ⟨fun h ↦ ?_,fun h ↦ ?_⟩
  · simp only [armSec,armNs,h,↓reduceIte]
    refine ⟨BitVec.eq_of_toNat_eq ?_,True.intro⟩
    simp only [raw,BitVec.toNat_ofNat,Nat.mod_eq_of_lt (show 1001000000 - ns.toNat < 2^64 by omega)]
  · have le : 1000000000#64 ≤ nanosLeft ns := by
      refine BitVec.le_def.mpr ?_
      simp only [raw,BitVec.reduceToNat]; omega
    simp only [armSec,armNs,h,↓reduceIte]
    refine ⟨BitVec.eq_of_toNat_eq ?_,True.intro⟩
    simp only [BitVec.toNat_sub_of_le le,raw,BitVec.reduceToNat,BitVec.toNat_ofNat,
      Nat.mod_eq_of_lt (show 1001000000 - ns.toNat - 1000000000 < 2^64 by omega)]

theorem readNanos (m : Mem) (sec ns : BitVec 64) :
    read32 (bootClock m sec ns) 268436508#64 ++ read32 (bootClock m sec ns) 268436504#64 = ns := by
  simp only [bootClock,putPair,BitVec.reduceAdd,read32_write32_same]
  have e := read32_write32_far (write32 (putPair m 268436496#64 sec) 268436504#64 (ns.setWidth 32))
    268436508#64 268436504#64 (ns.extractLsb' 32 32) (by decide +kernel) (by decide +kernel) (by decide +kernel)
  simp only [putPair,BitVec.reduceAdd] at e
  simp only [e,read32_write32_same]
  refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
  simp only [BitVec.getLsbD_append,BitVec.getLsbD_extractLsb',BitVec.getLsbD_setWidth]
  split
  · have h : i < 32 := ‹_›
    simp only [h,decide_true,Bool.true_and]
  · have e : 32 + (i-32) = i := by omega
    have h : i-32 < 32 := by omega
    simp only [e,h,decide_true,Bool.true_and]

theorem timerParts (v : Nat) (small : v < 2^32) :
    ((BitVec.ofNat 64 v).setWidth 32).toNat = v ∧
    ((BitVec.ofNat 64 v).extractLsb' 32 32).toNat = 0 := by
  have extract : ((BitVec.ofNat 64 v).extractLsb' 32 32).toNat =
      ((BitVec.ofNat 64 v).toNat >>> 32) % 2^32 := rfl
  simp only [extract,BitVec.toNat_setWidth,BitVec.toNat_ofNat,
    Nat.mod_eq_of_lt (show v < 2^64 by omega),Nat.mod_eq_of_lt small,Nat.shiftRight_eq_div_pow,
    Nat.div_eq_of_lt small]
  decide +kernel

theorem initialZero (m : Mem) (p : BitVec 64) (lo : 268435456 ≤ p.toNat)
    (hi : p.toNat + 4 ≤ 269496320) : read32 (loadedMem m) p = 0 := by
  have z : ∀ q : BitVec 64, 268435456 ≤ q.toNat → q.toNat < 269496320 → loadedMem m q = 0 := by
    refine fun q l h ↦ ?_
    have ne : ¬ q.toNat < 0x400a30 := by omega
    simp only [loadedMem,ne,and_false,l,h,and_self,↓reduceIte]
  have zz : ∀ i : BitVec 64, i.toNat ≤ 3 → loadedMem m (p+i) = 0 := by
    refine fun i b ↦ z _ ?_ ?_ <;> simp only [BitVec.toNat_add] <;> omega
  simp only [read32,z p lo (by omega),zz 1 (by decide +kernel),zz 2 (by decide +kernel),
    zz 3 (by decide +kernel)]
  refine rfl

theorem bootSuccess : ∀ n k s, bootTree 0 0 n k s →
    ∃ o, bootRun 0 0 n k s o ∧ traceStart bootListeners 11 12 o
  | 0,k,s,h => by
    simp only [bootTree] at h
    refine ⟨s,?_,h.2.2.2⟩
    simp only [bootRun]; refine ⟨h.1,True.intro⟩
  | n+1,k,s,h => by
    simp only [bootTree] at h
    cases h with
    | inl cpu =>
      have ⟨t,e,tail⟩ := cpu
      have ⟨o,path,ok⟩ := bootSuccess n k t tail
      refine ⟨o,?_,ok⟩
      simp only [bootRun]; refine .inl ⟨t,e,path⟩
    | inr os =>
      have ⟨o,path,ok⟩ := bootSuccess n (k+1) _ os.2.2.2
      refine ⟨o,?_,ok⟩
      simp only [bootRun]; refine .inr ⟨os.1,os.2.1,path⟩

theorem bootDenied : ∀ n s, bootTree 0 0 n 0 s → ∃ j, denied j s
  | 0,s,h => by
    simp only [bootTree] at h
    refine False.elim ((by decide +kernel : ¬ 0 = (bootPlan (0#64).toNat).length) h.1)
  | n+1,s,h => by
    simp only [bootTree] at h
    cases h with
    | inl cpu =>
      have ⟨t,e,tail⟩ := cpu
      have ⟨j,path⟩ := bootDenied n t tail
      refine ⟨j+1,?_⟩
      simp only [denied]; refine ⟨t,e,path⟩
    | inr os =>
      refine ⟨0,?_⟩
      simp only [denied]
      refine ⟨os.1,os.2.1,os.2.2.1 (by decide +kernel) _ rfl⟩

theorem launch (setup : setupBound) (loop : postSetupLoop) : setupWitness := by
  have ⟨n,_,tree⟩ := setup.2 entryExample entryOK 0 0 (by decide +kernel)
  have ⟨o,path,ok⟩ := bootSuccess n 0 entryExample tree
  refine ⟨entryExample,n,o,entryOK,path,ok,bootDenied n _ tree,fun k ↦ ?_⟩
  have cut := loop.2 bootListeners 11 12 o 0 [] o ok (by simp only [prefixRun]; refine ⟨True.intro,True.intro⟩)
  have ⟨tr,t,_,run⟩ := cut.2.2.2.2.2.2.2.2.2 k
  refine ⟨tr,t,run⟩
