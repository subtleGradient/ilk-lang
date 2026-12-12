
theorem withinCap {ls ep tm tr m x} (b : settled m x (clients ls ep tm tr)) (f : Nat) :
    overCap 43000 ls ep tm tr f = false := by
  have le := Nat.le_trans (Nat.le_of_eq b.1.symm) b.2.1
  simp only [overCap,decide_eq_false (Nat.not_lt.mpr le),Bool.and_false]

theorem atRest {ls ep tm tr m x f} (b : settled m x (clients ls ep tm tr))
    (live : isConn tr f = true) (v : valid (slot m f) (story tr f) 0) :
    mustClose 43000 ls ep tm tr f = false ∧ owesFirst 43000 ls ep tm tr f = false := by
  have cap := withinCap b f
  cases v with
  | inl wait =>
    have verdict' : verdictOf tr f = pending := wait.2
    have young : age tr f < A := Nat.lt_of_le_of_lt (Nat.le_of_eq wait.1.2.2.2.1) wait.1.2.2.1
    have ok : hungUp tr f = false := wait.1.2.2.2.2.1
    have empty : sendsTo f (connSteps tr f) = [] := wait.1.2.2.2.2.2
    simp only [owesFirst,mustClose,cap,live,verdict',ok,allWhole,empty,decide_eq_false (Nat.not_le.mpr young)]
    refine ⟨rfl,rfl⟩
  | inr page =>
    have yes := (pageEq live).trans page.2
    simp only [served,Bool.and_eq_true,Bool.not_eq_true',beq_iff_eq] at yes
    have ⟨⟨⟨⟨_,verdict'⟩,ok⟩,all⟩,first⟩ := yes
    cases sends : sendsTo f (connSteps tr f) with
    | nil => simp only [sends] at first; cases first
    | cons p ps =>
      simp only [owesFirst,mustClose,cap,live,verdict',ok,all,sends]
      refine ⟨rfl,rfl⟩

theorem firstDue {ls ep tm tr m x f} (b : settled m x (clients ls ep tm tr))
    (live : isConn tr f = true) (fresh : clean (story tr f))
    (v : verdictOf tr f = serve ∨ verdictOf tr f = notFound) :
    owesFirst 43000 ls ep tm tr f = true := by
  have ok : hungUp tr f = false := fresh.1
  have empty : sendsTo f (connSteps tr f) = [] := fresh.2
  simp only [owesFirst,mustClose,withinCap b f,live,ok,empty,allWhole]
  cases v with
  | inl yes => simp only [yes]; refine rfl
  | inr yes => simp only [yes]; refine rfl

theorem missingBytes {ls ep tm tr t} (seen : Past ls ep tm tr t) (pc : t.pc = pcAt 213) :
    request t = .sendto (t.getX 0).toNat notFoundResponse := by
  have ⟨s,n,start,run'⟩ := seen
  have safe := (indexedAccess_proof ep n _ _ s tr t start.1.1.1 run').1
  have data : payload t 0x4009c8 101 = notFoundResponse := by
    refine Eq.trans ?_ start.2.2.2.2.2
    refine List.map_congr_left fun i mem ↦ ?_
    have hi := List.mem_range.mp mem
    have e := safe (0x4009c8+i) (.inl ⟨by omega,by omega⟩)
    simp only [e]
  have trail := (recover seen pc (by omega)).2.1.2.2.2.2.2
  have ⟨_,_,_,⟨_,nr,_,ptr,size,fl,z4,z5⟩,_⟩ :=
    blockAt (start := 206) (n := 7) trail pc (by decide +kernel) (by decide +kernel) notFoundPath_proof
  have tag : (t.getX 8).toNat = 206 := (congrArg BitVec.toNat nr).trans rfl
  have flags : (t.getX 3).toNat = 16448 := (congrArg BitVec.toNat fl).trans rfl
  have p : (t.getX 1).toNat = 0x4009c8 := (congrArg BitVec.toNat ptr).trans rfl
  have len : (t.getX 2).toNat = 101 := (congrArg BitVec.toNat size).trans rfl
  simp only [request,tag,flags,z4,z5,p,len,↓reduceIte,and_true,data]

theorem clientDuties_proof : clientDuties := by
  refine fun ls ep tm s n tr t start run' ↦ ?_
  have seen : Past ls ep tm tr t := ⟨s,n,start,run'⟩
  refine ⟨fun pc f mem ↦ ?_,fun pc ↦ ?_,fun sites ↦ ?_⟩
  · have ⟨_,_,_,old,hist,members⟩ := recover seen pc (by omega)
    simp only [book144] at old
    have live := (members _).mp mem
    have obs := hist f (old.1.2.2.1 _ mem)
    simp only [claim144] at obs
    have rest := atRest old.1 live (obs live)
    refine ⟨rest.1,rest.2,(exactScan_proof ls ep tm s n tr t start run').2 (.inl pc) f⟩
  · have ⟨_,ctx,_,old,hist,members⟩ := recover seen pc (by omega)
    simp only [book171] at old
    have mem := old.2.2.2
    have live := (members _).mp mem
    have obs := hist _ (old.1.2.2.1 _ mem)
    simp only [claim171] at obs
    have reserve := (setupSurvives_proof ls ep tm n _ s tr t start.2.1 start.1.1 run').2.1 tm
      (List.mem_append_right _ (List.mem_cons_of_mem _ (List.mem_cons_self ..)))
    refine ⟨?_,fun eq ↦ ?_,live,(atRest old.1 live (obs live).1).1⟩
    · have arg := locate (atTails ls ep tm n _ s tr t start.2.1 start.1.1 run') pc (by omega)
      simp only [tail171] at arg
      have ⟨_,_,_,_,nr,_,_,len,_⟩ :=
        blockAt (start := 167) (n := 4) ctx.2.2.2.2.2 pc (by decide +kernel) (by decide +kernel) readArgs_proof
      have tag : (t.getX 8).toNat = 63 := old.2.2.1
      have fd : t.getX 0 = t.getX 28#5 := arg
      simp only [request,tag,fd,len]; refine rfl
    · simp only [eq,reserve.2] at live; cases live
  · cases sites with
    | inl pc =>
      have ⟨_,_,_,old,hist,members⟩ := recover seen pc (by omega)
      simp only [book198] at old
      have mem := old.2.2.2
      have live := (members _).mp mem
      have obs := hist _ (old.1.2.2.1 _ mem)
      simp only [claim198] at obs
      have ⟨fd,_,_,focus⟩ := obs live
      have ⟨rd,v⟩ := focus True.intro
      have arg : (t.getX 0).toNat = (t.getX 28#5).toNat := fd
      have yes : verdictOf tr (t.getX 0).toNat = serve := by simp only [arg]; refine v
      refine ⟨?_,?_⟩
      · simp only [arg]; refine firstDue old.1 live rd.2.2.2.2 (.inl v)
      · simp only [yes,firstBytes,↓reduceIte]
        refine (headerAtSend_proof ep n _ _ s tr t start.1.1.1 start.1.2.2 run' pc).1
    | inr pc =>
      have ⟨_,_,_,old,hist,members⟩ := recover seen pc (by omega)
      simp only [book213] at old
      have mem := old.2.2.2
      have live := (members _).mp mem
      have obs := hist _ (old.1.2.2.1 _ mem)
      simp only [claim213] at obs
      have arg : (t.getX 0).toNat = (t.getX 28#5).toNat := (obs live).1
      have scan := locate (scanFound seen) pc (by omega)
      simp only [scan213] at scan
      have yes : verdictOf tr (t.getX 0).toNat = notFound := by simp only [arg]; refine scan.2.2
      refine ⟨?_,?_⟩
      · simp only [arg]; refine firstDue old.1 live scan.2.1 (.inr scan.2.2)
      · simp only [yes]; refine missingBytes seen pc
