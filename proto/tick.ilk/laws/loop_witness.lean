
-- Consistency witness, not a model of how setup executes. Only data read
-- by traceStart needs to be initialized. The arena defaults to zero.
def witnessByte (a : Nat) : BitVec 8 :=
  if 268443648 ≤ a then 0
  else if 268435456 ≤ a then
    if a = 268436633 then 8 else if a = 268436634 then 8 else
    if a = 268436688 then 1 else if a = 268436689 then 32 else 0
  else if 0x4009c8 ≤ a then (notFoundResponse.getD (a - 0x4009c8) 0).toBitVec
  else if 0x400804 ≤ a then (Tick.head.getD (a - 0x400804) 0).toBitVec
  else if 0x40079c ≤ a then
    (Cell.TickLoopAarch64.renderBody.getD (29 + (a - 0x40079c)/4) 0).extractLsb' (8 * ((a - 0x40079c)%4)) 8
  else
    (Cell.TickLoopAarch64.parseBody.getD (69 + (a - 0x400718)/4) 0).extractLsb' (8 * ((a - 0x400718)%4)) 8

def witnessState : State :=
  ⟨fun r => match r.val with
    | 19 => 3
    | 20 => 4
    | 21 => 5
    | 26 => 268443648
    | 27 => 268435456
    | _ => 0,
    269496320,pcAt 137,⟨false,false,false,false⟩,fun _ => 0,0,fun a => witnessByte a.toNat⟩

theorem witnessData (a : Nat) (small : a < 2^64) : witnessState.byteAt a = witnessByte a := by
  simp only [State.byteAt,witnessState,small,↓reduceIte,BitVec.toNat_ofNat,Nat.mod_eq_of_lt small]

theorem witnessVacant (f : Nat) (hf : f < 43064) : slotMode witnessState.mem f = 0 := by
  have zero : ∀ j, j < 4 → witnessState.byteAt (268443648 + 16*f+j) = 0 := by
    refine fun j hj ↦ ?_
    have lo : 268443648 ≤ 268443648 + 16*f+j := by omega
    simp only [witnessData (268443648 + 16*f+j) (by omega),witnessByte,lo,↓reduceIte]
  have word := wordAt_eq witnessState (268443648 + 16*f) (by omega)
  simp only [slotMode,← word,State.wordAt,zero 1 (by omega),zero 2 (by omega),zero 3 (by omega),
    show witnessState.byteAt (268443648 + 16*f) = 0 from zero 0 (by omega)]
  refine rfl

theorem witnessPayload {bs : Bytes} {p n} (len : bs.length = n)
    (data : ∀ i, i < n → witnessState.byteAt (p+i) = (bs.getD i 0).toBitVec) :
    payload witnessState p n = bs := by
  refine List.ext_getElem ?_ ?_
  · simp only [payload,List.length_map,List.length_range,len]
  refine fun i _ hi ↦ ?_
  have lt : i < n := len ▸ hi
  simp only [payload,List.getElem_map,List.getElem_range,data i lt,List.getD,
    List.getElem?_eq_getElem hi,Option.getD_some]
  refine UInt8.ofNat_toNat

theorem witnessStart : traceStart [5,6,7,8,9,10,11,12] 3 4 witnessState := by
  have parser : parseImage witnessState := by
    refine fun i hi ↦ ?_
    have arena : ¬ 268435456 ≤ 0x400718+i := by omega
    have tbl : ¬ 268443648 ≤ 0x400718+i := by omega
    have nf : ¬ 0x4009c8 ≤ 0x400718+i := by omega
    have hd : ¬ 0x400804 ≤ 0x400718+i := by omega
    have tpl : ¬ 0x40079c ≤ 0x400718+i := by omega
    simp only [witnessData (0x400718+i) (by omega),witnessByte,arena,tbl,nf,hd,tpl,↓reduceIte,Nat.add_sub_cancel_left]
  have renderer : renderImage witnessState := by
    have all : (List.range 12).all (fun j =>
        witnessState.wordAt (0x40079c + 4*j) == Cell.TickLoopAarch64.renderBody.getD (29+j) 0) = true := by
      decide +kernel
    refine fun j hj ↦ beq_iff_eq.mp (List.all_eq_true.mp all j (List.mem_range.mpr hj))
  have lit : literals witnessState := ⟨parser,renderer,by decide +kernel,by decide +kernel,by decide +kernel⟩
  have setup : ready witnessState := ⟨rfl,rfl,rfl,rfl,by decide +kernel,lit⟩
  refine ⟨⟨⟨setup,rfl,witnessVacant⟩,rfl,?_⟩,by decide +kernel,rfl,by decide +kernel,?_,?_⟩
  · refine witnessPayload (by decide +kernel) (fun i hi ↦ ?_)
    have a : ¬ 268443648 ≤ 0x400804+i := by omega
    have b : ¬ 268435456 ≤ 0x400804+i := by omega
    have c : ¬ 0x4009c8 ≤ 0x400804+i := by omega
    have d : 0x400804 ≤ 0x400804+i := by omega
    simp only [witnessData (0x400804+i) (by omega),witnessByte,a,b,c,d,↓reduceIte,Nat.add_sub_cancel_left]
  · refine fun f mem ↦ ?_
    have all : ([5,6,7,8,9,10,11,12] ++ [3,4]).all (fun x ↦ decide (x < 43064)) = true := by decide +kernel
    refine of_decide_eq_true (List.all_eq_true.mp all f mem)
  · refine witnessPayload (by decide +kernel) (fun i hi ↦ ?_)
    have a : ¬ 268443648 ≤ 0x4009c8+i := by omega
    have b : ¬ 268435456 ≤ 0x4009c8+i := by omega
    have c : 0x4009c8 ≤ 0x4009c8+i := by omega
    simp only [witnessData (0x4009c8+i) (by omega),witnessByte,a,b,c,↓reduceIte,Nat.add_sub_cancel_left]

theorem openAppend : ∀ fs (h l : Trace), openAfter fs (h ++ l) = openAfter (openAfter fs h) l
  | _, [], _ => rfl
  | _, _ :: h, l => openAppend _ h l

theorem extendBy {ep fs ws o n tr s} (setup : ready o) (run' : prefixRun ep n fs ws o tr s) :
    ∀ k, ∃ more u, prefixRun ep (n+k) fs ws o (tr ++ more) u ∧
      prefixRun ep k (openAfter fs tr) (watchTrace ep ws tr) s more u
  | 0 => by
    refine ⟨[],s,?_,rfl,rfl⟩
    simp only [List.append_nil]; refine run'
  | k+1 => by
    have ⟨more,u,long,tail⟩ := extendBy setup run' k
    have ⟨extra,v,one,full⟩ := (loopProgress_proof ep _ fs ws o _ u setup long).2.2
    refine ⟨more ++ extra,v,?_,extendRun ep k _ _ _ _ _ tail extra v ?_⟩
    · simp only [List.append_assoc] at full
      refine full
    · simp only [watchTrace,List.foldl_append,openAppend] at one
      refine one

-- Start with a positive event batch rather than an endless sequence of
-- interrupted waits. An epoll_event is sixteen bytes, with the fd at +8.
def timerReport (m : Mem) : Mem := write32 m 268435464#64 4#32

theorem witnessReport :
    ∃ t, prefixRun 3 8 ([5,6,7,8,9,10,11,12] ++ [3,4]) [4,5,6,7,8,9,10,11,12]
      witnessState [⟨.epollWait 3 64,.events [4]⟩] t := by
  have ⟨s,_,trap,call,buf,_,next⟩ := firstWait_proof witnessState [5,6,7,8,9,10,11,12] 4
  have wait : request s = .epollWait 3 64 := call
  have p : (s.getX 1).toNat = 268435456 := (congrArg BitVec.toNat buf).trans rfl
  refine ⟨resume s (resultX (.events [4])) (timerReport s.mem),
    (next ⟨.epollWait 3 64,.events [4]⟩ _ ⟨trap,wait.symm,?_,rfl⟩).1⟩
  simp only [kernelReply,wait,p]
  refine ⟨by decide +kernel,by decide +kernel,?_,?_,?_⟩
  · refine fun f mem ↦ ?_
    have e := List.mem_singleton.mp mem
    cases e
    refine List.mem_cons_self
  · refine fun a outside ↦ write32_other _ _ _ _ ?_
    have hi := a.isLt
    simp only [List.length_cons,List.length_nil] at outside
    simp only [BitVec.toNat_sub,BitVec.reduceToNat]
    omega
  · refine fun i f h ↦ ?_
    cases i with
    | zero =>
      have e : 4 = f := Option.some.inj h
      cases e
      refine congrArg BitVec.toNat (read32_write32_same s.mem 268435464#64 4#32)
    | succ i => cases h

theorem loopNonvacuous_proof : loopNonvacuous := by
  have ⟨s,run'⟩ := witnessReport
  refine ⟨witnessState,s,witnessStart,run',fun k ↦ ?_⟩
  have ⟨more,u,full,_⟩ := extendBy witnessStart.1.1.1 run' k
  refine ⟨more,u,full⟩

theorem postSetupLoop_proof : postSetupLoop := by
  refine ⟨loopNonvacuous_proof,fun ls ep tm o n tr s start run' ↦ ?_⟩
  have ⟨k,ok,wire,cap⟩ := exactLoop_proof ls ep tm o n tr s start run'
  have ⟨mapped',frame⟩ := loopFootprint_proof ls ep tm o n tr s start run'
  have setup := start.1.1.1
  have ⟨_,fetch',trap⟩ := prefixSafety_proof ep n _ _ o tr s setup.1 run'
  have ⟨resume',pure',_⟩ := loopProgress_proof ep n _ _ o tr s setup run'
  refine ⟨k,ok,wire,cap,mapped',frame,fetch',fun h ↦ ⟨trap h,(resume' h).2⟩,pure',extendBy setup run'⟩
