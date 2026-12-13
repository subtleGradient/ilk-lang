-- Connect the flat walk to the draft law and the host's sequence of reads.
namespace Flat
open IlkLean.Wasm Lit Next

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
  have key : (5 == Flight.tKey) = false := rfl
  have str : (5 == Flight.tString) = false := rfl
  have arr : (5 == Flight.tArray) = true := rfl
  have emptyVal : Flight.scalar a 0 0 = ([91,93],0) := by
    simp only [Flight.scalar,root]
    refine rfl
  simp only [Flight.encode,Flight.textRows,count,Flight.textRowsGo,Flight.modelGo,
    root,str,key,arr,size,Bool.false_and,Bool.true_or,Bool.true_and,
    Bool.false_eq_true,ite_false,ite_true,text,emptyVal,json]
  cases ks with
  | nil => refine rfl
  | cons h t =>
    have pos : 0 < (h :: t).length := Nat.succ_pos _
    have nz : (h :: t).length ≠ 0 := Nat.succ_ne_zero _
    simp only [decide_eq_true pos,ite_true,ite_eq_right nz,body]
    refine rfl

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
def Trace (M : Module) (addr : Word) : Nat → Runner → Row → Prop
  | 0, run, bs => bs = [] ∧ ∃ t, run 17 = Resume.done t 0 []
  | n+1, run, bs => ∃ fuel t len log part rest,
      run fuel = Resume.done t len log ∧ 0 < len.toNat ∧
      addr.toNat + len.toNat ≤ t.pages * 65536 ∧
      invoke M 2 [] (Resume.returned t len) 2 = Resume.done t addr [] ∧
      len.toNat = List.length part ∧ holds t.mem addr.toNat part ∧
      bs = part ++ rest ∧ Trace M addr n (call M (Resume.returned t addr)) rest

def Streams (M : Module) (l : Layout) (run : Runner) (bs : Row) :=
  ∃ n, Trace M (base l) (n+1) run bs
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
  have ⟨size,positive,fit,done,zero⟩ := fin
  have kept : Acc l (Resume.newline mem pos) pos a := by
    refine transfer pre ?_
    refine fun x low lt => ?_
    have no : ¬ (pos.toNat ≤ x ∧ x < pos.toNat+1) := by omega
    simp only [Resume.newline,writeBytes,ite_eq_right no]
  have bytes := joinSpan kept (singleton 10 (Resume.lastByte mem pos))
  have eq := bytes.1
  refine fun log => ?_
  refine ⟨0,20,stopped l (Resume.newline mem pos),pos+1-base l,log ++ [⟨pos.toNat,1⟩],
    a ++ [10],[],done log,positive,fit,rfl,by omega,bytes.2,(List.append_nil _).symm,rfl,_,zero⟩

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
    have ⟨eq,len,positive,fit,done,restartEq⟩ := link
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
    refine ⟨n+1,12,world l mem i sp,pos-base l,log,a,bs,done log,positive,fit,rfl,by omega,pre.2,rfl,trace⟩

theorem collectWalk (m : Module) (d : Func) (l : Layout) (ks : List Key) (fst : Bool)
    (i : Word) (s : State) (small : ks.length < 2^27) (walk : Walk (Resume.code m d) l ks fst i s) :
    Collect (Resume.code m d) l s (suffix ks fst ++ [10]) := by
  refine List.rec (motive := fun xs => ∀ v b j st, xs.length < 2^27 →
    Walk (Resume.code m d) v xs b j st → Collect (Resume.code m d) v st (suffix xs b ++ [10]))
    ?_ ?_ ks l fst i s small walk
  · refine fun v b j st _ w a pre => ?_
    have ⟨_,mem,saved,pos,t,eq,fin⟩ := w
    cases eq
    refine collectFinish m d v mem pos _ a pre fin
  · refine fun k xs ih v b j st bound w a pre => ?_
    have ⟨mem,saved,pos,t,eq,steps,_,out,nextState,link,rest⟩ := w
    cases eq
    have more := appendChild v mem _ pos b k xs a pre out bound
    simp only [List.length_cons] at bound
    have tail := ih (updated v pos) false (j+1) nextState (by omega) rest
    have result := precede steps (collectCut m d (updated v pos) _ saved _ _ (j+1) _ nextState _ _ more link tail)
    simp only [suffix,List.append_assoc] at result ⊢
    refine result

theorem openBytes (l : Layout) (mem : Mem) (pos r : Word) (a : Row)
    (domain : Domain l) (pre : Acc l mem pos a) (room : pos.toNat+1 < 2^32)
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
    (pre : Acc l mem pos [48,58]) (room : pos.toNat + 2 + 14 * ks.length + 120 ≤ 2^32)
    (here : pos.toNat+122 ≤ (cap l).toNat)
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
    have h := nonempty m d l mem pos r ks domain size rn count lo (by omega) (by omega) src tableOk
    simp only [Resume.binding] at h
    have ⟨steps,b,w⟩ := h
    have acc := openBytes l mem pos r _ domain pre (by omega) b
    have result := precede steps (collectWalk m d l ks true 1 _ small w _ acc)
    simp only [json,ite_eq_right nz,List.append_assoc] at result ⊢
    refine result

def passZero (l : Layout) (mem : Mem) : State :=
  ⟨[],[],[.i32 (arenaSize l),.i32 65552,.i32 (total l),.i32 (65552 + 16 * total l),
    .i32 0,.i32 0,.i32 0,.i32 0,.i32 (base l),.i32 (cap l),.i32 (chunk l)],mem,l.1⟩

def scanAt (l : Layout) (mem : Mem) (i p : Word) (pc : Nat) (st : List Val := [])
    (ls : List Label := Resume.scanLabels) :=
  atPC (passZero l mem) (base l) i (p,0,0,0,0,0) pc ls st

theorem scanItem (m : Module) (d : Func) (l : Layout) (mem : Mem) (i p : Word)
    (domain : Domain l) (space : (base l).toNat ≤ l.1 * 65536)
    (more : i.toNat < (total l).toNat) (skip : (tag mem i).toNat ≠ 4) :
    Steps (Resume.code m d) 26 (scanAt l mem i p 9) (scanAt l mem (i+1) (ptr i) 9) := by
  have a : Steps (Resume.code m d) 3 (scanAt l mem i p 9)
      (scanAt l mem i p 12 [.i32 (boolI32 (decide (i.toNat ≥ (total l).toNat)))]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  simp only [decide_eq_false (Nat.not_le_of_gt more)] at a
  have b : Steps (Resume.code m d) 12 (scanAt l mem i p 12 [.i32 0])
      (scanAt l mem (i+1) (ptr i) 24 [.i32 (ptr i)]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have c : step (Resume.code m d) (scanAt l mem (i+1) (ptr i) 24 [.i32 (ptr i)]) =
      if inBounds (passZero l mem) (ptr i).toNat 1 then
        Outcome.next (scanAt l mem (i+1) (ptr i) 25 [.i32 (tag mem i)]) []
      else .trap "out of bounds load" := rfl
  have bound := (index l i domain more).2.1
  have ok : inBounds (passZero l mem) (ptr i).toNat 1 = true :=
    decide_eq_true (by omega : (ptr i).toNat+1 ≤ l.1*65536)
  have e : Steps (Resume.code m d) 2 (scanAt l mem (i+1) (ptr i) 25 [.i32 (tag mem i)])
      (scanAt l mem (i+1) (ptr i) 27 [.i32 (boolI32 (irel .eq (tag mem i) 4))]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have ne : tag mem i ≠ 4 := by
    refine fun h => ?_
    refine skip (congrArg BitVec.toNat h)
  simp only [irel,decide_eq_false ne] at e
  have g : Steps (Resume.code m d) 6 (scanAt l mem (i+1) (ptr i) 27 [.i32 0])
      (scanAt l mem (i+1) (ptr i) 85
        [.i32 (boolI32 (decide ((base l - base l).toNat < (chunk l).toNat)))]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have z : (base l - base l).toNat = 0 := by simp only [BitVec.sub_self]; refine rfl
  simp only [z,decide_eq_true domain.2.2.2.2.2] at g
  have j : Steps (Resume.code m d) 2 (scanAt l mem (i+1) (ptr i) 85 [.i32 1])
      (scanAt l mem (i+1) (ptr i) 9) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  refine chain (chain (chain a b) (single (Eq.trans c (ite_eq_left ok)))) (chain (chain e g) j)

def scanned (l : Layout) (mem : Mem) (p : Word) :=
  scanAt l mem (total l) p 94 [] [⟨111,0,0⟩]

theorem scanAll (m : Module) (d : Func) (l : Layout) (mem : Mem) (ks : List Key) (i p : Word)
    (domain : Domain l) (space : (base l).toNat ≤ l.1 * 65536)
    (count : i.toNat + ks.length = (total l).toNat) (src : Children mem i ks) :
    ∃ q, Steps (Resume.code m d) (4 + 26 * ks.length) (scanAt l mem i p 9) (scanned l mem q) := by
  refine List.rec (motive := fun xs => ∀ j last : Word, j.toNat + xs.length = (total l).toNat →
    Children mem j xs → ∃ q, Steps (Resume.code m d) (4 + 26 * xs.length)
      (scanAt l mem j last 9) (scanned l mem q)) ?_ ?_ ks i p count src
  · refine fun j last len _ => ?_
    have eq : j = total l := BitVec.eq_of_toNat_eq len
    cases eq
    have a : Steps (Resume.code m d) 3 (scanAt l mem (total l) last 9)
        (scanAt l mem (total l) last 12
          [.i32 (boolI32 (decide ((total l).toNat ≥ (total l).toNat)))]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    simp only [decide_eq_true (Nat.le_refl (total l).toNat)] at a
    refine ⟨last,chain a (single rfl)⟩
  · refine fun k xs ih j last len h => ?_
    have ⟨value,rest⟩ := h
    simp only [List.length_cons] at len
    have more : j.toNat < (total l).toNat := by omega
    have inc := (index l j domain more).2.2
    have skip : (tag mem j).toNat ≠ 4 := by
      simp only [value]
      cases k with
      | mk x y => cases x <;> cases y <;> decide +kernel
    have ⟨q,tail⟩ := ih (j+1) (ptr j) (by omega) rest
    simp only [List.length_cons,Nat.mul_succ,← Nat.add_assoc]
    refine ⟨q,chain (scanItem m d l mem j last domain space more skip) tail⟩

def rowMem (l : Layout) (mem : Mem) := writeBytes mem (base l).toNat 2 14896
def afterPrefix (l : Layout) (mem : Mem) (p : Word) :=
  again l (rowMem l mem) 0 0 (base l+2) 0 (p,0,0,0,0,0)

theorem prefixStore (m : Module) (d : Func) (l : Layout) (reset : modelId l = 0) (mem : Mem) (p : Word)
    (domain : Domain l) (room : (base l).toNat+18 ≤ (cap l).toNat) :
    Steps (Resume.code m d) 36 (scanned l mem p) (afterPrefix l mem p) [⟨(base l).toNat,2⟩] := by
  have a : Steps (Resume.code m d) 14 (scanned l mem p)
      { passZero l mem with
        frames :=
        [⟨4,11,[.i32 (base l),.i64 2,.i64 ((base l).setWidth 64 + 2 + 16),.i64 0],[],0,0⟩,
         ⟨5,97,[.i32 (base l),.i32 (total l),.i32 p,.i32 0,.i32 0,.i32 0,.i32 0,.i32 0],[⟨111,0,0⟩],0,1⟩],
        stack := [.i32 (boolI32 (irel .leU ((base l).setWidth 64 + 2 + 16) ((cap l).setWidth 64)))] } := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have hit : irel .leU ((base l).setWidth 64 + 2 + 16) ((cap l).setWidth 64) = true := by
    have two : (2 : Wide).toNat = 2 := rfl
    have pad16 : (16 : Wide).toNat = 16 := rfl
    simp only [irel,BitVec.toNat_add,BitVec.toNat_setWidth,two,pad16]
    refine decide_eq_true (by omega)
  simp only [hit] at a
  have b : Steps (Resume.code m d) 18 (scanned l mem p)
      (scanAt l mem (total l) p 99 [.i32 14896,.i32 (base l)] [⟨111,0,0⟩]) := by
    refine chain a ?_
    refine quiet _ 4 _ _ ?_
    refine fun f log => ?_
    refine rfl
  have c : step (Resume.code m d) (scanAt l mem (total l) p 99 [.i32 14896,.i32 (base l)] [⟨111,0,0⟩]) =
      if inBounds (passZero l mem) (base l).toNat 2 then Outcome.next
        (scanAt l (rowMem l mem) (total l) p 100 [] [⟨111,0,0⟩]) [⟨(base l).toNat,2⟩]
      else .trap "out of bounds store" := rfl
  have valid := domain.2.2.2.2.1
  have ok : inBounds (passZero l mem) (base l).toNat 2 = true :=
    decide_eq_true (by omega : (base l).toNat+2 ≤ l.1*65536)
  have e : Steps (Resume.code m d) 17 (scanAt l (rowMem l mem) (total l) p 100 [] [⟨111,0,0⟩])
      (afterPrefix l mem p) := by
    refine quiet _ _ _ _ ?_
    simp only [afterPrefix,again,world,reset]
    refine fun f log => ?_
    refine rfl
  refine chain (chain b (single (Eq.trans c (ite_eq_left ok)))) e

theorem rootCheck (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos r : Word) (t : Tail)
    (domain : Domain l) (more : 0 < (total l).toNat)
    (root : tag mem 0 = 5) (size : field mem 0 = r) :
    Steps (Resume.code m d) 48 (again l mem saved 0 pos 0 t)
      (checking (world l mem saved 0) ⟨5,154,.i32 pos :: .i32 1 :: locals (arrayAt r t),outer,0,1⟩
        pos 11 0 [.i32 (testCap pos (cap l))] []) := by
  have pages := domain.1
  have space : (ptr 0).toNat + 8 ≤ l.1 * 65536 := by
    have ptr0 : (ptr 0).toNat = 65552 := rfl
    omega
  have a := fetch m d l mem saved pos 0 t 0 5 more space root
  simp only [size] at a
  have b : Steps (Resume.code m d) 28 (atPC (world l mem saved 0) pos 1 (arrayAt r t) 137)
      (checking (world l mem saved 0) ⟨5,154,.i32 pos :: .i32 1 :: locals (arrayAt r t),outer,0,1⟩
        pos 11 0 [.i32 (testCap pos (cap l))] []) := by
    have selectAt : Steps (Resume.code m d) 13 (atPC (world l mem saved 0) pos 1 (arrayAt r t) 137)
        (atPC (world l mem saved 0) pos 1 (arrayAt r t) 150 outer
          [.i32 (0 ||| 0),.i64 0,.i64 (r.setWidth 64 * 6),.i32 pos]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have bit : (0 ||| 0 : Word) = 0 := by decide +kernel
    simp only [bit] at selectAt
    refine chain selectAt ?_
    refine quiet _ 15 _ _ ?_
    refine fun f log => ?_
    refine rfl
  refine chain a b

theorem rootAt (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos r : Word) (t : Tail)
    (domain : Domain l) (more : 0 < (total l).toNat) (room : pos.toNat+120 ≤ (cap l).toNat)
    (root : tag mem 0 = 5) (size : field mem 0 = r) :
    Steps (Resume.code m d) 52 (again l mem saved 0 pos 0 t) (openingAt l mem saved pos r t) := by
  have b := rootCheck m d l mem saved pos r t domain more root size
  have wide : ((cap l).setWidth 64).toNat = (cap l).toNat := by
    simp only [BitVec.toNat_setWidth]
    omega
  have hit : testCap pos (cap l) = 1 := by
    simp only [testCap,irel,targetNat,wide,decide_eq_true room]
    refine rfl
  simp only [hit] at b
  have c : Steps (Resume.code m d) 4
      (checking (world l mem saved 0) ⟨5,154,.i32 pos :: .i32 1 :: locals (arrayAt r t),outer,0,1⟩
        pos 11 0 [.i32 1] []) (openingAt l mem saved pos r t) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  refine chain b c

theorem rootStep (m : Module) (d : Func) (l : Layout) (mem : Mem) (pos p r : Word)
    (domain : Domain l) (more : 0 < (total l).toNat) (room : pos.toNat+120 ≤ (cap l).toNat)
    (root : tag mem 0 = 5) (size : field mem 0 = r) :
    Steps (Resume.code m d) 52 (again l mem 0 0 pos 0 (p,0,0,0,0,0)) (opening l mem pos r) :=
  rootAt m d l mem 0 pos r (p,0,0,0,0,0) domain more room root size

theorem readLe (mem : Mem) (a : Row) (upload : holds mem 65536 a) (j n : Nat)
    (room : j+n ≤ a.length) : readBytes mem (65536+j) n = Flight.le a j n := by
  refine Nat.rec (motive := fun width => ∀ i, i+width ≤ a.length →
    readBytes mem (65536+i) width = Flight.le a i width) (fun _ _ => rfl) ?_ n j room
  refine fun w ih i h => ?_
  simp only [readBytes,Flight.le,upload i (by omega),Nat.add_assoc,ih (i+1) (by omega)]

theorem readTag (mem : Mem) (a : Row) (upload : holds mem 65536 a) (l : Layout)
    (domain : Domain l) (size : a.length = 16 + 16 * (total l).toNat) (i : Word)
    (more : i.toNat < (total l).toNat) :
    tag mem i = BitVec.ofNat 32 (Flight.tagOf a i.toNat) := by
  have addr := (index l i domain more).1
  have eq : (ptr i).toNat = 65536+(16+16*i.toNat) := by omega
  simp only [tag,eq,readBytes,upload (16+16*i.toNat) (by omega),Nat.mul_zero,Nat.add_zero,Flight.tagOf]

theorem allTags (mem : Mem) (a : Row) (upload : holds mem 65536 a) (l : Layout)
    (domain : Domain l) (size : a.length = 16 + 16 * (total l).toNat)
    (ks : List Key) (i : Word) (count : i.toNat + ks.length = (total l).toNat)
    (tags : Tags a i.toNat ks) : Children mem i ks := by
  refine List.rec (motive := fun xs => ∀ j : Word, j.toNat + xs.length = (total l).toNat →
    Tags a j.toNat xs → Children mem j xs) (fun _ _ _ => True.intro) ?_ ks i count tags
  refine fun k xs ih j len src => ?_
  have ⟨value,rest⟩ := src
  simp only [List.length_cons] at len
  have more : j.toNat < (total l).toNat := by omega
  have inc := (index l j domain more).2.2
  refine ⟨?_,ih (j+1) (by omega) ?_⟩
  · simp only [readTag mem a upload l domain size j more,value,BitVec.ofNat_toNat,BitVec.setWidth_eq]
  · simp only [inc]
    refine rest

theorem passOne (m : Module) (d : Func) (l : Layout) (reset : modelId l = 0) (mem : Mem) (p : Word)
    (a : Row) (ks : List Key) (ok : Canonical a ks) (domain : Domain l)
    (count : 1 + ks.length = (total l).toNat)
    (room : (base l).toNat + 4 + 14 * ks.length + 120 ≤ 2^32)
    (here : (base l).toNat+124 ≤ (cap l).toNat)
    (upload : holds mem 65536 a) (tableOk : holds mem 288 litTable) :
    Pending (Resume.code m d) l (scanned l mem p) (Flight.encode a) := by
  have ⟨_,len,_,_,_,root,size,tags⟩ := ok
  have gap := domain.2.2.2.1
  have small := domain.2.2.1
  have two : (2 : Word).toNat = 2 := rfl
  have inc : (base l+2).toNat = (base l).toNat+2 := by
    simp only [BitVec.toNat_add,two]
    refine Nat.mod_eq_of_lt (by omega)
  have full : a.length = 16 + 16 * (total l).toNat := by omega
  have uploaded : holds (rowMem l mem) 65536 a := by
    refine fun j hj => ?_
    have no : ¬ ((base l).toNat ≤ 65536+j ∧ 65536+j < (base l).toNat+2) := by omega
    simp only [rowMem,writeBytes,ite_eq_right no]
    refine upload j hj
  have table : holds (rowMem l mem) 288 litTable := by
    refine fun j hj => ?_
    have bytes : litTable.length = 59 := rfl
    have no : ¬ ((base l).toNat ≤ 288+j ∧ 288+j < (base l).toNat+2) := by omega
    simp only [rowMem,writeBytes,ite_eq_right no]
    refine tableOk j hj
  have rootTag : tag (rowMem l mem) 0 = 5 := by
    have z : (0 : Word).toNat = 0 := rfl
    simp only [readTag _ a uploaded l domain full 0 (by omega),z,root]
    refine rfl
  have rootSize : field (rowMem l mem) 0 = BitVec.ofNat 32 ks.length := by
    have read := readLe _ a uploaded 20 4 (by omega)
    refine congrArg (BitVec.ofNat 32) (Eq.trans read size)
  have pre : Acc l (rowMem l mem) (base l+2) [48,58] := by
    have x : (base l).toNat ≤ (base l).toNat ∧ (base l).toNat < (base l).toNat+2 := by and_intros <;> omega
    have y : (base l).toNat ≤ (base l).toNat+1 ∧ (base l).toNat+1 < (base l).toNat+2 := by and_intros <;> omega
    have fst : (rowMem l mem (base l).toNat).toNat = 48 := by
      simp only [rowMem,writeBytes,ite_eq_left x,Nat.sub_self]
      refine rfl
    have snd : (rowMem l mem ((base l).toNat+1)).toNat = 58 := by
      simp only [rowMem,writeBytes,ite_eq_left y,Nat.add_sub_cancel_left]
      refine rfl
    simp only [Acc,inc]
    refine joinSpan (singleton 48 fst) (singleton 58 snd)
  have r : (BitVec.ofNat 32 ks.length).toNat = ks.length := by
    simp only [BitVec.toNat_ofNat]
    refine Nat.mod_eq_of_lt (by omega)
  have src := allTags _ a uploaded l domain full ks 1 count tags
  have h := dispatch m d l _ _ _ a ks ok domain r count pre (by omega) (by omega) src table
  simp only [Resume.binding] at h
  refine precede (prefixStore m d l reset mem p domain (by omega))
    (precede (rootStep m d l _ _ p _ domain (by omega) (by omega) rootTag rootSize) h)

theorem nextTrace (m : Module) (d : Func) (l : Layout) (reset : modelId l = 0) (mem : Mem)
    (a : Row) (ks : List Key) (ok : Canonical a ks) (domain : Domain l)
    (count : 1 + ks.length = (total l).toNat)
    (room : (base l).toNat + 4 + 14 * ks.length + 120 ≤ 2^32)
    (here : (base l).toNat+124 ≤ (cap l).toNat)
    (upload : holds mem 65536 a) (tableOk : holds mem 288 litTable) :
    Streams (Resume.actual m d) l (call (Resume.actual m d) (Resume.returned (passZero l mem) 0))
      (Flight.encode a) := by
  have ⟨_,len,_,_,_,root,_,tags⟩ := ok
  have valid := domain.2.2.2.2.1
  have space : (base l).toNat ≤ l.1 * 65536 := by omega
  have full : a.length = 16 + 16 * (total l).toNat := by omega
  have src := allTags mem a upload l domain full ks 1 count tags
  have ⟨p,steps⟩ := scanAll m d l mem ks 1 65552 domain space count src
  have z : (0 : Word).toNat = 0 := rfl
  have skip : (tag mem 0).toNat ≠ 4 := by
    simp only [readTag mem a upload l domain full 0 (by omega),z,root]
    decide +kernel
  have firstStep := scanItem m d l mem 0 0 domain space (by omega) skip
  have tail := precede firstStep (precede steps (passOne m d l reset mem p a ks ok domain count room here upload tableOk))
  simp only [Resume.binding]
  refine earlier 9 ?_ (tail [])
  refine fun f => ?_
  refine rfl

-- The checked prepare rounds (ARENA + size + 79) down to 16 bytes.
def outputBase (size : Word) := (65536 + size + 79) &&& 0xfffffff0#32
def initialPages (size : Word) := pageCount ((outputBase size).toNat + 65552)

def layout (n : Nat) (arg : Word) : Layout :=
  let size := BitVec.ofNat 32 (16+16*(n+1))
  (initialPages size,BitVec.ofNat 32 (n+1),outputBase size,cached (initialPages size),Resume.normalized arg,size,0)

theorem align16 (y : Word) : (y &&& 0xfffffff0#32).toNat = y.toNat / 16 * 16 := by
  have mask : ∀ i : Fin 32, (0xfffffff0#32).getLsbD i.val = decide (4 ≤ i.val) := by decide +kernel
  have eq : y &&& 0xfffffff0#32 = y >>> 4 <<< 4 := by
    refine BitVec.eq_of_getLsbD_eq ?_
    refine fun i hi => ?_
    have bit : (0xfffffff0#32).getLsbD i = decide (4 ≤ i) := mask ⟨i,hi⟩
    simp only [BitVec.getLsbD_and,BitVec.getLsbD_shiftLeft,BitVec.getLsbD_ushiftRight,bit,hi,
      decide_true,Bool.true_and]
    cases Nat.lt_or_ge i 4 with
    | inl h =>
      simp only [h,Nat.not_le_of_gt h,decide_false,Bool.and_false,decide_true,Bool.not_true,Bool.false_and]
    | inr h =>
      have e : 4+(i-4) = i := by omega
      simp only [h,Nat.not_lt_of_ge h,decide_false,decide_true,Bool.and_true,Bool.not_false,Bool.true_and,e]
  simp only [eq,BitVec.toNat_shiftLeft,BitVec.toNat_ushiftRight,Nat.shiftLeft_eq,Nat.shiftRight_eq_div_pow]
  omega

theorem baseNat (n : Nat) (arg : Word) (small : n+1 < 2^27) :
    (base (layout n arg)).toNat = 65632 + 16*n := by
  have x : (65536 : Word).toNat = 65536 := rfl
  have y : (79 : Word).toNat = 79 := rfl
  simp only [base,layout,outputBase,align16,BitVec.toNat_add,BitVec.toNat_ofNat,x,y]
  omega

theorem bounds (n : Nat) (arg : Word) (small : n+1 < 2^27) :
    Domain (layout n arg) ∧ 1+n = (total (layout n arg)).toNat ∧
    (base (layout n arg)).toNat + 65536 ≤ (cap (layout n arg)).toNat ∧
    (base (layout n arg)).toNat + 4 + 14*n + 120 ≤ 2^32 := by
  have cnt : 1+n = (total (layout n arg)).toNat := by
    simp only [total,layout,BitVec.toNat_ofNat]
    omega
  have start := baseNat n arg small
  have pages : (layout n arg).1 = pageCount ((base (layout n arg)).toNat + 65552) := rfl
  have ⟨lo,_,hi⟩ := rounded ((base (layout n arg)).toNat + 65552) (by omega)
  have limit : (cap (layout n arg)).toNat + 16 = (layout n arg).1 * 65536 :=
    cachedNat (layout n arg).1 (by omega) (by omega)
  refine ⟨⟨by omega,by omega,by omega,by omega,by omega,Resume.positive arg⟩,cnt,by omega,by omega⟩

def readyState (mem : Mem) (size : Word) (pages : Nat) (limit : Word) : State :=
  ⟨[],[],[.i32 size,.i32 0,.i32 0,.i32 0,.i32 0,.i32 0,.i32 0,.i32 0,
    .i32 (outputBase size),.i32 limit,.i32 0],mem,pages⟩

def masking (mem : Mem) (size : Word) : State :=
  { Resume.fresh mem with
    globals := .i32 size :: List.replicate 10 (.i32 0)
    frames := [⟨0,8,[.i32 size],[],0,1⟩]
    stack := [.i32 0xfffffff0#32,.i32 (65536 + size + 79)] }

def prepared (mem : Mem) (size : Word) :=
  readyState mem size (initialPages size) (cached (initialPages size))

theorem prepareRoute (m : Module) (d : Func) (mem : Mem) (size : Word)
    (lo : 65536 ≤ (outputBase size).toNat) (hi : (outputBase size).toNat + 65552 ≤ 2^32) :
    Quote.Clean (Resume.code m d) 56
      (Quote.entryState (Resume.code m d) 0 [.i32 size] (Resume.fresh mem))
      {prepared mem size with frames := [⟨0,15,[.i32 size],[],0,1⟩]} := by
  have init : Quote.Clean (Resume.code m d) 8
      (Quote.entryState (Resume.code m d) 0 [.i32 size] (Resume.fresh mem)) (masking mem size) := by
    refine Quote.cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_; refine fun _ _ => ?_; refine rfl
  have enter : Quote.Clean (Resume.code m d) 7 (masking mem size)
      {readyState mem size 2 0 with frames := [⟨4,0,[.i32 (outputBase size),.i64 65536,.i64 0,.i64 0],[],0,0⟩,
        ⟨0,15,[.i32 size],[],0,1⟩]} := by
    refine Quote.cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_; refine fun _ _ => ?_; refine rfl
  have a : Quote.Clean (Resume.code m d) 11
      {readyState mem size 2 0 with frames := [⟨4,0,[.i32 (outputBase size),.i64 65536,.i64 0,.i64 0],[],0,0⟩,
        ⟨0,15,[.i32 size],[],0,1⟩]}
      (ensuring (readyState mem size 2 0) ⟨0,15,[.i32 size],[],0,1⟩ (outputBase size) 65536 11 0
        [.i32 (boolI32 (irel .leU (wanted (outputBase size) 65536) (0 : Wide)))]) := by
    refine Quote.cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_; refine fun _ _ => ?_; refine rfl
  have need : (65536 : Wide).toNat = 65536 := rfl
  have miss : ¬ (outputBase size).toNat + 65552 ≤ (0 : Word).toNat := by
    have z : (0 : Word).toNat = 0 := rfl
    omega
  have grow : ¬ (outputBase size).toNat + 65552 ≤ 2*65536 := by omega
  have plan := (ensureRoute m d (readyState mem size 2 0) ⟨0,15,[.i32 size],[],0,1⟩
    (outputBase size) 0 0 65536 (by decide : 2 ≤ 65536) (by decide : (0 : Word).toNat ≤ 2*65536) (by omega)).1
  have pages : (readyState mem size 2 0).pages = 2 := rfl
  have add : (outputBase size).toNat + 65536 + 16 = (outputBase size).toNat + 65552 := by omega
  simp only [ensureCost,ensured,need,add,pages,ite_eq_right miss,ite_eq_right grow] at plan
  have path := Quote.cleanChain (Quote.cleanChain init enter) (Quote.cleanChain a plan)
  simp only [resized,Next.env,Next.clean,readyState,prepared,initialPages] at path ⊢
  refine path

theorem prepareArray (m : Module) (d : Func) (mem : Mem) (size : Word)
    (lo : 65536 ≤ (outputBase size).toNat) (hi : (outputBase size).toNat + 65552 ≤ 2^32) :
    invoke (Resume.actual m d) 0 [.i32 size] (Resume.fresh mem) 58 =
      Resume.done (prepared mem size) 65536 [] := by
  simp only [Resume.binding]
  have path := prepareRoute m d mem size lo hi
  refine Eq.trans (path.1 2 []) ?_; refine rfl

def starting (mem : Mem) (size arg : Word) (pc : Nat) (n : Word) (st : List Val := []) : State :=
  { prepared mem size with frames := [⟨1,pc,[.i32 arg,.i32 n],[],0,1⟩], stack := st }

theorem headerLoad (m : Module) (d : Func) (mem : Mem) (size arg : Word)
    (pc : Nat) (n x v : Word) (st : List Val) (which : pc = 8 ∨ pc = 16 ∨ pc = 38)
    (lo : 65536 ≤ x.toNat) (ok : x.toNat+4 ≤ 65548) (value : BitVec.ofNat 32 (readBytes mem x.toNat 4) = v) :
    Quote.Clean (Resume.code m d) 1 (starting mem size arg pc n (.i32 x :: st))
      (starting mem size arg (pc+1) n (.i32 v :: st)) := by
  have h : step (Resume.code m d) (starting mem size arg pc n (.i32 x :: st)) =
      if inBounds (prepared mem size) x.toNat 4 then
        Outcome.next (starting mem size arg (pc+1) n (.i32 (BitVec.ofNat 32 (readBytes mem x.toNat 4)) :: st)) []
      else .trap "out of bounds load" := by
    cases which with
    | inl a => cases a <;> refine rfl
    | inr b => cases b with
      | inl a => cases a <;> refine rfl
      | inr a => cases a <;> refine rfl
  have fits : inBounds (prepared mem size) x.toNat 4 = true := by
    have fit : x.toNat + 4 ≤ (prepared mem size).pages * 65536 := by
      simp only [prepared,readyState,initialPages,pageCount]
      omega
    refine decide_eq_true fit
  simp only [value] at h
  refine Quote.cleanOne (Eq.trans h (ite_eq_left fits)) ?_
  refine fun arena len => ?_
  have yes : Quote.inside 65536 65548 x.toNat 4 = true := decide_eq_true (And.intro lo ok)
  cases which with
  | inl a => cases a; refine yes
  | inr b => cases b with
    | inl a => cases a; refine yes
    | inr a => cases a; refine yes

def declared (n : Word) : Wide := 16 + n.setWidth 64 * 16

theorem startChecks (m : Module) (d : Func) (mem : Mem) (size arg n heapLen : Word)
    (len : size.toNat = 16+16*n.toNat+heapLen.toNat) (positive : 0 < n.toNat) (small : n.toNat < 2^27)
    (magic : BitVec.ofNat 32 (readBytes mem 65536 4) = 827608134)
    (nodes : BitVec.ofNat 32 (readBytes mem 65540 4) = n)
    (heap : BitVec.ofNat 32 (readBytes mem 65544 4) = heapLen) :
    Quote.Clean (Resume.code m d) 33 (starting mem size arg 0 0) (starting mem size arg 48 n) := by
  have a : Quote.Clean (Resume.code m d) 3 (starting mem size arg 0 0)
      (starting mem size arg 3 0 [.i32 (boolI32 (decide (size.toNat < 16)))]) := by
    refine Quote.cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_
    refine fun f log => ?_
    refine rfl
  have long : ¬ size.toNat < 16 := by omega
  simp only [decide_eq_false long] at a
  have b : Quote.Clean (Resume.code m d) 2 (starting mem size arg 3 0 [.i32 0])
      (starting mem size arg 8 0 [.i32 65536]) := by
    refine Quote.cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_
    refine fun f log => ?_
    refine rfl
  have c := headerLoad m d mem size arg 8 0 65536 827608134 [] (.inl rfl) (by decide +kernel) (by decide +kernel) magic
  have e : Quote.Clean (Resume.code m d) 4 (starting mem size arg 9 0 [.i32 827608134])
      (starting mem size arg 16 0 [.i32 65540]) := by
    refine Quote.cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_
    refine fun f log => ?_
    refine rfl
  have g := headerLoad m d mem size arg 16 0 65540 n [] (.inr (.inl rfl)) (by decide +kernel) (by decide +kernel) nodes
  have h : Quote.Clean (Resume.code m d) 4 (starting mem size arg 17 0 [.i32 n])
      (starting mem size arg 21 n [.i32 (boolI32 (decide (n.toNat ≥ 134217728)))]) := by
    refine Quote.cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_
    refine fun f log => ?_
    refine rfl
  have below : ¬ n.toNat ≥ 134217728 := Nat.not_le_of_gt small
  simp only [decide_eq_false below] at h
  have j : Quote.Clean (Resume.code m d) 3 (starting mem size arg 21 n [.i32 0])
      (starting mem size arg 27 n [.i32 (boolI32 (decide (n = 0)))]) := by
    refine Quote.cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_
    refine fun f log => ?_
    refine rfl
  have nz : n ≠ 0 := by
    refine fun eq => ?_
    refine Nat.ne_of_gt positive (congrArg BitVec.toNat eq)
  simp only [decide_eq_false nz] at j
  have k : Quote.Clean (Resume.code m d) 8 (starting mem size arg 27 n [.i32 0])
      (starting mem size arg 38 n [.i32 65544,.i64 (declared n)]) := by
    refine Quote.cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_
    refine fun f log => ?_
    refine rfl
  have load := headerLoad m d mem size arg 38 n 65544 heapLen [.i64 (declared n)]
    (.inr (.inr rfl)) (by decide +kernel) (by decide +kernel) heap
  have test : Quote.Clean (Resume.code m d) 5 (starting mem size arg 39 n [.i32 heapLen,.i64 (declared n)])
      (starting mem size arg 44 n [.i32 (boolI32 (decide (declared n + heapLen.setWidth 64 ≠ size.setWidth 64)))]) := by
    refine Quote.cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_
    refine fun f log => ?_
    refine rfl
  have fits : declared n + heapLen.setWidth 64 = size.setWidth 64 := by
    refine BitVec.eq_of_toNat_eq ?_
    have x : (16 : Wide).toNat = 16 := rfl
    simp only [declared,BitVec.toNat_add,BitVec.toNat_mul,BitVec.toNat_setWidth,x]
    omega
  simp only [decide_eq_false (not_not_intro fits)] at test
  have last : Quote.Clean (Resume.code m d) 1 (starting mem size arg 44 n [.i32 0])
      (starting mem size arg 48 n) := by
    refine Quote.cleanOne rfl (fun _ _ => rfl)
  have head := Quote.cleanChain (Quote.cleanChain (Quote.cleanChain a b) c) (Quote.cleanChain e g)
  have middle := Quote.cleanChain (Quote.cleanChain h j) k
  have tail := Quote.cleanChain (Quote.cleanChain load test) last
  refine Quote.cleanChain head (Quote.cleanChain middle tail)

def initialized (mem : Mem) (size n arg : Word) : State :=
  ⟨[],[],[.i32 size,.i32 65552,.i32 n,.i32 (ptr n),.i32 0,.i32 0,.i32 0,.i32 0,
    .i32 (outputBase size),.i32 (cached (initialPages size)),.i32 (Resume.normalized arg)],mem,initialPages size⟩

theorem startReturn (m : Module) (d : Func) (mem : Mem) (size n arg : Word) :
    runGo (Resume.code m d) 25 (starting mem size arg 48 n) [] =
      Resume.done (initialized mem size n arg) 0 [] := by
  have selected : (if arg ≠ 0 then Val.i32 arg else Val.i32 1) = .i32 (Resume.normalized arg) := by
    cases Decidable.em (arg ≠ 0) with
    | inl h => simp only [Resume.normalized,ite_eq_left h]
    | inr h => simp only [Resume.normalized,ite_eq_right h]
  have last : runGo (Resume.code m d) 25 (starting mem size arg 48 n) [] =
      Resume.done { initialized mem size n arg with
        globals := [.i32 size,.i32 65552,.i32 n,.i32 (ptr n),.i32 0,.i32 0,.i32 0,.i32 0,
          .i32 (outputBase size),.i32 (cached (initialPages size)),if arg ≠ 0 then Val.i32 arg else Val.i32 1] } 0 [] := rfl
  simp only [last,selected]
  refine rfl

theorem startArray (m : Module) (d : Func) (mem : Mem) (arg : Word) (a : Row) (ks : List Key)
    (ok : Canonical a ks) (small : ks.length+1 < 2^27) (upload : holds mem 65536 a) :
    invoke (Resume.actual m d) 1 [.i32 arg]
      (Resume.returned (prepared mem (BitVec.ofNat 32 a.length)) 65536) 58 =
    Resume.done (passZero (layout ks.length arg) mem) 0 [] := by
  have ⟨_,len,magic,count,heap,_⟩ := ok
  have n : (BitVec.ofNat 32 (ks.length+1)).toNat = ks.length+1 := by
    simp only [BitVec.toNat_ofNat]
    refine Nat.mod_eq_of_lt (by omega)
  have fit : (BitVec.ofNat 32 a.length).toNat = 16+16*(BitVec.ofNat 32 (ks.length+1)).toNat := by
    simp only [n,BitVec.toNat_ofNat]
    omega
  have x : BitVec.ofNat 32 (readBytes mem 65536 4) = 827608134 :=
    congrArg (BitVec.ofNat 32) (Eq.trans (readLe mem a upload 0 4 (by omega)) magic)
  have y : BitVec.ofNat 32 (readBytes mem 65540 4) = BitVec.ofNat 32 (ks.length+1) :=
    congrArg (BitVec.ofNat 32) (Eq.trans (readLe mem a upload 4 4 (by omega)) count)
  have z : BitVec.ofNat 32 (readBytes mem 65544 4) = 0 :=
    congrArg (BitVec.ofNat 32) (Eq.trans (readLe mem a upload 8 4 (by omega)) heap)
  have h := startChecks m d mem _ arg _ 0 fit (by omega) (by omega) x y z
  have heapEq : 65552 + 16 * BitVec.ofNat 32 (ks.length+1) = ptr (BitVec.ofNat 32 (ks.length+1)) := by
    refine BitVec.eq_of_toNat_eq ?_
    have v : (16 : Word).toNat = 16 := rfl
    simp only [ptr,BitVec.toNat_add,BitVec.toNat_mul,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,v]
    omega
  simp only [Resume.binding]
  refine Eq.trans (h.1 25 []) (Eq.trans (startReturn m d mem _ _ arg) ?_)
  simp only [passZero,total,base,cap,chunk,arenaSize,layout,heapEq,len]
  refine rfl

def writeArena (mem : Mem) (a : Row) : Mem := fun x =>
  if 65536 ≤ x ∧ x < 65536+a.length then (a.getD (x-65536) 0).toBitVec else mem x

theorem arenaUpload (mem : Mem) (a : Row) : holds (writeArena mem a) 65536 a := by
  refine fun j hj => ?_
  have inside : 65536 ≤ 65536+j ∧ 65536+j < 65536+a.length := by and_intros <;> omega
  simp only [writeArena,ite_eq_left inside,Nat.add_sub_cancel_left]
  refine rfl

theorem uploaded (mem : Mem) (a : Row) (tableOk : holds mem 288 litTable) :
    holds (writeArena mem a) 65536 a ∧ holds (writeArena mem a) 288 litTable := by
  refine ⟨arenaUpload mem a,fun j hj => ?_⟩
  · have len : litTable.length = 59 := rfl
    have outside : ¬ (65536 ≤ 288+j ∧ 288+j < 65536+a.length) := by omega
    simp only [writeArena,ite_eq_right outside]
    refine tableOk j hj

theorem arrayStream (m : Module) (d : Func) (mem : Mem) (arg : Word) (a : Row) (ks : List Key)
    (ok : Canonical a ks) (small : ks.length+1 < 2^27) (tableOk : holds mem 288 litTable) :
    let M := Resume.actual m d
    let size := BitVec.ofNat 32 a.length
    let prepared := prepared mem size
    let l := layout ks.length arg
    let started := passZero l (writeArena mem a)
    invoke M 0 [.i32 size] (Resume.fresh mem) 58 = Resume.done prepared 65536 [] ∧
    invoke M 1 [.i32 arg] { Resume.returned prepared 65536 with mem := writeArena prepared.mem a } 58 =
      Resume.done started 0 [] ∧
    Streams M l (call M (Resume.returned started 0)) (Flight.encode a) := by
  have ⟨domain,count,available,room⟩ := bounds ks.length arg small
  have ⟨arena,table⟩ := uploaded mem a tableOk
  have addr : (outputBase (BitVec.ofNat 32 a.length)).toNat = 65632 + 16*ks.length := by
    simp only [ok.2.1]
    refine baseNat ks.length arg small
  refine ⟨prepareArray m d mem _ (by omega) (by omega),startArray m d _ arg a ks ok small arena,
    nextTrace m d (layout ks.length arg) rfl _ a ks ok domain count room (by omega) arena table⟩

end Flat
