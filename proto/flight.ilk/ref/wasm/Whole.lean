namespace Quote
open IlkLean.Wasm Lit Flat Next

-- checked contains the Lean decoder applied to every extracted body,
-- with function types and locals taken in module-index order.
theorem moduleBinding : checked = encoder := by
  simp only [checked,Decimal.numDecoded,Decimal.digitsDecoded]; refine rfl

theorem initialTables : tables Decimal.mem := by
  have size : quoteTable.length = 256 := by decide +kernel
  refine fun i lt => ?_
  have hit : 256 ≤ 256+i ∧ 256+i < 512 := ⟨by omega,by omega⟩
  simp only [Decimal.mem,ite_eq_right (by omega : ¬ 256+i < 200),ite_eq_left hit,Nat.add_sub_cancel_left]
  refine rfl

theorem initialPairs (a : Row) : Pairs Decimal.mem a := by
  refine fun _ _ _ => ?_; refine ⟨Decimal.tablePairs,?_⟩
  refine fun _ _ _ => ?_; refine ⟨rfl,rfl⟩

theorem initialZero (i : Nat) (hi : 10896 ≤ i) : Decimal.mem i = 0 := by
  simp only [Decimal.mem,ite_eq_right (by omega : ¬ i < 200),ite_eq_right (by omega : ¬ (256 ≤ i ∧ i < 512)),
    ite_eq_right (by omega : ¬ (1024 ≤ i ∧ i < 10896))]

def Export (M : Module) (g : Nat) (args : List Val) (s : State) (fuel : Nat) (t : State) (ret : Word) (log : List Store) :=
  invoke M g args s fuel = Resume.done t ret log ∧ Foot M g args s fuel (Resume.returned t ret) log

theorem checkedExport {M : Module} {g : Nat} {args : List Val} {s : State} {fuel : Nat} {t : State} {ret : Word} {log : List Store}
    (limit : M.maxPages ≤ 65536) (cap : s.pages ≤ 65536) (ok : invoke M g args s fuel = Resume.done t ret log) :
    Export M g args s fuel t ret log := ⟨ok,invokeFoot limit cap ok⟩

-- Each out call sees exactly the state returned by next. The host reads
-- the piece before resuming; the terminal zero is a real call as well.
def SafeTrace (M : Module) (addr : Word) : Nat → State → Row → Prop
  | 0, s, bs => bs = [] ∧ ∃ t, Export M 5 [] s 17 t 0 []
  | n+1, s, bs => ∃ fuel t len log part rest,
      Export M 5 [] s fuel t len log ∧ 0 < len.toNat ∧
      Within t addr.toNat len.toNat ∧
      Export M 2 [] (Resume.returned t len) 2 t addr [] ∧
      len.toNat = List.length part ∧ holds t.mem addr.toNat part ∧
      bs = part ++ rest ∧ SafeTrace M addr n (Resume.returned t addr) rest

theorem safeTrace (M : Module) (limit : M.maxPages ≤ 65536) (addr : Word) (n : Nat) (s : State) (bs : Row)
    (cap : s.pages ≤ 65536) (trace : Trace M addr n (call M s) bs) : SafeTrace M addr n s bs := by
  refine Nat.rec (motive := fun k => ∀ u xs, u.pages ≤ 65536 → Trace M addr k (call M u) xs →
    SafeTrace M addr k u xs) ?_ ?_ n s bs cap trace
  · refine fun u xs hi h => ?_
    have ⟨empty,t,ok⟩ := h; refine ⟨empty,t,checkedExport limit hi ok⟩
  · refine fun k ih u xs hi h => ?_
    have ⟨fuel,t,len,log,part,rest,next,nz,room,out,size,bytes,eq,tail⟩ := h
    have firstCall := checkedExport limit hi next
    have fit : t.pages ≤ 65536 := firstCall.2.2.1.2.1
    refine ⟨fuel,t,len,log,part,rest,firstCall,nz,room,checkedExport limit fit out,size,bytes,eq,ih _ _ fit tail⟩

def Upload (s : State) (a : Row) := Within s 65536 a.length ∧ holds (writeArena s.mem a) 65536 a ∧
  ∀ i, i < 65536 ∨ 65536+a.length ≤ i → writeArena s.mem a i = s.mem i

def Whole (M : Module) (arg : Word) (a : Row) :=
  let size := byte a.length
  let ready := prepared Decimal.mem size
  let l := heapLayout a arg (Flight.nodeCount a)
  let started := passZero l (writeArena Decimal.mem a)
  Export M 0 [.i32 size] (Resume.fresh Decimal.mem) 58 ready 65536 [] ∧
  Upload ready a ∧
  Export M 1 [.i32 arg] {Resume.returned ready 65536 with mem := writeArena ready.mem a} 58 started 0 [] ∧
  (base l).toNat = alignedBase a ∧
  ∃ n, SafeTrace M (base l) (n+1) (Resume.returned started 0) (Flight.encode a)

theorem wholeEncoder (arg : Word) (a : Row) (mx n : Nat) (ok : Flight.WellFormed a)
    (nodes : Nodes a) (keys : KeyWidths a mx) (count : Flight.nodeCount a = n+1) (small : n+1 < 2^27)
    (fit : alignedBase a+65552 ≤ 2^32)
    (width : ∀ j, j < Flight.nodeCount a → Flight.tagOf a j = 4 → Flight.fieldA a j ≤ mx)
    (budget : alignedBase a+(Flight.encode a).length+6*mx+120 ≤ 2^32) : Whole checked arg a := by
  have header := ok
  simp only [Flight.WellFormed,Flight.wellFormedArena,Bool.and_eq_true_iff] at header
  have ⟨⟨⟨⟨⟨⟨⟨_,_⟩,_⟩,_⟩,_⟩,_⟩,len⟩,_⟩ := header
  have ⟨_,addr,_⟩ := heapReady a arg mx n count (eq_of_beq len) small fit width
  have ⟨pre,start,steps,trace⟩ := nestedStream Decimal.mem arg a mx n ok nodes keys count small fit width budget initialTables (initialPairs a)
  have limit : encoder.maxPages ≤ 65536 := Nat.le_refl _
  have prepareCall := checkedExport limit (by decide : (Resume.fresh Decimal.mem).pages ≤ 65536) pre
  have startCall := checkedExport limit (s := {Resume.returned (prepared Decimal.mem (byte a.length)) 65536 with mem := writeArena Decimal.mem a})
    prepareCall.2.2.1.2.1 start
  simp only [moduleBinding,Whole,count]
  refine ⟨prepareCall,?_,startCall,addr,steps,safeTrace _ limit _ _ _ _ startCall.2.2.1.2.1 trace⟩
  have gap : 65536+a.length ≤ alignedBase a := by simp only [alignedBase]; omega
  have baseEq : (outputBase (byte a.length)).toNat = alignedBase a := addr
  have room := (rounded _ fit).1
  refine ⟨?_,arenaUpload _ _,?_⟩
  · simp only [Within,prepared,readyState,initialPages,baseEq]; omega
  · refine fun i out => ?_; simp only [writeArena,ite_eq_right (by omega : ¬ (65536 ≤ i ∧ i < 65536+a.length))]

end Quote
