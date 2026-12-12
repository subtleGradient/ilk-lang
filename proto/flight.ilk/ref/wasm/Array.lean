-- Connect the flat walk to the draft law and the host's sequence of reads.
namespace Flat
open IlkLean.Wasm Lit Next
abbrev Row := IlkLean.Linux.Bytes

def Tags (a : Row) : Nat → List Key → Prop
  | _, [] => True
  | i, k :: ks => Flight.tagOf a i = (pick k).1.toNat ∧ Tags a (i+1) ks

def Canonical (a : Row) (ks : List Key) :=
  Flight.WellFormed a ∧ a.length = 16 + 16 * (ks.length+1) ∧
  Flight.u32 a 0 = Flight.magic ∧ Flight.nodeCount a = ks.length+1 ∧
  Flight.heapBytes a = 0 ∧ Flight.tagOf a 0 = 5 ∧ Flight.fieldA a 0 = ks.length ∧ Tags a 1 ks

def sep (fst : Bool) : Row := if fst then [] else [44]
def closingBytes (ks : List Key) : Row := if ks.length = 0 then [93] else []
def suffix : List Key → Bool → Row
  | [], _ => []
  | k :: ks, fst => sep fst ++ bytesFor k ++ closingBytes ks ++ suffix ks false

def json (ks : List Key) : Row :=
  if ks.length = 0 then [91,93] else [91] ++ suffix ks true

theorem literalTests (k : Key) :
    ((pick k).1.toNat == Flight.tString) = false ∧
    ((pick k).1.toNat == Flight.tKey) = false ∧
    ((pick k).1.toNat == Flight.tArray) = false ∧
    ((pick k).1.toNat == Flight.tObject) = false := by
  cases k with
  | mk x y => cases x <;> cases y <;> decide +kernel

theorem lawTail (a : Row) (ks : List Key) (i : Nat) (fst : Bool)
    (count : i + ks.length = Flight.nodeCount a) (tags : Tags a i ks) :
    Flight.textRowsGo a ks.length i 0 = [] ∧
    Flight.modelGo a ks.length i [(5,ks.length,fst)] 0 = suffix ks fst := by
  refine List.rec (motive := fun xs => ∀ j fst, j + xs.length = Flight.nodeCount a →
    Tags a j xs → Flight.textRowsGo a xs.length j 0 = [] ∧
    Flight.modelGo a xs.length j [(5,xs.length,fst)] 0 = suffix xs fst)
    (fun _ _ _ _ => ⟨rfl,rfl⟩) ?_ ks i fst count tags
  refine fun k xs ih j fst sz src => ?_
  have ⟨value,rest⟩ := src
  simp only [List.length_cons] at sz
  have more : ¬ j ≥ Flight.nodeCount a := by omega
  have ⟨text,body⟩ := ih (j+1) false (by omega) rest
  have ⟨str,key,arr,obj⟩ := literalTests k
  have same : (5 == Flight.tArray) = true := rfl
  refine ⟨?_,?_⟩
  · simp only [List.length_cons,Flight.textRowsGo,ite_eq_right more,value,str,Bool.false_and,
      Bool.false_eq_true,ite_false,text]
  · simp only [suffix,List.length_cons,Flight.modelGo,ite_eq_right more,scalar a j 0 k value,
      value,key,arr,obj,same,Bool.false_or,Bool.false_and,Bool.false_eq_true,ite_false,ite_true,
      Flight.complete,sep,closingBytes]
    cases xs with
    | nil => refine rfl
    | cons h t =>
      have big : ¬ (h :: t).length + 1 ≤ 1 := by simp only [List.length_cons]; omega
      have nz : (h :: t).length ≠ 0 := Nat.succ_ne_zero _
      simp only [ite_eq_right big,ite_eq_right nz,Nat.add_sub_cancel,body]

theorem law (a : Row) (ks : List Key) (ok : Canonical a ks) :
    Flight.encode a = [48,58] ++ json ks ++ [10] := by
  have ⟨_,_,_,count,_,root,size,tags⟩ := ok
  have ⟨text,body⟩ := lawTail a ks 1 true (by omega) tags
  have more : ¬ 0 ≥ Flight.nodeCount a := by omega
  have key : (5 == Flight.tKey) = false := rfl
  have str : (5 == Flight.tString) = false := rfl
  have arr : (5 == Flight.tArray) = true := rfl
  have emptyVal : Flight.scalar a 0 0 = ([91,93],0) := by
    simp only [Flight.scalar,root]
    refine rfl
  simp only [Flight.encode,Flight.textRows,count,Flight.textRowsGo,Flight.modelGo,
    ite_eq_right more,root,str,key,arr,size,Bool.false_and,Bool.true_or,Bool.true_and,
    Bool.false_eq_true,ite_false,ite_true,text,emptyVal,json]
  cases ks with
  | nil => refine rfl
  | cons h t =>
    have pos : 0 < (h :: t).length := Nat.succ_pos _
    have nz : (h :: t).length ≠ 0 := Nat.succ_ne_zero _
    simp only [decide_eq_true pos,ite_true,ite_eq_right nz,body]
    refine rfl

def Span (mem : Mem) (p q : Nat) (bs : Row) :=
  p + bs.length = q ∧ holds mem p bs

theorem joinSpan {mem : Mem} {p q r : Nat} {a b : Row}
    (x : Span mem p q a) (y : Span mem q r b) : Span mem p r (a ++ b) := by
  have ⟨ha,xa⟩ := x
  have ⟨hb,xb⟩ := y
  refine ⟨by simp only [List.length_append]; omega, fun j hj => ?_⟩
  simp only [List.length_append] at hj
  cases Nat.lt_or_ge j a.length with
  | inl lt =>
    simp only [Flight.byteAt,List.getD,List.getElem?_append_left lt]
    refine xa j lt
  | inr ge =>
    have e : p+j = q+(j-a.length) := by omega
    simp only [Flight.byteAt,List.getD,List.getElem?_append_right ge,e]
    refine xb _ (by omega)

theorem singleton {mem : Mem} {p : Nat} (b : UInt8) (h : (mem p).toNat = b.toNat) :
    Span mem p (p+1) [b] := by
  refine ⟨rfl,fun j hj => ?_⟩
  have eq : j = 0 := Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ hj)
  cases eq
  refine h

theorem transfer {old new : Mem} {p q : Nat} {a : Row} (h : Span old p q a)
    (keep : ∀ x, p ≤ x → x < q → new x = old x) : Span new p q a := by
  have ⟨len,bs⟩ := h
  refine ⟨len,fun j hj => ?_⟩
  simp only [keep (p+j) (by omega) (by omega)]
  refine bs j hj

def Acc (l : Layout) (mem : Mem) (pos : Word) := Span mem (base l).toNat pos.toNat

theorem appendChild (l : Layout) (old new : Mem) (pos : Word) (fst : Bool) (k : Key)
    (ks : List Key) (a : Row) (pre : Acc l old pos a)
    (out : Output l old new pos fst k (remain ks.length)) (small : ks.length+1 < 2^27) :
    Acc l new (resultPos pos fst k (remain ks.length)) (a ++ (sep fst ++ bytesFor k ++ closingBytes ks)) := by
  have ⟨keep,offset,comma,token,len,bracket,last⟩ := out
  have s : Span new pos.toNat (dest pos fst).toNat (sep fst) := by
    cases fst with
    | true => refine ⟨rfl,fun j h => ?_⟩ <;> refine False.elim (Nat.not_lt_zero j h)
    | false =>
      simp only [offset,Bool.false_eq_true,ite_false]
      refine singleton 44 (comma rfl)
  have tok : Span new (dest pos fst).toNat (nextPos pos fst k).toNat (bytesFor k) := ⟨len.symm,token⟩
  refine joinSpan (transfer pre keep) (joinSpan (joinSpan s tok) ?_)
  have z : remain ks.length = 0 ↔ ks.length = 0 := by
    have rn := (remainNat ks.length small).2
    refine ⟨fun h => Eq.trans rn.symm (congrArg BitVec.toNat h),
      fun h => BitVec.eq_of_toNat_eq (Eq.trans rn h)⟩
  cases Decidable.em (ks.length = 0) with
  | inl h =>
    simp only [last,closingBytes,ite_eq_left h,ite_eq_left (z.mpr h)]
    refine singleton 93 (bracket (z.mpr h))
  | inr h =>
    simp only [last,closingBytes,ite_eq_right h,ite_eq_right (mt z.mp h)]
    refine ⟨rfl,fun j h => ?_⟩ <;> refine False.elim (Nat.not_lt_zero j h)

-- The first runner can be an in-flight continuation. Every further runner
-- is a fresh exported next() on exactly the state returned by out().
abbrev Runner := Nat → RunResult × List Store
def call (M : Module) (s : State) : Runner := invoke M 5 [] s
def Trace (M : Module) (l : Layout) : Nat → Runner → Row → Prop
  | 0, run, bs => bs = [] ∧ ∃ t, run 17 = Resume.done t 0 []
  | n+1, run, bs => ∃ fuel t len log part rest,
      run fuel = Resume.done t len log ∧ 0 < len.toNat ∧
      invoke M 2 [] (Resume.returned t len) 2 = Resume.done t (base l) [] ∧
      len.toNat = List.length part ∧ holds t.mem (base l).toNat part ∧
      bs = part ++ rest ∧ Trace M l n (call M (Resume.returned t (base l))) rest

def Streams (M : Module) (l : Layout) (run : Runner) (bs : Row) :=
  ∃ n, Trace M l (n+1) run bs
def Pending (M : Module) (l : Layout) (s : State) (bs : Row) :=
  ∀ log, Streams M l (fun fuel => runGo M fuel s log) bs

theorem earlier {M : Module} {l : Layout} {run later : Runner} {bs : Row} (cost : Nat)
    (stepEq : ∀ f, run (f+cost) = later f) (tail : Streams M l later bs) : Streams M l run bs := by
  have ⟨n,f,t,len,log,part,rest,h,more⟩ := tail
  refine ⟨n,f+cost,t,len,log,part,rest,Eq.trans (stepEq f) h,more⟩

theorem precede {M : Module} {l : Layout} {s t : State} {n : Nat} {log : List Store} {bs : Row}
    (steps : Steps M n s t log) (tail : Pending M l t bs) : Pending M l s bs := by
  refine fun old => ?_
  refine earlier n (fun f => steps f old) (tail (old ++ log))

theorem collectFinish (m : Module) (d : Func) (l : Layout) (mem : Mem) (pos : Word)
    (s : State) (a : Row) (pre : Acc l mem pos a) (fin : Finish (Resume.code m d) l mem pos s) :
    Pending (Resume.code m d) l s (a ++ [10]) := by
  have ⟨size,positive,done,zero⟩ := fin
  have kept : Acc l (Resume.newline mem pos) pos a := by
    refine transfer pre ?_
    refine fun x low lt => ?_
    have no : ¬ (pos.toNat ≤ x ∧ x < pos.toNat+1) := by omega
    simp only [Resume.newline,writeBytes,ite_eq_right no]
  have bytes := joinSpan kept (singleton 10 (Resume.lastByte mem pos))
  have eq := bytes.1
  refine fun log => ?_
  refine ⟨0,20,stopped l (Resume.newline mem pos),pos+1-base l,log ++ [⟨pos.toNat,1⟩],
    a ++ [10],[],done log,positive,rfl,by omega,bytes.2,(List.append_nil _).symm,rfl,_,zero⟩

def cursor (s : State) : Word :=
  match s.frames with
  | ⟨_,_,.i32 p :: _,_,_,_⟩ :: _ => p
  | _ => 0

def Buffered (l : Layout) (s : State) := Acc l s.mem (cursor s)
def Collect (M : Module) (l : Layout) (s : State) (bs : Row) :=
  ∀ a, Buffered l s a → Pending M l s (a ++ bs)

theorem collectCut (m : Module) (d : Func) (l : Layout) (mem : Mem)
    (saved sp pos i : Word) (t : Tail) (s : State) (a bs : Row)
    (pre : Acc l mem pos a) (link : boundary (Resume.code m d) l mem saved sp pos i t s)
    (tail : Collect (Resume.code m d) l s bs) :
    Pending (Resume.code m d) l (check l mem saved sp pos i t) (a ++ bs) := by
  cases Decidable.em (pos.toNat - (base l).toNat < (chunk l).toNat) with
  | inl h =>
    simp only [boundary,ite_eq_left h] at link
    have eq := link.1
    cases eq
    refine precede link.2 (tail a pre)
  | inr h =>
    simp only [boundary,ite_eq_right h] at link
    have ⟨eq,len,positive,done,restartEq⟩ := link
    cases eq
    have blank : Acc l mem (base l) [] := by
      refine ⟨rfl,fun j hj => ?_⟩
      refine False.elim (Nat.not_lt_zero j hj)
    have resumed : Streams (Resume.code m d) l
        (call (Resume.code m d) (Resume.returned (world l mem i sp) (base l))) bs :=
      earlier 13 restartEq (tail [] blank [])
    have ⟨n,trace⟩ := resumed
    have size := pre.1
    refine fun log => ?_
    refine ⟨n+1,12,world l mem i sp,pos-base l,log,a,bs,done log,positive,rfl,by omega,pre.2,rfl,trace⟩

theorem collectWalk (m : Module) (d : Func) (l : Layout) (ks : List Key) (fst : Bool)
    (i : Word) (s : State) (small : ks.length < 2^27) (walk : Walk (Resume.code m d) l ks fst i s) :
    Collect (Resume.code m d) l s (suffix ks fst ++ [10]) := by
  refine List.rec (motive := fun xs => ∀ b j st, xs.length < 2^27 →
    Walk (Resume.code m d) l xs b j st → Collect (Resume.code m d) l st (suffix xs b ++ [10]))
    ?_ ?_ ks fst i s small walk
  · refine fun b j st _ w a pre => ?_
    have ⟨_,mem,saved,pos,t,eq,fin⟩ := w
    cases eq
    refine collectFinish m d l mem pos _ a pre fin
  · refine fun k xs ih b j st bound w a pre => ?_
    have ⟨mem,saved,pos,t,eq,steps,_,out,nextState,link,rest⟩ := w
    cases eq
    have more := appendChild l mem _ pos b k xs a pre out bound
    simp only [List.length_cons] at bound
    have tail := ih false (j+1) nextState (by omega) rest
    have result := precede steps (collectCut m d l _ saved _ _ (j+1) _ nextState _ _ more link tail)
    simp only [suffix,List.append_assoc] at result ⊢
    refine result

theorem openBytes (l : Layout) (mem : Mem) (pos r : Word) (a : Row)
    (domain : Domain l) (pre : Acc l mem pos a) (room : pos.toNat+1 ≤ (cap l).toNat)
    (byte : (pushed mem pos r pos.toNat).toNat = 91) :
    Acc l (pushed mem pos r) (pos+1) (a ++ [91]) := by
  have gap := domain.2.2.2.1
  have one : (1 : Word).toNat = 1 := rfl
  have inc : (pos+1).toNat = pos.toNat+1 := by
    simp only [BitVec.toNat_add,one]
    refine Nat.mod_eq_of_lt (by omega)
  simp only [Acc,inc]
  refine joinSpan (transfer pre ?_) (singleton 91 byte)
  refine fun x low lt => ?_
  have a1 : ¬ (11268 ≤ x ∧ x < 11268+2) := by omega
  have a2 : ¬ (11264 ≤ x ∧ x < 11264+4) := by omega
  have a3 : ¬ (pos.toNat ≤ x ∧ x < pos.toNat+1) := by omega
  simp only [pushed,decMem,writeBytes,ite_eq_right a1,ite_eq_right a2,ite_eq_right a3]

theorem dispatch (m : Module) (d : Func) (l : Layout) (mem : Mem) (pos r : Word)
    (a : Row) (ks : List Key) (ok : Canonical a ks) (domain : Domain l)
    (size : r.toNat = ks.length) (count : 1 + ks.length = (total l).toNat)
    (pre : Acc l mem pos [48,58]) (room : pos.toNat + 2 + 14 * ks.length + 120 ≤ (cap l).toNat)
    (src : Children mem 1 ks) (tableOk : holds mem 288 litTable) :
    Pending (Resume.actual m d) l (opening l mem pos r) (Flight.encode a) := by
  have bound := domain.2.2.1
  have small : ks.length < 2^27 := by omega
  have low := pre.1
  have lo : (base l).toNat ≤ pos.toNat := by omega
  simp only [law a ks ok,Resume.binding]
  cases Decidable.em (ks.length = 0) with
  | inl z =>
    have eq : r = 0 := BitVec.eq_of_toNat_eq (Eq.trans size z)
    have one : (1 : Word).toNat = 1 := rfl
    have totalEq : total l = 1 := BitVec.eq_of_toNat_eq (by omega)
    have h := empty m d l mem pos domain totalEq lo (by omega) tableOk
    simp only [Resume.binding] at h
    have ⟨steps,b,c,s,link,w⟩ := h
    have two : (2 : Word).toNat = 2 := rfl
    have inc : (pos+2).toNat = pos.toNat+2 := by
      simp only [BitVec.toNat_add,two]
      refine Nat.mod_eq_of_lt (by omega)
    have acc : Acc l (pairMem mem pos) (pos+2) ([48,58] ++ [91,93]) := by
      simp only [Acc,inc]
      refine joinSpan (transfer pre ?_) (joinSpan (singleton 91 b) (singleton 93 c))
      refine fun x low lt => ?_
      have outside : ¬ (pos.toNat ≤ x ∧ x < pos.toNat+2) := by omega
      simp only [pairMem,writeBytes,ite_eq_right outside]
    simp only [eq,json,ite_eq_left z]
    refine precede steps (collectCut m d l _ _ _ _ _ _ s _ _ acc link
      (collectWalk m d l [] false 1 s (by decide) w))
  | inr nz =>
    have rn : r ≠ 0 := by
      refine fun eq => ?_
      refine nz (Eq.trans size.symm (congrArg BitVec.toNat eq))
    have h := nonempty m d l mem pos r ks domain size rn count lo (by omega) src tableOk
    simp only [Resume.binding] at h
    have ⟨steps,b,w⟩ := h
    have acc := openBytes l mem pos r _ domain pre (by omega) b
    have result := precede steps (collectWalk m d l ks true 1 _ small w _ acc)
    simp only [json,ite_eq_right nz,List.append_assoc] at result ⊢
    refine result

end Flat
