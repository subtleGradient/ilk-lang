/-! Proofs of the closed laws of `tick:loop`: the worked traces, by evaluation. They show the loop law accepts a real
exchange and rejects an echo, a skipped chunk, a wrong count, a kept slow client, a misplaced page, a close without a
reason and a foreign system call. The machine-word proofs follow these examples. -/

open IlkLean.Linux Tick

theorem ex_loop_proof : ex_loop := by refine ⟨?_, ?_, ?_⟩ <;> decide +kernel
theorem ex_late_byte_proof : ex_late_byte := by refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> decide +kernel
theorem ex_echo_rejected_proof : ex_echo_rejected := by refine (?_ : _ = _); decide +kernel
theorem ex_wait_owing_rejected_proof : ex_wait_owing_rejected := by refine (?_ : _ = _); decide +kernel
theorem ex_count_rejected_proof : ex_count_rejected := by refine (?_ : _ = _); decide +kernel
theorem ex_slow_dropped_proof : ex_slow_dropped := by refine ⟨?_, ?_⟩ <;> decide +kernel
theorem ex_not_found_proof : ex_not_found := by refine ⟨?_, ?_⟩ <;> decide +kernel
theorem ex_no_reason_rejected_proof : ex_no_reason_rejected := by refine ⟨?_, ?_⟩ <;> decide +kernel
theorem ex_among_proof : ex_among := by refine ⟨?_, ?_⟩ <;> decide +kernel

open IlkLean.A64

theorem loopEnv_allow (a : Access) : loopEnv.allow a = true := rfl

theorem tableFits_proof : tableFits := by
  refine fun f hf ↦ ?_
  omega

theorem directEdges_proof : directEdges := by
  refine ⟨rfl, ?_⟩
  decide +kernel

theorem arenaBases_proof : arenaBases := by
  refine fun _ _ _ _ h ↦ ⟨run_keepsX (r := 26) (by omega) ?_ h, run_keepsX (r := 27) (by omega) ?_ h⟩
  · decide +kernel
  · decide +kernel

-- As for sub_flags32, keep the kernel from reducing a symbolic subtract by a
-- literal as a very long sequence of successors. These branches inspect Z only.
theorem loopFlags (x y : BitVec 64) :
    (addWithCarry x (~~~y) true).2 =
      { n := (x - y).msb, z := decide (x = y), c := decide (y.toNat ≤ x.toNat),
        v := decide ((x - y).toInt ≠ x.toInt + (~~~y).toInt + Int.ofNat true.toNat) } := by
  have e : BitVec.ofNat 64 (x.toNat + (~~~y).toNat + true.toNat) = x - y := addWithCarry_sub x y
  have hz : (addWithCarry x (~~~y) true).2.z = decide (x = y) := bool_eq_decide (sub_z64 x y)
  have hc : (addWithCarry x (~~~y) true).2.c = decide (y.toNat ≤ x.toNat) := bool_eq_decide (sub_c64 x y)
  refine (congr (congr (congr (congrArg Flags.mk (congrArg BitVec.msb e)) hz) hc)
    (congrArg (fun r ↦ decide (r.toInt ≠ x.toInt + (~~~y).toInt + Int.ofNat true.toNat)) e) :
    Flags.mk _ _ _ _ = Flags.mk _ _ _ _)

theorem bridgeSlow (path : chunkPath) : slowDrop := by
  refine fun s fds watched ↦ ?_
  have ⟨t, l, hr, hg, args, hm, paths⟩ := path s
  have ⟨trap, nr, fd, buf, len, flags, z4, z5⟩ := args
  have call : request t = .sendto (s.getX 16).toNat (payload s (s.getX 27 + 1088).toNat 47) := by
    simp only [request, nr, fd, buf, len, flags, z4, z5, payload, State.byteAt, hm]
    refine rfl
  refine ⟨t, l, hr, hg, call, ?_, ?_⟩
  · refine ⟨resume t (resultX (.err 11)) t.mem, trap, call.symm, ?_, rfl⟩
    simp only [kernelReply, call]
    refine ⟨rfl, by omega, by omega, rfl⟩
  · refine fun ev u hsvc hs ↦ ?_
    have ⟨_, _, hk, hu⟩ := hsvc
    have mem : u.mem = t.mem := by
      simp only [kernelReply, call] at hk
      cases er : ev.ret with
      | err e => simp only [er] at hk; refine hk.2.2.2
      | _ => simp only [er] at hk; refine hk.2
    have he : u = resume t (resultX ev.ret) t.mem := hu.trans (congrArg (resume t (resultX ev.ret)) mem)
    have ⟨v, ll, hv, ge, close, mv⟩ := (paths (resultX ev.ret)).1 hs
    simp only [he]
    have ⟨tr, cn, cf⟩ := close
    refine ⟨v, ll, hv, ge, tr, ?_, mv⟩
    have n8 : v.getX 8 = 57 := cn
    have f0 : v.getX 0 = s.getX 16 := cf
    simp only [request, n8, f0]
    refine rfl

-- Forward control certificate. Zero means "no known syscall number": in
-- particular an edge carrying zero cannot enter a trap. Only MOVZ X8 carries
-- a nonzero number. We test *both* successors at conditional branches.
def needsFlags (pc : BitVec 64) : Bool :=
  [195,196,197,198,210,211,212,213,312,313,314,315].any (fun i => pc == pcAt i)

def goodPC (pc nr : BitVec 64) : Bool :=
  match fetch loopEnv pc with
  | none => false
  | some w => if w == 0xd4000001 then syscallNumber nr && (nr != 206 || needsFlags pc) else true

-- Only MOVZ X3 with the right constant can establish this invariant; the
-- other 64-bit MOVZ instructions can propagate it. All other edges forget it.
def flagEdges (p : BitVec 64) : Inst → Bool
  | .b imm => !needsFlags (p + (imm ++ 0#2).signExtend 64)
  | .bCond imm _ => !needsFlags (p + (imm ++ 0#2).signExtend 64) && !needsFlags (p + 4#64)
  | .movz true hw imm rd => !needsFlags (p + 4#64) ||
    (if rd == 3 then (imm.setWidth 64 <<< (16 * hw.toNat)) == 16448 else needsFlags p)
  | _ => !needsFlags (p + 4#64)

def edges (p : BitVec 64) : Inst → Bool
  | .b imm => goodPC (p + (imm ++ 0#2).signExtend 64) 0
  | .bCond imm _ => goodPC (p + (imm ++ 0#2).signExtend 64) 0 && goodPC (p + 4) 0
  | .ret _ => false
  | .movz sf hw imm rd =>
    if sf && rd == 8 then goodPC (p + 4) (imm.setWidth 64 <<< (16 * hw.toNat))
    else goodPC (p + 4) 0
  | .addImm .. | .subsImmW .. | .ubfm .. | .addShift .. | .subsShift ..
  | .orrShift .. | .movnW .. | .ldrW .. | .strW .. | .adr .. | .unsupported .. => goodPC (p + 4) 0
  | _ => false

-- Depth inside a straight-line argument block. The checker below proves
-- these are mandatory predecessors, including when flags are unconstrained.
def trapBlocks : List (Nat × Nat) :=
  [(137,144),(167,171),(191,198),(206,213),(217,219),(229,235),
   (244,252),(267,268),(270,274),(277,280),(308,315),(318,320)]

def depth (p : BitVec 64) : Nat :=
  let i := (p.toNat - 0x4000e8) / 4
  ((281,284) :: (287,288) :: trapBlocks).foldl (fun n b => if b.1 < i ∧ i ≤ b.2 then i - b.1 else n) 0

def straight (p : BitVec 64) : Inst → Bool
  | .b imm => depth (p + (imm ++ 0#2).signExtend 64) == 0
  | .bCond imm _ => depth (p + (imm ++ 0#2).signExtend 64) == 0 && depth (p + 4) == 0
  | _ => depth (p + 4) == 0 || depth (p + 4) == depth p + 1

def trailCheck (p : BitVec 64) (w : BitVec 32) : Bool :=
  straight p (decode w) &&
  (!(w == 0xd4000001 || externalWord w) || depth (p + 4) == 0) &&
  (!(w == 0xd4000001) || trapBlocks.any (fun b => p == pcAt b.2))

def checkAt (i : Nat) : Bool :=
  let p := loopEnv.base + BitVec.ofNat 64 (4 * i)
  match fetch loopEnv p with
  | none => false
  | some w => trailCheck p w && (edges p (decode w) && flagEdges p (decode w)) &&
    (!(w == 0xd4000001 || externalWord w) || (goodPC (p + 4) 0 && !needsFlags (p + 4)))

theorem checkedPC : (List.range loopEnv.code.length).all checkAt = true := by
  decide +kernel

theorem fetchIndex {p : BitVec 64} {w : BitVec 32} (hf : fetch loopEnv p = some w) :
    ∃ i, i ∈ List.range loopEnv.code.length ∧ loopEnv.base + BitVec.ofNat 64 (4 * i) = p := by
  have h := hf
  simp only [fetch] at h
  split at h
  · have hi := List.getElem?_eq_some_iff.mp h
    have off : loopEnv.base + BitVec.ofNat 64 (4 * ((p - loopEnv.base).toNat / 4)) = p := by
      have hb := loopEnv.base.isLt
      have hp := p.isLt
      refine BitVec.eq_of_toNat_eq ?_
      simp only [BitVec.toNat_add, BitVec.toNat_ofNat, BitVec.toNat_sub] at *
      omega
    refine ⟨_, List.mem_range.mpr hi.1, off⟩
  · cases h

theorem checkedFetch {p : BitVec 64} {w : BitVec 32} (hf : fetch loopEnv p = some w) :
    (trailCheck p w = true ∧ edges p (decode w) = true ∧ flagEdges p (decode w) = true) ∧
    (w = 0xd4000001 ∨ externalWord w = true →
      goodPC (p + 4) 0 = true ∧ (!needsFlags (p + 4)) = true) := by
  have ⟨j, hj, off⟩ := fetchIndex hf
  have c := List.all_eq_true.mp checkedPC j hj
  simp only [checkAt, off, hf, Bool.and_eq_true] at c
  refine ⟨c.1, fun e ↦ ?_⟩
  have test : (w == 0xd4000001 || externalWord w) = true := by
    simp only [Bool.or_eq_true, beq_iff_eq, e]
  have d := c.2
  simp only [test, Bool.not_true, Bool.false_or, Bool.and_eq_true] at d
  refine d

theorem atPC {p : BitVec 64} {w : BitVec 32} (hf : fetch loopEnv p = some w) :
    (edges p (decode w) = true ∧ flagEdges p (decode w) = true) ∧
    (w = 0xd4000001 ∨ externalWord w = true →
      goodPC (p + 4) 0 = true ∧ (!needsFlags (p + 4)) = true) :=
  ⟨(checkedFetch hf).1.2, (checkedFetch hf).2⟩

theorem unknownNr {p : BitVec 64} (h : goodPC p 0 = true) (nr : BitVec 64) : goodPC p nr = true := by
  cases e : fetch loopEnv p with
  | none => simp only [goodPC, e] at h; cases h
  | some w =>
    simp only [goodPC, e] at h ⊢
    cases test : w == 0xd4000001 with
    | true => simp only [test, ↓reduceIte] at h; cases h
    | false => simp only [test, Bool.false_eq_true, ↓reduceIte]

theorem pc_setXSP (s : State) (r : BitVec 5) (v : BitVec 64) :
    (s.setXSP r v).pc = s.pc := by
  simp only [setXSP_eq]
  split <;> simp only [pc_set]

theorem execEdges {s t : State} {a : Option Access} {i : Inst}
    (hc : edges s.pc i = true) (he : exec i s = .ok (t, a)) :
    goodPC t.pc (t.getX 8) = true := by
  cases i with
  | b imm => simp only [exec_b] at he; cases he; refine unknownNr hc _
  | bCond imm cond =>
    simp only [edges, Bool.and_eq_true] at hc
    simp only [exec_bCond] at he
    split at he
    · cases he; refine unknownNr hc.1 _
    · cases he; refine unknownNr hc.2 _
  | ret rn => cases hc
  | movz sf hw imm rd =>
    simp only [edges, Bool.and_eq_true, beq_iff_eq] at hc
    simp only [exec_movz] at he
    split at hc
    · have ⟨hs, hd⟩ := ‹sf = true ∧ rd = 8›
      cases hd
      simp only [hs, ↓reduceIte] at he
      cases he
      refine hc
    · split at he <;> cases he <;> simp only [pc_next, pc_setX, setW_eq] <;> refine unknownNr hc _
  | addImm | subsImmW | ubfm | addShift | subsShift | orrShift | movnW | ldrW | strW | adr =>
    simp only [exec, pureStep, loadStep] at he
    (repeat (split at he)) <;> first
      | (cases he; simp only [pc_next, pc_setX, pc_setXSP, setW_eq, pc_setMem]; refine unknownNr hc _)
      | cases he
  | unsupported => cases he
  | _ => cases hc

-- Stronger than induction: every allowed step from *any* source PC lands
-- on a checked successor. The one exception to inspect separately is entry.
theorem controlInv : ∀ n s, reachablePC n s → goodPC s.pc (s.getX 8) = true
  | 0, s, h => by
    have hp : s.pc = pcAt 137 := h
    simp only [hp]
    refine unknownNr (by decide +kernel) _
  | n + 1, t, h => by
    have ⟨s, _, move⟩ := h
    cases move with
    | inl cpu =>
      have ⟨_, stepOk⟩ := cpu
      have ⟨w, f, e⟩ := step_ok stepOk
      refine execEdges (atPC f).1.1 e
    | inr ext =>
      have ⟨kind, pc⟩ := ext
      simp only [pc]
      cases kind with
      | inl trap => refine unknownNr ((atPC trap).2 (.inl rfl)).1 _
      | inr other =>
        have ⟨_, f, e⟩ := other
        refine unknownNr ((atPC f).2 (.inr e)).1 _

theorem noExit_proof : noExit := by
  refine fun n s hs ↦ ?_
  have h := controlInv n s hs
  simp only [goodPC] at h
  refine ⟨?_, fun ht ↦ ?_⟩
  · cases he : fetch loopEnv s.pc with
    | none => simp only [he] at h; cases h
    | some w => refine rfl
  · simp only [atTrap] at ht
    simp only [ht] at h
    simp only [beq_iff_eq, eq_self, ↓reduceIte, Bool.and_eq_true] at h
    refine h.1

def HasFlags (s : State) : Prop := needsFlags s.pc = true → s.getX 3 = 16448

theorem forgetFlags {p : BitVec 64} (h : (!needsFlags p) = true) {s : State} (e : s.pc = p) :
    HasFlags s := by
  refine fun bad ↦ ?_
  simp only [e] at bad
  simp only [bad] at h
  cases h

theorem execFlags {s t : State} {a : Option Access} {i : Inst} (before : HasFlags s)
    (valid : edges s.pc i = true) (hc : flagEdges s.pc i = true) (he : exec i s = .ok (t, a)) : HasFlags t := by
  cases i with
  | b imm => simp only [exec_b] at he; cases he; refine forgetFlags hc rfl
  | bCond imm cond =>
    simp only [flagEdges, Bool.and_eq_true] at hc
    simp only [exec_bCond] at he
    split at he
    · cases he; refine forgetFlags hc.1 rfl
    · cases he; refine forgetFlags hc.2 rfl
  | movz sf hw imm rd =>
    cases sf with
    | false =>
      simp only [exec_movz, Bool.false_eq_true, ↓reduceIte] at he
      cases he
      refine forgetFlags hc (by simp only [pc_next, pc_setX, setW_eq])
    | true =>
      simp only [exec_movz, ↓reduceIte] at he
      cases he
      refine fun need ↦ ?_
      simp only [pc_next, pc_setX] at need
      simp only [flagEdges, need, Bool.not_true, Bool.false_or, beq_iff_eq] at hc
      split at hc
      · have hd : rd = 3 := ‹rd = 3›
        cases hd
        refine eq_of_beq hc
      · have hd : rd ≠ 3 := ‹¬ rd = 3›
        have ne : (3 : BitVec 5) ≠ rd := Ne.symm hd
        simp only [getX_next, getX_setX, ne, ↓reduceIte]
        refine before hc
  | addImm | subsImmW | ubfm | addShift | subsShift | orrShift | movnW | ldrW | strW | adr =>
    have move : t.pc = s.pc + 4#64 := by
      simp only [exec, pureStep, loadStep, storeStep] at he
      (repeat (split at he)) <;> first
        | (cases he; simp only [pc_next, pc_setX, pc_setXSP, setW_eq, pc_setV, pc_setMem])
        | (cases he; refine rfl)
        | cases he
    refine forgetFlags hc move
  | unsupported => cases he
  | _ => cases valid

theorem flagsInv : ∀ n s, reachablePC n s → HasFlags s
  | 0, s, h => forgetFlags (p := pcAt 137) (by decide +kernel) h
  | n + 1, t, h => by
    have ⟨s, hs, move⟩ := h
    cases move with
    | inl cpu =>
      have ⟨_, stepOk⟩ := cpu
      have ⟨_, f, e⟩ := step_ok stepOk
      refine execFlags (flagsInv n s hs) (atPC f).1.1 (atPC f).1.2 e
    | inr ext =>
      have ⟨kind, pc⟩ := ext
      cases kind with
      | inl trap => refine forgetFlags ((atPC trap).2 (.inl rfl)).2 pc
      | inr other =>
        have ⟨_, f, e⟩ := other
        refine forgetFlags ((atPC f).2 (.inr e)).2 pc

theorem nonblockingSend_proof : nonblockingSend := by
  refine fun n s hs ht nr ↦ flagsInv n s hs ?_
  have h := controlInv n s hs
  simp only [atTrap] at ht
  simp only [goodPC, ht, nr, beq_iff_eq, eq_self, ↓reduceIte, Bool.and_eq_true, bne_self_eq_false, Bool.false_or] at h
  refine h.2

theorem trapReturn_proof : trapReturn := by
  refine fun fds watched s ev t hs ↦ ?_
  have ⟨trap, call, hk, ret⟩ := hs
  refine ⟨.inr ⟨.inl trap, ?_⟩, ?_, ?_, ?_⟩
  · refine (congrArg State.pc ret).trans rfl
  · cases ev with
    | mk c r =>
      have e : c = request s := call
      cases e
      refine hk.1
  · refine (congrArg (fun u : State => u.getX 26) ret).trans rfl
  · refine (congrArg (fun u : State => u.getX 27) ret).trans rfl

def executable : Inst → Bool
  | .ldrW _ _ rn _ | .strW _ _ rn _ => rn != 31
  | .ubfm r m _ _ => (decodeBitMasks true m r false).isSome
  | .addImm .. | .subsImmW .. | .addShift .. | .subsShift .. | .orrShift ..
  | .movnW .. | .movz .. | .adr .. | .b .. | .bCond .. => true
  | _ => false

theorem executable_ok (s : State) (i : Inst) (ok : executable i = true) :
    ∃ t a, exec i s = .ok (t, a) := by
  cases i with
  | ldrW rm sc rn rt | strW rm sc rn rt =>
    have h : rn ≠ 31#5 := by simp only [executable, bne_iff_ne] at ok; refine ok
    simp only [exec_ldrW, exec_strW, spMisaligned_eq, h, decide_false, Bool.false_and, Bool.false_eq_true, ↓reduceIte]
    refine ⟨_, _, rfl⟩
  | ubfm r m rn rd =>
    cases e : decodeBitMasks true m r false with
    | none => simp only [executable, e] at ok; cases ok
    | some p => cases p; simp only [exec_ubfm, e]; refine ⟨_, _, rfl⟩
  | bCond imm cond => simp only [exec_bCond]; refine ⟨_, _, rfl⟩
  | movz sf hw imm rd => cases sf <;> refine ⟨_, _, rfl⟩
  | addImm | subsImmW | addShift | subsShift | orrShift | movnW | adr | b => refine ⟨_, _, rfl⟩
  | _ => cases ok

theorem controlProgress_proof : controlProgress := by
  refine fun n s hs ↦ ?_
  have h := (noExit_proof n s hs).1
  cases he : fetch loopEnv s.pc with
  | none => simp only [he] at h; cases h
  | some w =>
    have all : loopEnv.code.all (fun v ↦ executable (decode v) || (v == 0xd4000001 || externalWord v)) = true := by
      decide +kernel
    have ok := List.all_eq_true.mp all w (fetch_mem he)
    simp only [Bool.or_eq_true, beq_iff_eq] at ok
    cases ok with
    | inl cpu =>
      have ⟨t, a, stepOk⟩ := executable_ok s (decode w) cpu
      refine .inl ⟨t, a, ?_⟩
      simp only [IlkLean.A64.step, he, stepOk]
      cases a <;> refine rfl
    | inr ext =>
      cases ext with
      | inl trap => cases trap; refine .inr (.inl he)
      | inr other => refine .inr (.inr ⟨w, rfl, other⟩)

theorem bodyPC {s t : State} {d : BitVec 64} {body : List (BitVec 32)}
    (h : bodyRun s t d body) : t.pc = s.pc + 4 := by
  have ⟨_, _, _, _, ret, _⟩ := h
  refine ret

theorem internalControl {s t : State} (h : internalStep s t) : controlStep s t := by
  cases h with
  | inl cpu => refine .inl cpu
  | inr other =>
    have ⟨w, f, b⟩ := other
    simp only [boundary] at b
    split at b
    · refine .inr ⟨.inr ⟨_, f, rfl⟩, bodyPC b⟩
    · refine .inr ⟨.inr ⟨_, f, rfl⟩, bodyPC b⟩
    · refine .inr ⟨.inr ⟨_, f, rfl⟩, bodyPC b⟩
    · refine .inr ⟨.inr ⟨_, f, rfl⟩, (congrArg State.pc b).trans rfl⟩
    · cases b

theorem projectPrefix (ep : Nat) : ∀ n fs ws s tr t i, reachablePC i s →
    prefixRun ep n fs ws s tr t → kernelOk fs tr = true ∧ reachablePC (i + n) t
  | 0, _, _, _, _, _, _, hi, h => by
    have ⟨e, eq⟩ := h
    cases e
    cases eq
    refine ⟨rfl, hi⟩
  | n + 1, fs, ws, s, tr, t, i, hi, h => by
    have ⟨u, move⟩ := h
    have idx : i + (n + 1) = i + 1 + n := by omega
    simp only [idx]
    cases move with
    | inl cpu =>
      refine projectPrefix ep n fs ws u tr t (i + 1) ⟨s, hi, internalControl cpu.1⟩ cpu.2
    | inr os =>
      have ⟨ev, rest, eq, hs, tail⟩ := os
      cases eq
      have ⟨move, ok, _⟩ := trapReturn_proof fs ws s ev u hs
      have ⟨kr, reach⟩ := projectPrefix ep n _ _ u rest t (i + 1) ⟨s, hi, move⟩ tail
      refine ⟨?_, reach⟩
      simp only [kernelOk, ok, kr, Bool.true_and]

theorem prefixSafety_proof : prefixSafety := by
  refine fun ep n fs ws s tr t start h ↦ ?_
  have ⟨ok, reach⟩ := projectPrefix ep n fs ws s tr t 0 start h
  have ⟨fetchOk, trap⟩ := noExit_proof _ _ reach
  refine ⟨ok, fetchOk, fun ht ↦ ⟨trap ht, nonblockingSend_proof _ _ reach ht⟩⟩

theorem loadedClock_proof : loadedClock := by
  refine fun fs ws s sec m call h ↦ ?_
  simp only [kernelReply, call] at h
  have ⟨bound, _, time⟩ := h.2
  refine ⟨?_, bound⟩
  have addr : BitVec.ofNat 64 ((s.getX 1).toNat + 4) = s.getX 1 + 4 := by
    simp only [BitVec.ofNat_add, BitVec.ofNat_toNat, BitVec.setWidth_eq]
    refine rfl
  simp only [addr, BitVec.ofNat_toNat, BitVec.setWidth_eq] at time
  have eq := Nat.shiftLeft_add_eq_or_of_lt (read32 m (s.getX 1)).isLt (read32 m (s.getX 1 + 4)).toNat
  simp only [seconds, BitVec.toNat_append, ← eq]
  simp only [Nat.shiftLeft_eq]
  omega

theorem loopLS (x y : BitVec 64) :
    (conditionHolds 9#4 (addWithCarry x (~~~y) true).2 = true) = (x.toNat ≤ y.toNat) := by
  have ls : ∀ f : Flags, (conditionHolds 9#4 f = true) = (f.c = true → f.z = true) := by
    refine fun ⟨n,z,c,v⟩ ↦ ?_
    cases c <;> cases z <;> cases n <;> cases v <;> refine propext ?_ <;> decide +kernel
  simp only [ls, sub_c64, sub_z64]
  refine propext ⟨fun h ↦ ?_, fun h h' ↦ BitVec.eq_of_toNat_eq (by omega)⟩
  refine (Decidable.em (y.toNat ≤ x.toNat)).elim (fun e ↦ ?_) (fun _ ↦ ?_)
  · have eq := h e
    cases eq
    omega
  · omega

theorem prependRun (ep : Nat) (fs ws : List Nat) : ∀ n s t log,
    run loopEnv n s = .ok (t, log) → ∀ k tr u, prefixRun ep k fs ws t tr u →
    prefixRun ep (k + n) fs ws s tr u
  | 0, _, _, _, h, _, _, _, tail => by cases h; refine tail
  | n + 1, _, _, _, h, k, tr, u, tail => by
    have ⟨v, a, l, one, rest, _⟩ := run_succ_ok.mp h
    refine ⟨v, .inl ⟨.inl ⟨a, one⟩, prependRun ep fs ws n _ _ l rest k tr u tail⟩⟩

theorem noInitialClients : ∀ l : List Nat, List.filter (fun _ ↦ false) l = []
  | [] => rfl
  | _ :: l => noInitialClients l

theorem entryWait (path : waitArgs) : firstWait := by
  refine fun s lsts tmr ↦ ?_
  have ⟨t, log, hr, _, trap, nr, ep, buf, size, timeout, mask, sig, _⟩ := path s
  have call : request t = .epollWait (s.getX 19).toNat 64 := by
    simp only [request, nr]
    have valid : (t.getX 3).toNat = 4294967295 ∧ t.getX 4 = 0 ∧ t.getX 5 = 8 :=
      ⟨(congrArg BitVec.toNat timeout).trans rfl, mask, sig⟩
    refine (if_pos valid).trans ?_
    refine congr (congrArg Call.epollWait (congrArg BitVec.toNat ep)) (congrArg BitVec.toNat size)
  refine ⟨t, prependRun _ _ _ 7 _ _ log hr 0 [] t ⟨rfl, rfl⟩, trap, call, buf, ?_, ?_⟩
  · refine ⟨resume t (resultX (.err 4)) t.mem, trap, call.symm, ?_, rfl⟩
    simp only [kernelReply, call]
    refine ⟨rfl, by omega, by omega, rfl⟩
  · refine fun ev u hs ↦ ⟨prependRun _ _ _ 7 _ _ log hr 1 [ev] u ?_, ?_⟩
    · refine ⟨u, .inr ⟨ev, [], rfl, hs, rfl, rfl⟩⟩
    · have ec := hs.2.1.trans call
      have empty : clients lsts (s.getX 19).toNat tmr [] = [] := noInitialClients _
      have idle : busy 43000 lsts (s.getX 19).toNat tmr [] = false := by
        simp only [busy, empty]
        refine rfl
      have room : decide (sinceWait [] < wakeMax lsts.length) = true := by
        have pos : 0 < wakeMax lsts.length :=
          Nat.lt_of_lt_of_le (by decide +kernel : 0 < 2 * N) (Nat.le_add_left _ _)
        refine decide_eq_true pos
      cases ev with
      | mk c r =>
        have eq : c = .epollWait (s.getX 19).toNat 64 := ec
        cases eq
        refine (?_ : (decide (sinceWait [] < wakeMax lsts.length) &&
          (((s.getX 19).toNat == (s.getX 19).toNat) && (64 == E) &&
          !busy 43000 lsts (s.getX 19).toNat tmr [] && true) && true) = true)
        -- Use Nat's direct BEq proof; the generic reflexivity instance via
        -- Nat.instLawfulEqOrd brings in Classical.choice on Lean 4.34.
        have same : ((s.getX 19).toNat == (s.getX 19).toNat) = true :=
          decide_eq_true (Eq.refl (s.getX 19).toNat)
        simp only [room, idle, same]
        refine rfl

theorem completeCall {s : State} {site target : Nat} {body : List (BitVec 32)}
    {Q : State → List Access → Prop} {k : Nat} {t : State} {log : List Access}
    (ret : Returns ⟨pcAt target, body, allowAll⟩ (callEntry s site target) k t log)
    (move : internalStep (s.setPC (pcAt site)) t)
    (abi : returnsAapcs64 (callEntry s site target).xn t.xn (callEntry s site target).dn t.dn
      s.sp.toNat t.sp.toNat t.pc.toNat)
    (post : Q t log) (ok : mapped log) : completes s site target body Q := by
  refine ⟨⟨k, t, log, ret, move⟩, fun j u l h ↦ ?_⟩
  have ⟨_, et, el⟩ := returns_unique ret h
  cases et
  cases el
  refine ⟨ok, ret.2.2.1, BitVec.eq_of_toNat_eq abi.2.1, fun r lo hi ↦ ?_, post⟩
  have eq := abi.2.2.1 r (by omega) (by omega)
  have ne : BitVec.ofNat 5 r ≠ 30#5 := by
    refine fun bad ↦ ?_
    have e := congrArg BitVec.toNat bad
    simp only [BitVec.toNat_ofNat, BitVec.reduceToNat] at e
    omega
  simp only [callEntry, State.xn, getX_set, ne, ↓reduceIte] at eq ⊢
  refine eq

theorem countProgress_proof : countProgress := by
  refine fun s sp table out n ↦ ?_
  have law : tick.slots.law_aarch64 := tick.slots.Proof.law_aarch64_proof
  have pre : tick.slots.pre (s.xn 0).toNat (s.xn 1).toNat (s.xn 2).toNat := by
    refine ⟨by omega, by omega, by omega⟩
  have ht : (s.xn 0).toNat + 16 * (s.xn 2).toNat ≤ 269496320 := by omega
  have ho : (s.xn 1).toNat + 4 ≤ 269496320 := by omega
  have ⟨k, t, log, ret, frame, result, abi, _⟩ :=
    law (pcAt 441) (callEntry s 284 441) 269496320 pre rfl
      (by refine (by decide +kernel : 4 * 14 ≤ (pcAt 285 - pcAt 441).toNat))
      ⟨Nat.zero_le _, sp⟩ (.inl ht) (.inl ho)
      (Nat.le_trans ht (by decide +kernel)) (Nat.le_trans ho (by decide +kernel))
  have fp : tick.slots.footprint (s.xn 0).toNat (s.xn 1).toNat (s.xn 2).toNat
      (loaded log) (stored log) s.byteAt t.byteAt := frame
  have fx : tick.slots.functional (s.xn 0).toNat (s.xn 1).toNat (s.xn 2).toNat s.wordAt t.wordAt := result
  simp only [table, out] at fp fx
  have fetchBL : fetch loopEnv (pcAt 284) = some 0x9400009d := by decide +kernel
  refine completeCall ret (.inr ⟨0x9400009d, fetchBL, ⟨k, log, ret⟩⟩) abi ⟨fp, fx⟩
    ⟨fun a h ↦ .inl ?_, fun a h ↦ ?_⟩
  · have ⟨_, _⟩ := fp.1 a h
    refine ⟨by omega, by omega⟩
  · have ⟨_, _⟩ := fp.2.1 a h
    refine ⟨by omega, by omega⟩

theorem renderProgress_proof : renderProgress := by
  refine fun s sp image out ↦ ?_
  have law : tick.render.law_aarch64 := tick.render.Proof.law_aarch64_proof
  have pre : tick.render.pre (s.xn 0).toNat 0x40079c := by
    refine ⟨by omega, by omega, .inr (by omega)⟩
  have ho : (s.xn 0).toNat + 48 ≤ 269496320 := by omega
  have ⟨k, t, log, ret, frame, result, abi, _⟩ :=
    law (pcAt 400) (callEntry s 289 400) 269496320 pre image rfl
      (by refine (by decide +kernel : 4 * 41 ≤ (pcAt 290 - pcAt 400).toNat))
      ⟨Nat.zero_le _, sp⟩ (.inl ho) (.inl (by decide +kernel))
      (Nat.le_trans ho (by decide +kernel)) (by simp only [untagged]; decide +kernel)
  have fp : tick.render.footprint (s.xn 0).toNat 0x40079c
      (loaded log) (stored log) s.byteAt t.byteAt := frame
  have fx : tick.render.functional (s.xn 0).toNat (s.xn 1).toNat (s.xn 2).toNat t.byteAt := result
  simp only [out] at fp fx
  have fetchBL : fetch loopEnv (pcAt 289) = some 0x9400006f := by decide +kernel
  refine completeCall ret (.inr ⟨0x9400006f, fetchBL, ⟨k, log, ret⟩⟩) abi ⟨fp, fx⟩
    ⟨fun a h ↦ .inr ?_, fun a h ↦ ?_⟩
  · have ⟨_, _⟩ := fp.1 a h
    refine ⟨by omega, by omega⟩
  · have ⟨_, _⟩ := fp.2.1 a h
    refine ⟨by omega, by omega⟩

theorem parseProgress_proof : parseProgress := by
  refine fun s fd sp image hf st v buf len ↦ ?_
  have law : tick.parse.law_aarch64 := tick.parse.Proof.law_aarch64_proof
  have pre : tick.parse.pre (s.xn 0).toNat (s.xn 1).toNat (s.xn 2).toNat (s.xn 3).toNat 0x400718 := by
    refine ⟨by omega, by omega, by omega, by omega, .inl (by omega)⟩
  have hs : (s.xn 0).toNat + 4 ≤ 269496320 := by omega
  have hv : (s.xn 1).toNat + 4 ≤ 269496320 := by omega
  have hb : (s.xn 2).toNat + (s.xn 3).toNat ≤ 269496320 := by omega
  have ⟨k, t, log, ret, frame, result, abi, _⟩ :=
    law (pcAt 327) (callEntry s 183 327) 269496320 pre image rfl
      (by refine (by decide +kernel : 4 * 73 ≤ (pcAt 184 - pcAt 327).toNat))
      ⟨Nat.zero_le _, sp⟩ (.inl hs) (.inl hv) (.inl hb) (.inl (by decide +kernel))
      (Nat.le_trans hs (by decide +kernel)) (Nat.le_trans hv (by decide +kernel))
      (Nat.le_trans hb (by decide +kernel)) (by simp only [untagged]; decide +kernel)
  have fp : tick.parse.footprint (s.xn 0).toNat (s.xn 1).toNat (s.xn 2).toNat (s.xn 3).toNat
      0x400718 (loaded log) (stored log) s.byteAt t.byteAt := frame
  have fetchBL : fetch loopEnv (pcAt 183) = some 0x94000090 := by decide +kernel
  refine completeCall ret (.inr ⟨0x94000090, fetchBL, ⟨k, log, ret⟩⟩) abi ⟨fp, result⟩
    ⟨fun a h ↦ ?_, fun a h ↦ ?_⟩
  · refine (fp.1 a h).elim (fun ha ↦ .inl ?_) (fun rest ↦ ?_)
    · refine ⟨by omega, by omega⟩
    · refine rest.elim (fun ha ↦ .inl ?_) (fun ha ↦ .inr ?_) <;> refine ⟨by omega, by omega⟩
  · refine (fp.2.1 a h).elim (fun ha ↦ ?_) (fun ha ↦ ?_) <;> refine ⟨by omega, by omega⟩

theorem bodyBases {s t : State} {d : BitVec 64} {body : List (BitVec 32)}
    (h : bodyRun s t d body)
    (keep : keepsX (body.map decode) 26 = true ∧ keepsX (body.map decode) 27 = true) :
    t.getX 26 = s.getX 26 ∧ t.getX 27 = s.getX 27 := by
  have ⟨_, _, _, hr, _⟩ := h
  have h26 := run_keepsX (env := ⟨s.pc + d, body, allowAll⟩) (r := 26) (by omega) keep.1 hr
  have h27 := run_keepsX (env := ⟨s.pc + d, body, allowAll⟩) (r := 27) (by omega) keep.2 hr
  refine ⟨h26, h27⟩

theorem internalBases {s t : State} (h : internalStep s t) :
    t.getX 26 = s.getX 26 ∧ t.getX 27 = s.getX 27 := by
  cases h with
  | inl cpu =>
    have ⟨a, ok⟩ := cpu
    refine arenaBases_proof 1 s t (logOf a []) (run_succ_ok.mpr ⟨t, a, [], ok, rfl, rfl⟩)
  | inr other =>
    have ⟨w, _, b⟩ := other
    simp only [boundary] at b
    split at b
    · refine bodyBases b (by decide +kernel)
    · refine bodyBases b (by decide +kernel)
    · refine bodyBases b (by decide +kernel)
    · cases b; refine ⟨rfl, rfl⟩
    · cases b

theorem keepBases (ep : Nat) : ∀ n fs ws s tr t, prefixRun ep n fs ws s tr t →
    t.getX 26 = s.getX 26 ∧ t.getX 27 = s.getX 27
  | 0, _, _, _, _, _, h => by
    have ⟨_, e⟩ := h
    cases e
    refine ⟨rfl, rfl⟩
  | n + 1, fs, ws, s, tr, t, h => by
    have ⟨u, move⟩ := h
    cases move with
    | inl cpu =>
      have ⟨a, b⟩ := internalBases cpu.1
      have ⟨c, d⟩ := keepBases ep n fs ws u tr t cpu.2
      refine ⟨c.trans a, d.trans b⟩
    | inr os =>
      have ⟨ev, rest, _, hs, tail⟩ := os
      have ⟨_, _, a, b⟩ := trapReturn_proof fs ws s ev u hs
      have ⟨c, d⟩ := keepBases ep n _ _ u rest t tail
      refine ⟨c.trans a, d.trans b⟩

theorem prefixBases_proof : prefixBases := keepBases

theorem secondsAccess_proof : secondsAccess := by
  refine fun ep n fs ws s tr t base h pc ↦ ?_
  have b := (keepBases ep n fs ws s tr t h).2.trans base
  refine ⟨fun i hi ↦ ?_, (t.setX 1 (seconds t.mem (t.getX 27 + 1040))).next,
    .inr ⟨0xf9420b61, ?_, rfl⟩, ?_, rfl, ?_⟩
  · simp only [b, writable]
    refine ⟨Nat.le_trans (by decide +kernel) (Nat.le_add_right _ _), ?_⟩
    refine Nat.lt_of_lt_of_le (Nat.add_lt_add_left hi _) (by decide +kernel)
  · simp only [pc]; decide +kernel
  · simp only [pc_next, pc_setX, pc]; refine rfl
  · simp only [b]; refine rfl

def Trail (s : State) : Prop :=
  ∃ x l, run loopEnv (depth s.pc) x = .ok (s, l) ∧
    x.pc + BitVec.ofNat 64 (depth s.pc * 4) = s.pc

theorem resetTrail {s : State} (h : depth s.pc = 0) : Trail s := by
  simp only [Trail, h]
  refine ⟨s, [], rfl, BitVec.add_zero _⟩

theorem advanceTrail {s t : State} {a : Option Access} (before : Trail s)
    (cpu : IlkLean.A64.step loopEnv s = .ok (t, a)) (pc : t.pc = s.pc + 4)
    (d : depth (s.pc + 4) = 0 ∨ depth (s.pc + 4) = depth s.pc + 1) : Trail t := by
  cases d with
  | inl zero => refine resetTrail ((congrArg depth pc).trans zero)
  | inr inc =>
    have ⟨x, l, hr, hx⟩ := before
    have one : run loopEnv 1 s = .ok (t, logOf a []) := run_succ_ok.mpr ⟨t, a, [], cpu, rfl, rfl⟩
    simp only [Trail, pc, inc]
    refine ⟨x, _, run_add_of _ _ _ _ _ _ _ hr one, ?_⟩
    simp only [Nat.add_mul, Nat.one_mul, BitVec.ofNat_add, ← BitVec.add_assoc, hx]
    refine rfl

theorem cpuTrail {s t : State} {a : Option Access} {i : Inst} (before : Trail s)
    (cpu : IlkLean.A64.step loopEnv s = .ok (t, a))
    (valid : edges s.pc i = true) (hc : straight s.pc i = true) (he : exec i s = .ok (t, a)) : Trail t := by
  simp only [straight, Bool.and_eq_true, Bool.or_eq_true, Nat.beq_eq_true_eq] at hc
  cases i with
  | b imm => simp only [exec_b] at he; cases he; refine resetTrail (of_decide_eq_true hc)
  | bCond imm cond =>
    simp only [Bool.and_eq_true, Nat.beq_eq_true_eq] at hc
    simp only [exec_bCond] at he
    split at he
    · cases he; refine resetTrail hc.1
    · cases he; refine resetTrail hc.2
  | addImm | subsImmW | ubfm | addShift | subsShift | orrShift | movnW | ldrW | strW | adr | movz =>
    refine advanceTrail before cpu ?_ ?_
    · simp only [exec, pureStep, loadStep, storeStep] at he
      (repeat (split at he)) <;> cases he <;>
        simp only [pc_next, pc_setX, pc_setXSP, setW_eq] <;> refine rfl
    · simp only [Bool.or_eq_true, Nat.beq_eq_true_eq] at hc
      refine hc
  | unsupported => cases he
  | _ => cases valid

theorem externalTrail {s t : State} {w : BitVec 32} (f : fetch loopEnv s.pc = some w)
    (ext : w = 0xd4000001 ∨ externalWord w = true) (pc : t.pc = s.pc + 4) : Trail t := by
  have h := (checkedFetch f).1.1
  have e : (w == 0xd4000001 || externalWord w) = true := by simp only [Bool.or_eq_true, beq_iff_eq, ext]
  simp only [trailCheck, e, Bool.not_true, Bool.false_or, Bool.and_eq_true] at h
  refine resetTrail ((congrArg depth pc).trans (of_decide_eq_true h.1.2))

theorem trailInv : ∀ n s, reachablePC n s → Trail s
  | 0, s, h => by
    have pc : s.pc = pcAt 137 := h
    refine resetTrail ((congrArg depth pc).trans (by decide +kernel))
  | n + 1, t, h => by
    have ⟨s, hs, move⟩ := h
    cases move with
    | inl cpu =>
      have ⟨_, ok⟩ := cpu
      have ⟨_, f, e⟩ := step_ok ok
      have ck := (checkedFetch f).1.1
      simp only [trailCheck, Bool.and_eq_true] at ck
      refine cpuTrail (trailInv n s hs) ok (atPC f).1.1 ck.1.1 e
    | inr ext =>
      have ⟨kind, pc⟩ := ext
      cases kind with
      | inl trap => refine externalTrail trap (.inl rfl) pc
      | inr other =>
        have ⟨_, f, e⟩ := other
        refine externalTrail f (.inr e) pc

theorem blockAt {t : State} (trail : Trail t) {start stop n : Nat}
    (pc : t.pc = pcAt stop) (hd : depth (pcAt stop) = n)
    (addr : pcAt start + BitVec.ofNat 64 (n * 4) = pcAt stop)
    {G : State → Event → Prop} {Q : State → State → Prop}
    (block : ∀ x, Runs loopEnv (G x) n (x.setPC (pcAt start)) (Q x)) :
    ∃ x, x.getX 27#5 = t.getX 27 ∧ x.getX 26#5 = t.getX 26 ∧ Q x t := by
  have ⟨x, l, hr, hx⟩ := trail
  simp only [pc, hd] at hx hr
  have eq : x.pc = pcAt start := by
    have he := hx.trans addr.symm
    refine BitVec.eq_of_toNat_eq ?_
    have a := x.pc.isLt
    have b := (pcAt start).isLt
    have c := (BitVec.ofNat 64 (n * 4)).isLt
    have d := congrArg BitVec.toNat he
    simp only [BitVec.toNat_add] at d
    omega
  have same : x.setPC (pcAt start) = x := by simp only [← eq]; refine rfl
  have ⟨y, _, hy, _, post⟩ := block x
  simp only [same, hr] at hy
  cases hy
  have bases := arenaBases_proof _ _ _ _ hr
  refine ⟨x, bases.2.symm, bases.1.symm, post⟩

-- Only the accept path changes x25. Check every other edge for preservation
-- of x25 and of the temporary fact live at its destination.
def phase (p : BitVec 64) : Nat :=
  if (pcAt 239).toNat ≤ p.toNat ∧ p.toNat ≤ (pcAt 241).toNat then 17 else
  if p = pcAt 242 then 1 else if p = pcAt 243 then 2 else if p = pcAt 244 then 3 else
  if (pcAt 245).toNat ≤ p.toNat ∧ p.toNat ≤ (pcAt 262).toNat then 14 else
  if (pcAt 263).toNat ≤ p.toNat ∧ p.toNat ≤ (pcAt 265).toNat then 9 else 0

def live (s : State) : Nat → Prop
  | 17 => s.getX 17#5 = 43000#64
  | 1 => s.getX 9#5 = 43064#64
  | 2 => (conditionHolds 2#4 s.nzcv = true) = (43064 ≤ (s.getX 0#5).toNat)
  | 3 => (s.getX 0#5).toNat < 43064
  | 14 => (s.getX 14#5).toNat < 43064
  | 9 => (s.getX 9#5).toNat ≤ 43064
  | _ => True

def Water (s : State) : Prop := (s.getX 25#5).toNat ≤ 43064 ∧ live s (phase s.pc)

def carry (p q : BitVec 64) (i : Inst) : Bool :=
  phase q == 0 || (phase q == phase p &&
    (phase q == 17 || phase q == 14 || phase q == 9) && keepsX [i] (phase q))

def carryJump (p : BitVec 64) (i : Inst) : Bool :=
  match i with
  | .b imm => carry p (p + (imm ++ 0#2).signExtend 64) i
  | .bCond imm _ => carry p (p + (imm ++ 0#2).signExtend 64) i
  | _ => true

def waterCheck (p : BitVec 64) (w : BitVec 32) : Bool :=
  let i := decode w
  let q := p + 4
  ([238,241,242,243,244,262,265].any (fun j => p == pcAt j) ||
    (keepsX [i] 25 && carry p q i && carryJump p i)) &&
  (!(w == 0xd4000001) || phase q == 0 || (phase p == 14 && phase q == 14)) &&
  (!externalWord w || phase q == 0)

theorem waterFetch {p : BitVec 64} {w : BitVec 32} (hf : fetch loopEnv p = some w) :
    waterCheck p w = true := by
  have all : (List.range loopEnv.code.length).all (fun i =>
      let a := loopEnv.base + BitVec.ofNat 64 (4 * i)
      waterCheck a ((fetch loopEnv a).getD 0)) = true := by decide +kernel
  have ⟨j, hj, off⟩ := fetchIndex hf
  have c := List.all_eq_true.mp all j hj
  simp only [off, hf, Option.getD_some] at c
  refine c

theorem holdX {s t : State} {i : Inst} {a : Option Access} (he : exec i s = .ok (t,a))
    {r : Nat} (lt : r < 31) (k : keepsX [i] r = true) : t.x ⟨r,lt⟩ = s.x ⟨r,lt⟩ := by
  simp only [keepsX, List.all_eq_true, bne_iff_ne, ne_eq] at k
  refine exec_x he _ (k i (List.mem_cons_self ..))

theorem waterCarry {s t : State} {i : Inst} {a : Option Access} (before : Water s)
    (he : exec i s = .ok (t,a)) (k : keepsX [i] 25 = true)
    (c : carry s.pc t.pc i = true) : Water t := by
  have same : t.getX 25#5 = s.getX 25#5 := holdX he (by decide +kernel : 25 < 31) k
  refine ⟨(congrArg BitVec.toNat same).symm ▸ before.1, ?_⟩
  simp only [carry, Bool.or_eq_true, Bool.and_eq_true, Nat.beq_eq_true_eq] at c
  cases c with
  | inl z => simp only [z]; refine True.intro
  | inr h =>
    have ⟨⟨eq, kind⟩, keep⟩ := h
    have b := before.2
    simp only [← eq] at b
    refine kind.elim (fun alt ↦ alt.elim (fun e ↦ ?_) (fun e ↦ ?_)) (fun e ↦ ?_)
    · simp only [e] at b keep ⊢
      have x : t.getX 17#5 = s.getX 17#5 := holdX he (by decide +kernel : 17 < 31) keep
      refine x.trans b
    · simp only [e] at b keep ⊢
      have x : t.getX 14#5 = s.getX 14#5 := holdX he (by decide +kernel : 14 < 31) keep
      simp only [live, x]; refine b
    · simp only [e] at b keep ⊢
      have x : t.getX 9#5 = s.getX 9#5 := holdX he (by decide +kernel : 9 < 31) keep
      simp only [live, x]; refine b

theorem waterOrdinary {s t : State} {i : Inst} {a : Option Access} (before : Water s)
    (he : exec i s = .ok (t,a)) (valid : edges s.pc i = true)
    (k : keepsX [i] 25 = true) (fall : carry s.pc (s.pc + 4) i = true)
    (jump : carryJump s.pc i = true) : Water t := by
  refine waterCarry before he k ?_
  cases i with
  | b imm => simp only [exec_b] at he; cases he; refine jump
  | bCond imm cond =>
    simp only [exec_bCond] at he
    split at he
    · cases he; refine jump
    · cases he; refine fall
  | addImm | subsImmW | ubfm | addShift | subsShift | orrShift | movnW | ldrW | strW | adr | movz =>
    simp only [exec, pureStep, loadStep, storeStep] at he
    (repeat (split at he)) <;> cases he <;>
      simp only [pc_next, pc_setX, pc_setXSP, setW_eq, pc_setMem] <;> refine fall
  | unsupported => cases he
  | _ => cases valid

theorem bodyWater {s t : State} {d : BitVec 64} {body : List (BitVec 32)}
    (h : bodyRun s t d body) (k : keepsX (body.map decode) 25 = true) :
    t.getX 25#5 = s.getX 25#5 := by
  have ⟨_, _, _, hr, _⟩ := h
  have x := run_keepsX (env := ⟨s.pc + d, body, allowAll⟩) (r := 25) (by omega) k hr
  refine x

theorem waterBoundary {s t : State} {w : BitVec 32} (before : Water s)
    (f : fetch loopEnv s.pc = some w) (b : boundary s t w) : Water t := by
  have h : externalWord w = true ∧ t.pc = s.pc + 4 ∧ t.getX 25#5 = s.getX 25#5 := by
    simp only [boundary] at b
    split at b
    · refine ⟨rfl, bodyPC b, bodyWater b (by decide +kernel)⟩
    · refine ⟨rfl, bodyPC b, bodyWater b (by decide +kernel)⟩
    · refine ⟨rfl, bodyPC b, bodyWater b (by decide +kernel)⟩
    · cases b; refine ⟨rfl, rfl, rfl⟩
    · cases b
  have ck := waterFetch f
  simp only [waterCheck, Bool.and_eq_true, h.1, Bool.not_true, Bool.false_or] at ck
  have z : phase (s.pc + 4) = 0 := of_decide_eq_true ck.2
  simp only [Water, h.2.1, h.2.2, z]
  refine ⟨before.1, True.intro⟩

theorem waterTrap {s t : State} {fs ws ev} (before : Water s) (os : svc fs ws s ev t) : Water t := by
  have ck := waterFetch os.1
  have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl
  simp only [waterCheck, test, Bool.not_true, Bool.false_or, Bool.and_eq_true] at ck
  have cases' := ck.1.2
  simp only [Bool.or_eq_true, Bool.and_eq_true, Nat.beq_eq_true_eq] at cases'
  have pc : t.pc = s.pc + 4 := (congrArg State.pc os.2.2.2).trans rfl
  have x : t.getX 25#5 = s.getX 25#5 := (congrArg (fun u : State => u.getX 25#5) os.2.2.2).trans rfl
  have y : t.getX 14#5 = s.getX 14#5 := (congrArg (fun u : State => u.getX 14#5) os.2.2.2).trans rfl
  simp only [Water, pc, x]
  refine ⟨before.1, ?_⟩
  cases cases' with
  | inl z => simp only [z]; refine True.intro
  | inr h =>
    have b := before.2
    simp only [h.1] at b
    simp only [h.2, live, y]
    refine b

-- Keep the second operand symbolic while checking SUBS. Specialising the
-- subtraction to 43064 here makes kernel reduction expand a symbolic carry.
theorem guardFlags {s t : State} {a : Option Access}
    (h : exec (.subsShift 9#5 0#6 0#5 31#5) s = .ok (t,a)) :
    t.pc = s.pc + 4#64 ∧ t.getX 25#5 = s.getX 25#5 ∧
    ((conditionHolds 2#4 t.nzcv = true) = ((s.getX 9#5).toNat ≤ (t.getX 0#5).toNat)) := by
  simp only [exec_subsShift, BitVec.reduceToNat, BitVec.shiftLeft_zero] at h
  cases h
  refine ⟨rfl, rfl, cmp_cs (s.getX 0#5) (s.getX 9#5)⟩

theorem waterCPU {s t : State} {a : Option Access} (before : Water s)
    (cpu : IlkLean.A64.step loopEnv s = .ok (t,a)) : Water t := by
  have ⟨w,f,he⟩ := step_ok cpu
  have ck := waterFetch f
  simp only [waterCheck, Bool.and_eq_true] at ck
  have path := ck.1.1
  simp only [Bool.or_eq_true, Bool.and_eq_true, List.any_cons, List.any_nil,
    Bool.false_eq_true, or_false, beq_iff_eq] at path
  refine path.elim (fun special ↦ ?_) (fun h ↦ waterOrdinary before he (atPC f).1.1 h.1.1 h.1.2 h.2)
  have b := before.2
  refine special.elim (fun pc ↦ ?_) (fun special ↦ ?_)
  · have ins : instAt loopEnv (pcAt 238) = some (.movz true 0 43000 17) := rfl
    simp only [step_eq, pc, ins, stepAt, stepInst, exec_movz, ↓reduceIte] at cpu
    cases cpu
    refine ⟨before.1, ?_⟩
    have dst : phase (pcAt 238 + 4#64) = 17 := by decide +kernel
    simp only [pc_next, pc_setX, pc, dst, live]
    refine rfl
  refine special.elim (fun pc ↦ ?_) (fun special ↦ ?_)
  · have ins : instAt loopEnv (pcAt 241) = some (.addImm false 64 17#5 9#5) := rfl
    have src : phase (pcAt 241) = 17 := by decide +kernel
    simp only [pc, src, live] at b
    have x : s.getX 17#5 = 43000#64 := b
    simp only [step_eq, pc, ins, stepAt, stepInst, exec_addImm, setXSP_eq, getXSP_eq,
      BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, x] at cpu
    cases cpu
    refine ⟨before.1, ?_⟩
    have dst : phase (pcAt 241 + 4#64) = 1 := by decide +kernel
    simp only [pc_next, pc_setX, pc, dst, live]
    refine rfl
  refine special.elim (fun pc ↦ ?_) (fun special ↦ ?_)
  · have ins : instAt loopEnv (pcAt 242) = some (.subsShift 9#5 0#6 0#5 31#5) := rfl
    have src : phase (pcAt 242) = 1 := by decide +kernel
    simp only [pc, src, live] at b
    have x : s.getX 9#5 = 43064#64 := b
    have fi : instAt loopEnv s.pc = some (decode w) := by simp only [instAt, f]
    simp only [pc, ins, Option.some.injEq] at fi
    simp only [← fi] at he
    have ⟨p, y, flags⟩ := guardFlags he
    have dst : phase (pcAt 242 + 4#64) = 2 := by decide +kernel
    simp only [Water, p, pc, dst, y, live]
    simp only [x, BitVec.reduceToNat] at flags
    refine ⟨before.1, flags⟩
  refine special.elim (fun pc ↦ ?_) (fun special ↦ ?_)
  · have ins : instAt loopEnv (pcAt 243) = some (.bCond 24 2) := rfl
    have src : phase (pcAt 243) = 2 := by decide +kernel
    simp only [pc, src, live] at b
    have cond : (conditionHolds 2 s.nzcv = true) = (43064 ≤ (s.getX 0#5).toNat) := b
    simp only [step_eq, pc, ins, stepAt, stepInst, exec_bCond, cond] at cpu
    split at cpu
    · cases cpu; refine ⟨before.1, True.intro⟩
    · have lt : (s.getX 0#5).toNat < 43064 := by omega
      cases cpu
      refine ⟨before.1, ?_⟩
      have dst : phase (pcAt 243 + 4#64) = 3 := by decide +kernel
      simp only [pc_next, pc, dst, live]; refine lt
  refine special.elim (fun pc ↦ ?_) (fun special ↦ ?_)
  · have ins : instAt loopEnv (pcAt 244) = some (.orrShift 0#5 0#6 31#5 14#5) := rfl
    have src : phase (pcAt 244) = 3 := by decide +kernel
    simp only [pc, src, live] at b
    simp only [step_eq, pc, ins, stepAt, stepInst, exec_orrShift, getX_31, BitVec.shiftLeft_zero,
      BitVec.zero_or, BitVec.reduceToNat] at cpu
    cases cpu
    refine ⟨before.1, ?_⟩
    have dst : phase (pcAt 244 + 4#64) = 14 := by decide +kernel
    simp only [pc_next, pc_setX, pc, dst, live]; refine b
  refine special.elim (fun pc ↦ ?_) (fun pc ↦ ?_)
  · have ins : instAt loopEnv (pcAt 262) = some (.addImm false 1 14 9) := rfl
    have src : phase (pcAt 262) = 14 := by decide +kernel
    simp only [pc, src, live] at b
    have x : (s.getX 14#5).toNat < 43064 := b
    have inc : (s.getX 14#5 + 1#64).toNat ≤ 43064 := by
      simp only [BitVec.toNat_add, BitVec.reduceToNat]; omega
    simp only [step_eq, pc, ins, stepAt, stepInst, exec_addImm] at cpu
    cases cpu
    refine ⟨before.1, ?_⟩
    have dst : phase (pcAt 262 + 4#64) = 9 := by decide +kernel
    simp only [pc_next, pc_setXSP, pc, dst, live]; refine inc
  · have ins : instAt loopEnv (pcAt 265) = some (.orrShift 9#5 0#6 31#5 25#5) := rfl
    have src : phase (pcAt 265) = 9 := by decide +kernel
    simp only [pc, src, live] at b
    simp only [step_eq, pc, ins, stepAt, stepInst, exec_orrShift, getX_31, BitVec.shiftLeft_zero,
      BitVec.zero_or, BitVec.reduceToNat] at cpu
    cases cpu
    refine ⟨b, ?_⟩
    have dst : phase (pcAt 265 + 4#64) = 0 := by decide +kernel
    simp only [pc_next, pc_setX, pc, dst, live]

theorem waterRun (ep : Nat) : ∀ n fs ws s tr t, Water s → prefixRun ep n fs ws s tr t → Water t
  | 0, _, _, _, _, _, b, h => by
    have ⟨_, eq⟩ := h
    cases eq
    refine b
  | n + 1, fs, ws, s, tr, t, b, h => by
    have ⟨u, move⟩ := h
    cases move with
    | inl inner =>
      refine waterRun ep n fs ws u tr t ?_ inner.2
      cases inner.1 with
      | inl cpu => have ⟨_, ok⟩ := cpu; refine waterCPU b ok
      | inr ext => have ⟨_, f, e⟩ := ext; refine waterBoundary b f e
    | inr os =>
      have ⟨_, rest, _, hs, tail⟩ := os
      refine waterRun ep n _ _ u rest t (waterTrap b hs) tail

theorem prefixWater_proof : prefixWater := by
  refine fun ep n fs ws s tr t start zero h ↦ ?_
  have init : Water s := by
    have z : s.getX 25#5 = 0#64 := zero
    simp only [Water, start, z]
    refine ⟨by decide +kernel, True.intro⟩
  have ⟨bound, temp⟩ := waterRun ep n fs ws s tr t init h
  refine ⟨bound, fun pc ↦ ?_, fun pc ↦ ?_⟩ <;> simp only [pc] at temp <;> refine temp

def flat : Inst → Bool
  | .addImm _ _ _ r | .andImm _ _ _ _ r | .addExt _ _ _ r | .subExt _ _ _ r
  | .ld1Post4s r _ | .st1Post4s r _ | .ld1FourPost4s r _ | .st1FourPost4s r _ => r != 31#5
  | _ => true

theorem flatExec {s t : State} {a : Option Access} {i : Inst}
    (h : exec i s = .ok (t,a)) (k : flat i = true) : t.sp = s.sp := by
  cases i <;> simp only [exec, pureStep, loadStep, storeStep] at h <;> (repeat (split at h)) <;> first
    | (cases h; refine rfl)
    | (cases h; simp only [flat, bne_iff_ne] at k
       simp only [sp_set, setW_eq, setXSP_eq, k, ↓reduceIte] <;> refine rfl)
    | cases h

theorem flatRun {env : Env} (k : (env.code.map decode).all flat = true) :
    ∀ n s t log, run env n s = .ok (t,log) → t.sp = s.sp
  | 0, _, _, _, h => by cases h; refine rfl
  | n + 1, s, t, _, h => by
    have ⟨u, _, l, hs, hr, _⟩ := run_succ_ok.mp h
    have ⟨_, f, he⟩ := step_ok hs
    refine (flatRun k n u t l hr).trans (flatExec he (List.all_eq_true.mp k _ (List.mem_map_of_mem (fetch_mem f))))

theorem flatBody {s t : State} {d : BitVec 64} {body : List (BitVec 32)}
    (h : bodyRun s t d body) (k : (body.map decode).all flat = true) : t.sp = s.sp := by
  have ⟨_, _, _, hr, _⟩ := h
  have eq := flatRun (env := ⟨s.pc + d, body, allowAll⟩) k _ _ _ _ hr
  refine eq

theorem flatInternal {s t : State} (h : internalStep s t) : t.sp = s.sp := by
  cases h with
  | inl cpu =>
    have ⟨_, ok⟩ := cpu
    have ⟨_, f, he⟩ := step_ok ok
    have k : (loopEnv.code.map decode).all flat = true := by decide +kernel
    refine flatExec he (List.all_eq_true.mp k _ (List.mem_map_of_mem (fetch_mem f)))
  | inr ext =>
    have ⟨_, _, b⟩ := ext
    simp only [boundary] at b
    split at b
    · refine flatBody b (by decide +kernel)
    · refine flatBody b (by decide +kernel)
    · refine flatBody b (by decide +kernel)
    · cases b; refine rfl
    · cases b

theorem keepSP (ep : Nat) : ∀ n fs ws s tr t, prefixRun ep n fs ws s tr t → t.sp = s.sp
  | 0, _, _, _, _, _, h => by
    have ⟨_, e⟩ := h
    cases e
    refine rfl
  | n + 1, fs, ws, s, tr, t, h => by
    have ⟨u, move⟩ := h
    cases move with
    | inl cpu => refine (keepSP ep n fs ws u tr t cpu.2).trans (flatInternal cpu.1)
    | inr os =>
      have ⟨_, rest, _, hs, tail⟩ := os
      refine (keepSP ep n _ _ u rest t tail).trans ((congrArg State.sp hs.2.2.2).trans rfl)

theorem prefixSP_proof : prefixSP := keepSP

theorem countBridge (args : countArgs) : reachableCount := by
  refine fun ep n fs ws s tr t start zero table arena sp h pc ↦ ?_
  have trail := trailInv _ t (projectPrefix ep n fs ws s tr t 0 start h).2
  have ⟨x, bx, tx, _, a0, a1, a2, _, a25⟩ := blockAt (start := 281) (n := 3) trail pc
    (by decide +kernel) (by decide +kernel) args
  have ⟨bt, ba⟩ := prefixBases_proof ep n fs ws s tr t h
  have arg0 : t.xn 0 = 268443648 := a0.trans (tx.trans (bt.trans table))
  have base : x.getX 27#5 = 268435456#64 := bx.trans (ba.trans arena)
  simp only [base] at a1
  have eq : (t.xn 2).toNat = (t.xn 25).toNat := congrArg BitVec.toNat (a2.trans a25.symm)
  have bound : (t.xn 25).toNat ≤ 43064 := (prefixWater_proof ep n fs ws s tr t start zero h).1
  have sp' : 269496320 ≤ t.sp.toNat := by simp only [keepSP ep n fs ws s tr t h]; refine sp
  have h0 : (t.xn 0).toNat = 268443648 := (congrArg BitVec.toNat arg0).trans rfl
  have h1 : (t.xn 1).toNat = 268436480 := (congrArg BitVec.toNat a1).trans rfl
  have ok := countProgress_proof t sp' h0 h1 (Nat.le_trans (Nat.le_of_eq eq) bound)
  simp only [eq] at ok
  refine ⟨eq, Nat.le_trans (Nat.le_of_eq eq) bound, ok⟩

theorem allocationBridge (alloc : allocSlot) : reachableAllocation := by
  refine fun ep n fs ws s tr t start zero table h pc ↦ ?_
  have fd : (t.getX 14#5).toNat < 43064 := (prefixWater_proof ep n fs ws s tr t start zero h).2.2 pc
  have base : t.getX 26#5 = 268443648#64 := (prefixBases_proof ep n fs ws s tr t h).1.trans table
  have same : t.setPC (pcAt 253) = t := by simp only [← pc]; refine rfl
  have ⟨u, l, hr, eventsOk, endPC, inc, _⟩ := alloc t
  simp only [same] at hr eventsOk
  refine ⟨u, l, hr, fun e he a ha ↦ ?_, endPC, inc⟩
  have hit := eventsOk e he
  simp only [slotWrites, ha, base, reduceCtorEq, false_or, Option.some.injEq] at hit
  have index : (t.getX 14).toNat = (t.getX 14#5).toNat := rfl
  refine hit.elim (fun eq ↦ ?_) (fun rest ↦ rest.elim (fun eq ↦ ?_)
    (fun last ↦ last.elim (fun eq ↦ ?_) (fun eq ↦ ?_))) <;>
    cases eq <;> refine ⟨rfl, ?_, ?_, fun i (hi : i < 4) ↦ ⟨?_, ?_⟩⟩ <;>
    simp only [index, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      BitVec.reduceToNat] <;> omega

theorem carryWord {s t : State} (h : unchanged s t) (p : Nat)
    (ok : ∀ j, j < 4 → constantByte (p+j)) : t.wordAt p = s.wordAt p := by
  simp only [State.wordAt, h _ (ok 3 (by omega)), h _ (ok 2 (by omega)),
    h _ (ok 1 (by omega)), h p (ok 0 (by omega))]

theorem carryLiterals {s t : State} (h : unchanged s t) (b : literals s) : literals t := by
  have ⟨parse, render, flags, mask, high⟩ := b
  refine ⟨fun j hj ↦ (h _ (.inl ⟨by omega, by omega⟩)).trans (parse j hj),
    fun j hj ↦ (carryWord h _ (fun i hi ↦ .inl ⟨by omega, by omega⟩)).trans (render j hj),
    (carryWord h _ (fun i hi ↦ .inr (.inl ⟨by omega, by omega⟩))).trans flags,
    (carryWord h _ (fun i hi ↦ .inr (.inr (.inl ⟨by omega, by omega⟩)))).trans mask,
    (carryWord h _ (fun i hi ↦ .inr (.inr (.inr ⟨by omega, by omega⟩)))).trans high⟩

def osShape (p : Nat) : Call → Prop
  | .other _ => False
  | .epollWait _ n => p = 268435456 ∧ n = 64
  | .read _ n => (p = 268439552 ∧ n = 4096) ∨ (p = 268436480 ∧ n = 8)
  | .clockGettime => p = 268436496
  | _ => True

theorem sameMemory {s t : State} (e : t.mem = s.mem) : unchanged s t := by
  refine fun a _ ↦ ?_
  simp only [State.byteAt, e]

theorem kernelOutside {s t : State} {n : Nat}
    (outside : ∀ i : BitVec 64, i.toNat < (s.getX 1).toNat ∨ (s.getX 1).toNat + n ≤ i.toNat →
      t.mem i = s.mem i)
    (disjoint : ∀ a, constantByte a → a < (s.getX 1).toNat ∨ (s.getX 1).toNat + n ≤ a) :
    unchanged s t := by
  refine fun a ha ↦ ?_
  have e := disjoint a ha
  simp only [constantByte] at ha
  have small : a < 2^64 := by omega
  simp only [State.byteAt, small, ↓reduceIte]
  refine outside _ ?_
  simp only [BitVec.toNat_ofNat, Nat.mod_eq_of_lt small, e]

theorem replySafe {s t : State} {fs ws ev} (shape : osShape (s.getX 1).toNat (request s))
    (h : svc fs ws s ev t) : unchanged s t := by
  have k := h.2.2.1
  cases c : request s <;> cases r : ev.ret <;>
    simp only [kernelReply, c, r, kernelStep, osShape, Bool.and_eq_true, decide_eq_true_eq] at k shape <;> first
    | refine False.elim shape
    | refine False.elim k.2
    | refine False.elim (Bool.false_ne_true k.1)
    | refine sameMemory k.2
    | refine sameMemory k.2.2.2
    | refine sameMemory k.2.2
    | (refine kernelOutside k.2.2.2.1 ?_; refine fun a ha ↦ ?_; simp only [constantByte] at ha; omega)
    | (refine kernelOutside k.2.1 ?_; refine fun a ha ↦ ?_; simp only [constantByte] at ha; omega)
    | (refine kernelOutside k.2.2.1 ?_; refine fun a ha ↦ ?_; simp only [constantByte] at ha; omega)

theorem addData {t x : State} (w : Water t) (pc : t.pc = pcAt 252)
    (fd : t.getX 14 = x.getX 0#5) (arg : t.getX 2 = x.getX 0#5)
    (mem : t.mem = write32 x.mem 268436696#64 ((x.getX 0#5).setWidth 32)) :
    (t.wordAt 268436696).toNat = (t.getX 2).toNat := by
  have b := w.2
  have ph : phase (pcAt 252) = 14 := by decide +kernel
  have f : t.getX 14#5 = x.getX 0#5 := fd
  simp only [pc, ph, live, f] at b
  have word : t.wordAt 268436696 = (x.getX 0#5).setWidth 32 := by
    simp only [wordAt_eq t 268436696 (by decide +kernel), mem]
    refine read32_write32_same _ _ _
  simp only [word, arg, BitVec.toNat_setWidth]
  omega

def shapeAt (t : State) : Prop :=
  Trail t → Water t → t.getX 27 = 268435456 → literals t → atTrap t →
    osShape (t.getX 1).toNat (request t)

theorem frameBridge (classify : ∀ t, shapeAt t) : replyFrame := by
  refine fun ep n fs ws s tr t start zero base run' lit trap ↦ ?_
  have z : s.getX 25#5 = 0#64 := zero
  have w : Water s := by simp only [Water, start, z]; refine ⟨by decide +kernel, True.intro⟩
  have shape := classify t (trailInv _ _ (projectPrefix ep n fs ws s tr t 0 start run').2)
    (waterRun ep n fs ws s tr t w run') ((keepBases ep n fs ws s tr t run').2.trans base) lit trap
  refine ⟨fun nr e ↦ ?_, fun _ _ _ _ h ↦ replySafe shape h⟩
  simp only [e, osShape] at shape

-- Generated below by laws/loop_blocks.py.

theorem entry137 : pcAt 137 = 0x40030c#64 := rfl
theorem word137 : instAt loopEnv 0x40030c#64 = some (.orrShift 0x13#5 0x00#6 0x1f#5 0x00#5) := rfl
theorem word138 : instAt loopEnv 0x400310#64 = some (.orrShift 0x1b#5 0x00#6 0x1f#5 0x01#5) := rfl
theorem word139 : instAt loopEnv 0x400314#64 = some (.movz true 0x0#2 0x0040#16 0x02#5) := rfl
theorem word140 : instAt loopEnv 0x400318#64 = some (.movnW 0#2 0#16 3#5) := rfl
theorem word141 : instAt loopEnv 0x40031c#64 = some (.movz true 0x0#2 0x0000#16 0x04#5) := rfl
theorem word142 : instAt loopEnv 0x400320#64 = some (.movz true 0x0#2 0x0008#16 0x05#5) := rfl
theorem word143 : instAt loopEnv 0x400324#64 = some (.movz true 0x0#2 0x0016#16 0x08#5) := rfl
theorem word144 : fetch loopEnv 0x400328#64 = some 0xd4000001 := rfl

theorem waitArgs_proof : waitArgs := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, BitVec.reduceNot, setW_eq, entry137,
    exec_orrShift, word137, word138, exec_movz, word139, exec_movnW,
    word140, word141, word142, word143, word144]

theorem entry167 : pcAt 167 = 0x400384#64 := rfl
theorem word167 : instAt loopEnv 0x400384#64 = some (.orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) := rfl
theorem word168 : instAt loopEnv 0x400388#64 = some (.addImm true 0x001#12 0x1b#5 0x01#5) := rfl
theorem word169 : instAt loopEnv 0x40038c#64 = some (.movz true 0x0#2 0x1000#16 0x02#5) := rfl
theorem word170 : instAt loopEnv 0x400390#64 = some (.movz true 0x0#2 0x003f#16 0x08#5) := rfl
theorem word171 : fetch loopEnv 0x400394#64 = some 0xd4000001 := rfl

theorem readArgs_proof : readArgs := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, BitVec.reduceHShiftLeft, entry167, exec_orrShift,
    word167, exec_addImm, word168, exec_movz, word169, word170,
    word171]

theorem entry270 : pcAt 270 = 0x400520#64 := rfl
theorem word270 : instAt loopEnv 0x400520#64 = some (.orrShift 0x14#5 0x00#6 0x1f#5 0x00#5) := rfl
theorem word271 : instAt loopEnv 0x400524#64 = some (.addImm false 0x400#12 0x1b#5 0x01#5) := rfl
theorem word272 : instAt loopEnv 0x400528#64 = some (.movz true 0x0#2 0x0008#16 0x02#5) := rfl
theorem word273 : instAt loopEnv 0x40052c#64 = some (.movz true 0x0#2 0x003f#16 0x08#5) := rfl
theorem word274 : fetch loopEnv 0x400530#64 = some 0xd4000001 := rfl

theorem timerArgs_proof : timerArgs := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, entry270, exec_orrShift, word270,
    exec_addImm, word271, exec_movz, word272, word273, word274]

theorem entry277 : pcAt 277 = 0x40053c#64 := rfl
theorem word277 : instAt loopEnv 0x40053c#64 = some (.movz true 0x0#2 0x0000#16 0x00#5) := rfl
theorem word278 : instAt loopEnv 0x400540#64 = some (.addImm false 0x410#12 0x1b#5 0x01#5) := rfl
theorem word279 : instAt loopEnv 0x400544#64 = some (.movz true 0x0#2 0x0071#16 0x08#5) := rfl
theorem word280 : fetch loopEnv 0x400548#64 = some 0xd4000001 := rfl

theorem clockArgs_proof : clockArgs := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, entry277, exec_movz, word277,
    exec_addImm, word278, word279, word280]

theorem entry229 : pcAt 229 = 0x40047c#64 := rfl
theorem word229 : instAt loopEnv 0x40047c#64 = some (.orrShift 0x0f#5 0x00#6 0x1f#5 0x00#5) := rfl
theorem word230 : instAt loopEnv 0x400480#64 = some (.movz true 0x0#2 0x0000#16 0x01#5) := rfl
theorem word231 : instAt loopEnv 0x400484#64 = some (.movz true 0x0#2 0x0000#16 0x02#5) := rfl
theorem word232 : instAt loopEnv 0x400488#64 = some (.movz true 0x0#2 0x0126#16 0x09#5) := rfl
theorem word233 : instAt loopEnv 0x40048c#64 = some (.ldrW 0x09#5 true 0x1b#5 0x03#5) := rfl
theorem word234 : instAt loopEnv 0x400490#64 = some (.movz true 0x0#2 0x00f2#16 0x08#5) := rfl
theorem word235 : fetch loopEnv 0x400494#64 = some 0xd4000001 := rfl

theorem acceptArgs_proof : acceptArgs := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, entry229, exec_orrShift,
    word229, exec_movz, word230, word231, word232, exec_ldrW,
    word233, word234, word235]

theorem entry244 : pcAt 244 = 0x4004b8#64 := rfl
theorem word244 : instAt loopEnv 0x4004b8#64 = some (.orrShift 0x00#5 0x00#6 0x1f#5 0x0e#5) := rfl
theorem word245 : instAt loopEnv 0x4004bc#64 = some (.movz true 0x0#2 0x0136#16 0x09#5) := rfl
theorem word246 : instAt loopEnv 0x4004c0#64 = some (.strW 0x09#5 true 0x1b#5 0x0e#5) := rfl
theorem word247 : instAt loopEnv 0x4004c4#64 = some (.orrShift 0x13#5 0x00#6 0x1f#5 0x00#5) := rfl
theorem word248 : instAt loopEnv 0x4004c8#64 = some (.movz true 0x0#2 0x0001#16 0x01#5) := rfl
theorem word249 : instAt loopEnv 0x4004cc#64 = some (.orrShift 0x0e#5 0x00#6 0x1f#5 0x02#5) := rfl
theorem word250 : instAt loopEnv 0x4004d0#64 = some (.addImm false 0x4d0#12 0x1b#5 0x03#5) := rfl
theorem word251 : instAt loopEnv 0x4004d4#64 = some (.movz true 0x0#2 0x0015#16 0x08#5) := rfl
theorem word252 : fetch loopEnv 0x4004d8#64 = some 0xd4000001 := rfl

theorem addArgs_proof : addArgs := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, entry244, exec_orrShift,
    word244, exec_movz, word245, exec_strW, word246, word247,
    word248, word249, exec_addImm, word250, word251, word252]

theorem entry267 : pcAt 267 = 0x400514#64 := rfl
theorem word267 : instAt loopEnv 0x400514#64 = some (.movz true 0x0#2 0x0039#16 0x08#5) := rfl
theorem word268 : fetch loopEnv 0x400518#64 = some 0xd4000001 := rfl
theorem word269 : instAt loopEnv 0x40051c#64 = some (.b 0x3ffffd5#26) := rfl

theorem overflowClose_proof : overflowClose := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, resume, closeArgs, entry267,
    exec_movz, word267, word268, exec_b, word269]
  refine fun _ ↦ rfl

theorem entry321 : pcAt 321 = 0x4005ec#64 := rfl
theorem word321 : instAt loopEnv 0x4005ec#64 = some (.strW 0x1f#5 false 0x0c#5 0x1f#5) := rfl
theorem word322 : instAt loopEnv 0x4005f0#64 = some (.subsImmW false 0x001#12 0x18#5 0x18#5) := rfl
theorem word323 : instAt loopEnv 0x4005f4#64 = some (.b 0x3ffffe0#26) := rfl

theorem freeTick_proof : freeTick := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, entry321, exec_strW,
    word321, exec_subsImmW, word322, exec_b, word323]
  refine rfl

theorem entry220 : pcAt 220 = 0x400458#64 := rfl
theorem word220 : instAt loopEnv 0x400458#64 = some (.addShift 0x1c#5 0x04#6 0x1a#5 0x0c#5) := rfl
theorem word221 : instAt loopEnv 0x40045c#64 = some (.strW 0x1f#5 false 0x0c#5 0x1f#5) := rfl
theorem word222 : instAt loopEnv 0x400460#64 = some (.subsImmW false 0x001#12 0x18#5 0x18#5) := rfl
theorem word223 : instAt loopEnv 0x400464#64 = some (.b 0x3ffffb6#26) := rfl

theorem freeClient_proof : freeClient := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, entry220, exec_addShift,
    word220, exec_strW, word221, exec_subsImmW, word222, exec_b,
    word223]
  refine rfl

theorem entry253 : pcAt 253 = 0x4004dc#64 := rfl
theorem word253 : instAt loopEnv 0x4004dc#64 = some (.addShift 0x0e#5 0x04#6 0x1a#5 0x0c#5) := rfl
theorem word254 : instAt loopEnv 0x4004e0#64 = some (.movz true 0x0#2 0x0001#16 0x09#5) := rfl
theorem word255 : instAt loopEnv 0x4004e4#64 = some (.strW 0x1f#5 false 0x0c#5 0x09#5) := rfl
theorem word256 : instAt loopEnv 0x4004e8#64 = some (.strW 0x09#5 true 0x0c#5 0x1f#5) := rfl
theorem word257 : instAt loopEnv 0x4004ec#64 = some (.movz true 0x0#2 0x0002#16 0x09#5) := rfl
theorem word258 : instAt loopEnv 0x4004f0#64 = some (.strW 0x09#5 true 0x0c#5 0x1f#5) := rfl
theorem word259 : instAt loopEnv 0x4004f4#64 = some (.movz true 0x0#2 0x0003#16 0x09#5) := rfl
theorem word260 : instAt loopEnv 0x4004f8#64 = some (.strW 0x09#5 true 0x0c#5 0x1f#5) := rfl
theorem word261 : instAt loopEnv 0x4004fc#64 = some (.addImm false 0x001#12 0x18#5 0x18#5) := rfl

theorem allocSlot_proof : allocSlot := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, slotWrites, BitVec.add_assoc,
    entry253, exec_addShift, word253, exec_movz, word254, exec_strW,
    word255, word256, word257, word258, word259, word260,
    exec_addImm, word261]
  refine rfl

theorem entry281 : pcAt 281 = 0x40054c#64 := rfl
theorem word281 : instAt loopEnv 0x40054c#64 = some (.orrShift 0x1a#5 0x00#6 0x1f#5 0x00#5) := rfl
theorem word282 : instAt loopEnv 0x400550#64 = some (.addImm false 0x400#12 0x1b#5 0x01#5) := rfl
theorem word283 : instAt loopEnv 0x400554#64 = some (.orrShift 0x19#5 0x00#6 0x1f#5 0x02#5) := rfl

theorem countArgs_proof : countArgs := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, entry281, exec_orrShift, word281,
    exec_addImm, word282, word283]
  refine rfl

theorem entry179 : pcAt 179 = 0x4003b4#64 := rfl
theorem word179 : instAt loopEnv 0x4003b4#64 = some (.orrShift 0x00#5 0x00#6 0x1f#5 0x03#5) := rfl
theorem word180 : instAt loopEnv 0x4003b8#64 = some (.addImm false 0x004#12 0x0c#5 0x00#5) := rfl
theorem word181 : instAt loopEnv 0x4003bc#64 = some (.addImm false 0x008#12 0x0c#5 0x01#5) := rfl
theorem word182 : instAt loopEnv 0x4003c0#64 = some (.addImm true 0x001#12 0x1b#5 0x02#5) := rfl

theorem parseArgs_proof : parseArgs := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, BitVec.reduceHShiftLeft, entry179, exec_orrShift,
    word179, exec_addImm, word180, word181, word182]
  refine rfl

theorem entry201 : pcAt 201 = 0x40040c#64 := rfl
theorem word201 : instAt loopEnv 0x40040c#64 = some (.movz true 0x0#2 0x0002#16 0x09#5) := rfl
theorem word202 : instAt loopEnv 0x400410#64 = some (.strW 0x1f#5 false 0x0c#5 0x09#5) := rfl
theorem word203 : instAt loopEnv 0x400414#64 = some (.b 0x3ffffca#26) := rfl

theorem promote_proof : promote := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, entry201, exec_movz,
    word201, exec_strW, word202, exec_b, word203]
  refine rfl

theorem entry285 : pcAt 285 = 0x40055c#64 := rfl
theorem word285 : instAt loopEnv 0x40055c#64 = some (.addImm false 0x440#12 0x1b#5 0x00#5) := rfl
theorem word286 : fetch loopEnv 0x400560#64 = some 0xf9420b61 := rfl
theorem word287 : instAt loopEnv 0x400564#64 = some (.movz true 0x0#2 0x0100#16 0x09#5) := rfl
theorem word288 : instAt loopEnv 0x400568#64 = some (.ldrW 0x09#5 true 0x1b#5 0x02#5) := rfl

theorem renderArgs_proof : renderArgs := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, boundary, entry285,
    exec_addImm, word285, word286, exec_movz, word287, exec_ldrW,
    word288]
  refine fun v hv ↦ ?_
  cases hv
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, boundary, entry285,
    exec_addImm, word285, word286, exec_movz, word287, exec_ldrW,
    word288]
  refine rfl

theorem entry262 : pcAt 262 = 0x400500#64 := rfl
theorem word262 : instAt loopEnv 0x400500#64 = some (.addImm false 0x001#12 0x0e#5 0x09#5) := rfl
theorem word263 : instAt loopEnv 0x400504#64 = some (.subsShift 0x19#5 0x00#6 0x09#5 0x1f#5) := rfl
theorem word264 : instAt loopEnv 0x400508#64 = some (.bCond 0x7ffda#19 0x9#4) := rfl
theorem word265 : instAt loopEnv 0x40050c#64 = some (.orrShift 0x09#5 0x00#6 0x1f#5 0x19#5) := rfl
theorem word266 : instAt loopEnv 0x400510#64 = some (.b 0x3ffffd8#26) := rfl

theorem highWater_proof : highWater := by
  refine fun s ↦ ?_
  refine fun hf hn ↦ ?_
  have inc : (s.getX 14#5 + 1#64).toNat = (s.getX 14#5).toNat + 1 := by
    simp only [BitVec.toNat_add, BitVec.reduceToNat]; omega
  refine (Decidable.em ((s.getX 14#5 + 1#64).toNat ≤ (s.getX 25#5).toNat)).elim
    (fun h ↦ ⟨3, ?_⟩) (fun h ↦ ⟨5, ?_⟩)
  · simp only [h, quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopLS, entry262, exec_addImm, word262,
    exec_subsShift, word263, exec_bCond, word264, exec_orrShift, word265,
    exec_b, word266]
    refine ⟨rfl, by omega, by omega⟩
  · simp only [h, quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopLS, entry262, exec_addImm, word262,
    exec_subsShift, word263, exec_bCond, word264, exec_orrShift, word265,
    exec_b, word266]
    refine ⟨rfl, by omega, by omega⟩

theorem entry238 : pcAt 238 = 0x4004a0#64 := rfl
theorem word238 : instAt loopEnv 0x4004a0#64 = some (.movz true 0x0#2 0xa7f8#16 0x11#5) := rfl
theorem word239 : instAt loopEnv 0x4004a4#64 = some (.subsShift 0x11#5 0x00#6 0x18#5 0x1f#5) := rfl
theorem word240 : instAt loopEnv 0x4004a8#64 = some (.bCond 0x0001b#19 0x2#4) := rfl

theorem capFull_proof : capFull := by
  refine fun s ↦ ?_
  refine fun full ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, cond_cs_mk, decide_eq_true_eq, closeArgs,
    full, entry238, exec_movz, word238, exec_subsShift, word239,
    exec_bCond, word240, word267, word268]

theorem word241 : instAt loopEnv 0x4004ac#64 = some (.addImm false 0x040#12 0x11#5 0x09#5) := rfl
theorem word242 : instAt loopEnv 0x4004b0#64 = some (.subsShift 0x09#5 0x00#6 0x00#5 0x1f#5) := rfl
theorem word243 : instAt loopEnv 0x4004b4#64 = some (.bCond 0x00018#19 0x2#4) := rfl

theorem capSpace_proof : capSpace := by
  refine fun s ↦ ?_
  refine fun hc hf ↦ ?_
  have space : ¬ 43000 ≤ (s.getX 24#5).toNat := by omega
  have fits : ¬ 43064 ≤ (s.getX 0#5).toNat := by omega
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, cond_cs_mk, decide_eq_true_eq, space,
    fits, entry238, exec_movz, word238, exec_subsShift, word239,
    exec_bCond, word240, exec_addImm, word241, word242, word243]
  refine rfl

theorem entry217 : pcAt 217 = 0x40044c#64 := rfl
theorem word217 : instAt loopEnv 0x40044c#64 = some (.orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) := rfl
theorem word218 : instAt loopEnv 0x400450#64 = some (.movz true 0x0#2 0x0039#16 0x08#5) := rfl
theorem word219 : fetch loopEnv 0x400454#64 = some 0xd4000001 := rfl

theorem closeClientArgs_proof : closeClientArgs := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, closeArgs, entry217, exec_orrShift,
    word217, exec_movz, word218, word219]

theorem entry318 : pcAt 318 = 0x4005e0#64 := rfl
theorem word318 : instAt loopEnv 0x4005e0#64 = some (.orrShift 0x10#5 0x00#6 0x1f#5 0x00#5) := rfl
theorem word319 : instAt loopEnv 0x4005e4#64 = some (.movz true 0x0#2 0x0039#16 0x08#5) := rfl
theorem word320 : fetch loopEnv 0x4005e8#64 = some 0xd4000001 := rfl

theorem closeTickArgs_proof : closeTickArgs := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, closeArgs, entry318, exec_orrShift,
    word318, exec_movz, word319, word320]


theorem acceptIndex_proof : acceptIndex := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, entry229, exec_orrShift, word229,
    exec_movz, word230, word231, word232]


theorem addIndex_proof : addIndex := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, entry244, exec_orrShift, word244,
    exec_movz, word245]

theorem entry287 : pcAt 287 = 0x400564#64 := rfl

theorem renderIndex_proof : renderIndex := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, entry287, exec_movz, word287]

theorem entry191 : pcAt 191 = 0x4003e4#64 := rfl
theorem word191 : instAt loopEnv 0x4003e4#64 = some (.orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) := rfl
theorem word192 : instAt loopEnv 0x4003e8#64 = some (.adr 0x0#2 0x00107#19 0x01#5) := rfl
theorem word193 : instAt loopEnv 0x4003ec#64 = some (.movz true 0x0#2 0x01c1#16 0x02#5) := rfl
theorem word194 : instAt loopEnv 0x4003f0#64 = some (.movz true 0x0#2 0x4040#16 0x03#5) := rfl
theorem word195 : instAt loopEnv 0x4003f4#64 = some (.movz true 0x0#2 0x0000#16 0x04#5) := rfl
theorem word196 : instAt loopEnv 0x4003f8#64 = some (.movz true 0x0#2 0x0000#16 0x05#5) := rfl
theorem word197 : instAt loopEnv 0x4003fc#64 = some (.movz true 0x0#2 0x00ce#16 0x08#5) := rfl
theorem word198 : fetch loopEnv 0x400400#64 = some 0xd4000001 := rfl
theorem word199 : instAt loopEnv 0x400404#64 = some (.subsShift 0x02#5 0x00#6 0x00#5 0x1f#5) := rfl
theorem word200 : instAt loopEnv 0x400408#64 = some (.bCond 0x00011#19 0x1#4) := rfl

theorem headPath_proof : headPath := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, sendArgs, closeArgs, resume,
    cond_ne_mk, decide_eq_false_iff_not, not_true_eq_false, not_false_eq_true, entry191, exec_orrShift,
    word191, exec_adr, word192, exec_movz, word193, word194,
    word195, word196, word197, word198, exec_subsShift, word199,
    exec_bCond, word200, word217, word218, word219]
  refine fun r ↦ ⟨fun h ↦ ?_, fun h ↦ ?_⟩
  · simp only [h, quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, sendArgs, closeArgs, resume,
    cond_ne_mk, decide_eq_false_iff_not, not_true_eq_false, not_false_eq_true, entry191, exec_orrShift,
    word191, exec_adr, word192, exec_movz, word193, word194,
    word195, word196, word197, word198, exec_subsShift, word199,
    exec_bCond, word200, word217, word218, word219]
  · simp only [h, quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, sendArgs, closeArgs, resume,
    cond_ne_mk, decide_eq_false_iff_not, not_true_eq_false, not_false_eq_true, entry191, exec_orrShift,
    word191, exec_adr, word192, exec_movz, word193, word194,
    word195, word196, word197, word198, exec_subsShift, word199,
    exec_bCond, word200, word217, word218, word219]
    refine rfl

theorem entry206 : pcAt 206 = 0x400420#64 := rfl
theorem word206 : instAt loopEnv 0x400420#64 = some (.orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) := rfl
theorem word207 : instAt loopEnv 0x400424#64 = some (.adr 0x0#2 0x00169#19 0x01#5) := rfl
theorem word208 : instAt loopEnv 0x400428#64 = some (.movz true 0x0#2 0x0065#16 0x02#5) := rfl
theorem word209 : instAt loopEnv 0x40042c#64 = some (.movz true 0x0#2 0x4040#16 0x03#5) := rfl
theorem word210 : instAt loopEnv 0x400430#64 = some (.movz true 0x0#2 0x0000#16 0x04#5) := rfl
theorem word211 : instAt loopEnv 0x400434#64 = some (.movz true 0x0#2 0x0000#16 0x05#5) := rfl
theorem word212 : instAt loopEnv 0x400438#64 = some (.movz true 0x0#2 0x00ce#16 0x08#5) := rfl
theorem word213 : fetch loopEnv 0x40043c#64 = some 0xd4000001 := rfl
theorem word214 : instAt loopEnv 0x400440#64 = some (.b 0x0000003#26) := rfl

theorem notFoundPath_proof : notFoundPath := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, sendArgs, closeArgs, resume,
    entry206, exec_orrShift, word206, exec_adr, word207, exec_movz,
    word208, word209, word210, word211, word212, word213,
    exec_b, word214, word217, word218, word219]
  refine fun _ ↦ True.intro

theorem entry308 : pcAt 308 = 0x4005b8#64 := rfl
theorem word308 : instAt loopEnv 0x4005b8#64 = some (.orrShift 0x10#5 0x00#6 0x1f#5 0x00#5) := rfl
theorem word309 : instAt loopEnv 0x4005bc#64 = some (.addImm false 0x440#12 0x1b#5 0x01#5) := rfl
theorem word310 : instAt loopEnv 0x4005c0#64 = some (.movz true 0x0#2 0x002f#16 0x02#5) := rfl
theorem word311 : instAt loopEnv 0x4005c4#64 = some (.movz true 0x0#2 0x4040#16 0x03#5) := rfl
theorem word312 : instAt loopEnv 0x4005c8#64 = some (.movz true 0x0#2 0x0000#16 0x04#5) := rfl
theorem word313 : instAt loopEnv 0x4005cc#64 = some (.movz true 0x0#2 0x0000#16 0x05#5) := rfl
theorem word314 : instAt loopEnv 0x4005d0#64 = some (.movz true 0x0#2 0x00ce#16 0x08#5) := rfl
theorem word315 : fetch loopEnv 0x4005d4#64 = some 0xd4000001 := rfl
theorem word316 : instAt loopEnv 0x4005d8#64 = some (.subsShift 0x02#5 0x00#6 0x00#5 0x1f#5) := rfl
theorem word317 : instAt loopEnv 0x4005dc#64 = some (.bCond 0x7ffe6#19 0x0#4) := rfl

theorem chunkPath_proof : chunkPath := by
  refine fun s ↦ ?_
  simp only [quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, sendArgs, closeArgs, resume,
    cond_eq_mk, decide_eq_true_eq, entry308, exec_orrShift, word308, exec_addImm,
    word309, exec_movz, word310, word311, word312, word313,
    word314, word315, exec_subsShift, word316, exec_bCond, word317,
    word318, word319, word320]
  refine fun r ↦ ⟨fun h ↦ ?_, fun h ↦ ?_⟩
  · simp only [h, quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, sendArgs, closeArgs, resume,
    cond_eq_mk, decide_eq_true_eq, entry308, exec_orrShift, word308, exec_addImm,
    word309, exec_movz, word310, word311, word312, word313,
    word314, word315, exec_subsShift, word316, exec_bCond, word317,
    word318, word319, word320]
  · simp only [h, quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, sendArgs, closeArgs, resume,
    cond_eq_mk, decide_eq_true_eq, entry308, exec_orrShift, word308, exec_addImm,
    word309, exec_movz, word310, word311, word312, word313,
    word314, word315, exec_subsShift, word316, exec_bCond, word317,
    word318, word319, word320]
    refine rfl

theorem slowDrop_proof : slowDrop := bridgeSlow chunkPath_proof
theorem reachableCount_proof : reachableCount := countBridge countArgs_proof
theorem reachableAllocation_proof : reachableAllocation := allocationBridge allocSlot_proof
theorem firstWait_proof : firstWait := entryWait waitArgs_proof

theorem kernelBuffers_proof : kernelBuffers := by
  refine fun ep n fs ws s tr t start base h trap ↦ ?_
  have trail := trailInv _ t (projectPrefix ep n fs ws s tr t 0 start h).2
  have arena := (prefixBases_proof ep n fs ws s tr t h).2.trans base
  have sites := (checkedFetch trap).1.1
  simp only [trailCheck, Bool.and_eq_true] at sites
  have atSite := sites.2
  have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl
  simp only [test, Bool.not_true, Bool.false_or, trapBlocks, List.any_cons,
    List.any_nil, Bool.or_false, Bool.or_eq_true, beq_iff_eq] at atSite
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _, ptr, size, _, mask, _, _⟩ := blockAt (start := 137) (n := 7) trail pc
      (by decide +kernel) (by decide +kernel) waitArgs_proof
    have tag : (t.getX 8).toNat = 22 := (congrArg BitVec.toNat nr).trans rfl
    simp only [userBuffers, tag, ptr, size, mask, bx, arena]
    decide +kernel
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _, ptr, size, _⟩ := blockAt (start := 167) (n := 4) trail pc
      (by decide +kernel) (by decide +kernel) readArgs_proof
    have tag : (t.getX 8).toNat = 63 := (congrArg BitVec.toNat nr).trans rfl
    simp only [userBuffers, tag, ptr, size, bx, arena]
    decide +kernel
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, ⟨_, nr, _, ptr, size, _, z4, z5⟩, _⟩ := blockAt (start := 191) (n := 7) trail pc
      (by decide +kernel) (by decide +kernel) headPath_proof
    have tag : (t.getX 8).toNat = 206 := (congrArg BitVec.toNat nr).trans rfl
    simp only [userBuffers, tag, ptr, size, z4, z5, bx, arena]
    decide +kernel
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, ⟨_, nr, _, ptr, size, _, z4, z5⟩, _⟩ := blockAt (start := 206) (n := 7) trail pc
      (by decide +kernel) (by decide +kernel) notFoundPath_proof
    have tag : (t.getX 8).toNat = 206 := (congrArg BitVec.toNat nr).trans rfl
    simp only [userBuffers, tag, ptr, size, z4, z5, bx, arena]
    decide +kernel
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _⟩ := blockAt (start := 217) (n := 2) trail pc
      (by decide +kernel) (by decide +kernel) closeClientArgs_proof
    have num : t.getX 8 = 57 := nr
    simp only [userBuffers, num]
    refine True.intro
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _, ptr, size, _⟩ := blockAt (start := 229) (n := 6) trail pc
      (by decide +kernel) (by decide +kernel) acceptArgs_proof
    have tag : (t.getX 8).toNat = 242 := (congrArg BitVec.toNat nr).trans rfl
    simp only [userBuffers, tag, ptr, size, bx, arena]
    decide +kernel
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _, _, _, ptr, _⟩ := blockAt (start := 244) (n := 8) trail pc
      (by decide +kernel) (by decide +kernel) addArgs_proof
    have tag : (t.getX 8).toNat = 21 := (congrArg BitVec.toNat nr).trans rfl
    simp only [userBuffers, tag, ptr, bx, arena]
    decide +kernel
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, ⟨_, nr, _⟩, _⟩ := blockAt (start := 267) (n := 1) trail pc
      (by decide +kernel) (by decide +kernel) overflowClose_proof
    have num : t.getX 8 = 57 := nr
    simp only [userBuffers, num]
    refine True.intro
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _, ptr, size, _⟩ := blockAt (start := 270) (n := 4) trail pc
      (by decide +kernel) (by decide +kernel) timerArgs_proof
    have tag : (t.getX 8).toNat = 63 := (congrArg BitVec.toNat nr).trans rfl
    simp only [userBuffers, tag, ptr, size, bx, arena]
    decide +kernel
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _, ptr, _⟩ := blockAt (start := 277) (n := 3) trail pc
      (by decide +kernel) (by decide +kernel) clockArgs_proof
    have tag : (t.getX 8).toNat = 113 := (congrArg BitVec.toNat nr).trans rfl
    simp only [userBuffers, tag, ptr, bx, arena]
    decide +kernel
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, ⟨_, nr, _, ptr, size, _, z4, z5⟩, _⟩ := blockAt (start := 308) (n := 7) trail pc
      (by decide +kernel) (by decide +kernel) chunkPath_proof
    have tag : (t.getX 8).toNat = 206 := (congrArg BitVec.toNat nr).trans rfl
    simp only [userBuffers, tag, ptr, size, z4, z5, bx, arena]
    decide +kernel
  have pc := atSite
  · have ⟨x, bx, _, _, nr, _⟩ := blockAt (start := 318) (n := 2) trail pc
      (by decide +kernel) (by decide +kernel) closeTickArgs_proof
    have num : t.getX 8 = 57 := nr
    simp only [userBuffers, num]
    refine True.intro

theorem classifyTrap : ∀ t, shapeAt t := by
  refine fun t trail water arena lit trap ↦ ?_
  have ⟨_, _, flags, mask, high⟩ := lit
  have sites := (checkedFetch trap).1.1
  simp only [trailCheck, Bool.and_eq_true] at sites
  have atSite := sites.2
  have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl
  simp only [test, Bool.not_true, Bool.false_or, trapBlocks, List.any_cons,
    List.any_nil, Bool.or_false, Bool.or_eq_true, beq_iff_eq] at atSite
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _, ptr, size, timeout, z4, sig, _⟩ := blockAt (start := 137) (n := 7) trail pc
      (by decide +kernel) (by decide +kernel) waitArgs_proof
    have tag : (t.getX 8).toNat = 22 := (congrArg BitVec.toNat nr).trans rfl
    have d : (t.getX 3).toNat = 4294967295 := (congrArg BitVec.toNat timeout).trans rfl
    simp only [request, tag, d, z4, sig, and_true, ↓reduceIte, osShape, ptr, size, bx, arena]
    refine ⟨rfl,rfl⟩
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _, ptr, size, _⟩ := blockAt (start := 167) (n := 4) trail pc
      (by decide +kernel) (by decide +kernel) readArgs_proof
    have tag : (t.getX 8).toNat = 63 := (congrArg BitVec.toNat nr).trans rfl
    simp only [request, tag, ptr, size, bx, arena, osShape]
    decide +kernel
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, ⟨_, nr, _, ptr, size, fl, z4, z5⟩, _⟩ := blockAt (start := 191) (n := 7) trail pc
      (by decide +kernel) (by decide +kernel) headPath_proof
    have tag : (t.getX 8).toNat = 206 := (congrArg BitVec.toNat nr).trans rfl
    have d : (t.getX 3).toNat = 16448 := (congrArg BitVec.toNat fl).trans rfl
    simp only [request, tag, d, z4, z5, and_true, ↓reduceIte, osShape]
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, ⟨_, nr, _, ptr, size, fl, z4, z5⟩, _⟩ := blockAt (start := 206) (n := 7) trail pc
      (by decide +kernel) (by decide +kernel) notFoundPath_proof
    have tag : (t.getX 8).toNat = 206 := (congrArg BitVec.toNat nr).trans rfl
    have d : (t.getX 3).toNat = 16448 := (congrArg BitVec.toNat fl).trans rfl
    simp only [request, tag, d, z4, z5, and_true, ↓reduceIte, osShape]
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _⟩ := blockAt (start := 217) (n := 2) trail pc
      (by decide +kernel) (by decide +kernel) closeClientArgs_proof
    have tag : (t.getX 8).toNat = 57 := (congrArg BitVec.toNat nr).trans rfl
    simp only [request, tag, osShape]
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _, ptr, size, mode, mem⟩ := blockAt (start := 229) (n := 6) trail pc
      (by decide +kernel) (by decide +kernel) acceptArgs_proof
    have tag : (t.getX 8).toNat = 242 := (congrArg BitVec.toNat nr).trans rfl
    simp only [bx, arena, ← mem] at mode
    have f : read32 t.mem (268435456 + 1176) = 526336 := (wordAt_eq t 268436632 (by decide +kernel)).symm.trans flags
    have m : (t.getX 3).toNat = 526336 := (congrArg BitVec.toNat (mode.trans (congrArg (BitVec.setWidth 64) f))).trans rfl
    have p : (t.getX 1).toNat = 0 := (congrArg BitVec.toNat ptr).trans rfl
    have n : (t.getX 2).toNat = 0 := (congrArg BitVec.toNat size).trans rfl
    simp only [request, tag, p, n, m, and_true, ↓reduceIte, osShape]
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _, op, arg, ptr, fd, mem⟩ := blockAt (start := 244) (n := 8) trail pc
      (by decide +kernel) (by decide +kernel) addArgs_proof
    have tag : (t.getX 8).toNat = 21 := (congrArg BitVec.toNat nr).trans rfl
    simp only [bx, arena] at ptr mem
    have d : (t.getX 3).toNat = 268436688 := (congrArg BitVec.toNat ptr).trans rfl
    have data := addData water pc fd arg mem
    have one : (t.getX 1).toNat = 1 := (congrArg BitVec.toNat op).trans rfl
    simp only [request, tag, one, d, Nat.reduceAdd, mask, high, data, and_true, ↓reduceIte, osShape]
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, ⟨_, nr, _⟩, _⟩ := blockAt (start := 267) (n := 1) trail pc
      (by decide +kernel) (by decide +kernel) overflowClose_proof
    have tag : (t.getX 8).toNat = 57 := (congrArg BitVec.toNat nr).trans rfl
    simp only [request, tag, osShape]
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, _, ptr, size, _⟩ := blockAt (start := 270) (n := 4) trail pc
      (by decide +kernel) (by decide +kernel) timerArgs_proof
    have tag : (t.getX 8).toNat = 63 := (congrArg BitVec.toNat nr).trans rfl
    simp only [request, tag, ptr, size, bx, arena, osShape]
    decide +kernel
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, _, nr, clock, ptr, _⟩ := blockAt (start := 277) (n := 3) trail pc
      (by decide +kernel) (by decide +kernel) clockArgs_proof
    have tag : (t.getX 8).toNat = 113 := (congrArg BitVec.toNat nr).trans rfl
    have z : (t.getX 0).toNat = 0 := (congrArg BitVec.toNat clock).trans rfl
    simp only [request, tag, z, ↓reduceIte, osShape, ptr, bx, arena]
    refine rfl
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have ⟨x, bx, _, ⟨_, nr, _, ptr, size, fl, z4, z5⟩, _⟩ := blockAt (start := 308) (n := 7) trail pc
      (by decide +kernel) (by decide +kernel) chunkPath_proof
    have tag : (t.getX 8).toNat = 206 := (congrArg BitVec.toNat nr).trans rfl
    have d : (t.getX 3).toNat = 16448 := (congrArg BitVec.toNat fl).trans rfl
    simp only [request, tag, d, z4, z5, and_true, ↓reduceIte, osShape]
  have pc := atSite
  · have ⟨x, bx, _, _, nr, _⟩ := blockAt (start := 318) (n := 2) trail pc
      (by decide +kernel) (by decide +kernel) closeTickArgs_proof
    have tag : (t.getX 8).toNat = 57 := (congrArg BitVec.toNat nr).trans rfl
    simp only [request, tag, osShape]
theorem replyFrame_proof : replyFrame := frameBridge classifyTrap

theorem fixedAccess_proof : fixedAccess := by
  refine fun ep n fs ws s tr t start base h ↦ ?_
  have trail := trailInv _ t (projectPrefix ep n fs ws s tr t 0 start h).2
  have arena : t.getX 27#5 = 0x10000000#64 := (prefixBases_proof ep n fs ws s tr t h).2.trans base
  refine ⟨fun pc ↦ ?_, fun pc ↦ ?_, fun pc ↦ ?_⟩
  · have ⟨_, _, _, idx⟩ := blockAt (start := 229) (n := 4) trail pc
      (by decide +kernel) (by decide +kernel) acceptIndex_proof
    have here : t.pc = 0x40048c#64 := pc
    refine ⟨fun i hi ↦ ⟨by omega, by omega⟩, ?_⟩
    simp only [step_eq, here, word233, stepAt, stepInst, exec_ldrW, exec_strW,
      spMisaligned_eq, BitVec.reduceEq, Bool.false_and, Bool.false_eq_true, ↓reduceIte,
      getXSP_eq, arena, idx, loopEnv_allow]
    refine ⟨_, rfl⟩
  · have ⟨_, _, _, idx⟩ := blockAt (start := 244) (n := 2) trail pc
      (by decide +kernel) (by decide +kernel) addIndex_proof
    have here : t.pc = 0x4004c0#64 := pc
    refine ⟨fun i hi ↦ ⟨by omega, by omega⟩, ?_⟩
    simp only [step_eq, here, word246, stepAt, stepInst, exec_ldrW, exec_strW,
      spMisaligned_eq, BitVec.reduceEq, Bool.false_and, Bool.false_eq_true, ↓reduceIte,
      getXSP_eq, arena, idx, loopEnv_allow]
    refine ⟨_, rfl⟩
  · have ⟨_, _, _, idx⟩ := blockAt (start := 287) (n := 1) trail pc
      (by decide +kernel) (by decide +kernel) renderIndex_proof
    have here : t.pc = 0x400568#64 := pc
    refine ⟨fun i hi ↦ ⟨by omega, by omega⟩, ?_⟩
    simp only [step_eq, here, word288, stepAt, stepInst, exec_ldrW, exec_strW,
      spMisaligned_eq, BitVec.reduceEq, Bool.false_and, Bool.false_eq_true, ↓reduceIte,
      getXSP_eq, arena, idx, loopEnv_allow]
    refine ⟨_, rfl⟩
