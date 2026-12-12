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

def sameModes (m n : Mem) : Prop :=
  ∀ f, f < 43064 → slotMode n f = slotMode m f

theorem modesByByte {s t : State}
    (h : ∀ f, f < 43064 → ∀ i, i < 4 →
      t.byteAt (268443648+16*f+i) = s.byteAt (268443648+16*f+i)) : sameModes s.mem t.mem := by
  refine fun f hf ↦ ?_
  have small : 268443648 + 16*f + 4 ≤ 2^64 := by omega
  have e : t.wordAt (268443648+16*f) = s.wordAt (268443648+16*f) := by
    have z : t.byteAt (268443648+16*f) = s.byteAt (268443648+16*f) := h f hf 0 (by omega)
    simp only [State.wordAt, h f hf 3 (by omega), h f hf 2 (by omega), h f hf 1 (by omega), z]
  simp only [wordAt_eq _ _ small] at e
  refine congrArg BitVec.toNat e

theorem sameMemory {s t : State} (e : t.mem = s.mem) : unchanged s t := by
  refine fun a _ ↦ ?_
  simp only [State.byteAt, e]

def untouched (s t : State) : Prop := unchanged s t ∧ sameModes s.mem t.mem

theorem idleMemory {s t : State} (e : t.mem = s.mem) : untouched s t := by
  refine ⟨sameMemory e, fun f _ ↦ ?_⟩
  simp only [e]

theorem kernelOutside {s t : State} {n : Nat}
    (outside : ∀ i : BitVec 64, i.toNat < (s.getX 1).toNat ∨ (s.getX 1).toNat + n ≤ i.toNat →
      t.mem i = s.mem i)
    (disjoint : ∀ a, constantByte a → a < (s.getX 1).toNat ∨ (s.getX 1).toNat + n ≤ a)
    (bounded : (s.getX 1).toNat + n ≤ 268443648) : untouched s t := by
  refine ⟨fun a ha ↦ ?_, modesByByte (fun f hf i hi ↦ ?_)⟩
  · have e := disjoint a ha
    simp only [constantByte] at ha
    have small : a < 2^64 := by omega
    simp only [State.byteAt, small, ↓reduceIte]
    refine outside _ ?_
    simp only [BitVec.toNat_ofNat, Nat.mod_eq_of_lt small, e]
  have small : 268443648 + 16*f + i < 2^64 := by omega
  simp only [State.byteAt, small, ↓reduceIte]
  refine outside _ (.inr ?_)
  simp only [BitVec.toNat_ofNat, Nat.mod_eq_of_lt small]
  omega

theorem replyUntouched {s t : State} {fs ws ev} (shape : osShape (s.getX 1).toNat (request s))
    (h : svc fs ws s ev t) : untouched s t := by
  have k := h.2.2.1
  cases c : request s <;> cases r : ev.ret <;>
    simp only [kernelReply, c, r, kernelStep, osShape, Bool.and_eq_true, decide_eq_true_eq] at k shape <;> first
    | refine False.elim shape
    | refine False.elim k.2
    | refine False.elim (Bool.false_ne_true k.1)
    | refine idleMemory k.2
    | refine idleMemory k.2.2.2
    | refine idleMemory k.2.2
    | (refine kernelOutside k.2.2.2.1 ?_ (by omega); refine fun a ha ↦ ?_; simp only [constantByte] at ha; omega)
    | (refine kernelOutside k.2.1 ?_ (by omega); refine fun a ha ↦ ?_; simp only [constantByte] at ha; omega)
    | (refine kernelOutside k.2.2.1 ?_ (by omega); refine fun a ha ↦ ?_; simp only [constantByte] at ha; omega)

theorem replySafe {s t : State} {fs ws ev} (shape : osShape (s.getX 1).toNat (request s))
    (h : svc fs ws s ev t) : unchanged s t := (replyUntouched shape h).1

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

-- A negative errno must fail the signed W test; successful lengths are
-- bounded in the full X register, which is what the caller copies.
def positiveBound (x : BitVec 64) (n : Nat) : Prop :=
  0 ≤ (x.setWidth 32).toInt → x.toNat ≤ n

def onPositive (s : State) (n : Nat) : Prop :=
  ¬ conditionHolds 13#4 s.nzcv = true → 0 < (s.getX 0#5).toNat ∧ (s.getX 0#5).toNat ≤ n

theorem pastZero {x : BitVec 64}
    (h : ¬ conditionHolds 13#4 (addWithCarry (x.setWidth 32) 0xffffffff#32 true).2 = true) :
    0 < x.toNat := by
  refine Nat.pos_of_ne_zero (fun z ↦ h ?_)
  have eq : x = 0#64 := BitVec.eq_of_toNat_eq z
  cases eq
  decide +kernel

theorem notLE {w : BitVec 32}
    (h : ¬ conditionHolds 13#4 (addWithCarry w 0xffffffff#32 true).2 = true) : 0 ≤ w.toInt := by
  have le : ∀ f : Flags, conditionHolds 11#4 f = true → conditionHolds 13#4 f = true := by
    refine fun ⟨n,z,c,v⟩ ↦ ?_
    cases n <;> cases z <;> cases c <;> cases v <;> decide +kernel
  have bad : ¬ w.toInt < 0 := by
    refine fun lt ↦ h (le _ ?_)
    simp only [cmpw0_lt, lt]
  omega

theorem errnoBound (e n : Nat) (lo : 0 < e) (hi : e ≤ 4095) :
    positiveBound (resultX (.err e)) n := by
  refine fun h ↦ ?_
  have sign := toInt_cases32 ((resultX (.err e)).setWidth 32)
  have top := ((resultX (.err e)).setWidth 32).isLt
  have big : 2147483648 ≤ ((resultX (.err e)).setWidth 32).toNat := by
    simp only [resultX, BitVec.toNat_setWidth, BitVec.toNat_neg, BitVec.toNat_ofNat]
    omega
  omega

theorem waitBound {s t : State} {fs ws ev} (os : svc fs ws s ev t)
    (trail : Trail s) (pc : s.pc = pcAt 144) (args : waitArgs) :
    positiveBound (t.getX 0#5) 64 := by
  have ⟨x, _, _, _, nr, _, _, size, timeout, mask, sig, _⟩ :=
    blockAt (start := 137) (n := 7) trail pc (by decide +kernel) (by decide +kernel) args
  have call : request s = .epollWait (s.getX 0).toNat 64 := by
    have d : (s.getX 3).toNat = 4294967295 := (congrArg BitVec.toNat timeout).trans rfl
    have tag : (s.getX 8).toNat = 22 := (congrArg BitVec.toNat nr).trans rfl
    simp only [request, tag, d, mask, sig, size, and_true, ↓reduceIte]
    refine rfl
  have x0 : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  have k := os.2.2.1
  simp only [x0]
  cases r : ev.ret <;> simp only [kernelReply, call, r, kernelStep, Bool.and_eq_true, decide_eq_true_eq] at k
  · cases k.1
  · cases k.1
  · refine fun _ ↦ ?_; simp only [resultX, BitVec.toNat_ofNat]; omega
  · cases k.1
  · refine errnoBound _ _ k.2.1 k.2.2.1

theorem readBound {s t : State} {fs ws ev} (os : svc fs ws s ev t)
    (trail : Trail s) (pc : s.pc = pcAt 171) (args : readArgs) :
    positiveBound (t.getX 0#5) 4096 := by
  have ⟨x, _, _, _, nr, _, _, size, _⟩ :=
    blockAt (start := 167) (n := 4) trail pc (by decide +kernel) (by decide +kernel) args
  have call : request s = .read (s.getX 0).toNat 4096 := by simp only [request, nr, size]; refine rfl
  have x0 : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  have k := os.2.2.1
  simp only [x0]
  cases r : ev.ret <;> simp only [kernelReply, call, r, kernelStep, decide_eq_true_eq] at k
  · cases k.1
  · refine fun _ ↦ ?_; simp only [resultX, BitVec.toNat_ofNat]; omega
  · cases k.1
  · cases k.1
  · refine errnoBound _ _ k.2.1 k.2.2.1

def ifDifferent (s : State) (i j : Nat) : Prop :=
  ¬ conditionHolds 0#4 s.nzcv = true → s.xn i ≠ s.xn j

def ifBelow (s : State) : Prop :=
  ¬ conditionHolds 2#4 s.nzcv = true → (s.getX 10#5).toNat < (s.getX 25#5).toNat

def slotRange (s : State) : Prop :=
  268443648 ≤ (s.getX 12#5).toNat ∧ (s.getX 12#5).toNat + 16 ≤ 269496320

def permitted : Option Access → Prop
  | none => True
  | some a => 268435456 ≤ a.addr.toNat ∧ a.addr.toNat + a.bytes ≤ 269496320 ∧
    (a.store = true → 268443648 ≤ a.addr.toNat ∨ (a.addr.toNat = 268436696 ∧ a.bytes = 4))

theorem cpuFrame {s t : State} {a : Option Access}
    (ok : IlkLean.A64.step loopEnv s = .ok (t,a)) (safe : permitted a) : unchanged s t := by
  have ⟨_, _, he⟩ := step_ok ok
  refine fun n hn ↦ ?_
  simp only [constantByte] at hn
  have small : n < 2^64 := by omega
  simp only [State.byteAt, small, ↓reduceIte]
  refine exec_mem he _ (fun ac eq st hit ↦ ?_)
  cases eq
  have ⟨_, _, atAddr⟩ := safe
  have loc := atAddr st
  simp only [Access.touches, BitVec.toNat_sub, BitVec.toNat_ofNat, Nat.mod_eq_of_lt small] at hit
  omega

def contextAt (s : State) : Prop :=
  s.getX 26#5 = 268443648#64 ∧ s.getX 27#5 = 268435456#64 ∧
  269496320 ≤ s.sp.toNat ∧ literals s ∧ Water s ∧ Trail s

def Located (N : Nat → State → Prop) (s : State) : Prop :=
  ∃ i, (137 ≤ i ∧ i < 324) ∧ s.pc = pcAt i ∧ N i s

def Transfer (N : Nat → State → Prop) (s : State) : Prop :=
  (∀ t a, IlkLean.A64.step loopEnv s = .ok (t,a) → permitted a ∧ Located N t) ∧
  (∀ t w, fetch loopEnv s.pc = some w → boundary s t w → unchanged s t ∧ Located N t) ∧
  (∀ fs ws ev t, svc fs ws s ev t → Located N t)

def Row (N : Nat → State → Prop) (i : Nat) : Prop :=
  ∀ s, s.pc = pcAt i → contextAt s → N i s → Transfer N s

-- When both successors need the same bounds, the flags need not be reduced.
theorem cmpOnly {s t : State} {a : Option Access} {sh imm r rd}
    (h : exec (.subsImmW sh imm r rd) s = .ok (t,a)) :
    ∃ v f, ((s.setW rd v).setFlags f).next = t ∧ a = none := by
  simp only [exec_subsImmW] at h
  cases h
  refine ⟨_, _, rfl, rfl⟩

theorem normalRow {N : Nat → State → Prop} {s : State} {w : BitVec 32} {i : Inst}
    (f : fetch loopEnv s.pc = some w) (d : decode w = i)
    (no : (w == 0xd4000001 || externalWord w) = false)
    (step' : ∀ t a, exec i s = .ok (t,a) → permitted a ∧ Located N t) : Transfer N s := by
  refine ⟨fun t a h ↦ ?_, fun t v hv b ↦ ?_, fun fs ws ev t os ↦ ?_⟩
  · have ⟨v, hv, he⟩ := step_ok h
    have e := Option.some.inj (hv.symm.trans f)
    simp only [e, d] at he
    refine step' t a he
  · have e := Option.some.inj (f.symm.trans hv)
    cases e
    simp only [boundary] at b
    split at b <;> first | cases no | cases b
  · have e := Option.some.inj (f.symm.trans os.1)
    cases e
    cases no

theorem svcRegs {s t : State} {fs ws ev} (os : svc fs ws s ev t)
    (r : BitVec 5) (ne : r ≠ 0) : t.getX r = s.getX r := by
  refine (congrArg (fun u : State => u.getX r) os.2.2.2).trans ?_
  simp only [resume, getX_set, ne, ↓reduceIte]

theorem trapRow {N : Nat → State → Prop} {s : State} (f : atTrap s)
    (next : ∀ fs ws ev t, svc fs ws s ev t → Located N t) : Transfer N s := by
  refine ⟨fun t a h ↦ ?_, fun t w hw b ↦ ?_, next⟩
  · simp only [IlkLean.A64.step, show fetch loopEnv s.pc = some 0xd4000001 from f] at h
    cases h
  · have eq := Option.some.inj (hw.symm.trans f)
    cases eq
    cases b

theorem externalRow {N : Nat → State → Prop} {s : State} {w : BitVec 32}
    (f : fetch loopEnv s.pc = some w) (d : decode w = .unsupported w) (ne : w ≠ 0xd4000001)
    (next : ∀ t, boundary s t w → unchanged s t ∧ Located N t) : Transfer N s := by
  refine ⟨fun t a h ↦ ?_, fun t v hv b ↦ ?_, fun _ _ _ _ os ↦ ?_⟩
  · simp only [IlkLean.A64.step, f, d, exec] at h
    cases h
  · have eq := Option.some.inj (hv.symm.trans f)
    cases eq
    refine next t b
  · refine absurd (Option.some.inj (f.symm.trans os.1)) ne

def afterBL (s t : State) (j : Nat) : Prop :=
  unchanged s t ∧ t.pc = pcAt j ∧ t.getX 22#5 = s.getX 22#5 ∧
    t.getX 23#5 = s.getX 23#5 ∧ t.getX 28#5 = s.getX 28#5 ∧
    t.getX 24#5 = s.getX 24#5 ∧ t.getX 25#5 = s.getX 25#5 ∧ sameModes s.mem t.mem

theorem parseReturn {s t : State} (pc : s.pc = pcAt 183) (sp : 269496320 ≤ s.sp.toNat)
    (lit : literals s) (client : (s.xn 28).toNat < 43064) (len : (s.xn 3).toNat ≤ 4096)
    (st : (s.xn 0).toNat = 268443652 + 16 * (s.xn 28).toNat)
    (val : (s.xn 1).toNat = 268443656 + 16 * (s.xn 28).toNat)
    (buf : (s.xn 2).toNat = 268439552) (call : boundary s t 0x94000090) : afterBL s t 184 := by
  have c := parseProgress_proof s _ sp lit.1 client st val buf len
  simp only [boundary, bodyRun, pc] at call
  have ⟨k, log, ret⟩ := call
  have ⟨_, e, _, regs, fp, _⟩ := c.2 k t log ret
  refine ⟨fun a ha ↦ ?_, e, regs 22 (by omega) (by omega), regs 23 (by omega) (by omega),
    regs 28 (by omega) (by omega), regs 24 (by omega) (by omega), regs 25 (by omega) (by omega),
    modesByByte (fun f hf i hi ↦ ?_)⟩
  · simp only [constantByte] at ha
    refine fp.2.2 a (fun h ↦ ?_) (fun h ↦ ?_) <;> simp only [tick.parse.within] at h <;> omega
  · refine fp.2.2 _ (fun h ↦ ?_) (fun h ↦ ?_) <;> simp only [tick.parse.within] at h <;> omega

theorem countReturn {s t : State} (pc : s.pc = pcAt 284) (sp : 269496320 ≤ s.sp.toNat)
    (tbl : (s.xn 0).toNat = 268443648) (out : (s.xn 1).toNat = 268436480)
    (count : (s.xn 2).toNat ≤ 43064) (call : boundary s t 0x9400009d) : afterBL s t 285 := by
  have c := countProgress_proof s sp tbl out count
  simp only [boundary, bodyRun, pc] at call
  have ⟨k, log, ret⟩ := call
  have ⟨_, e, _, regs, fp, _⟩ := c.2 k t log ret
  refine ⟨fun a ha ↦ fp.2.2 a (fun h ↦ ?_), e, regs 22 (by omega) (by omega),
    regs 23 (by omega) (by omega), regs 28 (by omega) (by omega), regs 24 (by omega) (by omega),
    regs 25 (by omega) (by omega), modesByByte (fun f hf i hi ↦ fp.2.2 _ (fun h ↦ ?_))⟩
  · simp only [constantByte, tick.slots.within] at ha h
    omega
  · simp only [tick.slots.within] at h
    omega

theorem renderReturn {s t : State} (pc : s.pc = pcAt 289) (sp : 269496320 ≤ s.sp.toNat)
    (lit : literals s) (dest : (s.xn 0).toNat = 268436544) (call : boundary s t 0x9400006f) :
    afterBL s t 290 := by
  have c := renderProgress_proof s sp lit.2.1 dest
  simp only [boundary, bodyRun, pc] at call
  have ⟨k, log, ret⟩ := call
  have ⟨_, e, _, regs, fp, _⟩ := c.2 k t log ret
  refine ⟨fun a ha ↦ fp.2.2 a (fun h ↦ ?_), e, regs 22 (by omega) (by omega),
    regs 23 (by omega) (by omega), regs 28 (by omega) (by omega), regs 24 (by omega) (by omega),
    regs 25 (by omega) (by omega), modesByByte (fun f hf i hi ↦ fp.2.2 _ (fun h ↦ ?_))⟩
  · simp only [constantByte, tick.render.within] at ha h
    omega
  · simp only [tick.render.within] at h
    omega

def covers (N : Nat → State → Prop) (lo hi : Nat) : Prop :=
  ∀ i, lo ≤ i → i < hi → Row N i

theorem singleRow {N : Nat → State → Prop} {i : Nat} (row : Row N i) : covers N i (i+1) := by
  refine fun j lo hi ↦ ?_
  have eq : j = i := by omega
  cases eq
  refine row

theorem joinRows {N : Nat → State → Prop} {i j k : Nat} (left : covers N i j)
    (right : covers N j k) : covers N i k := by
  refine fun m lo hi ↦ (Decidable.em (m < j)).elim (fun l ↦ left _ lo l) (fun h ↦ right _ (by omega) hi)

theorem locate {N : Nat → State → Prop} {s : State} {i : Nat} (loc : Located N s)
    (pc : s.pc = pcAt i) (small : i < 324) : N i s := by
  have ⟨j, bounds, e, inv⟩ := loc
  have a := congrArg BitVec.toNat (e.symm.trans pc)
  simp only [pcAt, BitVec.toNat_ofNat] at a
  have eq : j = i := by omega
  cases eq
  refine inv

def Active (N : Nat → State → Prop) (s : State) : Prop := contextAt s ∧ Located N s

theorem transferAt {N : Nat → State → Prop} (rows : covers N 137 324) {s : State}
    (b : Active N s) : Transfer N s := by
  have ⟨i, bounds, pc, inv⟩ := b.2
  refine rows i bounds.1 bounds.2 s pc b.1 inv

theorem nextActive {N : Nat → State → Prop} {s u : State} {ep n : Nat} {fs ws tr}
    (b : Active N s) (reach : reachablePC n s) (run' : prefixRun ep 1 fs ws s tr u)
    (ok : unchanged s u) (loc : Located N u) : Active N u := by
  have ⟨table, arena, sp, lit, water, _⟩ := b.1
  have ⟨bt, ba⟩ := keepBases ep 1 fs ws s tr u run'
  have su := keepSP ep 1 fs ws s tr u run'
  refine ⟨⟨bt.trans table, ba.trans arena, ?_, carryLiterals ok lit, waterRun ep 1 fs ws s tr u water run',
    trailInv _ _ (projectPrefix ep 1 fs ws s tr u n reach run').2⟩, loc⟩
  simp only [su, sp]

theorem throughPrefix {N : Nat → State → Prop} (rows : covers N 137 324)
    (shape : ∀ t, shapeAt t) (ep : Nat) : ∀ n fs ws s tr t i, reachablePC i s → Active N s →
    prefixRun ep n fs ws s tr t → unchanged s t ∧ Active N t
  | 0, _, _, _, _, _, _, _, b, h => by
    have ⟨_, e⟩ := h
    cases e
    refine ⟨fun _ _ ↦ rfl, b⟩
  | n+1, fs, ws, s, tr, t, i, reach, b, h => by
    have ⟨cpu, ext, trap⟩ := transferAt rows b
    have ⟨u, move⟩ := h
    have compose : ∀ ds watches rest events, prefixRun ep 1 fs ws s events u →
        prefixRun ep n ds watches u rest t → unchanged s u → Located N u → unchanged s t ∧ Active N t := by
      refine fun ds watches rest events one tail ok loc ↦ ?_
      have active := nextActive b reach one ok loc
      have next := (projectPrefix ep 1 fs ws s events u i reach one).2
      have ⟨frame, state⟩ := throughPrefix rows shape ep n ds watches u rest t _ next active tail
      refine ⟨fun a ha ↦ (frame a ha).trans (ok a ha), state⟩
    cases move with
    | inl inner =>
      have one : prefixRun ep 1 fs ws s [] u := ⟨u, .inl ⟨inner.1, rfl, rfl⟩⟩
      cases inner.1 with
      | inl step' =>
        have ⟨a, hs⟩ := step'
        have ⟨safe, loc⟩ := cpu u a hs
        refine compose _ _ _ _ one inner.2 (cpuFrame hs safe) loc
      | inr call =>
        have ⟨w,f,he⟩ := call
        have ⟨frame, loc⟩ := ext u w f he
        refine compose _ _ _ _ one inner.2 frame loc
    | inr os =>
      have ⟨ev, rest, _, hs, tail⟩ := os
      have one : prefixRun ep 1 fs ws s [ev] u := ⟨u, .inr ⟨ev, [], rfl, hs, rfl, rfl⟩⟩
      have ⟨_, arena, _, lit, water, trail⟩ := b.1
      have frame := replySafe (shape s trail water arena lit hs.1) hs
      refine compose _ _ _ _ one tail frame (trap fs ws ev u hs)

theorem startIndex {N : Nat → State → Prop} (rows : covers N 137 324)
    (shape : ∀ t, shapeAt t) (init : ∀ s, N 137 s) {ep n fs ws s tr t}
    (setup : ready s) (h : prefixRun ep n fs ws s tr t) : unchanged s t ∧ Active N t := by
  have ⟨start, zero, table, arena, sp, lit⟩ := setup
  have z : s.getX 25#5 = 0#64 := zero
  have w : Water s := by simp only [Water, start, z]; refine ⟨by decide +kernel, True.intro⟩
  refine throughPrefix rows shape ep n fs ws s tr t 0 start
    ⟨⟨table, arena, sp, lit, w, trailInv 0 s start⟩, 137, by decide +kernel, start, init s⟩ h

theorem snocOpen (ev : IlkLean.Linux.Step) : ∀ (h : Trace) fs,
    openAfter fs (h ++ [ev]) = stepOpen (openAfter fs h) ev
  | [], _ => rfl
  | _ :: h, _ => snocOpen ev h _

theorem snocHistory (ev : IlkLean.Linux.Step) (f : Nat) : ∀ h : Trace,
    afterAccept f (h ++ [ev]) =
      if ev.acceptedAs f then some [] else (afterAccept f h).map (fun xs => xs ++ [ev])
  | [] => by cases e : ev.acceptedAs f <;> simp only [afterAccept, List.nil_append, e, ↓reduceIte] <;> refine rfl
  | x :: xs => by
    have ih := snocHistory ev f xs
    cases a : afterAccept f xs <;> cases b : ev.acceptedAs f <;> cases c : x.acceptedAs f <;>
      simp only [List.cons_append, afterAccept, ih, a, b, c, ↓reduceIte, Option.map] <;> refine rfl

theorem snocConn (ev : IlkLean.Linux.Step) (f : Nat) (h : Trace) :
    isConn (h ++ [ev]) f = (ev.acceptedAs f || (isConn h f && !ev.closes f)) := by
  cases a : afterAccept f h <;> cases b : ev.acceptedAs f <;>
    simp only [isConn, snocHistory, a, b, ↓reduceIte, Option.map, List.any_append,
      List.any_cons, List.any_nil, Bool.or_false, Bool.not_or, Bool.false_or, Bool.true_or, Bool.false_and,
      Bool.false_eq_true, Bool.not_false]

-- Constructive Nat-specific erase facts: the generic filter/erase bridge
-- in Lean 4.34 uses classical decidability.
theorem selfNat (x : Nat) : (x == x) = true := decide_eq_true (Eq.refl x)

theorem neqBool {f g : Nat} (ne : f ≠ g) : (f == g) = false := by
  cases e : f == g
  · refine rfl
  · refine False.elim (ne (eq_of_beq e))

theorem eraseOther {g f : Nat} (ne : g ≠ f) : ∀ xs : List Nat, g ∈ xs.erase f ↔ g ∈ xs
  | [] => Iff.rfl
  | x :: xs => by
    refine (Decidable.em (x = f)).elim (fun e ↦ ?_) (fun h ↦ ?_)
    · cases e
      simp only [List.erase_cons, selfNat, ↓reduceIte, List.mem_cons, ne, false_or]
    · simp only [List.erase_cons, neqBool h, Bool.false_eq_true, ↓reduceIte, List.mem_cons, eraseOther ne xs]

theorem eraseSize (f : Nat) : ∀ xs : List Nat, f ∈ xs → (xs.erase f).length + 1 = xs.length
  | [], h => nomatch h
  | x :: xs, mem => by
    refine (Decidable.em (x = f)).elim (fun e ↦ ?_) (fun h ↦ ?_)
    · cases e
      simp only [List.erase_cons, selfNat, ↓reduceIte, List.length_cons]
    · have tail := (List.mem_cons.mp mem).resolve_left (Ne.symm h)
      simp only [List.erase_cons, neqBool h, Bool.false_eq_true, ↓reduceIte, List.length_cons, eraseSize f xs tail]

theorem absentErase (f : Nat) : ∀ {fs : List Nat}, fs.Nodup → f ∉ fs.erase f
  | [], _ => fun h ↦ nomatch h
  | x :: xs, nd => by
    have ⟨out, rest⟩ := List.nodup_cons.mp nd
    refine (Decidable.em (x = f)).elim (fun e ↦ ?_) (fun h ↦ ?_)
    · cases e
      simp only [List.erase_cons, selfNat, ↓reduceIte]
      refine out
    · simp only [List.erase_cons, neqBool h, Bool.false_eq_true, ↓reduceIte, List.mem_cons]
      refine fun a ↦ a.elim (Ne.symm h) (absentErase f rest)

theorem filteredErase (p : Nat → Bool) (f : Nat) : ∀ xs : List Nat, xs.Nodup →
    (xs.filter p).erase f = (xs.erase f).filter p
  | [], _ => rfl
  | x :: xs, nd => by
    have ⟨out, rest⟩ := List.nodup_cons.mp nd
    refine (Decidable.em (x = f)).elim (fun e ↦ ?_) (fun h ↦ ?_)
    · cases e
      cases a : p f <;> simp only [List.erase_cons, selfNat, ↓reduceIte, List.filter_cons, a, Bool.false_eq_true]
      refine List.erase_of_not_mem (fun mem ↦ out (List.mem_filter.mp mem).1)
    · cases a : p x <;> simp only [List.erase_cons, neqBool h, Bool.false_eq_true, ↓reduceIte,
        List.filter_cons, a, filteredErase p f xs rest]

def soundFD (fs : List Nat) (h : Trace) : Prop :=
  fs.Nodup ∧ ∀ f, isConn h f = true → f ∈ fs

theorem nextFD {fs h} (ok : soundFD fs h) (ev : IlkLean.Linux.Step)
    (k : kernelStep fs ev = true) :
    soundFD (stepOpen fs ev) (h ++ [ev]) ∧
    (stepOpen fs ev).filter (isConn (h ++ [ev])) = stepOpen (fs.filter (isConn h)) ev := by
  have ⟨nd, sub⟩ := ok
  have idle : stepOpen fs ev = fs → stepOpen (fs.filter (isConn h)) ev = fs.filter (isConn h) →
      (∀ f, ev.acceptedAs f = false) → (∀ f, ev.closes f = false) →
      soundFD (stepOpen fs ev) (h ++ [ev]) ∧
      (stepOpen fs ev).filter (isConn (h ++ [ev])) = stepOpen (fs.filter (isConn h)) ev := by
    refine fun a b c d ↦ ?_
    have eq : isConn (h ++ [ev]) = isConn h := by
      refine funext fun f ↦ ?_
      simp only [snocConn, c, d, Bool.not_false, Bool.and_true, Bool.false_or]
    simp only [soundFD, a, b, eq]
    refine ⟨⟨nd, sub⟩, True.intro⟩
  have shut : ∀ f r, ev = ⟨.close f,r⟩ →
      soundFD (stepOpen fs ev) (h ++ [ev]) ∧
      (stepOpen fs ev).filter (isConn (h ++ [ev])) = stepOpen (fs.filter (isConn h)) ev := by
    refine fun f r eq ↦ ?_
    cases eq
    simp only [stepOpen, filteredErase _ f fs nd]
    refine ⟨⟨nd.erase f, fun g live ↦ ?_⟩, List.filter_congr (fun g mem ↦ ?_)⟩
    · simp only [snocConn, Step.acceptedAs, Step.closes, Bool.false_or, Bool.and_eq_true,
        Bool.not_eq_true'] at live
      have ne : g ≠ f := by
        refine fun e ↦ ?_
        cases e
        refine Bool.false_ne_true (live.2.symm.trans (selfNat _))
      refine (eraseOther ne fs).mpr (sub g live.1)
    · have ne : f ≠ g := fun e ↦ absentErase f nd (e.symm ▸ mem)
      simp only [snocConn, Step.acceptedAs, Step.closes, neqBool ne,
        Bool.not_false, Bool.and_true, Bool.false_or]
  have fresh : ∀ l f, ev = ⟨.accept4 l,.ok f⟩ →
      soundFD (stepOpen fs ev) (h ++ [ev]) ∧
      (stepOpen fs ev).filter (isConn (h ++ [ev])) = stepOpen (fs.filter (isConn h)) ev := by
    refine fun l f eq ↦ ?_
    cases eq
    have new : f ∉ fs := fun mem ↦ Bool.false_ne_true (by
      simp only [kernelStep, List.contains_iff_mem.mpr mem, Bool.not_true] at k; refine k)
    simp only [stepOpen, List.filter_cons, snocConn, Step.acceptedAs, Step.closes,
      selfNat, Bool.true_or, ↓reduceIte]
    refine ⟨⟨List.nodup_cons.mpr ⟨new, nd⟩, fun g live ↦ ?_⟩, congrArg (List.cons f) (List.filter_congr ?_)⟩
    · simp only [snocConn, Step.acceptedAs, Step.closes, Bool.or_eq_true, beq_iff_eq,
        Bool.not_false, Bool.and_true] at live
      refine List.mem_cons.mpr (live.elim (fun e ↦ .inl e.symm) (fun a ↦ .inr (sub g a)))
    · refine fun g mem ↦ ?_
      have ne : f ≠ g := fun e ↦ new (e.symm ▸ mem)
      simp only [snocConn, Step.acceptedAs, Step.closes, neqBool ne,
        Bool.not_false, Bool.and_true, Bool.false_or]
  cases ev with
  | mk c r =>
    cases c <;> cases r <;> first
      | refine idle rfl rfl (fun _ ↦ rfl) (fun _ ↦ rfl)
      | refine shut _ _ rfl
      | refine fresh _ _ rfl

theorem runFD : ∀ tr fs h, soundFD fs h → kernelOk fs tr = true →
    soundFD (openAfter fs tr) (h ++ tr)
  | [], _, _, ok, _ => by simp only [List.append_nil, openAfter]; refine ok
  | ev :: rest, fs, h, ok, k => by
    have ⟨a,b⟩ := Bool.and_eq_true_iff.mp k
    have next := runFD rest _ _ (nextFD ok ev a).1 b
    simp only [List.append_assoc, List.singleton_append] at next
    refine next

theorem generations_proof : generations := by
  refine fun ls ep tm h f nd k ↦ ?_
  have ok := runFD h _ [] ⟨nd, fun _ bad ↦ False.elim (Bool.false_ne_true bad)⟩ k
  have add := nextFD ok
  refine ⟨ok.1.sublist List.filter_sublist, ⟨fun mem ↦ (List.mem_filter.mp mem).2,
    fun live ↦ List.mem_filter.mpr ⟨ok.2 f live, live⟩⟩, fun l new ↦ ?_, fun r ↦ ?_⟩
  · have fresh : kernelStep (openAfter (ls ++ [ep, tm]) h) ⟨.accept4 l,.ok f⟩ = true := by
      cases e : (openAfter (ls ++ [ep, tm]) h).contains f
      · simp only [kernelStep, e, Bool.not_false]
      · refine False.elim (new (List.contains_iff_mem.mp e))
    simp only [clients, snocOpen, snocHistory, Step.acceptedAs, selfNat, ↓reduceIte]
    refine ⟨(add _ fresh).2, True.intro⟩
  · simp only [clients, snocOpen, stepOpen, filteredErase _ f _ ok.1]
    refine List.filter_congr (fun g mem ↦ ?_)
    have ne : f ≠ g := fun e ↦ absentErase f ok.1 (e.symm ▸ mem)
    simp only [snocConn, Step.acceptedAs, Step.closes, neqBool ne,
      Bool.not_false, Bool.and_true, Bool.false_or]

theorem keepSettled {m n x cs} (b : settled m x cs) (eq : sameModes m n) : settled n x cs := by
  refine ⟨b.1, b.2.1, b.2.2.1, fun f hf ↦ ?_⟩
  simp only [eq f hf]
  refine b.2.2.2 f hf

theorem keepAdmitting {m n x cs f} (b : admitting m x cs f) (eq : sameModes m n) :
    admitting n x cs f := by
  have ⟨old, e, h, a⟩ := b
  refine ⟨old, e, h, keepSettled a eq⟩

theorem offModes {m : Mem} {p : BitVec 64} {w : BitVec 32}
    (apart : ∀ f, f < 43064 → 268443648 + 16*f + 4 ≤ p.toNat ∨ p.toNat + 4 ≤ 268443648 + 16*f)
    (small : p.toNat + 4 ≤ 2^64) : sameModes m (write32 m p w) := by
  refine fun f hf ↦ congrArg BitVec.toNat (read32_write32_off m p w _ small (by omega) (apart f hf))

theorem updateMode {m : Mem} {p : BitVec 64} {w : BitVec 32} {f : Nat}
    (hf : f < 43064) (addr : p.toNat = 268443648 + 16*f) :
    slotMode (write32 m p w) f = w.toNat ∧
    ∀ g, g < 43064 → g ≠ f → slotMode (write32 m p w) g = slotMode m g := by
  refine ⟨congrArg BitVec.toNat (read32_write32_at m p w _ addr), fun g hg ne ↦
    congrArg BitVec.toNat (read32_write32_off m p w _ (by omega) (by omega) (by omega))⟩

theorem install {m x cs f} {p : BitVec 64} (b : admitting m x cs f) (room : x < 43000)
    (addr : p.toNat = 268443648 + 16*f) :
    settled (write32 m p 1) (x+1) cs := by
  have ⟨old, e, hf, size, _, bounded, slots⟩ := b
  cases e
  have ⟨hit, miss⟩ := updateMode (m := m) (w := 1) hf addr
  refine ⟨congrArg Nat.succ size, room, fun g mem ↦ ?_, fun g hg ↦ ?_⟩
  · refine (List.mem_cons.mp mem).elim (fun eq ↦ eq.symm ▸ hf) (bounded g)
  · refine (Decidable.em (g = f)).elim (fun eq ↦ ?_) (fun ne ↦ ?_)
    · cases eq
      refine ⟨fun _ ↦ .inl hit, fun no ↦ False.elim (no List.mem_cons_self)⟩
    · simp only [miss g hg ne, List.mem_cons, ne, false_or]
      refine slots g hg

theorem markServing {m x cs f} {p : BitVec 64} (b : settled m x cs) (mem : f ∈ cs)
    (addr : p.toNat = 268443648 + 16*f) : settled (write32 m p 2) x cs := by
  have ⟨hit, miss⟩ := updateMode (m := m) (w := 2) (b.2.2.1 _ mem) addr
  refine ⟨b.1, b.2.1, b.2.2.1, fun g hg ↦ ?_⟩
  refine (Decidable.em (g = f)).elim (fun eq ↦ ?_) (fun ne ↦ ?_)
  · cases eq
    refine ⟨fun _ ↦ .inr hit, fun no ↦ False.elim (no mem)⟩
  · simp only [miss g hg ne]
    refine b.2.2.2 g hg

theorem releaseSlot {m x cs f} {p : BitVec 64} (b : retiring m x cs f)
    (addr : p.toNat = 268443648 + 16*f) :
    0 < x ∧ x ≤ 43000 ∧ settled (write32 m p 0) (x-1) cs := by
  have ⟨old, nd, mem, e, size, cap, bounded, slots⟩ := b
  cases e
  have ⟨hit, miss⟩ := updateMode (m := m) (w := 0) (bounded _ mem) addr
  have pos := eraseSize f old mem
  refine ⟨by omega, cap, by omega, by omega,
    fun g h ↦ bounded g (List.mem_of_mem_erase h), fun g hg ↦ ?_⟩
  refine (Decidable.em (g = f)).elim (fun eq ↦ ?_) (fun ne ↦ ?_)
  · cases eq
    refine ⟨fun h ↦ False.elim (absentErase _ nd h), fun _ ↦ hit⟩
  · simp only [miss g hg ne, eraseOther ne]
    refine slots g hg

theorem modeTransitions_proof : modeTransitions := by
  refine fun _ _ _ _ _ a ↦ ⟨fun b h ↦ install b h a, fun b h ↦ markServing b h a,
    fun b ↦ releaseSlot b a⟩

theorem capAt {i s cs} (b : balance i s cs) :
    (s.getX 24#5).toNat ≤ 43000 ∧ cs.length ≤ 43001 := by
  have add : ∀ f, admitting s.mem (s.getX 24#5).toNat cs f →
      (s.getX 24#5).toNat ≤ 43000 ∧ cs.length ≤ 43001 := by
    refine fun f h ↦ ?_
    have ⟨old, e, _, size, cap, _⟩ := h
    simp only [e, List.length_cons]
    refine ⟨cap, by omega⟩
  have del : ∀ f, retiring s.mem (s.getX 24#5).toNat cs f →
      (s.getX 24#5).toNat ≤ 43000 ∧ cs.length ≤ 43001 := by
    refine fun f h ↦ ?_
    have ⟨old, _, mem, e, size, cap, _⟩ := h
    have k := eraseSize f old mem
    cases e
    refine ⟨cap, by omega⟩
  simp only [balance] at b
  split at b
  · refine b.elim (fun h ↦ ⟨h.2.2.1, by have a := h.2.1; have c := h.2.2.1; omega⟩) (fun h ↦ add _ h.2)
  split at b
  · refine add _ b
  split at b
  · refine add _ b
  split at b
  · simp only [settled] at b; refine ⟨by omega, by omega⟩
  split at b
  · refine del _ b
  split at b
  · refine del _ b
  split at b <;> simp only [settled, clearing] at b <;> refine ⟨by omega, by omega⟩

theorem smallResult (f : Nat) (hf : f < 43064) :
    0 ≤ ((resultX (.ok f)).setWidth 32).toInt ∧ (resultX (.ok f)).toNat = f := by
  have sign := toInt_cases32 ((resultX (.ok f)).setWidth 32)
  have eq : ((resultX (.ok f)).setWidth 32).toNat = f := by
    simp only [resultX, BitVec.toNat_setWidth, BitVec.toNat_ofNat]; omega
  refine ⟨by omega, ?_⟩
  simp only [resultX, BitVec.toNat_ofNat]; omega

theorem acceptLive {s t : State} {fs ws ev cs} (os : svc fs ws s ev t)
    (tag : (s.getX 8).toNat = 242) (shape : osShape (s.getX 1).toNat (request s))
    (b : settled s.mem (s.getX 24#5).toNat cs) :
    accepted t.mem (t.getX 24#5).toNat (stepOpen cs ev) (t.getX 0#5) := by
  have call : request s = .accept4 (s.getX 0).toNat := by
    simp only [request, tag] at shape
    simp only [request, tag]
    split at shape <;> first | (simp only [‹_ ∧ _ ∧ _›, and_true, ↓reduceIte]) | refine False.elim shape
  have k := os.2.2.1
  have x0 : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  have old := keepSettled b (replyUntouched shape os).2
  simp only [accepted, svcRegs os 24#5 (by decide +kernel), x0, stepOpen, os.2.1, call]
  cases r : ev.ret <;> simp only [kernelReply, call, r, kernelStep] at k
  · have ⟨sign,eq⟩ := smallResult _ k.2.1
    refine .inr ⟨sign, cs, congrArg (fun f ↦ f :: cs) eq.symm, eq.symm ▸ k.2.1, old⟩
  · cases k.1
  · cases k.1
  · cases k.1
  · refine .inl ⟨?_, old⟩
    have z := errnoBound _ 0 k.2.1 k.2.2.1
    refine Int.lt_of_not_ge fun h ↦ ?_
    have small := z h
    simp only [resultX, BitVec.toNat_neg, BitVec.toNat_ofNat] at small
    omega

theorem idleFD {s t : State} {fs ws ev} (os : svc fs ws s ev t)
    (tag : (s.getX 8).toNat = 22 ∨ (s.getX 8).toNat = 63 ∨ (s.getX 8).toNat = 206 ∨
      (s.getX 8).toNat = 113 ∨ (s.getX 8).toNat = 21) (cs : List Nat) : stepOpen cs ev = cs := by
  have c := os.2.1
  refine tag.elim (fun e ↦ ?_) (fun tag ↦ ?_)
  · simp only [request,e] at c; split at c <;> simp only [stepOpen,c]
  refine tag.elim (fun e ↦ ?_) (fun tag ↦ ?_)
  · simp only [stepOpen,c,request,e]
  refine tag.elim (fun e ↦ ?_) (fun tag ↦ ?_)
  · simp only [request,e] at c; split at c <;> simp only [stepOpen,c]
  refine tag.elim (fun e ↦ ?_) (fun e ↦ ?_) <;> simp only [request,e] at c <;> split at c <;> simp only [stepOpen,c]

theorem decLive (x : BitVec 64) (lo : 0 < x.toNat) (hi : x.toNat ≤ 43000) :
    (((addWithCarry (x.setWidth 32) 0xfffffffe#32 true).1).setWidth 64).toNat = x.toNat - 1 := by
  have neg : 0xfffffffe#32 = ~~~1#32 := rfl
  simp only [neg]
  simp only [addWithCarry_sub32, BitVec.toNat_setWidth, BitVec.toNat_sub, BitVec.reduceToNat]
  omega

def BookStep (B : List Nat → Nat → State → Prop) (cs : List Nat) (s : State) : Prop :=
  (∀ t, internalStep s t → Located (B cs) t) ∧
  (∀ fs ws ev t, svc fs ws s ev t → Located (B (stepOpen cs ev)) t)

theorem bookCPU {B cs s} {w : BitVec 32} {i : Inst}
    (f : fetch loopEnv (State.pc s) = some w) (d : decode w = i)
    (no : (w == 0xd4000001 || externalWord w) = false)
    (next : ∀ t a, exec i s = .ok (t,a) → Located (B cs) t) : BookStep B cs s := by
  refine ⟨fun t h ↦ ?_, fun _ _ _ _ os ↦ ?_⟩
  · cases h with
    | inl cpu =>
      have ⟨a, st⟩ := cpu
      have ⟨v,hv,he⟩ := step_ok st
      have e := Option.some.inj (hv.symm.trans f)
      simp only [e,d] at he
      refine next _ _ he
    | inr ext =>
      have ⟨v,hv,b⟩ := ext
      have e := Option.some.inj (f.symm.trans hv)
      cases e
      simp only [boundary] at b
      split at b <;> first | cases no | cases b
  · have e := Option.some.inj (f.symm.trans os.1)
    cases e
    cases no

theorem bookSvc {B cs s} (f : atTrap s)
    (next : ∀ fs ws ev t, svc fs ws s ev t → Located (B (stepOpen cs ev)) t) : BookStep B cs s := by
  refine ⟨fun t h ↦ ?_, next⟩
  cases h with
  | inl cpu =>
    have ⟨_,st⟩ := cpu
    simp only [IlkLean.A64.step, show fetch loopEnv s.pc = some 0xd4000001 from f] at st
    cases st
  | inr ext =>
    have ⟨_,hv,b⟩ := ext
    have e := Option.some.inj (hv.symm.trans f)
    cases e
    cases b

theorem bookBL {B cs s} {w : BitVec 32} (f : fetch loopEnv (State.pc s) = some w)
    (d : decode w = .unsupported w) (ne : w ≠ 0xd4000001)
    (next : ∀ t, boundary s t w → Located (B cs) t) : BookStep B cs s := by
  refine ⟨fun t h ↦ ?_, fun _ _ _ _ os ↦ absurd (Option.some.inj (f.symm.trans os.1)) ne⟩
  cases h with
  | inl cpu =>
    have ⟨_,st⟩ := cpu
    simp only [IlkLean.A64.step, f, d, exec] at st
    cases st
  | inr ext =>
    have ⟨_,hv,b⟩ := ext
    have e := Option.some.inj (hv.symm.trans f)
    cases e
    refine next t b

theorem emptyRead {m x cs f} {p : BitVec 64} (b : settled m x cs)
    (small : f < 43064) (addr : p.toNat = 268443648 + 16*f) (no : f ∉ cs) :
    ((read32 m p).setWidth 64).setWidth 32 = 0#32 := by
  have z := (b.2.2.2 f small).2 no
  simp only [slotMode, ← eq_ofNat_of_toNat addr] at z
  have e : read32 m p = 0#32 := BitVec.eq_of_toNat_eq z
  simp only [e]; refine rfl

theorem memberByGuard {f : Nat} {cs : List Nat} {P : Prop}
    (h : f ∉ cs → P) (no : ¬P) : f ∈ cs :=
  (Decidable.em (f ∈ cs)).elim (fun a ↦ a) (fun a ↦ False.elim (no (h a)))

theorem admitBranch {m x cs r flags}
    (b : accepted m x cs r)
    (eq : (conditionHolds 11#4 flags = true) = ((r.setWidth 32).toInt < 0)) :
    (conditionHolds 11#4 flags = true → settled m x cs) ∧
    (¬ conditionHolds 11#4 flags = true → admitting m x cs r.toNat) := by
  simp only [eq]
  cases b with
  | inl h => refine ⟨fun _ ↦ h.2, fun n ↦ False.elim (n h.1)⟩
  | inr h => refine ⟨fun lt ↦ False.elim (Int.not_lt_of_ge h.1 lt), fun _ ↦ h.2⟩

def Census (N : Nat → State → Prop) (B : List Nat → Nat → State → Prop) (i : Nat) : Prop :=
  ∀ s cs, s.pc = pcAt i → contextAt s → N i s → cs.Nodup → B cs i s → BookStep B cs s

def interval (P : Nat → Prop) (lo hi : Nat) : Prop := ∀ i, lo ≤ i → i < hi → P i

theorem unitInterval {P : Nat → Prop} {i : Nat} (h : P i) : interval P i (i+1) := by
  refine fun j a b ↦ ?_
  have e : j = i := by omega
  cases e
  refine h

theorem unionInterval {P : Nat → Prop} {i j k : Nat} (l : interval P i j) (r : interval P j k) :
    interval P i k := fun m lo hi ↦
  (Decidable.em (m < j)).elim (fun a ↦ l _ lo a) (fun a ↦ r _ (by omega) hi)

theorem walkBook {N B} (rows : covers N 137 324) (shape : ∀ s, shapeAt s)
    (steps : interval (Census N B) 137 324)
    (account : ∀ cs i s, B cs i s → balance i s cs)
    (ls : List Nat) (ep tm : Nat) :
    ∀ n ws s tr t j h, reachablePC j s → Active N s →
      soundFD (openAfter (ls ++ [ep,tm]) h) h → Located (B (clients ls ep tm h)) s →
      prefixRun ep n (openAfter (ls ++ [ep,tm]) h) ws s tr t →
      Located (B (clients ls ep tm (h ++ tr))) t ∧
      ∀ k, (clients ls ep tm (h ++ tr.take k)).length ≤ 43001
  | 0, _, s, tr, t, _, h, _, _, _, loc, run' => by
    have ⟨e, r⟩ := run'
    cases e
    cases r
    have ⟨i, _, _, a⟩ := loc
    simp only [List.take_nil, List.append_nil]
    refine ⟨loc, fun _ ↦ (capAt (account _ _ _ a)).2⟩
  | n+1, ws, s, tr, t, j, h, reach, active, sound, loc, run' => by
    have ⟨i, range, pc, b⟩ := loc
    have nd : (clients ls ep tm h).Nodup := sound.1.sublist List.filter_sublist
    have ⟨inner, outer⟩ := steps i range.1 range.2 s _ pc active.1 (locate active.2 pc range.2) nd b
    have ⟨u, move⟩ := run'
    have advance : ∀ events, prefixRun ep 1 (openAfter (ls ++ [ep,tm]) h) ws s events u →
        reachablePC (j+1) u ∧ Active N u := by
      refine fun events one ↦ ⟨(projectPrefix ep 1 _ _ _ _ _ j reach one).2,
        (throughPrefix rows shape ep 1 _ _ _ _ _ j reach active one).2⟩
    cases move with
    | inl cpu =>
      have ⟨r,a⟩ := advance [] ⟨u, .inl ⟨cpu.1, rfl, rfl⟩⟩
      refine walkBook rows shape steps account ls ep tm n ws u tr t _ h r a sound (inner _ cpu.1) cpu.2
    | inr os =>
      have ⟨ev, tail, eq, svc', rest⟩ := os
      cases eq
      have ⟨r,a⟩ := advance [ev] ⟨u, .inr ⟨ev, [], rfl, svc', rfl, rfl⟩⟩
      have k := (trapReturn_proof _ _ _ _ _ svc').2.1
      have ⟨ok,update⟩ := nextFD sound ev k
      have atNext : Located (B (clients ls ep tm (h ++ [ev]))) u := by
        simp only [clients, snocOpen, update]
        refine outer _ _ _ _ svc'
      have ⟨final, bound⟩ := walkBook rows shape steps account ls ep tm n (watchAfter ep ws ev) u tail t _
        (h ++ [ev]) r a (by simp only [snocOpen]; refine ok) atNext (by simp only [snocOpen]; refine rest)
      simp only [List.append_assoc, List.singleton_append] at final bound
      refine ⟨final, fun k' ↦ ?_⟩
      cases k' with
      | zero =>
        simp only [List.take_zero, List.append_nil]
        refine (capAt (account _ _ _ b)).2
      | succ l => refine bound l

def below (cs : List Nat) (n : Nat) : Prop := ∀ f, f ∈ cs → f < n

def exceptFD (cs : List Nat) (n r : Nat) : Prop :=
  ∀ f, f ∈ cs → f < n ∨ f = r

theorem acceptedUpper {s t : State} {fs ws ev cs} (os : svc fs ws s ev t)
    (top : below cs (s.getX 25#5).toNat) :
    exceptFD (stepOpen cs ev) (t.getX 25#5).toNat (t.getX 0#5).toNat := by
  have x0 : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  have k := os.2.2.1
  simp only [exceptFD, svcRegs os 25#5 (by decide +kernel), x0, stepOpen, os.2.1]
  refine fun f ↦ ?_
  cases c : request s <;> cases r : ev.ret <;> first
    | refine fun mem ↦ .inl (top _ mem)
    | refine fun mem ↦ .inl (top _ (List.mem_of_mem_erase mem))
    | (simp only [kernelReply, c, r] at k
       refine fun mem ↦ (List.mem_cons.mp mem).elim
         (fun eq ↦ .inr (eq.trans (smallResult _ k.2.1).2.symm)) (fun m ↦ .inl (top f m)))

theorem refusedUpper {cs n x m} {r : BitVec 64}
    (top : exceptFD cs n r.toNat) (b : accepted m x cs r)
    (neg : (r.setWidth 32).toInt < 0) : below cs n := by
  refine fun f mem ↦ (top f mem).elim (fun lt ↦ lt) (fun e ↦ ?_)
  have small : r.toNat < 43064 := by
    cases b with
    | inl h => refine e ▸ h.2.2.2.1 f mem
    | inr h => refine False.elim (Int.not_lt_of_ge h.1 neg)
  have sign := (smallResult _ small).1
  have eq : resultX (.ok r.toNat) = r := (eq_ofNat_of_toNat (x := r) rfl).symm
  simp only [eq] at sign
  omega

theorem raised {cs n r k} (top : exceptFD cs n r) (le : n ≤ k) (lt : r < k) : below cs k := by
  refine fun f mem ↦ ?_
  have h := top f mem
  omega

theorem sizeOfSelected (p : Nat → Bool) : ∀ n (xs : List Nat), xs.Nodup →
    (∀ f, f ∈ xs ↔ f < n ∧ p f = true) →
    xs.length = ((List.range n).filter p).length
  | 0, [], _, _ => rfl
  | 0, x :: _, _, mem => False.elim (Nat.not_lt_zero x ((mem x).mp List.mem_cons_self).1)
  | n+1, xs, nd, mem => by
    simp only [List.range_succ, List.filter_append, List.length_append, List.filter_cons, List.filter_nil]
    cases e : p n with
    | false =>
      have less : ∀ f, f ∈ xs ↔ f < n ∧ p f = true := by
        refine fun f ↦ ⟨fun h ↦ ?_, fun h ↦ (mem _).mpr ⟨by omega, h.2⟩⟩
        have ⟨lt, yes⟩ := (mem _).mp h
        have ne : f ≠ n := fun eq ↦ Bool.false_ne_true (e.symm.trans (eq ▸ yes))
        refine ⟨by omega, yes⟩
      simp only [Bool.false_eq_true, ↓reduceIte, List.length_nil, Nat.add_zero]
      refine sizeOfSelected p n xs nd less
    | true =>
      have less : ∀ f, f ∈ xs.erase n ↔ f < n ∧ p f = true := by
        refine fun f ↦ (Decidable.em (f = n)).elim (fun eq ↦ ?_) (fun ne ↦ ?_)
        · cases eq
          refine ⟨fun h ↦ False.elim (absentErase _ nd h), fun h ↦ False.elim (Nat.lt_irrefl _ h.1)⟩
        · simp only [eraseOther ne, mem]
          refine ⟨fun h ↦ ⟨by omega, h.2⟩, fun h ↦ ⟨by omega, h.2⟩⟩
      have size := sizeOfSelected p n _ (nd.erase n) less
      have del := eraseSize n xs ((mem n).mpr ⟨by omega, e⟩)
      simp only [↓reduceIte, List.length_cons, List.length_nil]
      omega

theorem selectedModes {s : State} {cs : List Nat} (nd : cs.Nodup)
    (en : enrolled s.mem cs) (upper : (s.xn 25).toNat ≤ 43064)
    (bound : ∀ f, f ∈ cs → f < (s.xn 25).toNat) :
    ((tick.slots.modes s.wordAt 268443648 (s.xn 25).toNat).filter
      (fun v => v == tick.slots.serving)).length = (modeClients s cs).length := by
  simp only [tick.slots.modes, List.filter_map, List.length_map, modeClients]
  refine (sizeOfSelected _ _ _ (nd.sublist List.filter_sublist) ?_).symm
  refine fun f ↦ ?_
  simp only [List.mem_filter, Function.comp_apply, tick.slots.serving]
  refine ⟨fun h ↦ ⟨bound f h.1,h.2⟩, fun h ↦ ⟨?_,h.2⟩⟩
  refine (Decidable.em (f ∈ cs)).elim (fun a ↦ a) (fun no ↦ False.elim ?_)
  have z := (en.2 f (by omega)).2 no
  have hit := eq_of_beq h.2
  simp only [wordAt_eq _ _ (show 268443648+16*f+4 ≤ 2^64 by omega)] at hit
  simp only [slotMode] at z
  omega

-- Serving correspondence
theorem transientService_proof : transientService := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> decide +kernel

abbrev MachineState := Nat × Nat × Nat
abbrev Writes := List (Bytes × Ret)
abbrev History := MachineState × Bool × Writes × Nat
abbrev Slot := Nat × MachineState × Nat

def story (h : Trace) (f : Nat) : History :=
  (feed start (got h f), hungUp h f, sendsTo f (connSteps h f), age h f)

def slot (m : Mem) (f : Nat) : Slot :=
  (slotMode m f, tick.parse.stOf (field m f 4), (field m f 12).toNat)

def whole (p : Bytes × Ret) : Bool :=
  match p.2 with
  | .ok n => n == p.1.length
  | _ => false

def activePage (a : History) : Bool :=
  verdict a.1 == serve && !a.2.1 && a.2.2.1.all whole &&
    (match a.2.2.1 with | (b, _) :: _ => b == Tick.head | [] => false)

theorem pageEq {h f} (live : isConn h f = true) : served h f = activePage (story h f) := by
  simp only [served, live, Bool.true_and]
  refine rfl

def clean (a : History) : Prop := a.2.1 = false ∧ a.2.2.1 = []

def reading (d : Slot) (a : History) (lag : Nat) : Prop :=
  d.1 = 1 ∧ d.2.1 = a.1 ∧ d.2.2 < 5 ∧ a.2.2.2 = d.2.2 + lag ∧ clean a

def valid (d : Slot) (a : History) (lag : Nat) : Prop :=
  (reading d a lag ∧ verdict a.1 = pending) ∨ (d.1 = 2 ∧ activePage a = true)

theorem validWaiting {m h f lag} (ok : valid (slot m f) (story h f) lag) (one : slotMode m f = 1) :
    waitingAt m h f lag := by
  cases ok with
  | inl a => refine ⟨a.1.2.1, a.2, a.1.2.2.1, a.1.2.2.2.1⟩
  | inr a => have e : 1 = 2 := one.symm.trans a.1; cases e

theorem validPage {m h f lag} (ok : valid (slot m f) (story h f) lag) (live : isConn h f = true) :
    slotMode m f = 2 ↔ served h f = true := by
  simp only [pageEq live]
  cases ok with
  | inl a =>
    have no := a.2
    simp only [activePage, no, pending, serve]
    refine ⟨fun e ↦ ?_, fun h ↦ ?_⟩
    · have bad : 1 = 2 := Eq.trans a.1.1.symm e
      cases bad
    · cases h
  | inr a => refine ⟨fun _ ↦ a.2, fun _ ↦ a.1⟩

-- Keep the physical filter in the same order as the trace, so no
-- cardinality or permutation assumption enters the count argument.
theorem pagesOf {s : State} {cs : List Nat} {h : Trace}
    (small : ∀ f, f ∈ cs → f < 43064) (live : ∀ f, f ∈ cs → isConn h f = true)
    (ok : ∀ f, f ∈ cs → valid (slot s.mem f) (story h f) 1) :
    modeClients s cs = cs.filter (served h) := by
  refine List.filter_congr fun f mem ↦ ?_
  have bound := small f mem
  have eq := validPage (ok _ mem) (live _ mem)
  simp only [wordAt_eq _ _ (show 268443648 + 16*f + 4 ≤ 2^64 by omega)]
  cases e : served h f with
  | true => refine beq_iff_eq.mpr (eq.mpr e)
  | false =>
    have ne : slotMode s.mem f ≠ 2 := fun two ↦ Bool.false_ne_true (e.symm.trans (eq.mp two))
    refine neqBool ne

def received (f : Nat) (e : IlkLean.Linux.Step) : Bytes :=
  match e.call, e.ret with
  | .read g _, .bytes b => if g == f then b else []
  | _, _ => []

def sent (f : Nat) (e : IlkLean.Linux.Step) : Writes :=
  match e.call with
  | .sendto g b => if g == f then [(b,e.ret)] else []
  | _ => []

def ended (f : Nat) (e : IlkLean.Linux.Step) : Bool :=
  match e.call, e.ret with
  | .read g _, .bytes b => g == f && b.isEmpty
  | .read g _, .err err => g == f && err != eagain
  | _, _ => false

def ticked (e : IlkLean.Linux.Step) : Bool :=
  match e.call with | .clockGettime => true | _ => false

def evolve (a : History) (f : Nat) (e : IlkLean.Linux.Step) : History :=
  (feed a.1 (received f e), a.2.1 || ended f e, a.2.2.1 ++ sent f e,
   a.2.2.2 + (if ticked e then 1 else 0))

theorem snocIO (f : Nat) (ev : IlkLean.Linux.Step) : ∀ h : Trace,
    readFrom f (h ++ [ev]) = readFrom f h ++ received f ev ∧
    sendsTo f (h ++ [ev]) = sendsTo f h ++ sent f ev
  | [] => by
    simp only [List.nil_append, readFrom, sendsTo, received, sent, List.append_nil]
    refine ⟨rfl,?_⟩
    cases ev.call <;> first | refine rfl | (split <;> refine rfl)
  | x :: xs => by
    have ⟨r,w⟩ := snocIO f ev xs
    simp only [List.cons_append, readFrom, sendsTo, r, w, List.append_assoc]
    split <;> first | (split <;> refine ⟨True.intro,rfl⟩) | refine ⟨True.intro,rfl⟩

theorem snocStory {h f} (live : isConn h f = true) (ev : IlkLean.Linux.Step)
    (old : ev.acceptedAs f = false) : story (h ++ [ev]) f = evolve (story h f) f ev := by
  cases a : afterAccept f h with
  | none => simp only [isConn,a] at live; cases live
  | some xs =>
    have eq : connSteps (h ++ [ev]) f = connSteps h f ++ [ev] := by
      simp only [connSteps,snocHistory,old,Bool.false_eq_true,↓reduceIte,a]; refine rfl
    have ⟨r,w⟩ := snocIO f ev (connSteps h f)
    have hung : hungUp (h ++ [ev]) f = (hungUp h f || ended f ev) := by
      simp only [hungUp,eq,List.any_append,List.any_cons,List.any_nil,Bool.or_false]; refine rfl
    have ticks : age (h ++ [ev]) f = age h f + (if ticked ev then 1 else 0) := by
      simp only [age,eq,List.filter_append,List.length_append,List.filter_cons,List.filter_nil,ticked]
      have len : ∀ b : Bool, (if b then [ev] else []).length = (if b then 1 else 0) := by
        refine fun b ↦ ?_
        cases b <;> refine rfl
      refine congrArg (Nat.add _) (len (ticked ev))
    simp only [story,evolve,got,eq,r,w,hung,ticks,feed,List.foldl_append]

def freshStory : History := (start,false,[],0)

theorem resetStory (h : Trace) (l f : Nat) :
    story (h ++ [⟨.accept4 l,.ok f⟩]) f = freshStory := by
  simp only [story, got, age, hungUp, connSteps, snocHistory, Step.acceptedAs, selfNat, ↓reduceIte]
  refine rfl

theorem wholeEq (b : Bytes) (r : Ret) : whole (b,r) = true ↔ r = .ok b.length := by
  cases r <;> simp only [whole, beq_iff_eq, Ret.ok.injEq, Bool.false_eq_true, reduceCtorEq]

theorem sendPage (a : History) (b : Bytes) (r : Ret) :
    activePage (a.1,a.2.1,a.2.2.1 ++ [(b,r)],a.2.2.2) = true ↔
      r = .ok b.length ∧ (activePage a = true ∨
        (a.2.2.1 = [] ∧ b = Tick.head ∧ verdict a.1 = serve ∧ a.2.1 = false)) := by
  cases e : a.2.2.1 with
  | nil =>
    simp only [activePage,e,List.nil_append,List.all_cons,List.all_nil,Bool.and_true,
      Bool.and_false,Bool.and_eq_true,Bool.not_eq_true',wholeEq,beq_iff_eq,Bool.false_eq_true,
      false_or,true_and]
    refine ⟨fun h ↦ ⟨h.1.2,h.2,h.1.1⟩,fun h ↦ ⟨⟨h.2.2,h.1⟩,h.2.1⟩⟩
  | cons p ps =>
    simp only [activePage,e,List.all_append,List.all_cons,List.all_nil,List.cons_append,
      Bool.and_true,Bool.and_eq_true,wholeEq,List.cons_ne_nil,false_and,or_false]
    refine ⟨fun h ↦ ⟨h.1.2.2.2,⟨h.1.1,h.1.2.1,h.1.2.2.1⟩,h.2⟩,
      fun h ↦ ⟨⟨h.2.1.1,h.2.1.2.1,h.2.1.2.2,h.1⟩,h.2.2⟩⟩

theorem generationIO_proof : generationIO := by
  refine fun h f live ↦ ⟨fun n bs ↦ ?_,fun sec ↦ ?_,fun b r ↦ ?_⟩
  · have a := snocStory live ⟨.read f n,.bytes bs⟩ rfl
    simp only [evolve, received, ended, selfNat, ↓reduceIte, Bool.true_and] at a
    refine ⟨congrArg Prod.fst a,congrArg (fun x : History => x.2.2.2) a,
      congrArg (fun x : History => x.2.1) a⟩
  · have a := snocStory live ⟨.clockGettime,.time sec⟩ rfl
    have l : isConn (h ++ [⟨.clockGettime,.time sec⟩]) f = true := by
      simp only [snocConn, live]; refine rfl
    refine ⟨congrArg (fun x : History => x.2.2.2) a,?_,?_⟩
    · simp only [pageEq l,pageEq live,a,evolve,received,ended,sent,Bool.or_false,List.append_nil]
      refine rfl
    · cases e : afterAccept f h with
      | none => simp only [isConn,e] at live; cases live
      | some xs =>
        have r := (snocIO f ⟨.clockGettime,.time sec⟩ xs).1
        simp only [got,connSteps,snocHistory,Step.acceptedAs,e,Bool.false_eq_true,↓reduceIte,Option.map,Option.getD,
          r,received,List.append_nil]
  · have a := snocStory live ⟨.sendto f b,r⟩ rfl
    have l : isConn (h ++ [⟨.sendto f b,r⟩]) f = true := by
      simp only [snocConn, live]; refine rfl
    simp only [pageEq l,pageEq live,a,evolve,received,ended,sent,selfNat,↓reduceIte,Bool.or_false]
    refine sendPage (story h f) b r

theorem fieldFrame {s t : State} {g off : Nat} (hg : g < 43064) (ho : off ≤ 12)
    (h : ∀ i, i < 4 → t.byteAt (268443648+16*g+off+i) = s.byteAt (268443648+16*g+off+i)) :
    field t.mem g off = field s.mem g off := by
  have small : 268443648 + 16*g + off + 4 ≤ 2^64 := by omega
  simp only [field, ← wordAt_eq _ _ small, State.wordAt, h 3 (by omega), h 2 (by omega),
    h 1 (by omega), show t.byteAt (268443648+16*g+off) = s.byteAt (268443648+16*g+off) from h 0 (by omega)]

theorem payloadBytes (s : State) (p n : Nat) : tick.parse.bytesAt s.byteAt p n = payload s p n := by
  simp only [tick.parse.bytesAt,payload,List.map_map]
  refine List.map_congr_left (fun i _ ↦ ?_)
  simp only [Function.comp_apply, UInt8.ofNat, BitVec.ofNat_toNat, BitVec.setWidth_eq]

theorem transferFromAccess (access : reachableParse) : parseTransfer := by
  refine fun ep n fs ws s tr t setup run' pc ↦ ?_
  have ⟨small,st,val,buf,_,_,done⟩ := access ep n fs ws s tr t setup run' pc
  refine ⟨done.1,fun fuel u log ret ↦ ?_⟩
  have ⟨mapped',next,stack,regs,fp,func⟩ := done.2 fuel u log ret
  have a : (t.xn 0).toNat = 268443648 + 16*(t.xn 28).toNat + 4 := by omega
  have b : (t.xn 1).toNat = 268443648 + 16*(t.xn 28).toNat + 8 := by omega
  have sa : (t.xn 0).toNat + 4 ≤ 2^64 := by omega
  have sb : (t.xn 1).toNat + 4 ≤ 2^64 := by omega
  simp only [tick.parse.functional,tick.parse.Functional,wordAt_eq _ _ sa,wordAt_eq _ _ sb] at func
  simp only [a,b,buf,payloadBytes] at func
  refine ⟨mapped',next,stack,regs,func.1,func.2.trans (congrArg verdict func.1),fun g hg ↦
    ⟨fieldFrame hg (by omega) (fun i hi ↦ ?_), fun ne ↦ fieldFrame hg (by omega) (fun i hi ↦ ?_)⟩⟩ <;>
    refine fp.2.2 _ (fun bad ↦ ?_) (fun bad ↦ ?_) <;> simp only [tick.parse.within] at bad <;> omega

abbrev Route := Trace → Nat → State → Prop

def Hop (R : Route) (h : Trace) (s : State) : Prop :=
  (∀ t, internalStep s t → Located (R h) t) ∧
  ∀ fs ws ev t, svc fs ws s ev t → Located (R (h ++ [ev])) t

theorem hopCPU {R h s} {w : BitVec 32} {i : Inst}
    (f : fetch loopEnv (State.pc s) = some w) (d : decode w = i)
    (no : (w == 0xd4000001 || externalWord w) = false)
    (next : ∀ t a, exec i s = .ok (t,a) → Located (R h) t) : Hop R h s := by
  refine ⟨(bookCPU (B := fun _ => R h) (cs := []) f d no next).1,fun _ _ _ _ os ↦ ?_⟩
  have e := Option.some.inj (f.symm.trans os.1)
  cases e
  cases no

theorem hopBL {R h s} {w : BitVec 32} (f : fetch loopEnv (State.pc s) = some w)
    (d : decode w = .unsupported w) (ne : w ≠ 0xd4000001)
    (next : ∀ t, boundary s t w → Located (R h) t) : Hop R h s :=
  ⟨(bookBL (B := fun _ => R h) (cs := []) f d ne next).1,
    fun _ _ _ _ os ↦ absurd (Option.some.inj (f.symm.trans os.1)) ne⟩

theorem hopSvc {R h s} (f : atTrap s)
    (next : ∀ fs ws ev t, svc fs ws s ev t → Located (R (h ++ [ev])) t) : Hop R h s := by
  refine ⟨fun t inner ↦ ?_,next⟩
  cases inner with
  | inl cpu =>
    have ⟨_,st⟩ := cpu
    simp only [IlkLean.A64.step, show fetch loopEnv s.pc = some 0xd4000001 from f] at st
    cases st
  | inr ext =>
    have ⟨_,hv,b⟩ := ext
    have e := Option.some.inj (hv.symm.trans f)
    cases e
    cases b

def protectedFD (base : List Nat) (tr : Trace) : Prop :=
  ∀ f, f ∈ base → f ∈ openAfter base tr ∧ isConn tr f = false

theorem protectStep {base h ev} (before : protectedFD base h)
    (ok : kernelStep (openAfter base h) ev = true)
    (close : ∀ f, ev.call = .close f → isConn h f = true) : protectedFD base (h ++ [ev]) := by
  refine fun f mem ↦ ?_
  have ⟨op,dead⟩ := before f mem
  have fresh : ∀ l g, ev.call = .accept4 l → ev.ret = .ok g → g ≠ f := by
    refine fun l g c r eq ↦ ?_
    cases eq
    simp only [kernelStep,c,r,Bool.not_eq_true'] at ok
    refine Bool.false_ne_true (ok.symm.trans (List.contains_iff_mem.mpr op))
  have no : ev.acceptedAs f = false := by
    cases c : ev.call <;> cases r : ev.ret <;> simp only [Step.acceptedAs,c,r]
    refine neqBool (fresh _ _ c r)
  simp only [snocConn,dead,no,Bool.false_and,Bool.false_or,snocOpen,and_true]
  cases c : ev.call <;> cases r : ev.ret <;> simp only [stepOpen,c,r] <;> first
    | refine op
    | refine List.mem_cons_of_mem _ op
    | (refine (eraseOther ?_ _).mpr op
       refine fun eq ↦ Bool.false_ne_true (dead.symm.trans (eq.symm ▸ close _ c)))

def renderSite (i : Nat) : Bool :=
  let a := loopEnv.base + BitVec.ofNat 64 (4 * i)
  (fetch loopEnv a).getD 0 != 0x9400006f || a == pcAt 289

theorem timerReg {s t : State} (ctx : contextAt s)
    (arg : s.pc = pcAt 289 → (s.xn 0).toNat = 268436544)
    (h : internalStep s t) : t.getX 20#5 = s.getX 20#5 := by
  have body : ∀ d code, bodyRun s t d code → keepsX (code.map decode) 20 = true →
      t.getX 20#5 = s.getX 20#5 := by
    refine fun d code b keep ↦ ?_
    have ⟨_,_,_,run',_⟩ := b
    have e := run_keepsX (env := ⟨s.pc + d,code,allowAll⟩) (r := 20) (by omega) keep run'
    refine e
  cases h with
  | inl cpu =>
    have ⟨a,st⟩ := cpu
    have hr : run loopEnv 1 s = .ok (t,logOf a []) := run_succ_ok.mpr ⟨t,a,[],st,rfl,rfl⟩
    refine run_keepsX (r := 20) (by omega) (by decide +kernel) hr
  | inr ext =>
    have ⟨w,fetch',b⟩ := ext
    have render : w = 0x9400006f → s.pc = pcAt 289 := by
      refine fun eq ↦ ?_
      cases eq
      have all : (List.range loopEnv.code.length).all renderSite = true := by decide +kernel
      have ⟨j,hj,off⟩ := fetchIndex fetch'
      have c := List.all_eq_true.mp all j hj
      simp only [renderSite,off,fetch',Option.getD_some,bne_self_eq_false,Bool.false_or,beq_iff_eq] at c
      refine c
    simp only [boundary] at b
    split at b
    · refine body _ _ b (by decide +kernel)
    · refine body _ _ b (by decide +kernel)
    · have pc := render rfl
      have c := renderProgress_proof s ctx.2.2.1 ctx.2.2.2.1.2.1 (arg pc)
      simp only [bodyRun,pc] at b
      have ⟨k,log,ret⟩ := b
      refine (c.2 k t log ret).2.2.2.1 20 (by omega) (by omega)
    · cases b; refine rfl
    · cases b

def closesClient (B : List Nat → Nat → State → Prop) : Prop :=
  ∀ cs s, Located (B cs) s → atTrap s → ∀ f, request s = .close f → f ∈ cs

def Stage (N : Nat → State → Prop) (B : List Nat → Nat → State → Prop) (R : Route) (i : Nat) : Prop :=
  ∀ (s : State) (cs : List Nat) (h : Trace), s.pc = pcAt i → contextAt s →
    N i s → (∀ f, f ∈ cs → isConn h f = true) → B cs i s → R h i s → Hop R h s

theorem followRoute {N B R} (rows : covers N 137 324) (shape : ∀ s, shapeAt s)
    (steps : interval (Census N B) 137 324) (route : interval (Stage N B R) 137 324)
    (close : closesClient B)
    (dest : ∀ s, N 289 s → (s.xn 0).toNat = 268436544)
    (ls : List Nat) (ep tm : Nat) :
    ∀ n ws s tr t j h, reachablePC j s → Active N s →
      soundFD (openAfter (ls ++ [ep,tm]) h) h → Located (B (clients ls ep tm h)) s →
      Located (R h) s → protectedFD (ls ++ [ep,tm]) h →
      prefixRun ep n (openAfter (ls ++ [ep,tm]) h) ws s tr t →
      Located (R (h ++ tr)) t ∧ t.getX 20#5 = s.getX 20#5 ∧ protectedFD (ls ++ [ep,tm]) (h ++ tr)
  | 0, _, _, _, _, _, _, _, _, _, _, loc, saved, run' => by
    have ⟨e,r⟩ := run'
    cases e
    cases r
    simp only [List.append_nil]
    refine ⟨loc,True.intro,saved⟩
  | n+1, ws, s, tr, t, j, h, reach, active, sound, loc, path, saved, run' => by
    have ⟨i, range, pc, b⟩ := loc
    have nd : (clients ls ep tm h).Nodup := sound.1.sublist List.filter_sublist
    have inv := locate active.2 pc range.2
    have ⟨inner, outer⟩ := steps i range.1 range.2 s _ pc active.1 inv nd b
    have ⟨cpuNext, svcNext⟩ := route i range.1 range.2 s _ h pc active.1 inv
      (fun _ mem ↦ (List.mem_filter.mp mem).2) b (locate path pc range.2)
    have ⟨u, move⟩ := run'
    have advance : ∀ events, prefixRun ep 1 (openAfter (ls ++ [ep,tm]) h) ws s events u →
        reachablePC (j+1) u ∧ Active N u := by
      refine fun events one ↦ ⟨(projectPrefix ep 1 _ _ _ _ _ j reach one).2,
        (throughPrefix rows shape ep 1 _ _ _ _ _ j reach active one).2⟩
    cases move with
    | inl cpu =>
      have ⟨r,a⟩ := advance [] ⟨u, .inl ⟨cpu.1, rfl, rfl⟩⟩
      have ⟨last,reg,keep⟩ := followRoute rows shape steps route close dest ls ep tm n ws u tr t _ h r a sound
        (inner _ cpu.1) (cpuNext _ cpu.1) saved cpu.2
      refine ⟨last,reg.trans (timerReg active.1 (fun e ↦ dest _ (locate active.2 e (by omega))) cpu.1),keep⟩
    | inr os =>
      have ⟨ev, tail, eq, svc', rest⟩ := os
      cases eq
      have ⟨r,a⟩ := advance [ev] ⟨u, .inr ⟨ev, [], rfl, svc', rfl, rfl⟩⟩
      have ⟨ok,update⟩ := nextFD sound ev (trapReturn_proof _ _ _ _ _ svc').2.1
      have atNext : Located (B (clients ls ep tm (h ++ [ev]))) u := by
        simp only [clients, snocOpen, update]
        refine outer _ _ _ _ svc'
      have keep := protectStep saved (trapReturn_proof _ _ _ _ _ svc').2.1
        (fun f e ↦ (List.mem_filter.mp (close _ _ loc svc'.1 f (svc'.2.1.symm.trans e))).2)
      have final := followRoute rows shape steps route close dest ls ep tm n (watchAfter ep ws ev) u tail t _
        (h ++ [ev]) r a (by simp only [snocOpen]; refine ok) atNext (svcNext _ _ _ _ svc')
        keep (by simp only [snocOpen]; refine rest)
      simp only [List.append_assoc, List.singleton_append] at final
      refine ⟨final.1,final.2.1.trans (svcRegs svc' 20#5 (by decide +kernel)),final.2.2⟩

def readTail (tr : Trace) (m : Mem) (f n : Nat) : Prop :=
  ∃ h bs, tr = h ++ [⟨.read f 4096,.bytes bs⟩] ∧ isConn h f = true ∧
    ∀ t : State, t.mem = m → payload t 268439552 n = bs

def clockTail (tr : Trace) : Prop := ∃ h sec, tr = h ++ [⟨.clockGettime,.time sec⟩]

theorem fromRead {s t : State} {fs ws ev h} (os : svc fs ws s ev t)
    (live : isConn h (s.getX 28#5).toNat = true)
    (arg : s.getX 0 = s.getX 28#5) (trail : Trail s) (pc : s.pc = pcAt 171)
    (arena : s.getX 27#5 = 268435456#64) (args : readArgs) :
    0 < (t.getX 0#5).toNat → (t.getX 0#5).toNat ≤ 4096 →
    readTail (h ++ [ev]) t.mem (s.getX 28#5).toNat (t.getX 0#5).toNat := by
  have ⟨x,bx,_,_,nr,_,ptr,size,_⟩ :=
    blockAt (start := 167) (n := 4) trail pc (by decide +kernel) (by decide +kernel) args
  have call : request s = .read (s.getX 28#5).toNat 4096 := by
    simp only [request,nr,size,arg]; refine rfl
  have base : s.getX 27 = 268435456#64 := arena
  have p : (s.getX 1).toNat = 268439552 := by simp only [ptr,bx,base]; refine rfl
  have x0 : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  have k := os.2.2.1
  simp only [x0]
  refine fun lo hi ↦ ?_
  cases r : ev.ret <;> simp only [kernelReply,call,r,kernelStep,decide_eq_true_eq,p] at k
  · cases k.1
  · have len := k.1
    simp only [resultX,BitVec.toNat_ofNat,Nat.mod_eq_of_lt (Nat.lt_of_le_of_lt len (show 4096 < 2^64 by decide +kernel))]
    have c := os.2.1.trans call
    cases ev
    simp only at c r
    cases c
    cases r
    refine ⟨h,_,rfl,live,fun u eq ↦ Eq.trans ?_ k.2.2⟩
    simp only [payload,State.byteAt,eq,mem_set]
  · cases k.1
  · cases k.1
  · have ⟨a,b,_⟩ := k.2
    simp only [r,resultX,BitVec.toNat_neg,BitVec.toNat_ofNat] at hi lo
    refine False.elim (by omega)

theorem fromClock {s t : State} {fs ws ev} (os : svc fs ws s ev t)
    (trail : Trail s) (pc : s.pc = pcAt 280) (args : clockArgs) (h : Trace) :
    clockTail (h ++ [ev]) := by
  have ⟨_,_,_,_,nr,clock,_⟩ :=
    blockAt (start := 277) (n := 3) trail pc (by decide +kernel) (by decide +kernel) args
  have call : request s = .clockGettime := by simp only [request,nr,clock]; refine rfl
  have k := os.2.2.1
  have c := os.2.1.trans call
  cases ev with
  | mk x r =>
    cases c
    cases r <;> simp only [kernelReply,call] at k <;> first | refine ⟨h,_,rfl⟩ | cases k.2

theorem ageAfter {h f sec} {s : State} (hf : f < 43064)
    (live : isConn h f = true) (wait : waitingAt s.mem h f 0)
    (ptr : (s.getX 12#5).toNat = 268443648 + 16*f) :
    let tr := h ++ [⟨.clockGettime,.time sec⟩]
    let p := s.getX 12#5 + 12#64
    let w := ((read32 s.mem p).setWidth 64 + 1#64).setWidth 32
    let m := write32 s.mem p w
    waitingAt s.mem tr f 1 ∧ w.toNat = age tr f ∧ age tr f ≤ A ∧
    (field m f 12).toNat = age tr f ∧
    (age tr f < A → waitingAt m tr f 0) ∧
    ∀ g, g < 43064 → g ≠ f → field m g 12 = field s.mem g 12 := by
  have ⟨age',_,same⟩ := (generationIO_proof h f live).2.1 sec
  have ⟨st,v,young,eq⟩ := wait
  have pre : waitingAt s.mem (h ++ [⟨.clockGettime,.time sec⟩]) f 1 := by
    simp only [waitingAt,verdictOf,same,age',eq]
    refine ⟨st,v,young,True.intro⟩
  have addr : (s.getX 12#5 + 12#64).toNat = 268443648 + 16*f + 12 := by
    simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega
  have inc : (((read32 s.mem (s.getX 12#5 + 12#64)).setWidth 64 + 1#64).setWidth 32).toNat =
      age (h ++ [⟨.clockGettime,.time sec⟩]) f := by
    simp only [field,← eq_ofNat_of_toNat addr,A] at young eq
    simp only [BitVec.toNat_setWidth,BitVec.toNat_add,BitVec.reduceToNat]
    omega
  have hit := read32_write32_at s.mem _ (((read32 s.mem (s.getX 12#5 + 12#64)).setWidth 64 + 1#64).setWidth 32) _ addr
  refine ⟨pre,inc,?_,(congrArg BitVec.toNat hit).trans inc,fun lt ↦ ?_,fun g hg ne ↦ ?_⟩
  · simp only [A] at young
    simp only [A]
    omega
  · refine ⟨?_,pre.2.1,?_,?_⟩
    · refine Eq.trans (congrArg tick.parse.stOf (read32_write32_off _ _ _ _ (by omega) (by omega) (by omega))) pre.1
    · simp only [field,hit,inc,lt]
    · simp only [field,hit,inc,Nat.add_zero]
  · refine read32_write32_off _ _ _ _ (by omega) (by omega) (by omega)

theorem ageFrom (block : ageBlock) : ageTransition := by
  refine fun s h f sec live hf wait index ptr ↦ ?_
  have ⟨pre,inc,cap,hit,young,other⟩ := ageAfter (sec := sec) hf live wait ptr
  have addr : (s.getX 12#5 + 12#64).toNat = 268443648 + 16*f + 12 := by
    simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega
  have small := wait.2.2.1
  simp only [field,← eq_ofNat_of_toNat addr] at small
  have ⟨t,log,run',safe,pc,mem⟩ := block s index small
  simp only [inc] at pc
  refine ⟨pre,t,log,run',safe,?_⟩
  simp only [mem]
  refine ⟨hit,fun lt ↦ ⟨?_,young lt⟩,fun ge ↦ ⟨?_,Nat.le_antisymm cap ge⟩,other⟩
  · simp only [A] at lt
    simp only [pc,lt,↓reduceIte]
  · simp only [A] at ge
    simp only [pc,Nat.not_lt_of_ge ge,↓reduceIte]

theorem dispatchFrom (parse : parseTransfer) (path : verdictPath) (access : reachableParse) :
    parseDispatch := by
  refine fun ls ep tm n ws s tr t nd setup run' pc ↦ ?_
  have done := parse ep n _ ws s tr t setup.1 run' pc
  have small := (access ep n _ ws s tr t setup.1 run' pc).1
  refine ⟨done.1,fun k u log ret ↦ ?_⟩
  have ⟨mapped',next,stack,regs,state,result,_⟩ := done.2 k u log ret
  have base : (t.xn 26) = 268443648#64 :=
    (prefixBases_proof ep n _ ws s tr t run').1.trans setup.1.2.2.1
  have tab : u.getX 26#5 = 268443648#64 := (regs 26 (by omega) (by omega)).trans base
  have fd : (u.getX 28#5).toNat = (t.xn 28).toNat :=
    congrArg BitVec.toNat (regs 28 (by omega) (by omega))
  have step' := path u _ _ small fd tab result (tick.parse.Proof.verdict_range_proof _)
  have eq : u.setPC (pcAt 184) = u := by
    have e : u.pc = pcAt 184 := next
    simp only [← e]; refine rfl
  simp only [eq] at step'
  refine ⟨mapped',next,stack,regs,step',fun h e live old ↦ ?_⟩
  cases e
  have fed := ((generationIO_proof h _ live).1 4096 (payload t 268439552 (t.xn 3).toNat)).1
  simp only [old,← fed] at state
  simp only [old,← fed]
  refine ⟨state,rfl⟩

theorem headerFrame {s t : State} (safe : unchanged s t) :
    payload t 0x400804 449 = payload s 0x400804 449 := by
  refine List.map_congr_left fun i mem ↦ ?_
  have hi := List.mem_range.mp mem
  have e := safe (0x400804+i) (.inl ⟨by omega,by omega⟩)
  simp only [e]

theorem headerFrom (access : indexedAccess) (path : headPath) : headerAtSend := by
  refine fun ep n fs ws s tr t start image run' pc ↦ ?_
  have trail := trailInv _ t (projectPrefix ep n fs ws s tr t 0 start.1 run').2
  have ⟨_,_,_,⟨_,nr,_,ptr,size,fl,z4,z5⟩,_⟩ :=
    blockAt (start := 191) (n := 7) trail pc (by decide +kernel) (by decide +kernel) path
  have data := (headerFrame (access ep n fs ws s tr t start run').1).trans image
  have call : request t = .sendto (t.getX 0).toNat Tick.head := by
    have tag : (t.getX 8).toNat = 206 := (congrArg BitVec.toNat nr).trans rfl
    have flags : (t.getX 3).toNat = 16448 := (congrArg BitVec.toNat fl).trans rfl
    have p : (t.getX 1).toNat = 0x400804 := (congrArg BitVec.toNat ptr).trans rfl
    have len : (t.getX 2).toNat = 449 := (congrArg BitVec.toNat size).trans rfl
    simp only [request,tag,flags,z4,z5,p,len,↓reduceIte,and_true,data]
  refine ⟨call,fun ds watches ev u os live empty ↦ ?_⟩
  have c := os.2.1.trans call
  have k := os.2.2.1
  have x0 : u.getX 0 = resultX ev.ret := (congrArg (fun x : State => x.getX 0) os.2.2.2).trans rfl
  have len : Tick.head.length = 449 := by decide +kernel
  have full : ev.ret = .ok Tick.head.length ↔ u.getX 0 = 449#64 := by
    simp only [x0,len]
    cases r : ev.ret <;> simp only [kernelReply,call,r,kernelStep,decide_eq_true_eq,len] at k
    · simp only [Ret.ok.injEq, resultX]
      refine ⟨fun eq ↦ by simp only [eq],fun e ↦ ?_⟩
      have bound := k.1
      have num := congrArg BitVec.toNat e
      simp only [BitVec.toNat_ofNat,BitVec.reduceToNat] at num
      omega
    · cases k.1
    · cases k.1
    · cases k.1
    · have ⟨lo,hi,_⟩ := k.2
      refine ⟨fun e ↦ (by cases e),fun e ↦ False.elim ?_⟩
      have num := congrArg BitVec.toNat e
      simp only [resultX,BitVec.toNat_neg,BitVec.toNat_ofNat,BitVec.reduceToNat] at num
      omega
  have none : served tr (t.getX 0).toNat = false := by
    simp only [served,empty,Bool.and_false]
  cases ev with
  | mk tag r =>
    cases c
    have io := (generationIO_proof tr _ live).2.2 Tick.head r
    simp only [none,empty,Bool.false_eq_true,false_or,true_and] at io
    refine io.trans (and_congr full Iff.rfl)

def blank (tr : Trace) (f : Nat) : Prop :=
  got tr f = [] ∧ age tr f = 0 ∧ sendsTo f (connSteps tr f) = [] ∧ hungUp tr f = false

theorem acceptedBlank {s t : State} {fs ws ev} (os : svc fs ws s ev t)
    (tag : (s.getX 8).toNat = 242) (shape : osShape (s.getX 1).toNat (request s)) (tr : Trace) :
    0 ≤ ((t.getX 0#5).setWidth 32).toInt → blank (tr ++ [ev]) (t.getX 0#5).toNat := by
  have call : request s = .accept4 (s.getX 0).toNat := by
    simp only [request, tag] at shape
    simp only [request, tag]
    split at shape <;> first | (simp only [‹_ ∧ _ ∧ _›, and_true, ↓reduceIte]) | refine False.elim shape
  have k := os.2.2.1
  have x0 : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  have c := os.2.1.trans call
  simp only [x0]
  refine fun sign ↦ ?_
  cases r : ev.ret <;> simp only [kernelReply,call,r,kernelStep] at k
  · have eq := (smallResult _ k.2.1).2
    cases ev
    simp only at c r
    cases c
    cases r
    simp only [eq,blank,got,hungUp,age,connSteps,snocHistory,Step.acceptedAs,selfNat,↓reduceIte]
    refine ⟨rfl,rfl,rfl,rfl⟩
  · cases k.1
  · cases k.1
  · cases k.1
  · simp only [r] at sign
    have small := errnoBound _ 0 k.2.1 k.2.2.1 sign
    simp only [resultX,BitVec.toNat_neg,BitVec.toNat_ofNat] at small
    refine False.elim (by omega)

theorem addedBlank {s t : State} {fs ws ev f tr} (os : svc fs ws s ev t)
    (tag : (s.getX 8).toNat = 21) (live : isConn tr f = true) (empty : blank tr f) :
    blank (tr ++ [ev]) f := by
  have call := os.2.1
  simp only [request,tag] at call
  have still : ev.acceptedAs f = false := by
    split at call <;> simp only [Step.acceptedAs,call]
  have next := snocStory live ev still
  have same : story (tr ++ [ev]) f = story tr f := by
    split at call <;> simp only [next,evolve,received,ended,ticked,sent,call,Bool.or_false,
      List.append_nil,Bool.false_eq_true,↓reduceIte] <;> refine rfl
  refine ⟨?_,(congrArg (fun a : History => a.2.2.2) same).trans empty.2.1,
    (congrArg (fun a : History => a.2.2.1) same).trans empty.2.2.1,
    (congrArg (fun a : History => a.2.1) same).trans empty.2.2.2⟩
  cases e : afterAccept f tr with
  | none => simp only [isConn,e] at live; cases live
  | some xs =>
    have old := empty.1
    have no : received f ev = [] := by split at call <;> simp only [received,call]
    simp only [got,connSteps,e,Option.getD] at old
    simp only [got,connSteps,snocHistory,still,Bool.false_eq_true,↓reduceIte,e,Option.map,Option.getD,
      (snocIO f ev xs).1,no,List.append_nil,old]

theorem initFields {m : Mem} {p : BitVec 64} {f : Nat}
    (hf : f < 43064) (ptr : p.toNat = 268443648 + 16*f) :
    let u := write32 (write32 (write32 (write32 m p 1#32)
        (p + 4#64) 0#32) (p + 8#64) 0#32) (p + 12#64) 0#32
    slotMode u f = 1 ∧ field u f 4 = 0 ∧ field u f 12 = 0 ∧
    ∀ g, g < 43064 → g ≠ f → ∀ off, off ≤ 12 → field u g off = field m g off := by
  have a : (p+4#64).toNat = 268443648 + 16*f + 4 := by
    simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega
  have b : (p+8#64).toNat = 268443648 + 16*f + 8 := by
    simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega
  have c : (p+12#64).toNat = 268443648 + 16*f + 12 := by
    simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega
  refine ⟨congrArg BitVec.toNat (show read32 _ _ = 1#32 from ?_),?_,read32_write32_at _ _ _ _ c,
    fun g hg ne off ho ↦ ?_⟩
  · refine Eq.trans (read32_write32_off _ _ _ _ (by omega) (by omega) (by omega)) ?_
    refine Eq.trans (read32_write32_off _ _ _ _ (by omega) (by omega) (by omega)) ?_
    refine Eq.trans (read32_write32_off _ _ _ _ (by omega) (by omega) (by omega)) ?_
    refine read32_write32_at _ _ _ _ ptr
  · refine Eq.trans (read32_write32_off _ _ _ _ (by omega) (by omega) (by omega)) ?_
    refine Eq.trans (read32_write32_off _ _ _ _ (by omega) (by omega) (by omega)) ?_
    refine read32_write32_at _ _ _ _ a
  · refine Eq.trans (read32_write32_off _ _ _ _ (by omega) (by omega) (by omega)) ?_
    refine Eq.trans (read32_write32_off _ _ _ _ (by omega) (by omega) (by omega)) ?_
    refine Eq.trans (read32_write32_off _ _ _ _ (by omega) (by omega) (by omega)) ?_
    refine read32_write32_off _ _ _ _ (by omega) (by omega) (by omega)

-- Generated below by laws/loop_blocks.py.

theorem entry302 : pcAt 302 = 0x4005a0#64 := rfl
theorem word302 : instAt loopEnv 0x4005a0#64 = some (.ldrW 0x09#5 true 0x0c#5 0x0e#5) := rfl
theorem word303 : instAt loopEnv 0x4005a4#64 = some (.addImm false 0x001#12 0x0e#5 0x0e#5) := rfl
theorem word304 : instAt loopEnv 0x4005a8#64 = some (.strW 0x09#5 true 0x0c#5 0x0e#5) := rfl
theorem word305 : instAt loopEnv 0x4005ac#64 = some (.subsImmW false 0x005#12 0x0e#5 0x1f#5) := rfl
theorem word306 : instAt loopEnv 0x4005b0#64 = some (.bCond 0x7fff1#19 0x3#4) := rfl

theorem ageBlock_proof : ageBlock := by
  refine fun s ↦ ?_
  refine fun index small ↦ ?_
  simp only [A] at small
  have possible : (read32 s.mem (s.getX 12#5 + 12#64)).toNat = 0 ∨ (read32 s.mem (s.getX 12#5 + 12#64)).toNat = 1 ∨ (read32 s.mem (s.getX 12#5 + 12#64)).toNat = 2 ∨ (read32 s.mem (s.getX 12#5 + 12#64)).toNat = 3 ∨ (read32 s.mem (s.getX 12#5 + 12#64)).toNat = 4 := by omega
  refine possible.elim (fun e ↦ ?_) (fun possible ↦ ?_)
  · have load : (read32 s.mem (s.getX 12#5 + 12#64)) = 0#32 := BitVec.eq_of_toNat_eq e
    have test : conditionHolds 3#4 (addWithCarry 1#32 0xfffffffa#32 true).2 = true := by decide +kernel
    simp only [load,test,quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, index, BitVec.reduceNot,
    entry302, exec_ldrW, word302, exec_addImm, word303, exec_strW,
    word304, exec_subsImmW, word305, exec_bCond, word306]
    refine rfl
  refine possible.elim (fun e ↦ ?_) (fun possible ↦ ?_)
  · have load : (read32 s.mem (s.getX 12#5 + 12#64)) = 1#32 := BitVec.eq_of_toNat_eq e
    have test : conditionHolds 3#4 (addWithCarry 2#32 0xfffffffa#32 true).2 = true := by decide +kernel
    simp only [load,test,quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, index, BitVec.reduceNot,
    entry302, exec_ldrW, word302, exec_addImm, word303, exec_strW,
    word304, exec_subsImmW, word305, exec_bCond, word306]
    refine rfl
  refine possible.elim (fun e ↦ ?_) (fun possible ↦ ?_)
  · have load : (read32 s.mem (s.getX 12#5 + 12#64)) = 2#32 := BitVec.eq_of_toNat_eq e
    have test : conditionHolds 3#4 (addWithCarry 3#32 0xfffffffa#32 true).2 = true := by decide +kernel
    simp only [load,test,quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, index, BitVec.reduceNot,
    entry302, exec_ldrW, word302, exec_addImm, word303, exec_strW,
    word304, exec_subsImmW, word305, exec_bCond, word306]
    refine rfl
  refine possible.elim (fun e ↦ ?_) (fun possible ↦ ?_)
  · have load : (read32 s.mem (s.getX 12#5 + 12#64)) = 3#32 := BitVec.eq_of_toNat_eq e
    have test : conditionHolds 3#4 (addWithCarry 4#32 0xfffffffa#32 true).2 = true := by decide +kernel
    simp only [load,test,quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, index, BitVec.reduceNot,
    entry302, exec_ldrW, word302, exec_addImm, word303, exec_strW,
    word304, exec_subsImmW, word305, exec_bCond, word306]
    refine rfl
  have e := possible
  · have load : (read32 s.mem (s.getX 12#5 + 12#64)) = 4#32 := BitVec.eq_of_toNat_eq e
    have test : conditionHolds 3#4 (addWithCarry 5#32 0xfffffffa#32 true).2 = false := by decide +kernel
    simp only [load,test,quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, index, BitVec.reduceNot,
    entry302, exec_ldrW, word302, exec_addImm, word303, exec_strW,
    word304, exec_subsImmW, word305, exec_bCond, word306]
    refine rfl

theorem entry184 : pcAt 184 = 0x4003c8#64 := rfl
theorem word184 : instAt loopEnv 0x4003c8#64 = some (.addShift 0x1c#5 0x04#6 0x1a#5 0x0c#5) := rfl
theorem word185 : instAt loopEnv 0x4003cc#64 = some (.movz true 0x0#2 0x0002#16 0x09#5) := rfl
theorem word186 : instAt loopEnv 0x4003d0#64 = some (.ldrW 0x09#5 true 0x0c#5 0x0d#5) := rfl
theorem word187 : instAt loopEnv 0x4003d4#64 = some (.subsImmW false 0x000#12 0x0d#5 0x1f#5) := rfl
theorem word188 : instAt loopEnv 0x4003d8#64 = some (.bCond 0x7ffd9#19 0x0#4) := rfl
theorem word189 : instAt loopEnv 0x4003dc#64 = some (.subsImmW false 0x001#12 0x0d#5 0x1f#5) := rfl
theorem word190 : instAt loopEnv 0x4003e0#64 = some (.bCond 0x0000e#19 0x1#4) := rfl
theorem word204 : instAt loopEnv 0x400418#64 = some (.subsImmW false 0x002#12 0x0d#5 0x1f#5) := rfl
theorem word205 : instAt loopEnv 0x40041c#64 = some (.bCond 0x0000c#19 0x1#4) := rfl

theorem verdictPath_proof : verdictPath := by
  refine fun s ↦ ?_
  refine fun f v small fd table code bound ↦ ?_
  have addr : s.getX 26#5 + (s.getX 28#5 <<< 4) + 8#64 =
      BitVec.ofNat 64 (268443648 + 16*f + 8) := by
    refine eq_ofNat_of_toNat ?_
    simp only [table,BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,
      Nat.reducePow,BitVec.reduceToNat,fd]; omega
  have casesV : v = 0 ∨ v = 1 ∨ v = 2 ∨ v = 3 := by omega
  refine casesV.elim (fun e ↦ ?_) (fun casesV ↦ ?_)
  · have load : read32 s.mem (BitVec.ofNat 64 (268443648 + 16*f + 8)) = 0#32 :=
      BitVec.eq_of_toNat_eq (code.trans e)
    simp only [e, show conditionHolds 0#4 (addWithCarry 0#32 4294967295#32 true).2 = true by decide +kernel, quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, dispatch, pending,
    serve, notFound, addr, load, fd, BitVec.reduceNot,
    entry184, exec_addShift, word184, exec_movz, word185, exec_ldrW,
    word186, exec_subsImmW, word187, exec_bCond, word188, word189,
    word190, word204, word205]
    refine rfl
  refine casesV.elim (fun e ↦ ?_) (fun casesV ↦ ?_)
  · have load : read32 s.mem (BitVec.ofNat 64 (268443648 + 16*f + 8)) = 1#32 :=
      BitVec.eq_of_toNat_eq (code.trans e)
    simp only [e, show ¬ (1 : Nat) = 0 by decide +kernel,
      show conditionHolds 0#4 (addWithCarry 1#32 4294967295#32 true).2 = false by decide +kernel,
      show conditionHolds 1#4 (addWithCarry 1#32 4294967294#32 true).2 = false by decide +kernel, quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, dispatch, pending,
    serve, notFound, addr, load, fd, BitVec.reduceNot,
    entry184, exec_addShift, word184, exec_movz, word185, exec_ldrW,
    word186, exec_subsImmW, word187, exec_bCond, word188, word189,
    word190, word204, word205]
    refine rfl
  refine casesV.elim (fun e ↦ ?_) (fun casesV ↦ ?_)
  · have load : read32 s.mem (BitVec.ofNat 64 (268443648 + 16*f + 8)) = 2#32 :=
      BitVec.eq_of_toNat_eq (code.trans e)
    simp only [e, show ¬ (2 : Nat) = 0 by decide +kernel,
      show ¬ (2 : Nat) = 1 by decide +kernel,
      show conditionHolds 0#4 (addWithCarry 2#32 4294967295#32 true).2 = false by decide +kernel,
      show conditionHolds 1#4 (addWithCarry 2#32 4294967294#32 true).2 = true by decide +kernel,
      show conditionHolds 1#4 (addWithCarry 2#32 4294967293#32 true).2 = false by decide +kernel, quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, dispatch, pending,
    serve, notFound, addr, load, fd, BitVec.reduceNot,
    entry184, exec_addShift, word184, exec_movz, word185, exec_ldrW,
    word186, exec_subsImmW, word187, exec_bCond, word188, word189,
    word190, word204, word205]
    refine rfl
  have e := casesV
  · have load : read32 s.mem (BitVec.ofNat 64 (268443648 + 16*f + 8)) = 3#32 :=
      BitVec.eq_of_toNat_eq (code.trans e)
    simp only [e, show ¬ (3 : Nat) = 0 by decide +kernel,
      show ¬ (3 : Nat) = 1 by decide +kernel,
      show ¬ (3 : Nat) = 2 by decide +kernel,
      show conditionHolds 0#4 (addWithCarry 3#32 4294967295#32 true).2 = false by decide +kernel,
      show conditionHolds 1#4 (addWithCarry 3#32 4294967294#32 true).2 = true by decide +kernel,
      show conditionHolds 1#4 (addWithCarry 3#32 4294967293#32 true).2 = true by decide +kernel, quietTo, runs_rules, stepAt, stepInst, getX_set, pc_set,
    nzcv_set, mem_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceAdd,
    BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero,
    BitVec.zero_or, Nat.reduceMul, ↓reduceIte, eq_self, true_and, and_true,
    Bool.false_eq_true, atTrap, loopFlags, oneWord, getW_eq, getWSP_eq,
    setW_eq, BitVec.reduceHShiftLeft, spMisaligned_eq, decide_false, Bool.false_and, loopEnv_allow,
    true_or, or_true, BitVec.add_zero, addWithCarry_sub32, dispatch, pending,
    serve, notFound, addr, load, fd, BitVec.reduceNot,
    entry184, exec_addShift, word184, exec_movz, word185, exec_ldrW,
    word186, exec_subsImmW, word187, exec_bCond, word188, word189,
    word190, word204, word205]
    refine rfl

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
def need137 (s : State) : Prop := True
def need145 (s : State) : Prop := positiveBound (s.getX 0#5) 64
def need146 (s : State) : Prop := onPositive s 64
def need147 (s : State) : Prop := (s.getX 0#5).toNat ≤ 64
def need148 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64
def need149 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat
def need150 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ ifDifferent s 23 22
def need151 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat < (s.getX 22#5).toNat
def need152 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat < (s.getX 22#5).toNat ∧ (s.getX 11#5).toNat = 4 * (s.getX 23#5).toNat
def need153 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat < (s.getX 22#5).toNat ∧ (s.getX 11#5).toNat = 4 * (s.getX 23#5).toNat + 2
def need161 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ ifBelow s
def need162 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 10#5).toNat < 43064
def need163 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 10#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 10#5).toNat
def need167 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat
def need172 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ positiveBound (s.getX 0#5) 4096
def need178 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ onPositive s 4096
def need179 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ 0 < (s.getX 0#5).toNat ∧ (s.getX 0#5).toNat ≤ 4096
def need180 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ 0 < (s.getX 3#5).toNat ∧ (s.getX 3#5).toNat ≤ 4096
def need181 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ 0 < (s.getX 3#5).toNat ∧ (s.getX 3#5).toNat ≤ 4096 ∧ (s.getX 0#5).toNat = 268443652 + 16 * (s.getX 28#5).toNat
def need182 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ 0 < (s.getX 3#5).toNat ∧ (s.getX 3#5).toNat ≤ 4096 ∧ (s.getX 0#5).toNat = 268443652 + 16 * (s.getX 28#5).toNat ∧ (s.getX 1#5).toNat = 268443656 + 16 * (s.getX 28#5).toNat
def need183 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ 0 < (s.getX 3#5).toNat ∧ (s.getX 3#5).toNat ≤ 4096 ∧ (s.getX 0#5).toNat = 268443652 + 16 * (s.getX 28#5).toNat ∧ (s.getX 1#5).toNat = 268443656 + 16 * (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 268439552
def need184 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064
def need186 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ (s.getX 9#5).toNat = 2
def need233 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 294
def need246 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 310
def need254 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ slotRange s
def need255 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 1 ∧ slotRange s
def need258 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 2 ∧ slotRange s
def need260 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 3 ∧ slotRange s
def need282 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 0#5).toNat = 268443648
def need283 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 0#5).toNat = 268443648 ∧ (s.getX 1#5).toNat = 268436480
def need284 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 0#5).toNat = 268443648 ∧ (s.getX 1#5).toNat = 268436480 ∧ (s.getX 2#5).toNat ≤ 43064
def need286 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 0#5).toNat = 268436544
def need288 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 256 ∧ (s.getX 0#5).toNat = 268436544
def need291 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat
def need292 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ ifDifferent s 15 25
def need293 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat < (s.getX 25#5).toNat
def need294 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat < (s.getX 25#5).toNat ∧ slotRange s
def need296 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s
def need302 (s : State) : Prop := (s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 3 ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s

def grid (i : Nat) : State → Prop :=
  let k := i - 137
  let page := [[need137, need137, need137, need137, need137, need137, need137, need137, need145, need146, need147, need148, need149, need150, need151, need152],
    [need153, need151, need149, need149, need149, need149, need149, need149, need161, need162, need163, need163, need163, need163, need167, need167],
    [need167, need167, need167, need172, need172, need172, need172, need172, need172, need178, need179, need180, need181, need182, need183, need184],
    [need167, need186, need167, need167, need167, need167, need167, need167, need167, need167, need167, need167, need167, need167, need167, need167],
    [need167, need167, need184, need184, need184, need184, need184, need184, need184, need184, need184, need184, need184, need184, need184, need184],
    [need184, need184, need184, need184, need167, need149, need149, need149, need149, need149, need149, need149, need149, need149, need149, need149],
    [need233, need149, need149, need149, need149, need149, need149, need149, need149, need149, need149, need149, need149, need246, need149, need149],
    [need149, need149, need149, need149, need149, need254, need255, need255, need254, need258, need254, need260, need149, need149, need149, need149],
    [need149, need149, need149, need149, need149, need149, need149, need149, need149, need149, need149, need149, need149, need149, need149, need149],
    [need149, need282, need283, need284, need149, need286, need286, need288, need286, need149, need291, need292, need293, need294, need294, need296],
    [need296, need296, need296, need296, need296, need302, need302, need302, need296, need296, need296, need296, need296, need296, need296, need296],
    [need296, need296, need296, need296, need296, need296, need296, need296, need296, need291, need291]].getD (k / 16) []
  page.getD (k % 16) (fun _ => False)
theorem card137 (s : State) : grid 137 s = (True) := rfl
theorem card138 (s : State) : grid 138 s = (True) := rfl
theorem card139 (s : State) : grid 139 s = (True) := rfl
theorem card140 (s : State) : grid 140 s = (True) := rfl
theorem card141 (s : State) : grid 141 s = (True) := rfl
theorem card142 (s : State) : grid 142 s = (True) := rfl
theorem card143 (s : State) : grid 143 s = (True) := rfl
theorem card144 (s : State) : grid 144 s = (True) := rfl
theorem card145 (s : State) : grid 145 s = (positiveBound (s.getX 0#5) 64) := rfl
theorem card146 (s : State) : grid 146 s = (onPositive s 64) := rfl
theorem card147 (s : State) : grid 147 s = ((s.getX 0#5).toNat ≤ 64) := rfl
theorem card148 (s : State) : grid 148 s = ((s.getX 22#5).toNat ≤ 64) := rfl
theorem card149 (s : State) : grid 149 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card150 (s : State) : grid 150 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ ifDifferent s 23 22) := rfl
theorem card151 (s : State) : grid 151 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat < (s.getX 22#5).toNat) := rfl
theorem card152 (s : State) : grid 152 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat < (s.getX 22#5).toNat ∧ (s.getX 11#5).toNat = 4 * (s.getX 23#5).toNat) := rfl
theorem card153 (s : State) : grid 153 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat < (s.getX 22#5).toNat ∧ (s.getX 11#5).toNat = 4 * (s.getX 23#5).toNat + 2) := rfl
theorem card154 (s : State) : grid 154 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat < (s.getX 22#5).toNat) := rfl
theorem card155 (s : State) : grid 155 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card156 (s : State) : grid 156 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card157 (s : State) : grid 157 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card158 (s : State) : grid 158 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card159 (s : State) : grid 159 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card160 (s : State) : grid 160 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card161 (s : State) : grid 161 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ ifBelow s) := rfl
theorem card162 (s : State) : grid 162 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 10#5).toNat < 43064) := rfl
theorem card163 (s : State) : grid 163 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 10#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 10#5).toNat) := rfl
theorem card164 (s : State) : grid 164 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 10#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 10#5).toNat) := rfl
theorem card165 (s : State) : grid 165 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 10#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 10#5).toNat) := rfl
theorem card166 (s : State) : grid 166 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 10#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 10#5).toNat) := rfl
theorem card167 (s : State) : grid 167 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card168 (s : State) : grid 168 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card169 (s : State) : grid 169 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card170 (s : State) : grid 170 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card171 (s : State) : grid 171 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card172 (s : State) : grid 172 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ positiveBound (s.getX 0#5) 4096) := rfl
theorem card173 (s : State) : grid 173 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ positiveBound (s.getX 0#5) 4096) := rfl
theorem card174 (s : State) : grid 174 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ positiveBound (s.getX 0#5) 4096) := rfl
theorem card175 (s : State) : grid 175 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ positiveBound (s.getX 0#5) 4096) := rfl
theorem card176 (s : State) : grid 176 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ positiveBound (s.getX 0#5) 4096) := rfl
theorem card177 (s : State) : grid 177 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ positiveBound (s.getX 0#5) 4096) := rfl
theorem card178 (s : State) : grid 178 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ onPositive s 4096) := rfl
theorem card179 (s : State) : grid 179 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ 0 < (s.getX 0#5).toNat ∧ (s.getX 0#5).toNat ≤ 4096) := rfl
theorem card180 (s : State) : grid 180 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ 0 < (s.getX 3#5).toNat ∧ (s.getX 3#5).toNat ≤ 4096) := rfl
theorem card181 (s : State) : grid 181 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ 0 < (s.getX 3#5).toNat ∧ (s.getX 3#5).toNat ≤ 4096 ∧ (s.getX 0#5).toNat = 268443652 + 16 * (s.getX 28#5).toNat) := rfl
theorem card182 (s : State) : grid 182 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ 0 < (s.getX 3#5).toNat ∧ (s.getX 3#5).toNat ≤ 4096 ∧ (s.getX 0#5).toNat = 268443652 + 16 * (s.getX 28#5).toNat ∧ (s.getX 1#5).toNat = 268443656 + 16 * (s.getX 28#5).toNat) := rfl
theorem card183 (s : State) : grid 183 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ 0 < (s.getX 3#5).toNat ∧ (s.getX 3#5).toNat ≤ 4096 ∧ (s.getX 0#5).toNat = 268443652 + 16 * (s.getX 28#5).toNat ∧ (s.getX 1#5).toNat = 268443656 + 16 * (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 268439552) := rfl
theorem card184 (s : State) : grid 184 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card185 (s : State) : grid 185 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card186 (s : State) : grid 186 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat ∧ (s.getX 9#5).toNat = 2) := rfl
theorem card187 (s : State) : grid 187 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card188 (s : State) : grid 188 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card189 (s : State) : grid 189 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card190 (s : State) : grid 190 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card191 (s : State) : grid 191 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card192 (s : State) : grid 192 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card193 (s : State) : grid 193 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card194 (s : State) : grid 194 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card195 (s : State) : grid 195 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card196 (s : State) : grid 196 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card197 (s : State) : grid 197 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card198 (s : State) : grid 198 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card199 (s : State) : grid 199 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card200 (s : State) : grid 200 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card201 (s : State) : grid 201 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card202 (s : State) : grid 202 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card203 (s : State) : grid 203 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card204 (s : State) : grid 204 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card205 (s : State) : grid 205 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card206 (s : State) : grid 206 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card207 (s : State) : grid 207 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card208 (s : State) : grid 208 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card209 (s : State) : grid 209 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card210 (s : State) : grid 210 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card211 (s : State) : grid 211 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card212 (s : State) : grid 212 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card213 (s : State) : grid 213 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card214 (s : State) : grid 214 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card215 (s : State) : grid 215 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card216 (s : State) : grid 216 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card217 (s : State) : grid 217 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card218 (s : State) : grid 218 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card219 (s : State) : grid 219 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card220 (s : State) : grid 220 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064) := rfl
theorem card221 (s : State) : grid 221 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 28#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 28#5).toNat) := rfl
theorem card222 (s : State) : grid 222 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card223 (s : State) : grid 223 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card224 (s : State) : grid 224 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card225 (s : State) : grid 225 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card226 (s : State) : grid 226 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card227 (s : State) : grid 227 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card228 (s : State) : grid 228 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card229 (s : State) : grid 229 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card230 (s : State) : grid 230 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card231 (s : State) : grid 231 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card232 (s : State) : grid 232 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card233 (s : State) : grid 233 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 294) := rfl
theorem card234 (s : State) : grid 234 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card235 (s : State) : grid 235 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card236 (s : State) : grid 236 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card237 (s : State) : grid 237 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card238 (s : State) : grid 238 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card239 (s : State) : grid 239 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card240 (s : State) : grid 240 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card241 (s : State) : grid 241 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card242 (s : State) : grid 242 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card243 (s : State) : grid 243 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card244 (s : State) : grid 244 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card245 (s : State) : grid 245 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card246 (s : State) : grid 246 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 310) := rfl
theorem card247 (s : State) : grid 247 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card248 (s : State) : grid 248 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card249 (s : State) : grid 249 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card250 (s : State) : grid 250 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card251 (s : State) : grid 251 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card252 (s : State) : grid 252 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card253 (s : State) : grid 253 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card254 (s : State) : grid 254 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ slotRange s) := rfl
theorem card255 (s : State) : grid 255 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 1 ∧ slotRange s) := rfl
theorem card256 (s : State) : grid 256 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 1 ∧ slotRange s) := rfl
theorem card257 (s : State) : grid 257 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ slotRange s) := rfl
theorem card258 (s : State) : grid 258 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 2 ∧ slotRange s) := rfl
theorem card259 (s : State) : grid 259 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ slotRange s) := rfl
theorem card260 (s : State) : grid 260 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 3 ∧ slotRange s) := rfl
theorem card261 (s : State) : grid 261 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card262 (s : State) : grid 262 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card263 (s : State) : grid 263 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card264 (s : State) : grid 264 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card265 (s : State) : grid 265 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card266 (s : State) : grid 266 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card267 (s : State) : grid 267 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card268 (s : State) : grid 268 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card269 (s : State) : grid 269 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card270 (s : State) : grid 270 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card271 (s : State) : grid 271 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card272 (s : State) : grid 272 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card273 (s : State) : grid 273 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card274 (s : State) : grid 274 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card275 (s : State) : grid 275 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card276 (s : State) : grid 276 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card277 (s : State) : grid 277 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card278 (s : State) : grid 278 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card279 (s : State) : grid 279 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card280 (s : State) : grid 280 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card281 (s : State) : grid 281 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card282 (s : State) : grid 282 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 0#5).toNat = 268443648) := rfl
theorem card283 (s : State) : grid 283 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 0#5).toNat = 268443648 ∧ (s.getX 1#5).toNat = 268436480) := rfl
theorem card284 (s : State) : grid 284 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 0#5).toNat = 268443648 ∧ (s.getX 1#5).toNat = 268436480 ∧ (s.getX 2#5).toNat ≤ 43064) := rfl
theorem card285 (s : State) : grid 285 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card286 (s : State) : grid 286 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 0#5).toNat = 268436544) := rfl
theorem card287 (s : State) : grid 287 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 0#5).toNat = 268436544) := rfl
theorem card288 (s : State) : grid 288 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 256 ∧ (s.getX 0#5).toNat = 268436544) := rfl
theorem card289 (s : State) : grid 289 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 0#5).toNat = 268436544) := rfl
theorem card290 (s : State) : grid 290 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat) := rfl
theorem card291 (s : State) : grid 291 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat) := rfl
theorem card292 (s : State) : grid 292 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ ifDifferent s 15 25) := rfl
theorem card293 (s : State) : grid 293 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat < (s.getX 25#5).toNat) := rfl
theorem card294 (s : State) : grid 294 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat < (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card295 (s : State) : grid 295 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat < (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card296 (s : State) : grid 296 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card297 (s : State) : grid 297 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card298 (s : State) : grid 298 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card299 (s : State) : grid 299 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card300 (s : State) : grid 300 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card301 (s : State) : grid 301 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card302 (s : State) : grid 302 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 3 ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card303 (s : State) : grid 303 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 3 ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card304 (s : State) : grid 304 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 9#5).toNat = 3 ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card305 (s : State) : grid 305 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card306 (s : State) : grid 306 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card307 (s : State) : grid 307 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card308 (s : State) : grid 308 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card309 (s : State) : grid 309 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card310 (s : State) : grid 310 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card311 (s : State) : grid 311 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card312 (s : State) : grid 312 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card313 (s : State) : grid 313 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card314 (s : State) : grid 314 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card315 (s : State) : grid 315 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card316 (s : State) : grid 316 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card317 (s : State) : grid 317 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card318 (s : State) : grid 318 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card319 (s : State) : grid 319 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card320 (s : State) : grid 320 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card321 (s : State) : grid 321 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat ∧ slotRange s) := rfl
theorem card322 (s : State) : grid 322 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat) := rfl
theorem card323 (s : State) : grid 323 s = ((s.getX 22#5).toNat ≤ 64 ∧ (s.getX 23#5).toNat ≤ (s.getX 22#5).toNat ∧ (s.getX 15#5).toNat ≤ (s.getX 25#5).toNat) := rfl

theorem row137 : Row grid 137 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  have f : fetch loopEnv s.pc = some 0xaa1303e0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x13#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨138, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card138, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]

theorem row138 : Row grid 138 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  have f : fetch loopEnv s.pc = some 0xaa1b03e1 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x1b#5 0x00#6 0x1f#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨139, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card139, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]

theorem row139 : Row grid 139 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  have f : fetch loopEnv s.pc = some 0xd2800802 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0040#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨140, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card140, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]

theorem row140 : Row grid 140 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  have f : fetch loopEnv s.pc = some 0x12800003 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movnW 0#2 0#16 3#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movnW] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨141, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card141, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]

theorem row141 : Row grid 141 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨142, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card142, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]

theorem row142 : Row grid 142 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  have f : fetch loopEnv s.pc = some 0xd2800105 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0008#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨143, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card143, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]

theorem row143 : Row grid 143 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  have f : fetch loopEnv s.pc = some 0xd28002c8 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0016#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨144, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card144, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]

theorem row144 : Row grid 144 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have size := waitBound os trail pc waitArgs_proof
  refine ⟨145, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card145]
  refine size

theorem row145 : Row grid 145 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card145] at inv
  have wait := inv
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨146, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card146, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ?_
  · simp only [onPositive, nzcv_set, getX_set, setW_eq, BitVec.reduceEq, ↓reduceIte]
    refine fun h ↦ ⟨pastZero h, wait (notLE h)⟩

theorem row146 : Row grid 146 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card146] at inv
  have wait := inv
  have f : fetch loopEnv s.pc = some 0x54fffeed := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7fff7#19 0xd#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨137, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card137, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  have untaken : ¬ conditionHolds 13#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨147, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card147, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine (wait untaken).2

theorem row147 : Row grid 147 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card147] at inv
  have len := inv
  have f : fetch loopEnv s.pc = some 0xaa0003f6 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x16#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨148, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card148, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine len

theorem row148 : Row grid 148 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card148] at inv
  have batch := inv
  have f : fetch loopEnv s.pc = some 0xd2800017 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x17#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨149, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, Nat.zero_le _⟩

theorem row149 : Row grid 149 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card149] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb1602ff := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsShift 0x16#5 0x00#6 0x17#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨150, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card150, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, ?_⟩
  · refine fun h eq ↦ h ?_
    simp only [nzcv_set, BitVec.reduceToNat, BitVec.shiftLeft_zero, cmp_eq]
    refine eq

theorem row150 : Row grid 150 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card150] at inv
  have ⟨batch, cursor, cmp⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffe60 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7fff3#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨137, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card137, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  have untaken : ¬ conditionHolds 0#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨151, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card151, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, ?_⟩
  · have ne := cmp untaken
    refine Nat.lt_of_le_of_ne cursor (fun e ↦ ne (BitVec.eq_of_toNat_eq e))

theorem row151 : Row grid 151 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card151] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd37ef6eb := by simp only [pc]; decide +kernel
  refine normalRow (i := .ubfm 0x3e#6 0x3d#6 0x17#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have masks : decodeBitMasks true 61#6 62#6 false = some (0xfffffffffffffffc#64, 0xffffffffffffffff#64) := rfl
  simp only [exec_ubfm, masks, BitVec.reduceToNat, lsl2] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨152, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card152, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row152 : Row grid 152 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card152] at inv
  have ⟨batch, cursor, idx⟩ := inv
  have f : fetch loopEnv s.pc = some 0x9100096b := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x002#12 0x0b#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨153, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card153, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row153 : Row grid 153 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card153] at inv
  have ⟨batch, cursor, idx⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb86b7b6a := by simp only [pc]; decide +kernel
  refine normalRow (i := .ldrW 0x0b#5 true 0x1b#5 0x0a#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have hi := batch
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    cases st
  refine ⟨154, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card154, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row154 : Row grid 154 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card154] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x910006f7 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x001#12 0x17#5 0x17#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨155, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card155, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row155 : Row grid 155 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card155] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb14015f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsShift 0x14#5 0x00#6 0x0a#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨156, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card156, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row156 : Row grid 156 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card156] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000e40 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x00072#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨270, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card270, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨157, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card157, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row157 : Row grid 157 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card157] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb15014b := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsShift 0x15#5 0x00#6 0x0a#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨158, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card158, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row158 : Row grid 158 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card158] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100217f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x008#12 0x0b#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨159, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card159, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row159 : Row grid 159 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card159] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000823 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x00041#19 0x3#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨224, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card224, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨160, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card160, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row160 : Row grid 160 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card160] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb19015f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsShift 0x19#5 0x00#6 0x0a#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨161, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card161, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, ?_⟩
  · refine fun h ↦ ?_
    simp only [nzcv_set, BitVec.reduceToNat, BitVec.shiftLeft_zero, cmp_cs] at h
    refine Nat.lt_of_not_ge h

theorem row161 : Row grid 161 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card161] at inv
  have ⟨batch, cursor, cmp⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffe82 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7fff4#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  have untaken : ¬ conditionHolds 2#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨162, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card162, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, Nat.lt_of_lt_of_le (cmp untaken) water.1⟩

theorem row162 : Row grid 162 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card162] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x8b0a134c := by simp only [pc]; decide +kernel
  refine normalRow (i := .addShift 0x0a#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨163, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card163, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row163 : Row grid 163 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card163] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb87f698d := by simp only [pc]; decide +kernel
  refine normalRow (i := .ldrW 0x1f#5 false 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have hi := batch
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    cases st
  refine ⟨164, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card164, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row164 : Row grid 164 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card164] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710001bf := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x000#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨165, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card165, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row165 : Row grid 165 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card165] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffe00 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7fff0#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨166, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card166, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row166 : Row grid 166 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card166] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0a03fc := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x0a#5 0x00#6 0x1f#5 0x1c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨167, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card167, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row167 : Row grid 167 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card167] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨168, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card168, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row168 : Row grid 168 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card168] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91400761 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm true 0x001#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨169, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card169, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row169 : Row grid 169 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card169] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2820002 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x1000#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨170, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card170, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row170 : Row grid 170 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card170] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28007e8 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x003f#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨171, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card171, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row171 : Row grid 171 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card171] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have size := readBound os trail pc readArgs_proof
  refine ⟨172, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card172]
  simp only [slotRange, svcRegs os 22#5 (by decide +kernel), svcRegs os 23#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel)]
  refine ⟨batch, cursor, client, slot, size⟩

theorem row172 : Row grid 172 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card172] at inv
  have ⟨batch, cursor, client, slot, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91002c09 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x00b#12 0x00#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨173, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card173, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, read⟩

theorem row173 : Row grid 173 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card173] at inv
  have ⟨batch, cursor, client, slot, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨174, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card174, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, read⟩

theorem row174 : Row grid 174 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card174] at inv
  have ⟨batch, cursor, client, slot, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000520 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x00029#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨215, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card215, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor, client⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨175, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card175, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, read⟩

theorem row175 : Row grid 175 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card175] at inv
  have ⟨batch, cursor, client, slot, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100013f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x000#12 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨176, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card176, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, read⟩

theorem row176 : Row grid 176 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card176] at inv
  have ⟨batch, cursor, client, slot, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffca0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7ffe5#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨177, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card177, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, read⟩

theorem row177 : Row grid 177 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card177] at inv
  have ⟨batch, cursor, client, slot, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨178, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card178, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, ?_⟩
  · simp only [onPositive, nzcv_set, getX_set, setW_eq, BitVec.reduceEq, ↓reduceIte]
    refine fun h ↦ ⟨pastZero h, read (notLE h)⟩

theorem row178 : Row grid 178 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card178] at inv
  have ⟨batch, cursor, client, slot, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x540004ed := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x00027#19 0xd#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨217, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card217, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor, client⟩
  have untaken : ¬ conditionHolds 13#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨179, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card179, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, (read untaken).1, (read untaken).2⟩

theorem row179 : Row grid 179 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card179] at inv
  have ⟨batch, cursor, client, slot, nonempty, len⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0003e3 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨180, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card180, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, nonempty, len⟩

theorem row180 : Row grid 180 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card180] at inv
  have ⟨batch, cursor, client, slot, nonempty, len⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91001180 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x004#12 0x0c#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨181, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card181, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, nonempty, len, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row181 : Row grid 181 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card181] at inv
  have ⟨batch, cursor, client, slot, nonempty, len, st⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91002181 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x008#12 0x0c#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨182, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card182, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, nonempty, len, st, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row182 : Row grid 182 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card182] at inv
  have ⟨batch, cursor, client, slot, nonempty, len, st, val⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91400762 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm true 0x001#12 0x1b#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨183, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card183, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, nonempty, len, st, val, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row183 : Row grid 183 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card183] at inv
  have ⟨batch, cursor, client, slot, nonempty, len, st, val, buf⟩ := inv
  have f : fetch loopEnv s.pc = some 0x94000090 := by simp only [pc]; decide +kernel
  refine externalRow f rfl (by decide +kernel) (fun t call ↦ ?_)
  have ⟨frame, ret, regs⟩ := parseReturn pc sp lit client len st val buf call
  refine ⟨frame, 184, by decide +kernel, ret, ?_⟩
  simp only [card184, regs.1, regs.2.1, regs.2.2.1]
  refine ⟨batch, cursor, client⟩

theorem row184 : Row grid 184 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card184] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x8b1c134c := by simp only [pc]; decide +kernel
  refine normalRow (i := .addShift 0x1c#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨185, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card185, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row185 : Row grid 185 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card185] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨186, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card186, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot, rfl⟩

theorem row186 : Row grid 186 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card186] at inv
  have ⟨batch, cursor, client, slot, idx⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb869798d := by simp only [pc]; decide +kernel
  refine normalRow (i := .ldrW 0x09#5 true 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have hi := batch
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    cases st
  refine ⟨187, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card187, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row187 : Row grid 187 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card187] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710001bf := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x000#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨188, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card188, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row188 : Row grid 188 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card188] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffb20 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7ffd9#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨189, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card189, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row189 : Row grid 189 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card189] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710005bf := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x001#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨190, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card190, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row190 : Row grid 190 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card190] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0x540001c1 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x0000e#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨204, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card204, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor, client⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨191, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card191, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row191 : Row grid 191 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card191] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨192, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card192, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row192 : Row grid 192 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card192] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0x100020e1 := by simp only [pc]; decide +kernel
  refine normalRow (i := .adr 0x0#2 0x00107#19 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_adr] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨193, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card193, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row193 : Row grid 193 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card193] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2803822 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x01c1#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨194, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card194, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row194 : Row grid 194 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card194] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨195, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card195, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row195 : Row grid 195 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card195] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨196, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card196, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row196 : Row grid 196 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card196] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨197, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card197, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row197 : Row grid 197 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card197] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨198, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card198, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row198 : Row grid 198 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card198] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨199, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card199]
  simp only [slotRange, svcRegs os 22#5 (by decide +kernel), svcRegs os 23#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel)]
  refine ⟨batch, cursor, client, slot⟩

theorem row199 : Row grid 199 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card199] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb02001f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsShift 0x02#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨200, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card200, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row200 : Row grid 200 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card200] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000221 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x00011#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨217, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card217, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor, client⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨201, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card201, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row201 : Row grid 201 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card201] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨202, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card202, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, slot⟩

theorem row202 : Row grid 202 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card202] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb83f6989 := by simp only [pc]; decide +kernel
  refine normalRow (i := .strW 0x1f#5 false 0x0c#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have hi := batch
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    refine .inl (by omega)
  refine ⟨203, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card203, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row203 : Row grid 203 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card203] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x17ffffca := by simp only [pc]; decide +kernel
  refine normalRow (i := .b 0x3ffffca#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨149, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row204 : Row grid 204 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card204] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨205, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card205, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row205 : Row grid 205 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card205] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000181 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x0000c#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨217, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card217, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor, client⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨206, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card206, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row206 : Row grid 206 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card206] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨207, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card207, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row207 : Row grid 207 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card207] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x10002d21 := by simp only [pc]; decide +kernel
  refine normalRow (i := .adr 0x0#2 0x00169#19 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_adr] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨208, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card208, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row208 : Row grid 208 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card208] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800ca2 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0065#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨209, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card209, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row209 : Row grid 209 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card209] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨210, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card210, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row210 : Row grid 210 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card210] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨211, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card211, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row211 : Row grid 211 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card211] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨212, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card212, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row212 : Row grid 212 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card212] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨213, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card213, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row213 : Row grid 213 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card213] at inv
  have ⟨batch, cursor, client⟩ := inv
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨214, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card214]
  simp only [slotRange, svcRegs os 22#5 (by decide +kernel), svcRegs os 23#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel)]
  refine ⟨batch, cursor, client⟩

theorem row214 : Row grid 214 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card214] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x14000003 := by simp only [pc]; decide +kernel
  refine normalRow (i := .b 0x0000003#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨217, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card217, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row215 : Row grid 215 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card215] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100013f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x000#12 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨216, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card216, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row216 : Row grid 216 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card216] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fff7a0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7ffbd#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨217, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card217, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row217 : Row grid 217 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card217] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨218, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card218, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row218 : Row grid 218 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card218] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨219, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card219, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client⟩

theorem row219 : Row grid 219 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card219] at inv
  have ⟨batch, cursor, client⟩ := inv
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨220, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card220]
  simp only [slotRange, svcRegs os 22#5 (by decide +kernel), svcRegs os 23#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel)]
  refine ⟨batch, cursor, client⟩

theorem row220 : Row grid 220 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card220] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x8b1c134c := by simp only [pc]; decide +kernel
  refine normalRow (i := .addShift 0x1c#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨221, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card221, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, client, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row221 : Row grid 221 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card221] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb83f699f := by simp only [pc]; decide +kernel
  refine normalRow (i := .strW 0x1f#5 false 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have hi := batch
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    refine .inl (by omega)
  refine ⟨222, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card222, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row222 : Row grid 222 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card222] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x71000718 := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨223, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card223, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row223 : Row grid 223 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card223] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x17ffffb6 := by simp only [pc]; decide +kernel
  refine normalRow (i := .b 0x3ffffb6#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨149, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row224 : Row grid 224 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card224] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0a03ef := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x0a#5 0x00#6 0x1f#5 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨225, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card225, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row225 : Row grid 225 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card225] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800010 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨226, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card226, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row226 : Row grid 226 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card226] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7101021f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x040#12 0x10#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨227, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card227, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row227 : Row grid 227 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card227] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fff640 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7ffb2#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨228, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card228, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row228 : Row grid 228 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card228] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91000610 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x001#12 0x10#5 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨229, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card229, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row229 : Row grid 229 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card229] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0f03e0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x0f#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨230, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card230, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row230 : Row grid 230 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card230] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800001 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨231, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card231, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row231 : Row grid 231 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card231] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800002 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨232, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card232, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row232 : Row grid 232 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card232] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28024c9 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0126#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨233, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card233, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, rfl⟩

theorem row233 : Row grid 233 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card233] at inv
  have ⟨batch, cursor, idx⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb8697b63 := by simp only [pc]; decide +kernel
  refine normalRow (i := .ldrW 0x09#5 true 0x1b#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have hi := batch
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    cases st
  refine ⟨234, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card234, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row234 : Row grid 234 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card234] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2801e48 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x00f2#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨235, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card235, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row235 : Row grid 235 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card235] at inv
  have ⟨batch, cursor⟩ := inv
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨236, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card236]
  simp only [slotRange, svcRegs os 22#5 (by decide +kernel), svcRegs os 23#5 (by decide +kernel)]
  refine ⟨batch, cursor⟩

theorem row236 : Row grid 236 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card236] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨237, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card237, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row237 : Row grid 237 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card237] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fff50b := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7ffa8#19 0xb#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨238, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card238, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row238 : Row grid 238 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card238] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd294ff11 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0xa7f8#16 0x11#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨239, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card239, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row239 : Row grid 239 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card239] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb11031f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsShift 0x11#5 0x00#6 0x18#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨240, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card240, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row240 : Row grid 240 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card240] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000362 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x0001b#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨267, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card267, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨241, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card241, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row241 : Row grid 241 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card241] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91010229 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x040#12 0x11#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨242, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card242, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row242 : Row grid 242 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card242] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb09001f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsShift 0x09#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨243, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card243, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row243 : Row grid 243 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card243] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000302 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x00018#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨267, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card267, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨244, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card244, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row244 : Row grid 244 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card244] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0003ee := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨245, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card245, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row245 : Row grid 245 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card245] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28026c9 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0136#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨246, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card246, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, rfl⟩

theorem row246 : Row grid 246 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card246] at inv
  have ⟨batch, cursor, idx⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb8297b6e := by simp only [pc]; decide +kernel
  refine normalRow (i := .strW 0x09#5 true 0x1b#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have hi := batch
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    refine .inr ⟨by omega, True.intro⟩
  refine ⟨247, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card247, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row247 : Row grid 247 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card247] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1303e0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x13#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨248, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card248, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row248 : Row grid 248 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card248] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800021 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0001#16 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨249, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card249, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row249 : Row grid 249 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card249] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0e03e2 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x0e#5 0x00#6 0x1f#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨250, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card250, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row250 : Row grid 250 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card250] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91134363 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x4d0#12 0x1b#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨251, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card251, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row251 : Row grid 251 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card251] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28002a8 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0015#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨252, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card252, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row252 : Row grid 252 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card252] at inv
  have ⟨batch, cursor⟩ := inv
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨253, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card253]
  simp only [slotRange, svcRegs os 22#5 (by decide +kernel), svcRegs os 23#5 (by decide +kernel)]
  refine ⟨batch, cursor⟩

theorem row253 : Row grid 253 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card253] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x8b0e134c := by simp only [pc]; decide +kernel
  refine normalRow (i := .addShift 0x0e#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have fd := water.2
  have ph : phase (pcAt 253) = 14 := by decide +kernel
  simp only [pc, ph, live] at fd
  simp only [exec_addShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨254, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card254, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> refine ⟨by omega, by omega⟩

theorem row254 : Row grid 254 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card254] at inv
  have ⟨batch, cursor, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800029 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0001#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨255, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card255, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, rfl, alloc⟩

theorem row255 : Row grid 255 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card255] at inv
  have ⟨batch, cursor, idx, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb83f6989 := by simp only [pc]; decide +kernel
  refine normalRow (i := .strW 0x1f#5 false 0x0c#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have ⟨lo, hi⟩ := alloc
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    refine .inl (by omega)
  refine ⟨256, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card256, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, idx, alloc⟩

theorem row256 : Row grid 256 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card256] at inv
  have ⟨batch, cursor, idx, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine normalRow (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have ⟨lo, hi⟩ := alloc
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    refine .inl (by omega)
  refine ⟨257, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card257, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, alloc⟩

theorem row257 : Row grid 257 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card257] at inv
  have ⟨batch, cursor, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨258, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card258, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, rfl, alloc⟩

theorem row258 : Row grid 258 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card258] at inv
  have ⟨batch, cursor, idx, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine normalRow (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have ⟨lo, hi⟩ := alloc
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    refine .inl (by omega)
  refine ⟨259, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card259, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, alloc⟩

theorem row259 : Row grid 259 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card259] at inv
  have ⟨batch, cursor, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800069 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0003#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨260, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card260, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, rfl, alloc⟩

theorem row260 : Row grid 260 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card260] at inv
  have ⟨batch, cursor, idx, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine normalRow (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have ⟨lo, hi⟩ := alloc
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    refine .inl (by omega)
  refine ⟨261, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card261, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row261 : Row grid 261 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card261] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91000718 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨262, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card262, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row262 : Row grid 262 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card262] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x910005c9 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x001#12 0x0e#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨263, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card263, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row263 : Row grid 263 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card263] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb19013f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsShift 0x19#5 0x00#6 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨264, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card264, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row264 : Row grid 264 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card264] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffb49 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7ffda#19 0x9#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨226, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card226, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨265, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card265, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row265 : Row grid 265 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card265] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0903f9 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x09#5 0x00#6 0x1f#5 0x19#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨266, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card266, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row266 : Row grid 266 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card266] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x17ffffd8 := by simp only [pc]; decide +kernel
  refine normalRow (i := .b 0x3ffffd8#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨226, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card226, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row267 : Row grid 267 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card267] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨268, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card268, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row268 : Row grid 268 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card268] at inv
  have ⟨batch, cursor⟩ := inv
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨269, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card269]
  simp only [slotRange, svcRegs os 22#5 (by decide +kernel), svcRegs os 23#5 (by decide +kernel)]
  refine ⟨batch, cursor⟩

theorem row269 : Row grid 269 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card269] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x17ffffd5 := by simp only [pc]; decide +kernel
  refine normalRow (i := .b 0x3ffffd5#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨226, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card226, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row270 : Row grid 270 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card270] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1403e0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x14#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨271, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card271, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row271 : Row grid 271 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card271] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91100361 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x400#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨272, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card272, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row272 : Row grid 272 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card272] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800102 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0008#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨273, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card273, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row273 : Row grid 273 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card273] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28007e8 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x003f#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨274, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card274, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row274 : Row grid 274 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card274] at inv
  have ⟨batch, cursor⟩ := inv
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨275, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card275]
  simp only [slotRange, svcRegs os 22#5 (by decide +kernel), svcRegs os 23#5 (by decide +kernel)]
  refine ⟨batch, cursor⟩

theorem row275 : Row grid 275 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card275] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100201f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x008#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨276, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card276, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row276 : Row grid 276 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card276] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fff021 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7ff81#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨277, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card277, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row277 : Row grid 277 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card277] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800000 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨278, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card278, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row278 : Row grid 278 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card278] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91104361 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x410#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨279, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card279, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row279 : Row grid 279 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card279] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800e28 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0071#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨280, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card280, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor⟩

theorem row280 : Row grid 280 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card280] at inv
  have ⟨batch, cursor⟩ := inv
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨281, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card281]
  simp only [slotRange, svcRegs os 22#5 (by decide +kernel), svcRegs os 23#5 (by decide +kernel)]
  refine ⟨batch, cursor⟩

theorem row281 : Row grid 281 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card281] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1a03e0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x1a#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨282, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card282, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row282 : Row grid 282 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card282] at inv
  have ⟨batch, cursor, tbl⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91100361 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x400#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨283, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card283, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, tbl, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row283 : Row grid 283 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card283] at inv
  have ⟨batch, cursor, tbl, out⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1903e2 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x19#5 0x00#6 0x1f#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨284, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card284, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, tbl, out, water.1⟩

theorem row284 : Row grid 284 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card284] at inv
  have ⟨batch, cursor, tbl, out, count⟩ := inv
  have f : fetch loopEnv s.pc = some 0x9400009d := by simp only [pc]; decide +kernel
  refine externalRow f rfl (by decide +kernel) (fun t call ↦ ?_)
  have ⟨frame, ret, regs⟩ := countReturn pc sp tbl out count call
  refine ⟨frame, 285, by decide +kernel, ret, ?_⟩
  simp only [card285, regs.1, regs.2.1, regs.2.2.1]
  refine ⟨batch, cursor⟩

theorem row285 : Row grid 285 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card285] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91110360 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x440#12 0x1b#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨286, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card286, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row286 : Row grid 286 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card286] at inv
  have ⟨batch, cursor, dest⟩ := inv
  have f : fetch loopEnv s.pc = some 0xf9420b61 := by simp only [pc]; decide +kernel
  refine externalRow f rfl (by decide +kernel) (fun t call ↦ ?_)
  simp only [boundary] at call
  cases call
  refine ⟨sameMemory rfl, ?_⟩
  refine ⟨287, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card287, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, dest⟩

theorem row287 : Row grid 287 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card287] at inv
  have ⟨batch, cursor, dest⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2802009 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0100#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨288, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card288, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, rfl, dest⟩

theorem row288 : Row grid 288 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card288] at inv
  have ⟨batch, cursor, idx, dest⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb8697b62 := by simp only [pc]; decide +kernel
  refine normalRow (i := .ldrW 0x09#5 true 0x1b#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have hi := batch
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    cases st
  refine ⟨289, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card289, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, dest⟩

theorem row289 : Row grid 289 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card289] at inv
  have ⟨batch, cursor, dest⟩ := inv
  have f : fetch loopEnv s.pc = some 0x9400006f := by simp only [pc]; decide +kernel
  refine externalRow f rfl (by decide +kernel) (fun t call ↦ ?_)
  have ⟨frame, ret, regs⟩ := renderReturn pc sp lit dest call
  refine ⟨frame, 290, by decide +kernel, ret, ?_⟩
  simp only [card290, regs.1, regs.2.1, regs.2.2.1]
  refine ⟨batch, cursor⟩

theorem row290 : Row grid 290 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card290] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd280000f := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨291, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card291, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, Nat.zero_le _⟩

theorem row291 : Row grid 291 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card291] at inv
  have ⟨batch, cursor, scan⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb1901ff := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsShift 0x19#5 0x00#6 0x0f#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨292, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card292, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, ?_⟩
  · refine fun h eq ↦ h ?_
    simp only [nzcv_set, BitVec.reduceToNat, BitVec.shiftLeft_zero, cmp_eq]
    refine eq

theorem row292 : Row grid 292 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card292] at inv
  have ⟨batch, cursor, scan, cmp⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54ffee20 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7ff71#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card149, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor⟩
  have untaken : ¬ conditionHolds 0#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨293, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card293, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, ?_⟩
  · have ne := cmp untaken
    refine Nat.lt_of_le_of_ne scan (fun e ↦ ne (BitVec.eq_of_toNat_eq e))

theorem row293 : Row grid 293 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card293] at inv
  have ⟨batch, cursor, scan⟩ := inv
  have f : fetch loopEnv s.pc = some 0x8b0f134c := by simp only [pc]; decide +kernel
  refine normalRow (i := .addShift 0x0f#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have bound := water.1
  simp only [exec_addShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨294, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card294, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, ?_⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> refine ⟨by omega, by omega⟩

theorem row294 : Row grid 294 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card294] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0f03f0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x0f#5 0x00#6 0x1f#5 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨295, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card295, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row295 : Row grid 295 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card295] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x910005ef := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x001#12 0x0f#5 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨296, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card296, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, ?_, tick⟩
  · simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,
      ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,
      BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,
      table, arena, Bool.false_eq_true] <;> omega

theorem row296 : Row grid 296 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card296] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb87f698d := by simp only [pc]; decide +kernel
  refine normalRow (i := .ldrW 0x1f#5 false 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have ⟨lo, hi⟩ := tick
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    cases st
  refine ⟨297, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card297, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row297 : Row grid 297 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card297] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨298, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card298, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row298 : Row grid 298 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card298] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000140 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x0000a#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨308, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card308, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor, scan, tick⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨299, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card299, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row299 : Row grid 299 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card299] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710005bf := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x001#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨300, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card300, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row300 : Row grid 300 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card300] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffee1 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7fff7#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨291, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card291, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor, scan⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨301, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card301, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row301 : Row grid 301 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card301] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800069 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0003#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨302, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card302, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, rfl, scan, tick⟩

theorem row302 : Row grid 302 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card302] at inv
  have ⟨batch, cursor, idx, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb869798e := by simp only [pc]; decide +kernel
  refine normalRow (i := .ldrW 0x09#5 true 0x0c#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have ⟨lo, hi⟩ := tick
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    cases st
  refine ⟨303, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card303, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, idx, scan, tick⟩

theorem row303 : Row grid 303 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card303] at inv
  have ⟨batch, cursor, idx, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x910005ce := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x001#12 0x0e#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨304, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card304, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, idx, scan, tick⟩

theorem row304 : Row grid 304 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card304] at inv
  have ⟨batch, cursor, idx, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829798e := by simp only [pc]; decide +kernel
  refine normalRow (i := .strW 0x09#5 true 0x0c#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have ⟨lo, hi⟩ := tick
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    refine .inl (by omega)
  refine ⟨305, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card305, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row305 : Row grid 305 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card305] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710015df := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x005#12 0x0e#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨306, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card306, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row306 : Row grid 306 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card306] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffe23 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7fff1#19 0x3#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨291, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card291, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor, scan⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨307, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card307, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row307 : Row grid 307 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card307] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x1400000b := by simp only [pc]; decide +kernel
  refine normalRow (i := .b 0x000000b#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨318, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card318, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row308 : Row grid 308 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card308] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1003e0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x10#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨309, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card309, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row309 : Row grid 309 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card309] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91110361 := by simp only [pc]; decide +kernel
  refine normalRow (i := .addImm false 0x440#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨310, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card310, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row310 : Row grid 310 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card310] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28005e2 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x002f#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨311, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card311, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row311 : Row grid 311 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card311] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨312, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card312, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row312 : Row grid 312 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card312] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨313, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card313, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row313 : Row grid 313 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card313] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨314, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card314, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row314 : Row grid 314 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card314] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨315, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card315, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row315 : Row grid 315 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card315] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨316, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card316]
  simp only [slotRange, svcRegs os 22#5 (by decide +kernel), svcRegs os 23#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), svcRegs os 15#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel)]
  refine ⟨batch, cursor, scan, tick⟩

theorem row316 : Row grid 316 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card316] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb02001f := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsShift 0x02#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨317, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card317, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row317 : Row grid 317 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card317] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffcc0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .bCond 0x7ffe6#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨True.intro, ?_⟩
    refine ⟨291, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [card291, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
    refine ⟨batch, cursor, scan⟩
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨318, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card318, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row318 : Row grid 318 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card318] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1003e0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .orrShift 0x10#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨319, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card319, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row319 : Row grid 319 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card319] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine normalRow (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨320, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card320, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan, tick⟩

theorem row320 : Row grid 320 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card320] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨321, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [card321]
  simp only [slotRange, svcRegs os 22#5 (by decide +kernel), svcRegs os 23#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), svcRegs os 15#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel)]
  refine ⟨batch, cursor, scan, tick⟩

theorem row321 : Row grid 321 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card321] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb83f699f := by simp only [pc]; decide +kernel
  refine normalRow (i := .strW 0x1f#5 false 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨?_, ?_⟩
  · have ⟨lo, hi⟩ := tick
    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      Nat.reducePow, BitVec.reduceToNat]
    refine ⟨by omega, by omega, fun st ↦ ?_⟩
    refine .inl (by omega)
  refine ⟨322, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card322, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan⟩

theorem row322 : Row grid 322 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card322] at inv
  have ⟨batch, cursor, scan⟩ := inv
  have f : fetch loopEnv s.pc = some 0x71000718 := by simp only [pc]; decide +kernel
  refine normalRow (i := .subsImmW false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨True.intro, ?_⟩
  refine ⟨323, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card323, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan⟩

theorem row323 : Row grid 323 := by
  refine fun s pc ctx inv ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card323] at inv
  have ⟨batch, cursor, scan⟩ := inv
  have f : fetch loopEnv s.pc = some 0x17ffffe0 := by simp only [pc]; decide +kernel
  refine normalRow (i := .b 0x3ffffe0#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨True.intro, ?_⟩
  refine ⟨291, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [card291, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine ⟨batch, cursor, scan⟩

theorem rows137to148 : covers grid 137 148 :=
  joinRows (singleRow row137)
    (joinRows (singleRow row138)
    (joinRows (singleRow row139)
    (joinRows (singleRow row140)
    (joinRows (singleRow row141)
    (joinRows (singleRow row142)
    (joinRows (singleRow row143)
    (joinRows (singleRow row144)
    (joinRows (singleRow row145)
    (joinRows (singleRow row146)
    (singleRow row147))))))))))

theorem rows148to160 : covers grid 148 160 :=
  joinRows (singleRow row148)
    (joinRows (singleRow row149)
    (joinRows (singleRow row150)
    (joinRows (singleRow row151)
    (joinRows (singleRow row152)
    (joinRows (singleRow row153)
    (joinRows (singleRow row154)
    (joinRows (singleRow row155)
    (joinRows (singleRow row156)
    (joinRows (singleRow row157)
    (joinRows (singleRow row158)
    (singleRow row159)))))))))))

theorem rows137to160 : covers grid 137 160 :=
  joinRows rows137to148 rows148to160

theorem rows160to171 : covers grid 160 171 :=
  joinRows (singleRow row160)
    (joinRows (singleRow row161)
    (joinRows (singleRow row162)
    (joinRows (singleRow row163)
    (joinRows (singleRow row164)
    (joinRows (singleRow row165)
    (joinRows (singleRow row166)
    (joinRows (singleRow row167)
    (joinRows (singleRow row168)
    (joinRows (singleRow row169)
    (singleRow row170))))))))))

theorem rows171to183 : covers grid 171 183 :=
  joinRows (singleRow row171)
    (joinRows (singleRow row172)
    (joinRows (singleRow row173)
    (joinRows (singleRow row174)
    (joinRows (singleRow row175)
    (joinRows (singleRow row176)
    (joinRows (singleRow row177)
    (joinRows (singleRow row178)
    (joinRows (singleRow row179)
    (joinRows (singleRow row180)
    (joinRows (singleRow row181)
    (singleRow row182)))))))))))

theorem rows160to183 : covers grid 160 183 :=
  joinRows rows160to171 rows171to183

theorem rows137to183 : covers grid 137 183 :=
  joinRows rows137to160 rows160to183

theorem rows183to194 : covers grid 183 194 :=
  joinRows (singleRow row183)
    (joinRows (singleRow row184)
    (joinRows (singleRow row185)
    (joinRows (singleRow row186)
    (joinRows (singleRow row187)
    (joinRows (singleRow row188)
    (joinRows (singleRow row189)
    (joinRows (singleRow row190)
    (joinRows (singleRow row191)
    (joinRows (singleRow row192)
    (singleRow row193))))))))))

theorem rows194to206 : covers grid 194 206 :=
  joinRows (singleRow row194)
    (joinRows (singleRow row195)
    (joinRows (singleRow row196)
    (joinRows (singleRow row197)
    (joinRows (singleRow row198)
    (joinRows (singleRow row199)
    (joinRows (singleRow row200)
    (joinRows (singleRow row201)
    (joinRows (singleRow row202)
    (joinRows (singleRow row203)
    (joinRows (singleRow row204)
    (singleRow row205)))))))))))

theorem rows183to206 : covers grid 183 206 :=
  joinRows rows183to194 rows194to206

theorem rows206to218 : covers grid 206 218 :=
  joinRows (singleRow row206)
    (joinRows (singleRow row207)
    (joinRows (singleRow row208)
    (joinRows (singleRow row209)
    (joinRows (singleRow row210)
    (joinRows (singleRow row211)
    (joinRows (singleRow row212)
    (joinRows (singleRow row213)
    (joinRows (singleRow row214)
    (joinRows (singleRow row215)
    (joinRows (singleRow row216)
    (singleRow row217)))))))))))

theorem rows218to230 : covers grid 218 230 :=
  joinRows (singleRow row218)
    (joinRows (singleRow row219)
    (joinRows (singleRow row220)
    (joinRows (singleRow row221)
    (joinRows (singleRow row222)
    (joinRows (singleRow row223)
    (joinRows (singleRow row224)
    (joinRows (singleRow row225)
    (joinRows (singleRow row226)
    (joinRows (singleRow row227)
    (joinRows (singleRow row228)
    (singleRow row229)))))))))))

theorem rows206to230 : covers grid 206 230 :=
  joinRows rows206to218 rows218to230

theorem rows183to230 : covers grid 183 230 :=
  joinRows rows183to206 rows206to230

theorem rows137to230 : covers grid 137 230 :=
  joinRows rows137to183 rows183to230

theorem rows230to241 : covers grid 230 241 :=
  joinRows (singleRow row230)
    (joinRows (singleRow row231)
    (joinRows (singleRow row232)
    (joinRows (singleRow row233)
    (joinRows (singleRow row234)
    (joinRows (singleRow row235)
    (joinRows (singleRow row236)
    (joinRows (singleRow row237)
    (joinRows (singleRow row238)
    (joinRows (singleRow row239)
    (singleRow row240))))))))))

theorem rows241to253 : covers grid 241 253 :=
  joinRows (singleRow row241)
    (joinRows (singleRow row242)
    (joinRows (singleRow row243)
    (joinRows (singleRow row244)
    (joinRows (singleRow row245)
    (joinRows (singleRow row246)
    (joinRows (singleRow row247)
    (joinRows (singleRow row248)
    (joinRows (singleRow row249)
    (joinRows (singleRow row250)
    (joinRows (singleRow row251)
    (singleRow row252)))))))))))

theorem rows230to253 : covers grid 230 253 :=
  joinRows rows230to241 rows241to253

theorem rows253to265 : covers grid 253 265 :=
  joinRows (singleRow row253)
    (joinRows (singleRow row254)
    (joinRows (singleRow row255)
    (joinRows (singleRow row256)
    (joinRows (singleRow row257)
    (joinRows (singleRow row258)
    (joinRows (singleRow row259)
    (joinRows (singleRow row260)
    (joinRows (singleRow row261)
    (joinRows (singleRow row262)
    (joinRows (singleRow row263)
    (singleRow row264)))))))))))

theorem rows265to277 : covers grid 265 277 :=
  joinRows (singleRow row265)
    (joinRows (singleRow row266)
    (joinRows (singleRow row267)
    (joinRows (singleRow row268)
    (joinRows (singleRow row269)
    (joinRows (singleRow row270)
    (joinRows (singleRow row271)
    (joinRows (singleRow row272)
    (joinRows (singleRow row273)
    (joinRows (singleRow row274)
    (joinRows (singleRow row275)
    (singleRow row276)))))))))))

theorem rows253to277 : covers grid 253 277 :=
  joinRows rows253to265 rows265to277

theorem rows230to277 : covers grid 230 277 :=
  joinRows rows230to253 rows253to277

theorem rows277to288 : covers grid 277 288 :=
  joinRows (singleRow row277)
    (joinRows (singleRow row278)
    (joinRows (singleRow row279)
    (joinRows (singleRow row280)
    (joinRows (singleRow row281)
    (joinRows (singleRow row282)
    (joinRows (singleRow row283)
    (joinRows (singleRow row284)
    (joinRows (singleRow row285)
    (joinRows (singleRow row286)
    (singleRow row287))))))))))

theorem rows288to300 : covers grid 288 300 :=
  joinRows (singleRow row288)
    (joinRows (singleRow row289)
    (joinRows (singleRow row290)
    (joinRows (singleRow row291)
    (joinRows (singleRow row292)
    (joinRows (singleRow row293)
    (joinRows (singleRow row294)
    (joinRows (singleRow row295)
    (joinRows (singleRow row296)
    (joinRows (singleRow row297)
    (joinRows (singleRow row298)
    (singleRow row299)))))))))))

theorem rows277to300 : covers grid 277 300 :=
  joinRows rows277to288 rows288to300

theorem rows300to312 : covers grid 300 312 :=
  joinRows (singleRow row300)
    (joinRows (singleRow row301)
    (joinRows (singleRow row302)
    (joinRows (singleRow row303)
    (joinRows (singleRow row304)
    (joinRows (singleRow row305)
    (joinRows (singleRow row306)
    (joinRows (singleRow row307)
    (joinRows (singleRow row308)
    (joinRows (singleRow row309)
    (joinRows (singleRow row310)
    (singleRow row311)))))))))))

theorem rows312to324 : covers grid 312 324 :=
  joinRows (singleRow row312)
    (joinRows (singleRow row313)
    (joinRows (singleRow row314)
    (joinRows (singleRow row315)
    (joinRows (singleRow row316)
    (joinRows (singleRow row317)
    (joinRows (singleRow row318)
    (joinRows (singleRow row319)
    (joinRows (singleRow row320)
    (joinRows (singleRow row321)
    (joinRows (singleRow row322)
    (singleRow row323)))))))))))

theorem rows300to324 : covers grid 300 324 :=
  joinRows rows300to312 rows312to324

theorem rows277to324 : covers grid 277 324 :=
  joinRows rows277to300 rows300to324

theorem rows230to324 : covers grid 230 324 :=
  joinRows rows230to277 rows277to324

theorem rows137to324 : covers grid 137 324 :=
  joinRows rows137to230 rows230to324


theorem initGrid (s : State) : grid 137 s := by simp only [card137]

theorem indexedAccess_proof : indexedAccess := by
  refine fun ep n fs ws s tr t setup h ↦ ?_
  have ⟨frame, active⟩ := startIndex rows137to324 classifyTrap initGrid setup h
  refine ⟨frame, active.1.2.2.2.1, fun u a step' i hi ↦ ?_⟩
  have ⟨lo, upper, _⟩ := ((transferAt rows137to324 active).1 u (some a) step').1
  refine ⟨by omega, by omega⟩

theorem reachableParse_proof : reachableParse := by
  refine fun ep n fs ws s tr t setup h pc ↦ ?_
  have ⟨_, ctx, loc⟩ := startIndex rows137to324 classifyTrap initGrid setup h
  have ⟨_, _, sp, lit, _⟩ := ctx
  have inv := locate loc pc (by omega)
  simp only [card183] at inv
  have ⟨_, _, fd, _, nonempty, len, st, val, buf⟩ := inv
  refine ⟨fd, st, val, buf, nonempty, len, parseProgress_proof t (t.xn 28).toNat sp lit.1 fd st val buf len⟩

theorem reachableRender_proof : reachableRender := by
  refine fun ep n fs ws s tr t setup h pc ↦ ?_
  have ⟨_, ctx, loc⟩ := startIndex rows137to324 classifyTrap initGrid setup h
  have ⟨_, _, sp, lit, _⟩ := ctx
  have inv := locate loc pc (by omega)
  simp only [card289] at inv
  refine ⟨inv.2.2, renderProgress_proof t sp lit.2.1 inv.2.2⟩

def live137 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat

def live144 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 22

def live164 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ ((s.getX 10#5).toNat ∉ cs → (s.getX 13#5).setWidth 32 = 0#32)

def live165 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ ((s.getX 10#5).toNat ∉ cs → conditionHolds 0#4 s.nzcv = true)

def live166 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 10#5).toNat ∈ cs

def live167 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs

def live171 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 63 ∧ (s.getX 28#5).toNat ∈ cs

def live198 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 206 ∧ (s.getX 28#5).toNat ∈ cs

def live202 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs ∧ s.getW 9#5 = 2#32

def live218 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ s.getX 0#5 = s.getX 28#5 ∧ (s.getX 28#5).toNat ∈ cs

def live219 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 57 ∧ s.getX 0#5 = s.getX 28#5 ∧ (s.getX 28#5).toNat ∈ cs

def live235 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 242

def live236 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat

def live237 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ ((conditionHolds 11#4 s.nzcv = true) = (((s.getX 0#5).setWidth 32).toInt < 0))

def live239 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ (s.getX 17#5).toNat = 43000

def live240 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ ((conditionHolds 2#4 s.nzcv = true) = (43000 ≤ (s.getX 24#5).toNat))

def live241 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ (s.getX 24#5).toNat < 43000

def live245 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 24#5).toNat < 43000

def live252 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 8#5).toNat = 21 ∧ (s.getX 24#5).toNat < 43000

def live254 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 24#5).toNat < 43000 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 14#5).toNat

def live255 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ s.getW 9#5 = 1#32 ∧ (s.getX 24#5).toNat < 43000 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 14#5).toNat

def live256 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 14#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 14#5).toNat

def live261 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 14#5).toNat < 43064

def live263 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 9#5).toNat = (s.getX 14#5).toNat + 1

def live264 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 9#5).toNat = (s.getX 14#5).toNat + 1 ∧ ((conditionHolds 9#4 s.nzcv = true) = ((s.getX 9#5).toNat ≤ (s.getX 25#5).toNat))

def live265 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 9#5).toNat = (s.getX 14#5).toNat + 1 ∧ (s.getX 25#5).toNat < (s.getX 9#5).toNat

def live268 (cs : List Nat) (s : State) : Prop := exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ (s.getX 8#5).toNat = 57

def live274 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 63

def live280 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 113

def live294 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 15#5).toNat ∧ (s.getX 15#5).toNat < 43064

def live295 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat ∧ (s.getX 16#5).toNat < 43064

def live297 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ ((s.getX 16#5).toNat ∉ cs → (s.getX 13#5).setWidth 32 = 0#32) ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat

def live298 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ ((s.getX 16#5).toNat ∉ cs → (s.getX 13#5).setWidth 32 = 0#32) ∧ ((s.getX 16#5).toNat ∉ cs → ¬ conditionHolds 0#4 s.nzcv = true) ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat

def live300 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ ((s.getX 16#5).toNat ∉ cs → conditionHolds 1#4 s.nzcv = true) ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat

def live301 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat

def live315 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 206 ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat

def live319 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ s.getX 0#5 = s.getX 16#5 ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat

def live320 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 57 ∧ s.getX 0#5 = s.getX 16#5 ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat

def live321 (cs : List Nat) (s : State) : Prop := below cs (s.getX 25#5).toNat ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat

def extraLive (cs : List Nat) (i : Nat) (s : State) : Prop :=
  let k := i - 137
  let page := [[live137, live137, live137, live137, live137, live137, live137, live144, live137, live137, live137, live137, live137, live137, live137, live137],
    [live137, live137, live137, live137, live137, live137, live137, live137, live137, live137, live137, live164, live165, live166, live167, live167],
    [live167, live167, live171, live167, live167, live167, live167, live167, live167, live167, live167, live167, live167, live167, live167, live167],
    [live167, live167, live167, live167, live167, live167, live167, live167, live167, live167, live167, live167, live167, live198, live167, live167],
    [live167, live202, live167, live167, live167, live167, live167, live167, live167, live167, live167, live167, live198, live167, live167, live167],
    [live167, live218, live219, live137, live137, live137, live137, live137, live137, live137, live137, live137, live137, live137, live137, live137],
    [live137, live137, live235, live236, live237, live236, live239, live240, live241, live241, live241, live241, live245, live245, live245, live245],
    [live245, live245, live245, live252, live245, live254, live255, live256, live256, live256, live256, live256, live261, live261, live263, live264],
    [live265, live137, live236, live268, live137, live137, live137, live137, live137, live274, live137, live137, live137, live137, live137, live280],
    [live137, live137, live137, live137, live137, live137, live137, live137, live137, live137, live137, live137, live137, live294, live295, live295],
    [live297, live298, live297, live300, live301, live301, live301, live301, live301, live301, live301, live301, live301, live301, live301, live301],
    [live301, live301, live315, live301, live301, live301, live319, live320, live321, live137, live137]].getD (k / 16) []
  page.getD (k % 16) (fun _ _ => False) cs s
def book (cs : List Nat) (i : Nat) (s : State) : Prop := balance i s cs ∧ extraLive cs i s
theorem book137 (cs : List Nat) (s : State) : book cs 137 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book138 (cs : List Nat) (s : State) : book cs 138 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book139 (cs : List Nat) (s : State) : book cs 139 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book140 (cs : List Nat) (s : State) : book cs 140 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book141 (cs : List Nat) (s : State) : book cs 141 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book142 (cs : List Nat) (s : State) : book cs 142 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book143 (cs : List Nat) (s : State) : book cs 143 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book144 (cs : List Nat) (s : State) : book cs 144 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 22) := rfl
theorem book145 (cs : List Nat) (s : State) : book cs 145 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book146 (cs : List Nat) (s : State) : book cs 146 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book147 (cs : List Nat) (s : State) : book cs 147 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book148 (cs : List Nat) (s : State) : book cs 148 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book149 (cs : List Nat) (s : State) : book cs 149 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book150 (cs : List Nat) (s : State) : book cs 150 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book151 (cs : List Nat) (s : State) : book cs 151 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book152 (cs : List Nat) (s : State) : book cs 152 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book153 (cs : List Nat) (s : State) : book cs 153 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book154 (cs : List Nat) (s : State) : book cs 154 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book155 (cs : List Nat) (s : State) : book cs 155 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book156 (cs : List Nat) (s : State) : book cs 156 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book157 (cs : List Nat) (s : State) : book cs 157 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book158 (cs : List Nat) (s : State) : book cs 158 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book159 (cs : List Nat) (s : State) : book cs 159 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book160 (cs : List Nat) (s : State) : book cs 160 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book161 (cs : List Nat) (s : State) : book cs 161 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book162 (cs : List Nat) (s : State) : book cs 162 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book163 (cs : List Nat) (s : State) : book cs 163 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book164 (cs : List Nat) (s : State) : book cs 164 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ ((s.getX 10#5).toNat ∉ cs → (s.getX 13#5).setWidth 32 = 0#32)) := rfl
theorem book165 (cs : List Nat) (s : State) : book cs 165 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ ((s.getX 10#5).toNat ∉ cs → conditionHolds 0#4 s.nzcv = true)) := rfl
theorem book166 (cs : List Nat) (s : State) : book cs 166 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 10#5).toNat ∈ cs) := rfl
theorem book167 (cs : List Nat) (s : State) : book cs 167 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book168 (cs : List Nat) (s : State) : book cs 168 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book169 (cs : List Nat) (s : State) : book cs 169 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book170 (cs : List Nat) (s : State) : book cs 170 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book171 (cs : List Nat) (s : State) : book cs 171 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 63 ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book172 (cs : List Nat) (s : State) : book cs 172 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book173 (cs : List Nat) (s : State) : book cs 173 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book174 (cs : List Nat) (s : State) : book cs 174 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book175 (cs : List Nat) (s : State) : book cs 175 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book176 (cs : List Nat) (s : State) : book cs 176 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book177 (cs : List Nat) (s : State) : book cs 177 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book178 (cs : List Nat) (s : State) : book cs 178 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book179 (cs : List Nat) (s : State) : book cs 179 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book180 (cs : List Nat) (s : State) : book cs 180 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book181 (cs : List Nat) (s : State) : book cs 181 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book182 (cs : List Nat) (s : State) : book cs 182 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book183 (cs : List Nat) (s : State) : book cs 183 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book184 (cs : List Nat) (s : State) : book cs 184 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book185 (cs : List Nat) (s : State) : book cs 185 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book186 (cs : List Nat) (s : State) : book cs 186 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book187 (cs : List Nat) (s : State) : book cs 187 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book188 (cs : List Nat) (s : State) : book cs 188 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book189 (cs : List Nat) (s : State) : book cs 189 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book190 (cs : List Nat) (s : State) : book cs 190 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book191 (cs : List Nat) (s : State) : book cs 191 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book192 (cs : List Nat) (s : State) : book cs 192 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book193 (cs : List Nat) (s : State) : book cs 193 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book194 (cs : List Nat) (s : State) : book cs 194 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book195 (cs : List Nat) (s : State) : book cs 195 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book196 (cs : List Nat) (s : State) : book cs 196 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book197 (cs : List Nat) (s : State) : book cs 197 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book198 (cs : List Nat) (s : State) : book cs 198 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 206 ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book199 (cs : List Nat) (s : State) : book cs 199 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book200 (cs : List Nat) (s : State) : book cs 200 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book201 (cs : List Nat) (s : State) : book cs 201 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book202 (cs : List Nat) (s : State) : book cs 202 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs ∧ s.getW 9#5 = 2#32) := rfl
theorem book203 (cs : List Nat) (s : State) : book cs 203 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book204 (cs : List Nat) (s : State) : book cs 204 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book205 (cs : List Nat) (s : State) : book cs 205 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book206 (cs : List Nat) (s : State) : book cs 206 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book207 (cs : List Nat) (s : State) : book cs 207 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book208 (cs : List Nat) (s : State) : book cs 208 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book209 (cs : List Nat) (s : State) : book cs 209 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book210 (cs : List Nat) (s : State) : book cs 210 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book211 (cs : List Nat) (s : State) : book cs 211 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book212 (cs : List Nat) (s : State) : book cs 212 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book213 (cs : List Nat) (s : State) : book cs 213 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 206 ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book214 (cs : List Nat) (s : State) : book cs 214 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book215 (cs : List Nat) (s : State) : book cs 215 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book216 (cs : List Nat) (s : State) : book cs 216 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book217 (cs : List Nat) (s : State) : book cs 217 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book218 (cs : List Nat) (s : State) : book cs 218 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ s.getX 0#5 = s.getX 28#5 ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book219 (cs : List Nat) (s : State) : book cs 219 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 57 ∧ s.getX 0#5 = s.getX 28#5 ∧ (s.getX 28#5).toNat ∈ cs) := rfl
theorem book220 (cs : List Nat) (s : State) : book cs 220 s = (retiring s.mem (s.getX 24#5).toNat cs (s.getX 28#5).toNat ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book221 (cs : List Nat) (s : State) : book cs 221 s = (retiring s.mem (s.getX 24#5).toNat cs (s.getX 28#5).toNat ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book222 (cs : List Nat) (s : State) : book cs 222 s = (clearing s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book223 (cs : List Nat) (s : State) : book cs 223 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book224 (cs : List Nat) (s : State) : book cs 224 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book225 (cs : List Nat) (s : State) : book cs 225 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book226 (cs : List Nat) (s : State) : book cs 226 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book227 (cs : List Nat) (s : State) : book cs 227 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book228 (cs : List Nat) (s : State) : book cs 228 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book229 (cs : List Nat) (s : State) : book cs 229 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book230 (cs : List Nat) (s : State) : book cs 230 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book231 (cs : List Nat) (s : State) : book cs 231 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book232 (cs : List Nat) (s : State) : book cs 232 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book233 (cs : List Nat) (s : State) : book cs 233 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book234 (cs : List Nat) (s : State) : book cs 234 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book235 (cs : List Nat) (s : State) : book cs 235 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 242) := rfl
theorem book236 (cs : List Nat) (s : State) : book cs 236 s = (accepted s.mem (s.getX 24#5).toNat cs (s.getX 0#5) ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat) := rfl
theorem book237 (cs : List Nat) (s : State) : book cs 237 s = (accepted s.mem (s.getX 24#5).toNat cs (s.getX 0#5) ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ ((conditionHolds 11#4 s.nzcv = true) = (((s.getX 0#5).setWidth 32).toInt < 0))) := rfl
theorem book238 (cs : List Nat) (s : State) : book cs 238 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 0#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat) := rfl
theorem book239 (cs : List Nat) (s : State) : book cs 239 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 0#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ (s.getX 17#5).toNat = 43000) := rfl
theorem book240 (cs : List Nat) (s : State) : book cs 240 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 0#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ ((conditionHolds 2#4 s.nzcv = true) = (43000 ≤ (s.getX 24#5).toNat))) := rfl
theorem book241 (cs : List Nat) (s : State) : book cs 241 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 0#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book242 (cs : List Nat) (s : State) : book cs 242 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 0#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book243 (cs : List Nat) (s : State) : book cs 243 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 0#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book244 (cs : List Nat) (s : State) : book cs 244 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 0#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book245 (cs : List Nat) (s : State) : book cs 245 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 14#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book246 (cs : List Nat) (s : State) : book cs 246 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 14#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book247 (cs : List Nat) (s : State) : book cs 247 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 14#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book248 (cs : List Nat) (s : State) : book cs 248 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 14#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book249 (cs : List Nat) (s : State) : book cs 249 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 14#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book250 (cs : List Nat) (s : State) : book cs 250 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 14#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book251 (cs : List Nat) (s : State) : book cs 251 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 14#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book252 (cs : List Nat) (s : State) : book cs 252 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 14#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 8#5).toNat = 21 ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book253 (cs : List Nat) (s : State) : book cs 253 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 14#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 24#5).toNat < 43000) := rfl
theorem book254 (cs : List Nat) (s : State) : book cs 254 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 14#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 24#5).toNat < 43000 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 14#5).toNat) := rfl
theorem book255 (cs : List Nat) (s : State) : book cs 255 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 14#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ s.getW 9#5 = 1#32 ∧ (s.getX 24#5).toNat < 43000 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 14#5).toNat) := rfl
theorem book256 (cs : List Nat) (s : State) : book cs 256 s = (settled s.mem ((s.getX 24#5).toNat+1) cs ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 14#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 14#5).toNat) := rfl
theorem book257 (cs : List Nat) (s : State) : book cs 257 s = (settled s.mem ((s.getX 24#5).toNat+1) cs ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 14#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 14#5).toNat) := rfl
theorem book258 (cs : List Nat) (s : State) : book cs 258 s = (settled s.mem ((s.getX 24#5).toNat+1) cs ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 14#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 14#5).toNat) := rfl
theorem book259 (cs : List Nat) (s : State) : book cs 259 s = (settled s.mem ((s.getX 24#5).toNat+1) cs ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 14#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 14#5).toNat) := rfl
theorem book260 (cs : List Nat) (s : State) : book cs 260 s = (settled s.mem ((s.getX 24#5).toNat+1) cs ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 14#5).toNat < 43064 ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 14#5).toNat) := rfl
theorem book261 (cs : List Nat) (s : State) : book cs 261 s = (settled s.mem ((s.getX 24#5).toNat+1) cs ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 14#5).toNat < 43064) := rfl
theorem book262 (cs : List Nat) (s : State) : book cs 262 s = (settled s.mem (s.getX 24#5).toNat cs ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 14#5).toNat < 43064) := rfl
theorem book263 (cs : List Nat) (s : State) : book cs 263 s = (settled s.mem (s.getX 24#5).toNat cs ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 9#5).toNat = (s.getX 14#5).toNat + 1) := rfl
theorem book264 (cs : List Nat) (s : State) : book cs 264 s = (settled s.mem (s.getX 24#5).toNat cs ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 9#5).toNat = (s.getX 14#5).toNat + 1 ∧ ((conditionHolds 9#4 s.nzcv = true) = ((s.getX 9#5).toNat ≤ (s.getX 25#5).toNat))) := rfl
theorem book265 (cs : List Nat) (s : State) : book cs 265 s = (settled s.mem (s.getX 24#5).toNat cs ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 14#5).toNat ∧ (s.getX 9#5).toNat = (s.getX 14#5).toNat + 1 ∧ (s.getX 25#5).toNat < (s.getX 9#5).toNat) := rfl
theorem book266 (cs : List Nat) (s : State) : book cs 266 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book267 (cs : List Nat) (s : State) : book cs 267 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 0#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat) := rfl
theorem book268 (cs : List Nat) (s : State) : book cs 268 s = (admitting s.mem (s.getX 24#5).toNat cs (s.getX 0#5).toNat ∧ exceptFD cs (s.getX 25#5).toNat (s.getX 0#5).toNat ∧ (s.getX 8#5).toNat = 57) := rfl
theorem book269 (cs : List Nat) (s : State) : book cs 269 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book270 (cs : List Nat) (s : State) : book cs 270 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book271 (cs : List Nat) (s : State) : book cs 271 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book272 (cs : List Nat) (s : State) : book cs 272 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book273 (cs : List Nat) (s : State) : book cs 273 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book274 (cs : List Nat) (s : State) : book cs 274 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 63) := rfl
theorem book275 (cs : List Nat) (s : State) : book cs 275 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book276 (cs : List Nat) (s : State) : book cs 276 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book277 (cs : List Nat) (s : State) : book cs 277 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book278 (cs : List Nat) (s : State) : book cs 278 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book279 (cs : List Nat) (s : State) : book cs 279 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book280 (cs : List Nat) (s : State) : book cs 280 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 113) := rfl
theorem book281 (cs : List Nat) (s : State) : book cs 281 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book282 (cs : List Nat) (s : State) : book cs 282 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book283 (cs : List Nat) (s : State) : book cs 283 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book284 (cs : List Nat) (s : State) : book cs 284 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book285 (cs : List Nat) (s : State) : book cs 285 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book286 (cs : List Nat) (s : State) : book cs 286 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book287 (cs : List Nat) (s : State) : book cs 287 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book288 (cs : List Nat) (s : State) : book cs 288 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book289 (cs : List Nat) (s : State) : book cs 289 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book290 (cs : List Nat) (s : State) : book cs 290 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book291 (cs : List Nat) (s : State) : book cs 291 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book292 (cs : List Nat) (s : State) : book cs 292 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book293 (cs : List Nat) (s : State) : book cs 293 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book294 (cs : List Nat) (s : State) : book cs 294 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 15#5).toNat ∧ (s.getX 15#5).toNat < 43064) := rfl
theorem book295 (cs : List Nat) (s : State) : book cs 295 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat ∧ (s.getX 16#5).toNat < 43064) := rfl
theorem book296 (cs : List Nat) (s : State) : book cs 296 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat ∧ (s.getX 16#5).toNat < 43064) := rfl
theorem book297 (cs : List Nat) (s : State) : book cs 297 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ ((s.getX 16#5).toNat ∉ cs → (s.getX 13#5).setWidth 32 = 0#32) ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book298 (cs : List Nat) (s : State) : book cs 298 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ ((s.getX 16#5).toNat ∉ cs → (s.getX 13#5).setWidth 32 = 0#32) ∧ ((s.getX 16#5).toNat ∉ cs → ¬ conditionHolds 0#4 s.nzcv = true) ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book299 (cs : List Nat) (s : State) : book cs 299 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ ((s.getX 16#5).toNat ∉ cs → (s.getX 13#5).setWidth 32 = 0#32) ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book300 (cs : List Nat) (s : State) : book cs 300 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ ((s.getX 16#5).toNat ∉ cs → conditionHolds 1#4 s.nzcv = true) ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book301 (cs : List Nat) (s : State) : book cs 301 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book302 (cs : List Nat) (s : State) : book cs 302 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book303 (cs : List Nat) (s : State) : book cs 303 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book304 (cs : List Nat) (s : State) : book cs 304 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book305 (cs : List Nat) (s : State) : book cs 305 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book306 (cs : List Nat) (s : State) : book cs 306 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book307 (cs : List Nat) (s : State) : book cs 307 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book308 (cs : List Nat) (s : State) : book cs 308 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book309 (cs : List Nat) (s : State) : book cs 309 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book310 (cs : List Nat) (s : State) : book cs 310 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book311 (cs : List Nat) (s : State) : book cs 311 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book312 (cs : List Nat) (s : State) : book cs 312 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book313 (cs : List Nat) (s : State) : book cs 313 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book314 (cs : List Nat) (s : State) : book cs 314 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book315 (cs : List Nat) (s : State) : book cs 315 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 206 ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book316 (cs : List Nat) (s : State) : book cs 316 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book317 (cs : List Nat) (s : State) : book cs 317 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book318 (cs : List Nat) (s : State) : book cs 318 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book319 (cs : List Nat) (s : State) : book cs 319 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ s.getX 0#5 = s.getX 16#5 ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book320 (cs : List Nat) (s : State) : book cs 320 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 8#5).toNat = 57 ∧ s.getX 0#5 = s.getX 16#5 ∧ (s.getX 16#5).toNat ∈ cs ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book321 (cs : List Nat) (s : State) : book cs 321 s = (retiring s.mem (s.getX 24#5).toNat cs (s.getX 16#5).toNat ∧ below cs (s.getX 25#5).toNat ∧ (s.getX 12#5).toNat = 268443648 + 16 * (s.getX 16#5).toNat) := rfl
theorem book322 (cs : List Nat) (s : State) : book cs 322 s = (clearing s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl
theorem book323 (cs : List Nat) (s : State) : book cs 323 s = (settled s.mem (s.getX 24#5).toNat cs ∧ below cs (s.getX 25#5).toNat) := rfl

theorem census137 : Census grid book 137 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book137, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1303e0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x13#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨138, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book138, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census138 : Census grid book 138 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book138, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1b03e1 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x1b#5 0x00#6 0x1f#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨139, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book139, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census139 : Census grid book 139 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book139, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800802 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0040#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨140, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book140, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census140 : Census grid book 140 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book140, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x12800003 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movnW 0#2 0#16 3#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movnW] at h
  cases h
  refine ⟨141, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book141, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census141 : Census grid book 141 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book141, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨142, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book142, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census142 : Census grid book 142 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book142, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800105 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0008#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨143, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book143, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census143 : Census grid book 143 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book143, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd28002c8 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0016#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨144, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book144, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl⟩

theorem census144 : Census grid book 144 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book144, and_true] at old
  have ⟨b, top, tag⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨145, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have frame := (replyUntouched shape os).2
  simp only [book145, and_true, svcRegs os 24#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 16#5 (by decide +kernel), svcRegs os 14#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), idleFD os (.inl tag) cs]
  refine ⟨keepSettled b frame, top⟩

theorem census145 : Census grid book 145 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book145, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨146, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book146, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census146 : Census grid book 146 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book146, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fffeed := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7fff7#19 0xd#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨137, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book137, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  have untaken : ¬ conditionHolds 13#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨147, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book147, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census147 : Census grid book 147 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book147, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa0003f6 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x16#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨148, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book148, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census148 : Census grid book 148 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book148, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800017 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x17#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨149, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census149 : Census grid book 149 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book149, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xeb1602ff := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsShift 0x16#5 0x00#6 0x17#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨150, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book150, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census150 : Census grid book 150 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book150, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fffe60 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7fff3#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨137, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book137, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  have untaken : ¬ conditionHolds 0#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨151, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book151, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census151 : Census grid book 151 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book151, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd37ef6eb := by simp only [pc]; decide +kernel
  refine bookCPU (i := .ubfm 0x3e#6 0x3d#6 0x17#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have masks : decodeBitMasks true 61#6 62#6 false = some (0xfffffffffffffffc#64, 0xffffffffffffffff#64) := rfl
  simp only [exec_ubfm, masks, BitVec.reduceToNat, lsl2] at h
  cases h
  refine ⟨152, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book152, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census152 : Census grid book 152 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book152, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x9100096b := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x002#12 0x0b#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨153, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book153, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census153 : Census grid book 153 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book153, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xb86b7b6a := by simp only [pc]; decide +kernel
  refine bookCPU (i := .ldrW 0x0b#5 true 0x1b#5 0x0a#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨154, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book154, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census154 : Census grid book 154 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book154, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x910006f7 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x001#12 0x17#5 0x17#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨155, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book155, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census155 : Census grid book 155 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book155, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xeb14015f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsShift 0x14#5 0x00#6 0x0a#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨156, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book156, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census156 : Census grid book 156 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book156, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x54000e40 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x00072#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨270, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book270, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨157, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book157, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census157 : Census grid book 157 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book157, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xeb15014b := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsShift 0x15#5 0x00#6 0x0a#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨158, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book158, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census158 : Census grid book 158 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book158, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x7100217f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x008#12 0x0b#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨159, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book159, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census159 : Census grid book 159 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book159, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x54000823 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x00041#19 0x3#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨224, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book224, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨160, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book160, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census160 : Census grid book 160 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book160, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xeb19015f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsShift 0x19#5 0x00#6 0x0a#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨161, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book161, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census161 : Census grid book 161 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book161, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fffe82 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7fff4#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  have untaken : ¬ conditionHolds 2#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨162, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book162, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census162 : Census grid book 162 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book162, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x8b0a134c := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addShift 0x0a#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨163, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book163, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census163 : Census grid book 163 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book163, and_true] at old
  have ⟨b, top⟩ := old
  simp only [card163] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb87f698d := by simp only [pc]; decide +kernel
  refine bookCPU (i := .ldrW 0x1f#5 false 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨164, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book164, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, emptyRead b client slot⟩

theorem census164 : Census grid book 164 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book164, and_true] at old
  have ⟨b, top, zero⟩ := old
  have f : fetch loopEnv s.pc = some 0x710001bf := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x000#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨165, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book165, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, nzcv_set]
  refine ⟨b, top, ?_⟩
  refine fun miss ↦ ?_
  simp only [zero miss]; decide +kernel

theorem census165 : Census grid book 165 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book165, and_true] at old
  have ⟨b, top, test⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fffe00 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7fff0#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨166, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book166, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, memberByGuard test ‹_›⟩

theorem census166 : Census grid book 166 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book166, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa0a03fc := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x0a#5 0x00#6 0x1f#5 0x1c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨167, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book167, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census167 : Census grid book 167 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book167, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨168, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book168, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census168 : Census grid book 168 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book168, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x91400761 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm true 0x001#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨169, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book169, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census169 : Census grid book 169 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book169, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2820002 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x1000#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨170, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book170, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census170 : Census grid book 170 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book170, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd28007e8 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x003f#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨171, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book171, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl, member⟩

theorem census171 : Census grid book 171 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book171, and_true] at old
  have ⟨b, top, tag, member⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨172, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have frame := (replyUntouched shape os).2
  simp only [book172, and_true, svcRegs os 24#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 16#5 (by decide +kernel), svcRegs os 14#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), idleFD os (.inr (.inl tag)) cs]
  refine ⟨keepSettled b frame, top, member⟩

theorem census172 : Census grid book 172 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book172, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x91002c09 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x00b#12 0x00#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨173, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book173, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census173 : Census grid book 173 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book173, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨174, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book174, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census174 : Census grid book 174 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book174, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x54000520 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x00029#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨215, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book215, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top, member⟩
  cases h
  refine ⟨175, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book175, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census175 : Census grid book 175 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book175, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x7100013f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x000#12 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨176, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book176, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census176 : Census grid book 176 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book176, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fffca0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7ffe5#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨177, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book177, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census177 : Census grid book 177 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book177, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨178, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book178, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census178 : Census grid book 178 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book178, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x540004ed := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x00027#19 0xd#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨217, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book217, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top, member⟩
  have untaken : ¬ conditionHolds 13#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨179, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book179, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census179 : Census grid book 179 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book179, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa0003e3 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨180, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book180, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census180 : Census grid book 180 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book180, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x91001180 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x004#12 0x0c#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨181, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book181, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census181 : Census grid book 181 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book181, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x91002181 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x008#12 0x0c#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨182, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book182, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census182 : Census grid book 182 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book182, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x91400762 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm true 0x001#12 0x1b#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨183, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book183, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census183 : Census grid book 183 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book183, and_true] at old
  have ⟨b, top, member⟩ := old
  simp only [card183] at inv
  have ⟨batch, cursor, client, slot, nonempty, len, st, val, buf⟩ := inv
  have f : fetch loopEnv s.pc = some 0x94000090 := by simp only [pc]; decide +kernel
  refine bookBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  have ⟨_, ret, _, _, fd, x, high, frame⟩ := parseReturn pc sp lit client len st val buf call
  refine ⟨184, by decide +kernel, ret, ?_⟩
  simp only [book184, x, high, fd, and_true]
  refine ⟨keepSettled b frame, top, member⟩

theorem census184 : Census grid book 184 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book184, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x8b1c134c := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addShift 0x1c#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨185, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book185, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census185 : Census grid book 185 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book185, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨186, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book186, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census186 : Census grid book 186 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book186, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xb869798d := by simp only [pc]; decide +kernel
  refine bookCPU (i := .ldrW 0x09#5 true 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨187, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book187, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census187 : Census grid book 187 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book187, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x710001bf := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x000#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨188, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book188, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census188 : Census grid book 188 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book188, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fffb20 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7ffd9#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨189, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book189, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census189 : Census grid book 189 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book189, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x710005bf := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x001#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨190, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book190, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census190 : Census grid book 190 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book190, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x540001c1 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x0000e#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨204, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book204, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top, member⟩
  cases h
  refine ⟨191, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book191, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census191 : Census grid book 191 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book191, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨192, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book192, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census192 : Census grid book 192 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book192, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x100020e1 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .adr 0x0#2 0x00107#19 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_adr] at h
  cases h
  refine ⟨193, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book193, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census193 : Census grid book 193 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book193, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2803822 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x01c1#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨194, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book194, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census194 : Census grid book 194 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book194, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨195, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book195, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census195 : Census grid book 195 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book195, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨196, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book196, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census196 : Census grid book 196 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book196, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨197, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book197, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census197 : Census grid book 197 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book197, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨198, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book198, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl, member⟩

theorem census198 : Census grid book 198 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book198, and_true] at old
  have ⟨b, top, tag, member⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨199, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have frame := (replyUntouched shape os).2
  simp only [book199, and_true, svcRegs os 24#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 16#5 (by decide +kernel), svcRegs os 14#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), idleFD os (.inr (.inr (.inl tag))) cs]
  refine ⟨keepSettled b frame, top, member⟩

theorem census199 : Census grid book 199 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book199, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xeb02001f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsShift 0x02#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨200, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book200, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census200 : Census grid book 200 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book200, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x54000221 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x00011#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨217, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book217, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top, member⟩
  cases h
  refine ⟨201, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book201, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census201 : Census grid book 201 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book201, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨202, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book202, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, rfl⟩

theorem census202 : Census grid book 202 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book202, and_true] at old
  have ⟨b, top, member, mode⟩ := old
  simp only [card202] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb83f6989 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .strW 0x1f#5 false 0x0c#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨203, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book203, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, mode]
  refine ⟨markServing b member slot, top, member⟩

theorem census203 : Census grid book 203 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book203, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x17ffffca := by simp only [pc]; decide +kernel
  refine bookCPU (i := .b 0x3ffffca#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨149, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census204 : Census grid book 204 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book204, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨205, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book205, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census205 : Census grid book 205 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book205, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x54000181 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x0000c#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨217, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book217, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top, member⟩
  cases h
  refine ⟨206, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book206, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census206 : Census grid book 206 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book206, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨207, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book207, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census207 : Census grid book 207 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book207, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x10002d21 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .adr 0x0#2 0x00169#19 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_adr] at h
  cases h
  refine ⟨208, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book208, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census208 : Census grid book 208 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book208, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800ca2 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0065#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨209, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book209, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census209 : Census grid book 209 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book209, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨210, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book210, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census210 : Census grid book 210 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book210, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨211, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book211, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census211 : Census grid book 211 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book211, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨212, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book212, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census212 : Census grid book 212 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book212, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨213, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book213, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl, member⟩

theorem census213 : Census grid book 213 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book213, and_true] at old
  have ⟨b, top, tag, member⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨214, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have frame := (replyUntouched shape os).2
  simp only [book214, and_true, svcRegs os 24#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 16#5 (by decide +kernel), svcRegs os 14#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), idleFD os (.inr (.inr (.inl tag))) cs]
  refine ⟨keepSettled b frame, top, member⟩

theorem census214 : Census grid book 214 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book214, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x14000003 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .b 0x0000003#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨217, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book217, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census215 : Census grid book 215 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book215, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x7100013f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x000#12 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨216, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book216, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census216 : Census grid book 216 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book216, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fff7a0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7ffbd#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨217, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book217, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member⟩

theorem census217 : Census grid book 217 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book217, and_true] at old
  have ⟨b, top, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨218, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book218, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, True.intro, member⟩

theorem census218 : Census grid book 218 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book218, and_true] at old
  have ⟨b, top, arg, member⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨219, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book219, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl, arg, member⟩

theorem census219 : Census grid book 219 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book219, and_true] at old
  have ⟨b, top, tag, arg, member⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨220, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have frame := (replyUntouched shape os).2
  have close : stepOpen cs ev = cs.erase (s.getX 0#5).toNat := by
    have nr : (s.getX 8).toNat = 57 := tag
    simp only [stepOpen, os.2.1, request, nr]; refine rfl
  simp only [book220, and_true, svcRegs os 24#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 16#5 (by decide +kernel), svcRegs os 14#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), close, arg]
  refine ⟨⟨cs, nd, member, rfl, keepSettled b frame⟩, fun g m ↦ top g (List.mem_of_mem_erase m)⟩

theorem census220 : Census grid book 220 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book220, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x8b1c134c := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addShift 0x1c#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨221, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book221, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census221 : Census grid book 221 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book221, and_true] at old
  have ⟨b, top⟩ := old
  simp only [card221] at inv
  have ⟨batch, cursor, client, slot⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb83f699f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .strW 0x1f#5 false 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨222, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book222, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, State.getW, getX_31, BitVec.reduceSetWidth]
  refine ⟨releaseSlot b slot, top⟩

theorem census222 : Census grid book 222 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book222, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x71000718 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  have dec := decLive (s.getX 24#5) b.1 b.2.1
  refine ⟨223, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book223, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, dec]
  refine ⟨b.2.2, top⟩

theorem census223 : Census grid book 223 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book223, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x17ffffb6 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .b 0x3ffffb6#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨149, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census224 : Census grid book 224 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book224, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa0a03ef := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x0a#5 0x00#6 0x1f#5 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨225, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book225, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census225 : Census grid book 225 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book225, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800010 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨226, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book226, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census226 : Census grid book 226 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book226, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x7101021f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x040#12 0x10#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨227, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book227, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census227 : Census grid book 227 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book227, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fff640 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7ffb2#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨228, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book228, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census228 : Census grid book 228 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book228, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x91000610 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x001#12 0x10#5 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨229, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book229, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census229 : Census grid book 229 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book229, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa0f03e0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x0f#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨230, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book230, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census230 : Census grid book 230 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book230, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800001 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨231, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book231, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census231 : Census grid book 231 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book231, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800002 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨232, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book232, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census232 : Census grid book 232 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book232, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd28024c9 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0126#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨233, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book233, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census233 : Census grid book 233 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book233, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xb8697b63 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .ldrW 0x09#5 true 0x1b#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨234, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book234, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census234 : Census grid book 234 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book234, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2801e48 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x00f2#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨235, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book235, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl⟩

theorem census235 : Census grid book 235 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book235, and_true] at old
  have ⟨b, top, tag⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨236, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [book236, and_true]
  refine ⟨acceptLive os tag shape b, acceptedUpper os top⟩

theorem census236 : Census grid book 236 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book236, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨237, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book237, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, nzcv_set]
  refine ⟨b, top, cmpw0_lt _⟩

theorem census237 : Census grid book 237 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book237, and_true] at old
  have ⟨b, top, sign⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fff50b := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7ffa8#19 0xb#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨(admitBranch b sign).1 ‹_›, refusedUpper top b (sign.mp ‹_›)⟩
  cases h
  refine ⟨238, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book238, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨(admitBranch b sign).2 ‹_›, top⟩

theorem census238 : Census grid book 238 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book238, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd294ff11 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0xa7f8#16 0x11#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨239, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book239, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl⟩

theorem census239 : Census grid book 239 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book239, and_true] at old
  have ⟨b, top, cap⟩ := old
  have f : fetch loopEnv s.pc = some 0xeb11031f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsShift 0x11#5 0x00#6 0x18#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨240, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book240, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, nzcv_set]
  refine ⟨b, top, ?_⟩
  simp only [BitVec.reduceToNat, BitVec.shiftLeft_zero, cmp_cs, cap]

theorem census240 : Census grid book 240 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book240, and_true] at old
  have ⟨b, top, test⟩ := old
  have f : fetch loopEnv s.pc = some 0x54000362 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x0001b#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨267, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book267, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨241, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book241, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, Nat.lt_of_not_ge (fun ge ↦ ‹¬ conditionHolds 2#4 s.nzcv = true› (test.mpr ge))⟩

theorem census241 : Census grid book 241 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book241, and_true] at old
  have ⟨b, top, room⟩ := old
  have f : fetch loopEnv s.pc = some 0x91010229 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x040#12 0x11#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨242, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book242, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, room⟩

theorem census242 : Census grid book 242 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book242, and_true] at old
  have ⟨b, top, room⟩ := old
  have f : fetch loopEnv s.pc = some 0xeb09001f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsShift 0x09#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨243, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book243, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, room⟩

theorem census243 : Census grid book 243 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book243, and_true] at old
  have ⟨b, top, room⟩ := old
  have f : fetch loopEnv s.pc = some 0x54000302 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x00018#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨267, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book267, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨244, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book244, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, room⟩

theorem census244 : Census grid book 244 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book244, and_true] at old
  have ⟨b, top, room⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa0003ee := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨245, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book245, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, room⟩

theorem census245 : Census grid book 245 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book245, and_true] at old
  have ⟨b, top, room⟩ := old
  have f : fetch loopEnv s.pc = some 0xd28026c9 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0136#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨246, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book246, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, room⟩

theorem census246 : Census grid book 246 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book246, and_true] at old
  have ⟨b, top, room⟩ := old
  simp only [card246] at inv
  have ⟨batch, cursor, idx⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb8297b6e := by simp only [pc]; decide +kernel
  refine bookCPU (i := .strW 0x09#5 true 0x1b#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨247, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book247, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨keepAdmitting b (offModes (fun f hf ↦ ?_) ?_), top, room⟩
  · simp only [arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega
  · simp only [arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega

theorem census247 : Census grid book 247 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book247, and_true] at old
  have ⟨b, top, room⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1303e0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x13#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨248, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book248, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, room⟩

theorem census248 : Census grid book 248 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book248, and_true] at old
  have ⟨b, top, room⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800021 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0001#16 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨249, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book249, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, room⟩

theorem census249 : Census grid book 249 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book249, and_true] at old
  have ⟨b, top, room⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa0e03e2 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x0e#5 0x00#6 0x1f#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨250, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book250, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, room⟩

theorem census250 : Census grid book 250 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book250, and_true] at old
  have ⟨b, top, room⟩ := old
  have f : fetch loopEnv s.pc = some 0x91134363 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x4d0#12 0x1b#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨251, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book251, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, room⟩

theorem census251 : Census grid book 251 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book251, and_true] at old
  have ⟨b, top, room⟩ := old
  have f : fetch loopEnv s.pc = some 0xd28002a8 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0015#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨252, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book252, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl, room⟩

theorem census252 : Census grid book 252 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book252, and_true] at old
  have ⟨b, top, tag, room⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨253, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have frame := (replyUntouched shape os).2
  simp only [book253, and_true, svcRegs os 24#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 16#5 (by decide +kernel), svcRegs os 14#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), idleFD os (.inr (.inr (.inr (.inr tag)))) cs]
  refine ⟨keepAdmitting b frame, top, room⟩

theorem census253 : Census grid book 253 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book253, and_true] at old
  have ⟨b, top, room⟩ := old
  have f : fetch loopEnv s.pc = some 0x8b0e134c := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addShift 0x0e#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  have small : (s.getX 14#5).toNat < 43064 := by
    have ⟨_, _, h, _⟩ := b
    refine h
  refine ⟨254, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book254, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, room, ?_⟩
  simp only [table, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega

theorem census254 : Census grid book 254 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book254, and_true] at old
  have ⟨b, top, room, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800029 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0001#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨255, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book255, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl, room, ptr⟩

theorem census255 : Census grid book 255 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book255, and_true] at old
  have ⟨b, top, mode, room, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xb83f6989 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .strW 0x1f#5 false 0x0c#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  have young : (s.getX 14#5).toNat < 43064 := by
    have ⟨_, _, h, _⟩ := b
    refine h
  refine ⟨256, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book256, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, mode]
  refine ⟨install b room ptr, top, young, ptr⟩

theorem census256 : Census grid book 256 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book256, and_true] at old
  have ⟨b, top, young, ptr⟩ := old
  simp only [card256] at inv
  have ⟨batch, cursor, idx, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  have ⟨lo,hi⟩ := alloc
  refine ⟨257, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book257, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨keepSettled b (offModes (fun f hf ↦ ?_) ?_), top, young, ptr⟩
  · simp only [arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega
  · simp only [arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega

theorem census257 : Census grid book 257 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book257, and_true] at old
  have ⟨b, top, young, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨258, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book258, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, young, ptr⟩

theorem census258 : Census grid book 258 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book258, and_true] at old
  have ⟨b, top, young, ptr⟩ := old
  simp only [card258] at inv
  have ⟨batch, cursor, idx, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  have ⟨lo,hi⟩ := alloc
  refine ⟨259, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book259, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨keepSettled b (offModes (fun f hf ↦ ?_) ?_), top, young, ptr⟩
  · simp only [arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega
  · simp only [arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega

theorem census259 : Census grid book 259 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book259, and_true] at old
  have ⟨b, top, young, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800069 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0003#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨260, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book260, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, young, ptr⟩

theorem census260 : Census grid book 260 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book260, and_true] at old
  have ⟨b, top, young, ptr⟩ := old
  simp only [card260] at inv
  have ⟨batch, cursor, idx, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  have ⟨lo,hi⟩ := alloc
  refine ⟨261, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book261, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨keepSettled b (offModes (fun f hf ↦ ?_) ?_), top, young⟩
  · simp only [arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega
  · simp only [arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega

theorem census261 : Census grid book 261 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book261, and_true] at old
  have ⟨b, top, young⟩ := old
  have f : fetch loopEnv s.pc = some 0x91000718 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  have cap := b.2.1
  have inc : (s.getX 24#5 + 1#64).toNat = (s.getX 24#5).toNat + 1 := by
    simp only [BitVec.toNat_add, BitVec.reduceToNat]; omega
  refine ⟨262, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book262, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, BitVec.reduceSetWidth, inc]
  refine ⟨b, top, young⟩

theorem census262 : Census grid book 262 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book262, and_true] at old
  have ⟨b, top, young⟩ := old
  have f : fetch loopEnv s.pc = some 0x910005c9 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x001#12 0x0e#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨263, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book263, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, ?_⟩
  simp only [BitVec.toNat_add, BitVec.reduceSetWidth, BitVec.reduceToNat]; omega

theorem census263 : Census grid book 263 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book263, and_true] at old
  have ⟨b, top, incfd⟩ := old
  have f : fetch loopEnv s.pc = some 0xeb19013f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsShift 0x19#5 0x00#6 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨264, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book264, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, nzcv_set]
  refine ⟨b, top, incfd, ?_⟩
  simp only [BitVec.reduceToNat, BitVec.shiftLeft_zero, loopLS]

theorem census264 : Census grid book 264 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book264, and_true] at old
  have ⟨b, top, incfd, ls⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fffb49 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7ffda#19 0x9#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    have le := ls.mp ‹_›
    refine ⟨226, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book226, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, raised top (Nat.le_refl _) (by omega)⟩
  cases h
  refine ⟨265, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book265, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, incfd, Nat.lt_of_not_ge (fun le ↦ ‹¬ conditionHolds 9#4 s.nzcv = true› (ls.mpr le))⟩

theorem census265 : Census grid book 265 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book265, and_true] at old
  have ⟨b, top, incfd, more⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa0903f9 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x09#5 0x00#6 0x1f#5 0x19#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨266, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book266, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, raised top (Nat.le_of_lt more) (by omega)⟩

theorem census266 : Census grid book 266 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book266, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x17ffffd8 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .b 0x3ffffd8#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨226, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book226, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census267 : Census grid book 267 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book267, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨268, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book268, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl⟩

theorem census268 : Census grid book 268 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book268, and_true] at old
  have ⟨b, top, tag⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨269, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have frame := (replyUntouched shape os).2
  have close : stepOpen cs ev = cs.erase (s.getX 0#5).toNat := by
    have nr : (s.getX 8).toNat = 57 := tag
    simp only [stepOpen, os.2.1, request, nr]; refine rfl
  have ⟨old, e, _, a⟩ := b
  have eq : stepOpen cs ev = old := by simp only [close]; simp only [e, List.erase_cons, selfNat, ↓reduceIte]
  have lt : below old (s.getX 25#5).toNat := by
    refine fun g mem ↦ ?_
    have h := List.nodup_cons.mp (show ((s.getX 0#5).toNat :: old).Nodup from e ▸ nd)
    refine (top g (by simp only [e]; refine List.mem_cons_of_mem _ mem)).resolve_right ?_
    refine fun same ↦ h.1 (same ▸ mem)
  simp only [book269, and_true, svcRegs os 24#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 16#5 (by decide +kernel), svcRegs os 14#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), eq]
  refine ⟨keepSettled a frame, lt⟩

theorem census269 : Census grid book 269 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book269, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x17ffffd5 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .b 0x3ffffd5#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨226, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book226, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census270 : Census grid book 270 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book270, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1403e0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x14#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨271, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book271, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census271 : Census grid book 271 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book271, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x91100361 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x400#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨272, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book272, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census272 : Census grid book 272 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book272, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800102 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0008#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨273, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book273, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census273 : Census grid book 273 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book273, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd28007e8 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x003f#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨274, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book274, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl⟩

theorem census274 : Census grid book 274 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book274, and_true] at old
  have ⟨b, top, tag⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨275, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have frame := (replyUntouched shape os).2
  simp only [book275, and_true, svcRegs os 24#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 16#5 (by decide +kernel), svcRegs os 14#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), idleFD os (.inr (.inl tag)) cs]
  refine ⟨keepSettled b frame, top⟩

theorem census275 : Census grid book 275 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book275, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x7100201f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x008#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨276, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book276, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census276 : Census grid book 276 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book276, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fff021 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7ff81#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨277, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book277, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census277 : Census grid book 277 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book277, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800000 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨278, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book278, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census278 : Census grid book 278 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book278, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x91104361 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x410#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨279, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book279, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census279 : Census grid book 279 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book279, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800e28 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0071#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨280, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book280, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl⟩

theorem census280 : Census grid book 280 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book280, and_true] at old
  have ⟨b, top, tag⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨281, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have frame := (replyUntouched shape os).2
  simp only [book281, and_true, svcRegs os 24#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 16#5 (by decide +kernel), svcRegs os 14#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), idleFD os (.inr (.inr (.inr (.inl tag)))) cs]
  refine ⟨keepSettled b frame, top⟩

theorem census281 : Census grid book 281 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book281, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1a03e0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x1a#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨282, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book282, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census282 : Census grid book 282 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book282, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x91100361 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x400#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨283, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book283, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census283 : Census grid book 283 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book283, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1903e2 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x19#5 0x00#6 0x1f#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨284, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book284, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census284 : Census grid book 284 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book284, and_true] at old
  have ⟨b, top⟩ := old
  simp only [card284] at inv
  have ⟨batch, cursor, tbl, out, count⟩ := inv
  have f : fetch loopEnv s.pc = some 0x9400009d := by simp only [pc]; decide +kernel
  refine bookBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  have ⟨_, ret, _, _, fd, x, high, frame⟩ := countReturn pc sp tbl out count call
  refine ⟨285, by decide +kernel, ret, ?_⟩
  simp only [book285, x, high, fd, and_true]
  refine ⟨keepSettled b frame, top⟩

theorem census285 : Census grid book 285 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book285, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x91110360 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x440#12 0x1b#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨286, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book286, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census286 : Census grid book 286 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book286, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xf9420b61 := by simp only [pc]; decide +kernel
  refine bookBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  simp only [boundary] at call
  cases call
  refine ⟨287, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book287, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census287 : Census grid book 287 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book287, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2802009 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0100#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨288, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book288, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census288 : Census grid book 288 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book288, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xb8697b62 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .ldrW 0x09#5 true 0x1b#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨289, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book289, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census289 : Census grid book 289 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book289, and_true] at old
  have ⟨b, top⟩ := old
  simp only [card289] at inv
  have ⟨batch, cursor, dest⟩ := inv
  have f : fetch loopEnv s.pc = some 0x9400006f := by simp only [pc]; decide +kernel
  refine bookBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  have ⟨_, ret, _, _, fd, x, high, frame⟩ := renderReturn pc sp lit dest call
  refine ⟨290, by decide +kernel, ret, ?_⟩
  simp only [book290, x, high, fd, and_true]
  refine ⟨keepSettled b frame, top⟩

theorem census290 : Census grid book 290 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book290, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xd280000f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨291, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book291, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census291 : Census grid book 291 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book291, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0xeb1901ff := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsShift 0x19#5 0x00#6 0x0f#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨292, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book292, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census292 : Census grid book 292 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book292, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x54ffee20 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7ff71#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book149, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  have untaken : ¬ conditionHolds 0#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨293, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book293, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem census293 : Census grid book 293 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book293, and_true] at old
  have ⟨b, top⟩ := old
  simp only [card293] at inv
  have ⟨batch, cursor, scan⟩ := inv
  have f : fetch loopEnv s.pc = some 0x8b0f134c := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addShift 0x0f#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have bound := water.1
  simp only [exec_addShift] at h
  cases h
  refine ⟨294, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book294, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, ?_, Nat.lt_of_lt_of_le scan water.1⟩
  simp only [table, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega

theorem census294 : Census grid book 294 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book294, and_true] at old
  have ⟨b, top, ptr, small⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa0f03f0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x0f#5 0x00#6 0x1f#5 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨295, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book295, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, ptr, small⟩

theorem census295 : Census grid book 295 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book295, and_true] at old
  have ⟨b, top, ptr, small⟩ := old
  have f : fetch loopEnv s.pc = some 0x910005ef := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x001#12 0x0f#5 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨296, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book296, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, ptr, small⟩

theorem census296 : Census grid book 296 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book296, and_true] at old
  have ⟨b, top, ptr, small⟩ := old
  have f : fetch loopEnv s.pc = some 0xb87f698d := by simp only [pc]; decide +kernel
  refine bookCPU (i := .ldrW 0x1f#5 false 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨297, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book297, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, emptyRead b small ptr, ptr⟩

theorem census297 : Census grid book 297 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book297, and_true] at old
  have ⟨b, top, zero, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨298, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book298, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, nzcv_set]
  refine ⟨b, top, zero, ?_, ptr⟩
  refine fun miss ↦ ?_
  simp only [zero miss]; decide +kernel

theorem census298 : Census grid book 298 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book298, and_true] at old
  have ⟨b, top, zero, test, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0x54000140 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x0000a#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨308, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book308, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top, memberByGuard test (fun no ↦ no ‹_›), ptr⟩
  cases h
  refine ⟨299, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book299, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, zero, ptr⟩

theorem census299 : Census grid book 299 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book299, and_true] at old
  have ⟨b, top, zero, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0x710005bf := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x001#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨300, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book300, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, nzcv_set]
  refine ⟨b, top, ?_, ptr⟩
  refine fun miss ↦ ?_
  simp only [zero miss]; decide +kernel

theorem census300 : Census grid book 300 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book300, and_true] at old
  have ⟨b, top, test, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fffee1 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7fff7#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨291, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book291, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨301, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book301, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, memberByGuard test ‹_›, ptr⟩

theorem census301 : Census grid book 301 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book301, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800069 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0003#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨302, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book302, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census302 : Census grid book 302 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book302, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xb869798e := by simp only [pc]; decide +kernel
  refine bookCPU (i := .ldrW 0x09#5 true 0x0c#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨303, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book303, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census303 : Census grid book 303 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book303, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0x910005ce := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x001#12 0x0e#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨304, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book304, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census304 : Census grid book 304 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book304, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card304] at inv
  have ⟨batch, cursor, idx, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829798e := by simp only [pc]; decide +kernel
  refine bookCPU (i := .strW 0x09#5 true 0x0c#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  have ⟨lo,hi⟩ := tick
  refine ⟨305, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book305, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨keepSettled b (offModes (fun f hf ↦ ?_) ?_), top, member, ptr⟩
  · simp only [arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega
  · simp only [arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega

theorem census305 : Census grid book 305 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book305, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0x710015df := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x005#12 0x0e#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨306, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book306, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census306 : Census grid book 306 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book306, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fffe23 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7fff1#19 0x3#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨291, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book291, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨307, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book307, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census307 : Census grid book 307 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book307, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0x1400000b := by simp only [pc]; decide +kernel
  refine bookCPU (i := .b 0x000000b#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨318, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book318, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census308 : Census grid book 308 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book308, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1003e0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x10#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨309, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book309, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census309 : Census grid book 309 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book309, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0x91110361 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .addImm false 0x440#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨310, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book310, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census310 : Census grid book 310 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book310, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xd28005e2 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x002f#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨311, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book311, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census311 : Census grid book 311 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book311, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨312, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book312, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census312 : Census grid book 312 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book312, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨313, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book313, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census313 : Census grid book 313 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book313, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨314, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book314, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census314 : Census grid book 314 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book314, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨315, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book315, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl, member, ptr⟩

theorem census315 : Census grid book 315 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book315, and_true] at old
  have ⟨b, top, tag, member, ptr⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨316, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have frame := (replyUntouched shape os).2
  simp only [book316, and_true, svcRegs os 24#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 16#5 (by decide +kernel), svcRegs os 14#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), idleFD os (.inr (.inr (.inl tag))) cs]
  refine ⟨keepSettled b frame, top, member, ptr⟩

theorem census316 : Census grid book 316 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book316, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xeb02001f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsShift 0x02#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨317, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book317, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census317 : Census grid book 317 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book317, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fffcc0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .bCond 0x7ffe6#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨291, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    simp only [book291, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
    refine ⟨b, top⟩
  cases h
  refine ⟨318, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book318, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, member, ptr⟩

theorem census318 : Census grid book 318 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book318, and_true] at old
  have ⟨b, top, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xaa1003e0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .orrShift 0x10#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨319, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book319, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, True.intro, member, ptr⟩

theorem census319 : Census grid book 319 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book319, and_true] at old
  have ⟨b, top, arg, member, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨320, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book320, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top, rfl, arg, member, ptr⟩

theorem census320 : Census grid book 320 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book320, and_true] at old
  have ⟨b, top, tag, arg, member, ptr⟩ := old
  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  refine ⟨321, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have frame := (replyUntouched shape os).2
  have close : stepOpen cs ev = cs.erase (s.getX 0#5).toNat := by
    have nr : (s.getX 8).toNat = 57 := tag
    simp only [stepOpen, os.2.1, request, nr]; refine rfl
  simp only [book321, and_true, svcRegs os 24#5 (by decide +kernel), svcRegs os 25#5 (by decide +kernel), svcRegs os 28#5 (by decide +kernel), svcRegs os 16#5 (by decide +kernel), svcRegs os 14#5 (by decide +kernel), svcRegs os 12#5 (by decide +kernel), close, arg]
  refine ⟨⟨cs, nd, member, rfl, keepSettled b frame⟩, fun g m ↦ top g (List.mem_of_mem_erase m), ptr⟩

theorem census321 : Census grid book 321 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book321, and_true] at old
  have ⟨b, top, ptr⟩ := old
  have f : fetch loopEnv s.pc = some 0xb83f699f := by simp only [pc]; decide +kernel
  refine bookCPU (i := .strW 0x1f#5 false 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨322, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book322, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, State.getW, getX_31, BitVec.reduceSetWidth]
  refine ⟨releaseSlot b ptr, top⟩

theorem census322 : Census grid book 322 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book322, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x71000718 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .subsImmW false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  have dec := decLive (s.getX 24#5) b.1 b.2.1
  refine ⟨323, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book323, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true, dec]
  refine ⟨b.2.2, top⟩

theorem census323 : Census grid book 323 := by
  refine fun s cs pc ctx inv nd old ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book323, and_true] at old
  have ⟨b, top⟩ := old
  have f : fetch loopEnv s.pc = some 0x17ffffe0 := by simp only [pc]; decide +kernel
  refine bookCPU (i := .b 0x3ffffe0#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨291, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [book291, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte, and_true]
  refine ⟨b, top⟩

theorem span137to148 : interval (Census grid book) 137 148 :=
  unionInterval (unitInterval census137)
    (unionInterval (unitInterval census138)
    (unionInterval (unitInterval census139)
    (unionInterval (unitInterval census140)
    (unionInterval (unitInterval census141)
    (unionInterval (unitInterval census142)
    (unionInterval (unitInterval census143)
    (unionInterval (unitInterval census144)
    (unionInterval (unitInterval census145)
    (unionInterval (unitInterval census146)
    (unitInterval census147))))))))))

theorem span148to160 : interval (Census grid book) 148 160 :=
  unionInterval (unitInterval census148)
    (unionInterval (unitInterval census149)
    (unionInterval (unitInterval census150)
    (unionInterval (unitInterval census151)
    (unionInterval (unitInterval census152)
    (unionInterval (unitInterval census153)
    (unionInterval (unitInterval census154)
    (unionInterval (unitInterval census155)
    (unionInterval (unitInterval census156)
    (unionInterval (unitInterval census157)
    (unionInterval (unitInterval census158)
    (unitInterval census159)))))))))))

theorem span137to160 : interval (Census grid book) 137 160 :=
  unionInterval span137to148 span148to160

theorem span160to171 : interval (Census grid book) 160 171 :=
  unionInterval (unitInterval census160)
    (unionInterval (unitInterval census161)
    (unionInterval (unitInterval census162)
    (unionInterval (unitInterval census163)
    (unionInterval (unitInterval census164)
    (unionInterval (unitInterval census165)
    (unionInterval (unitInterval census166)
    (unionInterval (unitInterval census167)
    (unionInterval (unitInterval census168)
    (unionInterval (unitInterval census169)
    (unitInterval census170))))))))))

theorem span171to183 : interval (Census grid book) 171 183 :=
  unionInterval (unitInterval census171)
    (unionInterval (unitInterval census172)
    (unionInterval (unitInterval census173)
    (unionInterval (unitInterval census174)
    (unionInterval (unitInterval census175)
    (unionInterval (unitInterval census176)
    (unionInterval (unitInterval census177)
    (unionInterval (unitInterval census178)
    (unionInterval (unitInterval census179)
    (unionInterval (unitInterval census180)
    (unionInterval (unitInterval census181)
    (unitInterval census182)))))))))))

theorem span160to183 : interval (Census grid book) 160 183 :=
  unionInterval span160to171 span171to183

theorem span137to183 : interval (Census grid book) 137 183 :=
  unionInterval span137to160 span160to183

theorem span183to194 : interval (Census grid book) 183 194 :=
  unionInterval (unitInterval census183)
    (unionInterval (unitInterval census184)
    (unionInterval (unitInterval census185)
    (unionInterval (unitInterval census186)
    (unionInterval (unitInterval census187)
    (unionInterval (unitInterval census188)
    (unionInterval (unitInterval census189)
    (unionInterval (unitInterval census190)
    (unionInterval (unitInterval census191)
    (unionInterval (unitInterval census192)
    (unitInterval census193))))))))))

theorem span194to206 : interval (Census grid book) 194 206 :=
  unionInterval (unitInterval census194)
    (unionInterval (unitInterval census195)
    (unionInterval (unitInterval census196)
    (unionInterval (unitInterval census197)
    (unionInterval (unitInterval census198)
    (unionInterval (unitInterval census199)
    (unionInterval (unitInterval census200)
    (unionInterval (unitInterval census201)
    (unionInterval (unitInterval census202)
    (unionInterval (unitInterval census203)
    (unionInterval (unitInterval census204)
    (unitInterval census205)))))))))))

theorem span183to206 : interval (Census grid book) 183 206 :=
  unionInterval span183to194 span194to206

theorem span206to218 : interval (Census grid book) 206 218 :=
  unionInterval (unitInterval census206)
    (unionInterval (unitInterval census207)
    (unionInterval (unitInterval census208)
    (unionInterval (unitInterval census209)
    (unionInterval (unitInterval census210)
    (unionInterval (unitInterval census211)
    (unionInterval (unitInterval census212)
    (unionInterval (unitInterval census213)
    (unionInterval (unitInterval census214)
    (unionInterval (unitInterval census215)
    (unionInterval (unitInterval census216)
    (unitInterval census217)))))))))))

theorem span218to230 : interval (Census grid book) 218 230 :=
  unionInterval (unitInterval census218)
    (unionInterval (unitInterval census219)
    (unionInterval (unitInterval census220)
    (unionInterval (unitInterval census221)
    (unionInterval (unitInterval census222)
    (unionInterval (unitInterval census223)
    (unionInterval (unitInterval census224)
    (unionInterval (unitInterval census225)
    (unionInterval (unitInterval census226)
    (unionInterval (unitInterval census227)
    (unionInterval (unitInterval census228)
    (unitInterval census229)))))))))))

theorem span206to230 : interval (Census grid book) 206 230 :=
  unionInterval span206to218 span218to230

theorem span183to230 : interval (Census grid book) 183 230 :=
  unionInterval span183to206 span206to230

theorem span137to230 : interval (Census grid book) 137 230 :=
  unionInterval span137to183 span183to230

theorem span230to241 : interval (Census grid book) 230 241 :=
  unionInterval (unitInterval census230)
    (unionInterval (unitInterval census231)
    (unionInterval (unitInterval census232)
    (unionInterval (unitInterval census233)
    (unionInterval (unitInterval census234)
    (unionInterval (unitInterval census235)
    (unionInterval (unitInterval census236)
    (unionInterval (unitInterval census237)
    (unionInterval (unitInterval census238)
    (unionInterval (unitInterval census239)
    (unitInterval census240))))))))))

theorem span241to253 : interval (Census grid book) 241 253 :=
  unionInterval (unitInterval census241)
    (unionInterval (unitInterval census242)
    (unionInterval (unitInterval census243)
    (unionInterval (unitInterval census244)
    (unionInterval (unitInterval census245)
    (unionInterval (unitInterval census246)
    (unionInterval (unitInterval census247)
    (unionInterval (unitInterval census248)
    (unionInterval (unitInterval census249)
    (unionInterval (unitInterval census250)
    (unionInterval (unitInterval census251)
    (unitInterval census252)))))))))))

theorem span230to253 : interval (Census grid book) 230 253 :=
  unionInterval span230to241 span241to253

theorem span253to265 : interval (Census grid book) 253 265 :=
  unionInterval (unitInterval census253)
    (unionInterval (unitInterval census254)
    (unionInterval (unitInterval census255)
    (unionInterval (unitInterval census256)
    (unionInterval (unitInterval census257)
    (unionInterval (unitInterval census258)
    (unionInterval (unitInterval census259)
    (unionInterval (unitInterval census260)
    (unionInterval (unitInterval census261)
    (unionInterval (unitInterval census262)
    (unionInterval (unitInterval census263)
    (unitInterval census264)))))))))))

theorem span265to277 : interval (Census grid book) 265 277 :=
  unionInterval (unitInterval census265)
    (unionInterval (unitInterval census266)
    (unionInterval (unitInterval census267)
    (unionInterval (unitInterval census268)
    (unionInterval (unitInterval census269)
    (unionInterval (unitInterval census270)
    (unionInterval (unitInterval census271)
    (unionInterval (unitInterval census272)
    (unionInterval (unitInterval census273)
    (unionInterval (unitInterval census274)
    (unionInterval (unitInterval census275)
    (unitInterval census276)))))))))))

theorem span253to277 : interval (Census grid book) 253 277 :=
  unionInterval span253to265 span265to277

theorem span230to277 : interval (Census grid book) 230 277 :=
  unionInterval span230to253 span253to277

theorem span277to288 : interval (Census grid book) 277 288 :=
  unionInterval (unitInterval census277)
    (unionInterval (unitInterval census278)
    (unionInterval (unitInterval census279)
    (unionInterval (unitInterval census280)
    (unionInterval (unitInterval census281)
    (unionInterval (unitInterval census282)
    (unionInterval (unitInterval census283)
    (unionInterval (unitInterval census284)
    (unionInterval (unitInterval census285)
    (unionInterval (unitInterval census286)
    (unitInterval census287))))))))))

theorem span288to300 : interval (Census grid book) 288 300 :=
  unionInterval (unitInterval census288)
    (unionInterval (unitInterval census289)
    (unionInterval (unitInterval census290)
    (unionInterval (unitInterval census291)
    (unionInterval (unitInterval census292)
    (unionInterval (unitInterval census293)
    (unionInterval (unitInterval census294)
    (unionInterval (unitInterval census295)
    (unionInterval (unitInterval census296)
    (unionInterval (unitInterval census297)
    (unionInterval (unitInterval census298)
    (unitInterval census299)))))))))))

theorem span277to300 : interval (Census grid book) 277 300 :=
  unionInterval span277to288 span288to300

theorem span300to312 : interval (Census grid book) 300 312 :=
  unionInterval (unitInterval census300)
    (unionInterval (unitInterval census301)
    (unionInterval (unitInterval census302)
    (unionInterval (unitInterval census303)
    (unionInterval (unitInterval census304)
    (unionInterval (unitInterval census305)
    (unionInterval (unitInterval census306)
    (unionInterval (unitInterval census307)
    (unionInterval (unitInterval census308)
    (unionInterval (unitInterval census309)
    (unionInterval (unitInterval census310)
    (unitInterval census311)))))))))))

theorem span312to324 : interval (Census grid book) 312 324 :=
  unionInterval (unitInterval census312)
    (unionInterval (unitInterval census313)
    (unionInterval (unitInterval census314)
    (unionInterval (unitInterval census315)
    (unionInterval (unitInterval census316)
    (unionInterval (unitInterval census317)
    (unionInterval (unitInterval census318)
    (unionInterval (unitInterval census319)
    (unionInterval (unitInterval census320)
    (unionInterval (unitInterval census321)
    (unionInterval (unitInterval census322)
    (unitInterval census323)))))))))))

theorem span300to324 : interval (Census grid book) 300 324 :=
  unionInterval span300to312 span312to324

theorem span277to324 : interval (Census grid book) 277 324 :=
  unionInterval span277to300 span300to324

theorem span230to324 : interval (Census grid book) 230 324 :=
  unionInterval span230to277 span277to324

theorem span137to324 : interval (Census grid book) 137 324 :=
  unionInterval span137to230 span230to324

theorem atBook : ∀ ls ep tm n ws s tr t, (ls ++ [ep,tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep,tm]) ws s tr t →
    Located (book (clients ls ep tm tr)) t ∧ AtMostN 43000 ls ep tm tr := by
  refine fun ls ep tm n ws s tr t nd setup h ↦ ?_
  have ⟨start,zero,empty⟩ := setup
  have initial := (startIndex rows137to324 classifyTrap initGrid start
    (show prefixRun ep 0 (ls ++ [ep,tm]) ws s [] s from ⟨rfl,rfl⟩)).2
  have none : clients ls ep tm [] = [] := by
    cases e : clients ls ep tm [] with
    | nil => refine rfl
    | cons f xs =>
      have mem : f ∈ clients ls ep tm [] := e.symm ▸ List.mem_cons_self
      refine False.elim (Bool.false_ne_true (List.mem_filter.mp mem).2)
  have init : Located (book (clients ls ep tm [])) s := by
    refine ⟨137, by decide +kernel, start.1, ?_⟩
    simp only [book137, none, and_true]
    have z : (s.getX 24#5).toNat = 0 := (congrArg BitVec.toNat zero).trans rfl
    refine ⟨⟨z, by omega, ⟨fun _ mem ↦ False.elim (List.not_mem_nil mem),
      fun f hf ↦ ⟨fun mem ↦ False.elim (List.not_mem_nil mem), fun _ ↦ empty f hf⟩⟩⟩,
      fun _ mem ↦ False.elim (List.not_mem_nil mem)⟩
  have ⟨last, limit⟩ := walkBook rows137to324 classifyTrap span137to324 (fun _ _ _ a ↦ a.1)
    ls ep tm n ws s tr t 0 [] start.1 initial ⟨nd, fun _ bad ↦ False.elim (Bool.false_ne_true bad)⟩ init h
  refine ⟨last, fun j _ ↦ limit j⟩

theorem liveBalance_proof : liveBalance := by
  refine fun ls ep tm n ws s tr t nd setup h ↦ ?_
  have ⟨last, limit⟩ := atBook ls ep tm n ws s tr t nd setup h
  have ⟨i, _, _, inv⟩ := last
  refine ⟨(capAt inv.1).1, limit, fun j _ hi pc ↦ (locate last pc hi).1⟩

theorem countLive_proof : countLive := by
  refine fun ls ep tm n ws s tr t nd setup h pc ↦ ?_
  have here := locate (atBook ls ep tm n ws s tr t nd setup h).1 pc (by omega)
  simp only [book284] at here
  have ⟨b, top⟩ := here
  have ⟨start, zero, table, arena, sp, _⟩ := setup.1
  have ⟨width, upper, done⟩ := reachableCount_proof ep n _ ws s tr t start zero table arena sp h pc
  simp only [width] at upper
  have k := (projectPrefix ep n _ ws s tr t 0 start h).1
  have uniq := (generations_proof ls ep tm tr 0 nd k).1
  have selected := selectedModes (s := t) uniq b.2.2 upper top
  refine ⟨top, Nat.le_trans (List.Sublist.length_le List.filter_sublist) (Nat.le_of_eq b.1.symm),
    done.1, fun fuel u log ret ↦ ?_⟩
  have ⟨mapped', next, stack, regs, _, result⟩ := done.2 fuel u log ret
  refine ⟨mapped', next, stack, regs, Eq.trans result selected⟩

theorem excessClose_proof : excessClose := by
  refine fun ls ep tm n ws s tr t nd setup h trap over ↦ ?_
  have loc := (atBook ls ep tm n ws s tr t nd setup h).1
  have sites := (checkedFetch trap).1.1
  simp only [trailCheck, Bool.and_eq_true] at sites
  have atSite := sites.2
  have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl
  simp only [test, Bool.not_true, Bool.false_or, trapBlocks, List.any_cons,
    List.any_nil, Bool.or_false, Bool.or_eq_true, beq_iff_eq] at atSite
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book144] at a
    have ⟨size, cap, _⟩ := a.1
    refine False.elim (by omega)
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book171] at a
    have ⟨size, cap, _⟩ := a.1
    refine False.elim (by omega)
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book198] at a
    have ⟨size, cap, _⟩ := a.1
    refine False.elim (by omega)
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book213] at a
    have ⟨size, cap, _⟩ := a.1
    refine False.elim (by omega)
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book219] at a
    have ⟨size, cap, _⟩ := a.1
    refine False.elim (by omega)
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book235] at a
    have ⟨size, cap, _⟩ := a.1
    refine False.elim (by omega)
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book252] at a
    have ⟨_, _, _, room⟩ := a
    have ⟨old, e, _, size, _⟩ := a.1
    simp only [e, List.length_cons] at over
    refine False.elim (by omega)
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book268] at a
    have ⟨old, e, small, size, cap, _, modes⟩ := a.1
    have k := (projectPrefix ep n _ ws s tr t 0 setup.1.1 h).1
    have uniq := (generations_proof ls ep tm tr 0 nd k).1
    simp only [e, List.length_cons] at over
    simp only [e, List.nodup_cons] at uniq
    have tag : (t.getX 8).toNat = 57 := a.2.2
    refine ⟨_, old, e, uniq.1, (modes _ small).2 uniq.1, ?_, pc, ?_⟩
    · have full : (t.getX 24#5).toNat = 43000 := by omega
      refine full
    · simp only [request, tag]; refine rfl
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book274] at a
    have ⟨size, cap, _⟩ := a.1
    refine False.elim (by omega)
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book280] at a
    have ⟨size, cap, _⟩ := a.1
    refine False.elim (by omega)
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book315] at a
    have ⟨size, cap, _⟩ := a.1
    refine False.elim (by omega)
  have pc := atSite
  · have a := locate loc pc (by omega)
    simp only [book320] at a
    have ⟨size, cap, _⟩ := a.1
    refine False.elim (by omega)

theorem parseTransfer_proof : parseTransfer := transferFromAccess reachableParse_proof
theorem parseDispatch_proof : parseDispatch := dispatchFrom parseTransfer_proof verdictPath_proof reachableParse_proof
theorem headerAtSend_proof : headerAtSend := headerFrom indexedAccess_proof headPath_proof
theorem ageTransition_proof : ageTransition := ageFrom ageBlock_proof

-- Serving rows
def skipTail (tr : Trace) (s : State) : Prop := True
def afterClock (tr : Trace) (s : State) : Prop := clockTail tr
def after168 (tr : Trace) (s : State) : Prop := s.getX 0#5 = s.getX 28#5
def after172 (tr : Trace) (s : State) : Prop := 0 < (s.getX 0#5).toNat → (s.getX 0#5).toNat ≤ 4096 → readTail tr s.mem (s.getX 28#5).toNat (s.getX 0#5).toNat
def after179 (tr : Trace) (s : State) : Prop := readTail tr s.mem (s.getX 28#5).toNat (s.getX 0#5).toNat
def after180 (tr : Trace) (s : State) : Prop := readTail tr s.mem (s.getX 28#5).toNat (s.getX 3#5).toNat
def after236 (tr : Trace) (s : State) : Prop := 0 ≤ ((s.getX 0#5).setWidth 32).toInt → blank tr (s.getX 0#5).toNat
def after238 (tr : Trace) (s : State) : Prop := blank tr (s.getX 0#5).toNat
def after245 (tr : Trace) (s : State) : Prop := blank tr (s.getX 14#5).toNat
def tails (tr : Trace) (i : Nat) (s : State) : Prop :=
  let k := i - 137
  let page := [[skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail],
    [skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, after168],
    [after168, after168, after168, after172, after172, after172, after172, after172, after172, after172, after179, after180, after180, after180, after180, skipTail],
    [skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail],
    [skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail],
    [skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail],
    [skipTail, skipTail, skipTail, after236, after236, after238, after238, after238, after238, after238, after238, after238, after245, after245, after245, after245],
    [after245, after245, after245, after245, after245, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail],
    [skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail],
    [afterClock, afterClock, afterClock, afterClock, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail],
    [skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail],
    [skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail, skipTail]].getD (k / 16) []
  page.getD (k % 16) (fun _ _ => False) tr s
theorem tail168 (tr : Trace) (s : State) : tails tr 168 s = (s.getX 0#5 = s.getX 28#5) := rfl
theorem tail169 (tr : Trace) (s : State) : tails tr 169 s = (s.getX 0#5 = s.getX 28#5) := rfl
theorem tail170 (tr : Trace) (s : State) : tails tr 170 s = (s.getX 0#5 = s.getX 28#5) := rfl
theorem tail171 (tr : Trace) (s : State) : tails tr 171 s = (s.getX 0#5 = s.getX 28#5) := rfl
theorem tail172 (tr : Trace) (s : State) : tails tr 172 s = (0 < (s.getX 0#5).toNat → (s.getX 0#5).toNat ≤ 4096 → readTail tr s.mem (s.getX 28#5).toNat (s.getX 0#5).toNat) := rfl
theorem tail173 (tr : Trace) (s : State) : tails tr 173 s = (0 < (s.getX 0#5).toNat → (s.getX 0#5).toNat ≤ 4096 → readTail tr s.mem (s.getX 28#5).toNat (s.getX 0#5).toNat) := rfl
theorem tail174 (tr : Trace) (s : State) : tails tr 174 s = (0 < (s.getX 0#5).toNat → (s.getX 0#5).toNat ≤ 4096 → readTail tr s.mem (s.getX 28#5).toNat (s.getX 0#5).toNat) := rfl
theorem tail175 (tr : Trace) (s : State) : tails tr 175 s = (0 < (s.getX 0#5).toNat → (s.getX 0#5).toNat ≤ 4096 → readTail tr s.mem (s.getX 28#5).toNat (s.getX 0#5).toNat) := rfl
theorem tail176 (tr : Trace) (s : State) : tails tr 176 s = (0 < (s.getX 0#5).toNat → (s.getX 0#5).toNat ≤ 4096 → readTail tr s.mem (s.getX 28#5).toNat (s.getX 0#5).toNat) := rfl
theorem tail177 (tr : Trace) (s : State) : tails tr 177 s = (0 < (s.getX 0#5).toNat → (s.getX 0#5).toNat ≤ 4096 → readTail tr s.mem (s.getX 28#5).toNat (s.getX 0#5).toNat) := rfl
theorem tail178 (tr : Trace) (s : State) : tails tr 178 s = (0 < (s.getX 0#5).toNat → (s.getX 0#5).toNat ≤ 4096 → readTail tr s.mem (s.getX 28#5).toNat (s.getX 0#5).toNat) := rfl
theorem tail179 (tr : Trace) (s : State) : tails tr 179 s = (readTail tr s.mem (s.getX 28#5).toNat (s.getX 0#5).toNat) := rfl
theorem tail180 (tr : Trace) (s : State) : tails tr 180 s = (readTail tr s.mem (s.getX 28#5).toNat (s.getX 3#5).toNat) := rfl
theorem tail181 (tr : Trace) (s : State) : tails tr 181 s = (readTail tr s.mem (s.getX 28#5).toNat (s.getX 3#5).toNat) := rfl
theorem tail182 (tr : Trace) (s : State) : tails tr 182 s = (readTail tr s.mem (s.getX 28#5).toNat (s.getX 3#5).toNat) := rfl
theorem tail183 (tr : Trace) (s : State) : tails tr 183 s = (readTail tr s.mem (s.getX 28#5).toNat (s.getX 3#5).toNat) := rfl
theorem tail236 (tr : Trace) (s : State) : tails tr 236 s = (0 ≤ ((s.getX 0#5).setWidth 32).toInt → blank tr (s.getX 0#5).toNat) := rfl
theorem tail237 (tr : Trace) (s : State) : tails tr 237 s = (0 ≤ ((s.getX 0#5).setWidth 32).toInt → blank tr (s.getX 0#5).toNat) := rfl
theorem tail238 (tr : Trace) (s : State) : tails tr 238 s = (blank tr (s.getX 0#5).toNat) := rfl
theorem tail239 (tr : Trace) (s : State) : tails tr 239 s = (blank tr (s.getX 0#5).toNat) := rfl
theorem tail240 (tr : Trace) (s : State) : tails tr 240 s = (blank tr (s.getX 0#5).toNat) := rfl
theorem tail241 (tr : Trace) (s : State) : tails tr 241 s = (blank tr (s.getX 0#5).toNat) := rfl
theorem tail242 (tr : Trace) (s : State) : tails tr 242 s = (blank tr (s.getX 0#5).toNat) := rfl
theorem tail243 (tr : Trace) (s : State) : tails tr 243 s = (blank tr (s.getX 0#5).toNat) := rfl
theorem tail244 (tr : Trace) (s : State) : tails tr 244 s = (blank tr (s.getX 0#5).toNat) := rfl
theorem tail245 (tr : Trace) (s : State) : tails tr 245 s = (blank tr (s.getX 14#5).toNat) := rfl
theorem tail246 (tr : Trace) (s : State) : tails tr 246 s = (blank tr (s.getX 14#5).toNat) := rfl
theorem tail247 (tr : Trace) (s : State) : tails tr 247 s = (blank tr (s.getX 14#5).toNat) := rfl
theorem tail248 (tr : Trace) (s : State) : tails tr 248 s = (blank tr (s.getX 14#5).toNat) := rfl
theorem tail249 (tr : Trace) (s : State) : tails tr 249 s = (blank tr (s.getX 14#5).toNat) := rfl
theorem tail250 (tr : Trace) (s : State) : tails tr 250 s = (blank tr (s.getX 14#5).toNat) := rfl
theorem tail251 (tr : Trace) (s : State) : tails tr 251 s = (blank tr (s.getX 14#5).toNat) := rfl
theorem tail252 (tr : Trace) (s : State) : tails tr 252 s = (blank tr (s.getX 14#5).toNat) := rfl
theorem tail253 (tr : Trace) (s : State) : tails tr 253 s = (blank tr (s.getX 14#5).toNat) := rfl
theorem tail281 (tr : Trace) (s : State) : tails tr 281 s = (clockTail tr) := rfl
theorem tail282 (tr : Trace) (s : State) : tails tr 282 s = (clockTail tr) := rfl
theorem tail283 (tr : Trace) (s : State) : tails tr 283 s = (clockTail tr) := rfl
theorem tail284 (tr : Trace) (s : State) : tails tr 284 s = (clockTail tr) := rfl

theorem via137 : Stage grid book tails 137 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa1303e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x13#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨138, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via138 : Stage grid book tails 138 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa1b03e1 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1b#5 0x00#6 0x1f#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨139, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via139 : Stage grid book tails 139 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800802 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0040#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨140, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via140 : Stage grid book tails 140 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x12800003 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movnW 0#2 0#16 3#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movnW] at h
  cases h
  refine ⟨141, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via141 : Stage grid book tails 141 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨142, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via142 : Stage grid book tails 142 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800105 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0008#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨143, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via143 : Stage grid book tails 143 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd28002c8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0016#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨144, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via144 : Stage grid book tails 144 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨145, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  refine True.intro

theorem via145 : Stage grid book tails 145 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨146, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via146 : Stage grid book tails 146 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fffeed := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff7#19 0xd#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨137, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  have untaken : ¬ conditionHolds 13#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨147, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via147 : Stage grid book tails 147 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa0003f6 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x16#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨148, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via148 : Stage grid book tails 148 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800017 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x17#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨149, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via149 : Stage grid book tails 149 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xeb1602ff := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x16#5 0x00#6 0x17#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨150, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via150 : Stage grid book tails 150 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fffe60 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff3#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨137, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  have untaken : ¬ conditionHolds 0#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨151, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via151 : Stage grid book tails 151 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd37ef6eb := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ubfm 0x3e#6 0x3d#6 0x17#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have masks : decodeBitMasks true 61#6 62#6 false = some (0xfffffffffffffffc#64, 0xffffffffffffffff#64) := rfl
  simp only [exec_ubfm, masks, BitVec.reduceToNat, lsl2] at h
  cases h
  refine ⟨152, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via152 : Stage grid book tails 152 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x9100096b := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x002#12 0x0b#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨153, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via153 : Stage grid book tails 153 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb86b7b6a := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x0b#5 true 0x1b#5 0x0a#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨154, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via154 : Stage grid book tails 154 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x910006f7 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x17#5 0x17#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨155, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via155 : Stage grid book tails 155 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xeb14015f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x14#5 0x00#6 0x0a#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨156, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via156 : Stage grid book tails 156 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54000e40 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00072#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨270, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨157, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via157 : Stage grid book tails 157 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xeb15014b := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x15#5 0x00#6 0x0a#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨158, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via158 : Stage grid book tails 158 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x7100217f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x008#12 0x0b#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨159, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via159 : Stage grid book tails 159 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54000823 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00041#19 0x3#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨224, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨160, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via160 : Stage grid book tails 160 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xeb19015f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x19#5 0x00#6 0x0a#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨161, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via161 : Stage grid book tails 161 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fffe82 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff4#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  have untaken : ¬ conditionHolds 2#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨162, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via162 : Stage grid book tails 162 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x8b0a134c := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addShift 0x0a#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨163, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via163 : Stage grid book tails 163 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb87f698d := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x1f#5 false 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨164, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via164 : Stage grid book tails 164 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x710001bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨165, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via165 : Stage grid book tails 165 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fffe00 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff0#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨166, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via166 : Stage grid book tails 166 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa0a03fc := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x0a#5 0x00#6 0x1f#5 0x1c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨167, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via167 : Stage grid book tails 167 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨168, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail168, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]

theorem via168 : Stage grid book tails 168 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail168] at prev
  have f : fetch loopEnv s.pc = some 0x91400761 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm true 0x001#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨169, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail169, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via169 : Stage grid book tails 169 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail169] at prev
  have f : fetch loopEnv s.pc = some 0xd2820002 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x1000#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨170, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail170, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via170 : Stage grid book tails 170 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail170] at prev
  have f : fetch loopEnv s.pc = some 0xd28007e8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x003f#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨171, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail171, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via171 : Stage grid book tails 171 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail171] at prev
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book171] at old
  have ⟨b, top, tag, member⟩ := old
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨172, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  simp only [tail172,svcRegs os 28#5 (by decide +kernel)]
  refine fromRead os (live _ member) prev trail pc arena readArgs_proof

theorem via172 : Stage grid book tails 172 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail172] at prev
  have f : fetch loopEnv s.pc = some 0x91002c09 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x00b#12 0x00#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨173, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail173, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via173 : Stage grid book tails 173 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail173] at prev
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨174, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail174, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via174 : Stage grid book tails 174 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail174] at prev
  have f : fetch loopEnv s.pc = some 0x54000520 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00029#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨215, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨175, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail175, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via175 : Stage grid book tails 175 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail175] at prev
  have f : fetch loopEnv s.pc = some 0x7100013f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨176, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail176, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via176 : Stage grid book tails 176 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail176] at prev
  have f : fetch loopEnv s.pc = some 0x54fffca0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffe5#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨177, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail177, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via177 : Stage grid book tails 177 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail177] at prev
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨178, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail178, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via178 : Stage grid book tails 178 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail178] at prev
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [card178] at inv
  have ⟨batch, cursor, client, slot, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x540004ed := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00027#19 0xd#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨217, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  have untaken : ¬ conditionHolds 13#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨179, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail179, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev (read untaken).1 (read untaken).2

theorem via179 : Stage grid book tails 179 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail179] at prev
  have f : fetch loopEnv s.pc = some 0xaa0003e3 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨180, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail180, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via180 : Stage grid book tails 180 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail180] at prev
  have f : fetch loopEnv s.pc = some 0x91001180 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x004#12 0x0c#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨181, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail181, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via181 : Stage grid book tails 181 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail181] at prev
  have f : fetch loopEnv s.pc = some 0x91002181 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x008#12 0x0c#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨182, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail182, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via182 : Stage grid book tails 182 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail182] at prev
  have f : fetch loopEnv s.pc = some 0x91400762 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm true 0x001#12 0x1b#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨183, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail183, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via183 : Stage grid book tails 183 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail183] at prev
  have f : fetch loopEnv s.pc = some 0x94000090 := by simp only [pc]; decide +kernel
  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  refine ⟨184, by decide +kernel, ?_, True.intro⟩
  simp only [boundary] at call
  refine Eq.trans (bodyPC call) ?_
  simp only [pc]; refine rfl

theorem via184 : Stage grid book tails 184 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x8b1c134c := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addShift 0x1c#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨185, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via185 : Stage grid book tails 185 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨186, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via186 : Stage grid book tails 186 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb869798d := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x09#5 true 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨187, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via187 : Stage grid book tails 187 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x710001bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨188, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via188 : Stage grid book tails 188 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fffb20 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffd9#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨189, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via189 : Stage grid book tails 189 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x710005bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x001#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨190, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via190 : Stage grid book tails 190 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x540001c1 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x0000e#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨204, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨191, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via191 : Stage grid book tails 191 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨192, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via192 : Stage grid book tails 192 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x100020e1 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .adr 0x0#2 0x00107#19 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_adr] at h
  cases h
  refine ⟨193, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via193 : Stage grid book tails 193 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2803822 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x01c1#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨194, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via194 : Stage grid book tails 194 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨195, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via195 : Stage grid book tails 195 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨196, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via196 : Stage grid book tails 196 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨197, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via197 : Stage grid book tails 197 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨198, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via198 : Stage grid book tails 198 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨199, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  refine True.intro

theorem via199 : Stage grid book tails 199 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xeb02001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x02#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨200, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via200 : Stage grid book tails 200 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54000221 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00011#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨217, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨201, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via201 : Stage grid book tails 201 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨202, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via202 : Stage grid book tails 202 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb83f6989 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x1f#5 false 0x0c#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨203, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via203 : Stage grid book tails 203 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x17ffffca := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x3ffffca#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨149, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via204 : Stage grid book tails 204 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨205, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via205 : Stage grid book tails 205 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54000181 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x0000c#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨217, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨206, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via206 : Stage grid book tails 206 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨207, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via207 : Stage grid book tails 207 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x10002d21 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .adr 0x0#2 0x00169#19 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_adr] at h
  cases h
  refine ⟨208, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via208 : Stage grid book tails 208 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800ca2 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0065#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨209, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via209 : Stage grid book tails 209 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨210, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via210 : Stage grid book tails 210 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨211, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via211 : Stage grid book tails 211 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨212, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via212 : Stage grid book tails 212 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨213, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via213 : Stage grid book tails 213 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨214, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  refine True.intro

theorem via214 : Stage grid book tails 214 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x14000003 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x0000003#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨217, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via215 : Stage grid book tails 215 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x7100013f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨216, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via216 : Stage grid book tails 216 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fff7a0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffbd#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨217, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via217 : Stage grid book tails 217 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨218, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via218 : Stage grid book tails 218 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨219, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via219 : Stage grid book tails 219 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨220, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  refine True.intro

theorem via220 : Stage grid book tails 220 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x8b1c134c := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addShift 0x1c#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨221, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via221 : Stage grid book tails 221 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb83f699f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x1f#5 false 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨222, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via222 : Stage grid book tails 222 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x71000718 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨223, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via223 : Stage grid book tails 223 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x17ffffb6 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x3ffffb6#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨149, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via224 : Stage grid book tails 224 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa0a03ef := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x0a#5 0x00#6 0x1f#5 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨225, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via225 : Stage grid book tails 225 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800010 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨226, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via226 : Stage grid book tails 226 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x7101021f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x040#12 0x10#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨227, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via227 : Stage grid book tails 227 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fff640 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffb2#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨228, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via228 : Stage grid book tails 228 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x91000610 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x10#5 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨229, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via229 : Stage grid book tails 229 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa0f03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x0f#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨230, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via230 : Stage grid book tails 230 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800001 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨231, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via231 : Stage grid book tails 231 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800002 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨232, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via232 : Stage grid book tails 232 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd28024c9 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0126#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨233, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via233 : Stage grid book tails 233 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb8697b63 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x09#5 true 0x1b#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨234, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via234 : Stage grid book tails 234 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2801e48 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x00f2#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨235, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via235 : Stage grid book tails 235 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  simp only [book235] at old
  have ⟨b, top, tag⟩ := old
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨236, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  refine acceptedBlank os tag (classifyTrap s trail water arena lit os.1) tr

theorem via236 : Stage grid book tails 236 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail236] at prev
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨237, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail237, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via237 : Stage grid book tails 237 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail237] at prev
  simp only [book237] at old
  have ⟨b, top, sign⟩ := old
  have f : fetch loopEnv s.pc = some 0x54fff50b := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffa8#19 0xb#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨238, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail238, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev (Int.le_of_not_gt (fun lt ↦ ‹¬ conditionHolds 11#4 s.nzcv = true› (sign.mpr lt)))

theorem via238 : Stage grid book tails 238 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail238] at prev
  have f : fetch loopEnv s.pc = some 0xd294ff11 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0xa7f8#16 0x11#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨239, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail239, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via239 : Stage grid book tails 239 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail239] at prev
  have f : fetch loopEnv s.pc = some 0xeb11031f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x11#5 0x00#6 0x18#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨240, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail240, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via240 : Stage grid book tails 240 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail240] at prev
  have f : fetch loopEnv s.pc = some 0x54000362 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x0001b#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨267, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨241, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail241, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via241 : Stage grid book tails 241 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail241] at prev
  have f : fetch loopEnv s.pc = some 0x91010229 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x040#12 0x11#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨242, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail242, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via242 : Stage grid book tails 242 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail242] at prev
  have f : fetch loopEnv s.pc = some 0xeb09001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x09#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨243, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail243, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via243 : Stage grid book tails 243 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail243] at prev
  have f : fetch loopEnv s.pc = some 0x54000302 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00018#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨267, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨244, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail244, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via244 : Stage grid book tails 244 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail244] at prev
  have f : fetch loopEnv s.pc = some 0xaa0003ee := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨245, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail245, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via245 : Stage grid book tails 245 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail245] at prev
  have f : fetch loopEnv s.pc = some 0xd28026c9 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0136#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨246, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail246, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via246 : Stage grid book tails 246 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail246] at prev
  have f : fetch loopEnv s.pc = some 0xb8297b6e := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x09#5 true 0x1b#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨247, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail247, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via247 : Stage grid book tails 247 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail247] at prev
  have f : fetch loopEnv s.pc = some 0xaa1303e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x13#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨248, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail248, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via248 : Stage grid book tails 248 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail248] at prev
  have f : fetch loopEnv s.pc = some 0xd2800021 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0001#16 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨249, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail249, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via249 : Stage grid book tails 249 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail249] at prev
  have f : fetch loopEnv s.pc = some 0xaa0e03e2 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x0e#5 0x00#6 0x1f#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨250, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail250, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via250 : Stage grid book tails 250 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail250] at prev
  have f : fetch loopEnv s.pc = some 0x91134363 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x4d0#12 0x1b#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨251, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail251, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via251 : Stage grid book tails 251 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail251] at prev
  have f : fetch loopEnv s.pc = some 0xd28002a8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0015#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨252, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail252, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]
  refine prev

theorem via252 : Stage grid book tails 252 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail252] at prev
  simp only [book252] at old
  have ⟨b, top, tag, room⟩ := old
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨253, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  have ⟨_,eq,_⟩ := b
  simp only [tail253,svcRegs os 14#5 (by decide +kernel)]
  refine addedBlank os tag (live _ ?_) prev
  simp only [eq]; refine List.mem_cons_self

theorem via253 : Stage grid book tails 253 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail253] at prev
  have f : fetch loopEnv s.pc = some 0x8b0e134c := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addShift 0x0e#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨254, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via254 : Stage grid book tails 254 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800029 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0001#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨255, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via255 : Stage grid book tails 255 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb83f6989 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x1f#5 false 0x0c#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨256, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via256 : Stage grid book tails 256 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨257, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via257 : Stage grid book tails 257 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨258, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via258 : Stage grid book tails 258 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨259, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via259 : Stage grid book tails 259 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800069 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0003#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨260, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via260 : Stage grid book tails 260 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨261, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via261 : Stage grid book tails 261 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x91000718 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨262, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via262 : Stage grid book tails 262 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x910005c9 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x0e#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨263, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via263 : Stage grid book tails 263 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xeb19013f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x19#5 0x00#6 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨264, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via264 : Stage grid book tails 264 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fffb49 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffda#19 0x9#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨226, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨265, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via265 : Stage grid book tails 265 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa0903f9 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x09#5 0x00#6 0x1f#5 0x19#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨266, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via266 : Stage grid book tails 266 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x17ffffd8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x3ffffd8#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨226, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via267 : Stage grid book tails 267 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨268, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via268 : Stage grid book tails 268 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨269, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  refine True.intro

theorem via269 : Stage grid book tails 269 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x17ffffd5 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x3ffffd5#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨226, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via270 : Stage grid book tails 270 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa1403e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x14#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨271, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via271 : Stage grid book tails 271 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x91100361 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x400#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨272, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via272 : Stage grid book tails 272 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800102 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0008#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨273, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via273 : Stage grid book tails 273 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd28007e8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x003f#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨274, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via274 : Stage grid book tails 274 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨275, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  refine True.intro

theorem via275 : Stage grid book tails 275 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x7100201f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x008#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨276, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via276 : Stage grid book tails 276 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fff021 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ff81#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨277, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via277 : Stage grid book tails 277 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800000 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨278, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via278 : Stage grid book tails 278 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x91104361 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x410#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨279, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via279 : Stage grid book tails 279 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800e28 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0071#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨280, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via280 : Stage grid book tails 280 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨281, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  refine fromClock os trail pc clockArgs_proof tr

theorem via281 : Stage grid book tails 281 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail281] at prev
  have f : fetch loopEnv s.pc = some 0xaa1a03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1a#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨282, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail282]; refine prev

theorem via282 : Stage grid book tails 282 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail282] at prev
  have f : fetch loopEnv s.pc = some 0x91100361 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x400#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨283, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail283]; refine prev

theorem via283 : Stage grid book tails 283 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail283] at prev
  have f : fetch loopEnv s.pc = some 0xaa1903e2 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x19#5 0x00#6 0x1f#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨284, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  simp only [tail284]; refine prev

theorem via284 : Stage grid book tails 284 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  simp only [tail284] at prev
  have f : fetch loopEnv s.pc = some 0x9400009d := by simp only [pc]; decide +kernel
  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  refine ⟨285, by decide +kernel, ?_, True.intro⟩
  simp only [boundary] at call
  refine Eq.trans (bodyPC call) ?_
  simp only [pc]; refine rfl

theorem via285 : Stage grid book tails 285 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x91110360 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x440#12 0x1b#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨286, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via286 : Stage grid book tails 286 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xf9420b61 := by simp only [pc]; decide +kernel
  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  refine ⟨287, by decide +kernel, ?_, True.intro⟩
  simp only [boundary] at call
  refine Eq.trans (show t.pc = s.pc + 4 from (congrArg State.pc call).trans rfl) ?_
  simp only [pc]; refine rfl

theorem via287 : Stage grid book tails 287 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2802009 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0100#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨288, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via288 : Stage grid book tails 288 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb8697b62 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x09#5 true 0x1b#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨289, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via289 : Stage grid book tails 289 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x9400006f := by simp only [pc]; decide +kernel
  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  refine ⟨290, by decide +kernel, ?_, True.intro⟩
  simp only [boundary] at call
  refine Eq.trans (bodyPC call) ?_
  simp only [pc]; refine rfl

theorem via290 : Stage grid book tails 290 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd280000f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨291, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via291 : Stage grid book tails 291 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xeb1901ff := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x19#5 0x00#6 0x0f#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨292, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via292 : Stage grid book tails 292 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54ffee20 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ff71#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  have untaken : ¬ conditionHolds 0#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨293, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via293 : Stage grid book tails 293 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have ⟨table, arena, sp, lit, water, trail⟩ := ctx
  have f : fetch loopEnv s.pc = some 0x8b0f134c := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addShift 0x0f#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have bound := water.1
  simp only [exec_addShift] at h
  cases h
  refine ⟨294, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via294 : Stage grid book tails 294 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa0f03f0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x0f#5 0x00#6 0x1f#5 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨295, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via295 : Stage grid book tails 295 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x910005ef := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x0f#5 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨296, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via296 : Stage grid book tails 296 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb87f698d := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x1f#5 false 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨297, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via297 : Stage grid book tails 297 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨298, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via298 : Stage grid book tails 298 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54000140 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x0000a#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨308, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨299, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via299 : Stage grid book tails 299 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x710005bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x001#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨300, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via300 : Stage grid book tails 300 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fffee1 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff7#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨291, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨301, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via301 : Stage grid book tails 301 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800069 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0003#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨302, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via302 : Stage grid book tails 302 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb869798e := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x09#5 true 0x0c#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨303, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via303 : Stage grid book tails 303 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x910005ce := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x0e#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨304, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via304 : Stage grid book tails 304 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb829798e := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x09#5 true 0x0c#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨305, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via305 : Stage grid book tails 305 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x710015df := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x005#12 0x0e#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨306, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via306 : Stage grid book tails 306 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fffe23 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff1#19 0x3#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨291, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨307, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via307 : Stage grid book tails 307 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x1400000b := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x000000b#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨318, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via308 : Stage grid book tails 308 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa1003e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x10#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨309, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via309 : Stage grid book tails 309 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x91110361 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x440#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨310, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via310 : Stage grid book tails 310 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd28005e2 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x002f#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨311, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via311 : Stage grid book tails 311 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨312, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via312 : Stage grid book tails 312 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨313, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via313 : Stage grid book tails 313 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨314, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via314 : Stage grid book tails 314 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨315, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via315 : Stage grid book tails 315 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨316, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  refine True.intro

theorem via316 : Stage grid book tails 316 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xeb02001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x02#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨317, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via317 : Stage grid book tails 317 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x54fffcc0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffe6#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨291, by decide +kernel, ?_, ?_⟩
    · simp only [pc_set, setW_eq, pc]; refine rfl
    refine True.intro
  cases h
  refine ⟨318, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via318 : Stage grid book tails 318 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xaa1003e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x10#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨319, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via319 : Stage grid book tails 319 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨320, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via320 : Stage grid book tails 320 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  refine ⟨321, by decide +kernel, ?_, ?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_
    simp only [resume, pc_set, pc]; refine rfl
  refine True.intro

theorem via321 : Stage grid book tails 321 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0xb83f699f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x1f#5 false 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨322, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via322 : Stage grid book tails 322 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x71000718 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨323, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem via323 : Stage grid book tails 323 := by
  refine fun s cs tr pc ctx inv live old prev ↦ ?_
  have f : fetch loopEnv s.pc = some 0x17ffffe0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x3ffffe0#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨291, by decide +kernel, ?_, ?_⟩
  · simp only [pc_set, setW_eq, pc]; refine rfl
  refine True.intro

theorem route137to148 : interval (Stage grid book tails) 137 148 :=
  unionInterval (unitInterval via137)
    (unionInterval (unitInterval via138)
    (unionInterval (unitInterval via139)
    (unionInterval (unitInterval via140)
    (unionInterval (unitInterval via141)
    (unionInterval (unitInterval via142)
    (unionInterval (unitInterval via143)
    (unionInterval (unitInterval via144)
    (unionInterval (unitInterval via145)
    (unionInterval (unitInterval via146)
    (unitInterval via147))))))))))

theorem route148to160 : interval (Stage grid book tails) 148 160 :=
  unionInterval (unitInterval via148)
    (unionInterval (unitInterval via149)
    (unionInterval (unitInterval via150)
    (unionInterval (unitInterval via151)
    (unionInterval (unitInterval via152)
    (unionInterval (unitInterval via153)
    (unionInterval (unitInterval via154)
    (unionInterval (unitInterval via155)
    (unionInterval (unitInterval via156)
    (unionInterval (unitInterval via157)
    (unionInterval (unitInterval via158)
    (unitInterval via159)))))))))))

theorem route137to160 : interval (Stage grid book tails) 137 160 :=
  unionInterval route137to148 route148to160

theorem route160to171 : interval (Stage grid book tails) 160 171 :=
  unionInterval (unitInterval via160)
    (unionInterval (unitInterval via161)
    (unionInterval (unitInterval via162)
    (unionInterval (unitInterval via163)
    (unionInterval (unitInterval via164)
    (unionInterval (unitInterval via165)
    (unionInterval (unitInterval via166)
    (unionInterval (unitInterval via167)
    (unionInterval (unitInterval via168)
    (unionInterval (unitInterval via169)
    (unitInterval via170))))))))))

theorem route171to183 : interval (Stage grid book tails) 171 183 :=
  unionInterval (unitInterval via171)
    (unionInterval (unitInterval via172)
    (unionInterval (unitInterval via173)
    (unionInterval (unitInterval via174)
    (unionInterval (unitInterval via175)
    (unionInterval (unitInterval via176)
    (unionInterval (unitInterval via177)
    (unionInterval (unitInterval via178)
    (unionInterval (unitInterval via179)
    (unionInterval (unitInterval via180)
    (unionInterval (unitInterval via181)
    (unitInterval via182)))))))))))

theorem route160to183 : interval (Stage grid book tails) 160 183 :=
  unionInterval route160to171 route171to183

theorem route137to183 : interval (Stage grid book tails) 137 183 :=
  unionInterval route137to160 route160to183

theorem route183to194 : interval (Stage grid book tails) 183 194 :=
  unionInterval (unitInterval via183)
    (unionInterval (unitInterval via184)
    (unionInterval (unitInterval via185)
    (unionInterval (unitInterval via186)
    (unionInterval (unitInterval via187)
    (unionInterval (unitInterval via188)
    (unionInterval (unitInterval via189)
    (unionInterval (unitInterval via190)
    (unionInterval (unitInterval via191)
    (unionInterval (unitInterval via192)
    (unitInterval via193))))))))))

theorem route194to206 : interval (Stage grid book tails) 194 206 :=
  unionInterval (unitInterval via194)
    (unionInterval (unitInterval via195)
    (unionInterval (unitInterval via196)
    (unionInterval (unitInterval via197)
    (unionInterval (unitInterval via198)
    (unionInterval (unitInterval via199)
    (unionInterval (unitInterval via200)
    (unionInterval (unitInterval via201)
    (unionInterval (unitInterval via202)
    (unionInterval (unitInterval via203)
    (unionInterval (unitInterval via204)
    (unitInterval via205)))))))))))

theorem route183to206 : interval (Stage grid book tails) 183 206 :=
  unionInterval route183to194 route194to206

theorem route206to218 : interval (Stage grid book tails) 206 218 :=
  unionInterval (unitInterval via206)
    (unionInterval (unitInterval via207)
    (unionInterval (unitInterval via208)
    (unionInterval (unitInterval via209)
    (unionInterval (unitInterval via210)
    (unionInterval (unitInterval via211)
    (unionInterval (unitInterval via212)
    (unionInterval (unitInterval via213)
    (unionInterval (unitInterval via214)
    (unionInterval (unitInterval via215)
    (unionInterval (unitInterval via216)
    (unitInterval via217)))))))))))

theorem route218to230 : interval (Stage grid book tails) 218 230 :=
  unionInterval (unitInterval via218)
    (unionInterval (unitInterval via219)
    (unionInterval (unitInterval via220)
    (unionInterval (unitInterval via221)
    (unionInterval (unitInterval via222)
    (unionInterval (unitInterval via223)
    (unionInterval (unitInterval via224)
    (unionInterval (unitInterval via225)
    (unionInterval (unitInterval via226)
    (unionInterval (unitInterval via227)
    (unionInterval (unitInterval via228)
    (unitInterval via229)))))))))))

theorem route206to230 : interval (Stage grid book tails) 206 230 :=
  unionInterval route206to218 route218to230

theorem route183to230 : interval (Stage grid book tails) 183 230 :=
  unionInterval route183to206 route206to230

theorem route137to230 : interval (Stage grid book tails) 137 230 :=
  unionInterval route137to183 route183to230

theorem route230to241 : interval (Stage grid book tails) 230 241 :=
  unionInterval (unitInterval via230)
    (unionInterval (unitInterval via231)
    (unionInterval (unitInterval via232)
    (unionInterval (unitInterval via233)
    (unionInterval (unitInterval via234)
    (unionInterval (unitInterval via235)
    (unionInterval (unitInterval via236)
    (unionInterval (unitInterval via237)
    (unionInterval (unitInterval via238)
    (unionInterval (unitInterval via239)
    (unitInterval via240))))))))))

theorem route241to253 : interval (Stage grid book tails) 241 253 :=
  unionInterval (unitInterval via241)
    (unionInterval (unitInterval via242)
    (unionInterval (unitInterval via243)
    (unionInterval (unitInterval via244)
    (unionInterval (unitInterval via245)
    (unionInterval (unitInterval via246)
    (unionInterval (unitInterval via247)
    (unionInterval (unitInterval via248)
    (unionInterval (unitInterval via249)
    (unionInterval (unitInterval via250)
    (unionInterval (unitInterval via251)
    (unitInterval via252)))))))))))

theorem route230to253 : interval (Stage grid book tails) 230 253 :=
  unionInterval route230to241 route241to253

theorem route253to265 : interval (Stage grid book tails) 253 265 :=
  unionInterval (unitInterval via253)
    (unionInterval (unitInterval via254)
    (unionInterval (unitInterval via255)
    (unionInterval (unitInterval via256)
    (unionInterval (unitInterval via257)
    (unionInterval (unitInterval via258)
    (unionInterval (unitInterval via259)
    (unionInterval (unitInterval via260)
    (unionInterval (unitInterval via261)
    (unionInterval (unitInterval via262)
    (unionInterval (unitInterval via263)
    (unitInterval via264)))))))))))

theorem route265to277 : interval (Stage grid book tails) 265 277 :=
  unionInterval (unitInterval via265)
    (unionInterval (unitInterval via266)
    (unionInterval (unitInterval via267)
    (unionInterval (unitInterval via268)
    (unionInterval (unitInterval via269)
    (unionInterval (unitInterval via270)
    (unionInterval (unitInterval via271)
    (unionInterval (unitInterval via272)
    (unionInterval (unitInterval via273)
    (unionInterval (unitInterval via274)
    (unionInterval (unitInterval via275)
    (unitInterval via276)))))))))))

theorem route253to277 : interval (Stage grid book tails) 253 277 :=
  unionInterval route253to265 route265to277

theorem route230to277 : interval (Stage grid book tails) 230 277 :=
  unionInterval route230to253 route253to277

theorem route277to288 : interval (Stage grid book tails) 277 288 :=
  unionInterval (unitInterval via277)
    (unionInterval (unitInterval via278)
    (unionInterval (unitInterval via279)
    (unionInterval (unitInterval via280)
    (unionInterval (unitInterval via281)
    (unionInterval (unitInterval via282)
    (unionInterval (unitInterval via283)
    (unionInterval (unitInterval via284)
    (unionInterval (unitInterval via285)
    (unionInterval (unitInterval via286)
    (unitInterval via287))))))))))

theorem route288to300 : interval (Stage grid book tails) 288 300 :=
  unionInterval (unitInterval via288)
    (unionInterval (unitInterval via289)
    (unionInterval (unitInterval via290)
    (unionInterval (unitInterval via291)
    (unionInterval (unitInterval via292)
    (unionInterval (unitInterval via293)
    (unionInterval (unitInterval via294)
    (unionInterval (unitInterval via295)
    (unionInterval (unitInterval via296)
    (unionInterval (unitInterval via297)
    (unionInterval (unitInterval via298)
    (unitInterval via299)))))))))))

theorem route277to300 : interval (Stage grid book tails) 277 300 :=
  unionInterval route277to288 route288to300

theorem route300to312 : interval (Stage grid book tails) 300 312 :=
  unionInterval (unitInterval via300)
    (unionInterval (unitInterval via301)
    (unionInterval (unitInterval via302)
    (unionInterval (unitInterval via303)
    (unionInterval (unitInterval via304)
    (unionInterval (unitInterval via305)
    (unionInterval (unitInterval via306)
    (unionInterval (unitInterval via307)
    (unionInterval (unitInterval via308)
    (unionInterval (unitInterval via309)
    (unionInterval (unitInterval via310)
    (unitInterval via311)))))))))))

theorem route312to324 : interval (Stage grid book tails) 312 324 :=
  unionInterval (unitInterval via312)
    (unionInterval (unitInterval via313)
    (unionInterval (unitInterval via314)
    (unionInterval (unitInterval via315)
    (unionInterval (unitInterval via316)
    (unionInterval (unitInterval via317)
    (unionInterval (unitInterval via318)
    (unionInterval (unitInterval via319)
    (unionInterval (unitInterval via320)
    (unionInterval (unitInterval via321)
    (unionInterval (unitInterval via322)
    (unitInterval via323)))))))))))

theorem route300to324 : interval (Stage grid book tails) 300 324 :=
  unionInterval route300to312 route312to324

theorem route277to324 : interval (Stage grid book tails) 277 324 :=
  unionInterval route277to300 route300to324

theorem route230to324 : interval (Stage grid book tails) 230 324 :=
  unionInterval route230to277 route277to324

theorem route137to324 : interval (Stage grid book tails) 137 324 :=
  unionInterval route137to230 route230to324

theorem closeLive : closesClient book := by
  refine fun cs s loc trap f call ↦ ?_
  have sites := (checkedFetch trap).1.1
  simp only [trailCheck, Bool.and_eq_true] at sites
  have atSite := sites.2
  have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl
  simp only [test, Bool.not_true, Bool.false_or, trapBlocks, List.any_cons,
    List.any_nil, Bool.or_false, Bool.or_eq_true, beq_iff_eq] at atSite
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book144] at a
    have ⟨b, top, tag⟩ := a
    have nr : (s.getX 8).toNat = 22 := tag
    simp only [request,nr] at call
    split at call <;> cases call
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book171] at a
    have ⟨b, top, tag, member⟩ := a
    have nr : (s.getX 8).toNat = 63 := tag
    simp only [request,nr] at call
    cases call
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book198] at a
    have ⟨b, top, tag, member⟩ := a
    have nr : (s.getX 8).toNat = 206 := tag
    simp only [request,nr] at call
    split at call <;> cases call
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book213] at a
    have ⟨b, top, tag, member⟩ := a
    have nr : (s.getX 8).toNat = 206 := tag
    simp only [request,nr] at call
    split at call <;> cases call
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book219] at a
    have ⟨b, top, tag, arg, member⟩ := a
    have nr : (s.getX 8).toNat = 57 := tag
    simp only [request,nr] at call
    cases call
    have e : s.getX 0 = s.getX 28#5 := arg
    simp only [e]; refine member
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book235] at a
    have ⟨b, top, tag⟩ := a
    have nr : (s.getX 8).toNat = 242 := tag
    simp only [request,nr] at call
    split at call <;> cases call
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book252] at a
    have ⟨b, top, tag, room⟩ := a
    have nr : (s.getX 8).toNat = 21 := tag
    simp only [request,nr] at call
    split at call <;> cases call
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book268] at a
    have ⟨b, top, tag⟩ := a
    have nr : (s.getX 8).toNat = 57 := tag
    simp only [request,nr] at call
    cases call
    have ⟨_,e,_⟩ := b
    simp only [e]; refine List.mem_cons_self
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book274] at a
    have ⟨b, top, tag⟩ := a
    have nr : (s.getX 8).toNat = 63 := tag
    simp only [request,nr] at call
    cases call
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book280] at a
    have ⟨b, top, tag⟩ := a
    have nr : (s.getX 8).toNat = 113 := tag
    simp only [request,nr] at call
    split at call <;> cases call
  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
  · have a := locate loc pc (by omega)
    simp only [book315] at a
    have ⟨b, top, tag, member, ptr⟩ := a
    have nr : (s.getX 8).toNat = 206 := tag
    simp only [request,nr] at call
    split at call <;> cases call
  have pc := atSite
  · have a := locate loc pc (by omega)
    simp only [book320] at a
    have ⟨b, top, tag, arg, member, ptr⟩ := a
    have nr : (s.getX 8).toNat = 57 := tag
    simp only [request,nr] at call
    cases call
    have e : s.getX 0 = s.getX 16#5 := arg
    simp only [e]; refine member

theorem atService : ∀ ls ep tm n ws s tr t, (ls ++ [ep,tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep,tm]) ws s tr t → Located (tails tr) t ∧
      t.getX 20#5 = s.getX 20#5 ∧ protectedFD (ls ++ [ep,tm]) tr := by
  refine fun ls ep tm n ws s tr t nd setup run' ↦ ?_
  have empty : prefixRun ep 0 (ls ++ [ep,tm]) ws s [] s := ⟨rfl,rfl⟩
  have initial := (startIndex rows137to324 classifyTrap initGrid setup.1 empty).2
  have dest : ∀ u, grid 289 u → (u.xn 0).toNat = 268436544 := by
    refine fun u a ↦ ?_
    simp only [card289] at a
    refine a.2.2
  refine followRoute rows137to324 classifyTrap span137to324 route137to324 closeLive dest ls ep tm n ws s tr t 0 []
    setup.1.1 initial ⟨nd,fun _ bad ↦ False.elim (Bool.false_ne_true bad)⟩
    (atBook ls ep tm 0 ws s [] s nd setup empty).1 ⟨137,by decide +kernel,setup.1.1,True.intro⟩
    (fun _ mem ↦ ⟨mem,rfl⟩) run'

theorem atTails : ∀ ls ep tm n ws s tr t, (ls ++ [ep,tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep,tm]) ws s tr t → Located (tails tr) t :=
  fun ls ep tm n ws s tr t nd setup run' ↦ (atService ls ep tm n ws s tr t nd setup run').1

theorem parseInput_proof : parseInput := by
  refine fun ls ep tm n ws s tr t nd setup run' pc ↦ ?_
  have last := locate (atTails ls ep tm n ws s tr t nd setup run') pc (by omega)
  simp only [tail183] at last
  have ⟨h,bs,e,live,data⟩ := last
  cases e
  have io := (generationIO_proof h _ live).1 4096 bs
  have eq : payload t 268439552 (t.xn 3).toNat = bs := data t rfl
  cases eq
  refine ⟨h,rfl,live,io.1,io.2.1⟩

theorem countClock_proof : countClock := by
  refine fun ls ep tm n ws s tr t nd setup run' pc ↦ ?_
  have last : clockTail tr := locate (atTails ls ep tm n ws s tr t nd setup run') pc (by omega)
  have ⟨h,sec,e⟩ := last
  cases e
  refine ⟨h,sec,rfl,?_,fun f mem ↦ (generationIO_proof h f (List.mem_filter.mp mem).2).2.1 sec⟩
  have same : isConn (h ++ [⟨.clockGettime,.time sec⟩]) = isConn h := by
    refine funext fun f ↦ ?_
    simp only [snocConn,Step.acceptedAs,Step.closes,Bool.not_false,Bool.and_true,Bool.false_or]
  simp only [clients,snocOpen,same,stepOpen]

theorem freshAllocation_proof : freshAllocation := by
  refine fun ls ep tm n ws s tr t nd setup run' pc ↦ ?_
  have fresh : blank tr (t.getX 14#5).toNat :=
    locate (atTails ls ep tm n ws s tr t nd setup run') pc (by omega)
  have here := locate (atBook ls ep tm n ws s tr t nd setup run').1 pc (by omega)
  simp only [book253] at here
  have ⟨old,eq,small,_⟩ := here.1
  have mem : (t.getX 14#5).toNat ∈ clients ls ep tm tr := by
    simp only [eq]; refine List.mem_cons_self
  have base : t.getX 26#5 = 268443648#64 :=
    (prefixBases_proof ep n _ ws s tr t run').1.trans setup.1.2.2.1
  have addr : (t.getX 26#5 + (t.getX 14#5 <<< 4)).toNat =
      268443648 + 16*(t.getX 14#5).toNat := by
    simp only [base,BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow,BitVec.reduceToNat]
    omega
  have ⟨mode,parser,age',frame⟩ := initFields (m := t.mem) small addr
  have alloc := allocSlot_proof t
  have e : t.setPC (pcAt 253) = t := by simp only [← pc]; refine rfl
  simp only [e] at alloc
  have ⟨u,log,r,safe,next,_,memory⟩ := alloc
  refine ⟨(List.mem_filter.mp mem).2,fresh.1,fresh.2.1,fresh.2.2.1,fresh.2.2.2,u,log,r,safe,next,?_⟩
  simp only [memory]
  refine ⟨mode,?_,frame⟩
  simp only [waitingAt,verdictOf,parser,age',fresh.1,fresh.2.1]
  refine ⟨rfl,rfl,by decide +kernel,rfl⟩

theorem setupSurvives_proof : setupSurvives := by
  refine fun ls ep tm n ws s tr t nd setup run' ↦ ?_
  have ⟨_,reg,still⟩ := atService ls ep tm n ws s tr t nd setup run'
  refine ⟨reg,still,fun init pc ↦ ?_⟩
  have live := (still tm (by simp only [List.mem_append,List.mem_cons]; refine .inr (.inr (.inl True.intro)))).2
  have trail := trailInv _ t (projectPrefix ep n _ ws s tr t 0 setup.1.1 run').2
  have ⟨_,_,_,_,nr,_,_,size,_,fd⟩ :=
    blockAt (start := 270) (n := 4) trail pc (by decide +kernel) (by decide +kernel) timerArgs_proof
  have arg : (t.getX 0).toNat = tm := by
    refine (congrArg BitVec.toNat fd).trans ((congrArg BitVec.toNat reg).trans init)
  refine ⟨?_,fun f mem e ↦ ?_⟩
  · simp only [request,nr,arg,size]; refine rfl
  · cases e
    refine Bool.false_ne_true (live.symm.trans (List.mem_filter.mp mem).2)

-- History rows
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
def phaseAt137 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → valid (slot s.mem g) (story tr g) 0
def phaseAt164 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → valid (slot s.mem g) (story tr g) 0 ∧ ((s.getX 10#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)
def phaseAt167 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → valid (slot s.mem g) (story tr g) 0 ∧ ((s.getX 28#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)
def phaseAt172 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g ∧ readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) ((s.getX 0#5 + 11#64).setWidth 32 = 0#32) (slotMode s.mem g ≠ 2))
def phaseAt173 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g ∧ readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) ((s.getX 9#5).setWidth 32 = 0#32) (slotMode s.mem g ≠ 2))
def phaseAt174 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) ((s.getX 9#5).setWidth 32 = 0#32) (¬ conditionHolds 0#4 s.nzcv = true))
def phaseAt175 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) ((s.getX 9#5).setWidth 32 = 0#32) (True))
def phaseAt176 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) (conditionHolds 0#4 s.nzcv = true) (True))
def phaseAt177 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) (False) (True))
def phaseAt179 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → incoming (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5).toNat)
def phaseAt180 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → incoming (slot s.mem g) (story tr g) tr g s.mem (s.getX 3#5).toNat)
def phaseAt184 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ ((field s.mem g 8).toNat = verdict (story tr g).1))
def phaseAt187 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (((s.getX 13#5).setWidth 32).toNat = verdict (story tr g).1))
def phaseAt188 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (((s.getX 13#5).setWidth 32).toNat = verdict (story tr g).1 ∧ (conditionHolds 0#4 s.nzcv = true → verdict (story tr g).1 = pending)))
def phaseAt190 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (¬ conditionHolds 1#4 s.nzcv = true → verdict (story tr g).1 = serve))
def phaseAt191 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (verdict (story tr g).1 = serve))
def phaseAt192 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ ((((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (verdict (story tr g).1 = serve)))
def phaseAt194 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 449 ∧ ((((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (verdict (story tr g).1 = serve)))
def phaseAt199 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → (s.getX 0#5).toNat = (s.getX 2#5).toNat → activePage (story tr g) = true)
def phaseAt200 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → ¬ conditionHolds 1#4 s.nzcv = true → activePage (story tr g) = true)
def phaseAt201 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → activePage (story tr g) = true)
def phaseAt204 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → ((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0
def phaseAt207 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0)
def phaseAt209 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 101 ∧ (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0)
def phaseAt215 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → (s.getX 9#5).setWidth 32 = 0#32 → valid (slot s.mem g) (story tr g) 0)
def phaseAt216 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → conditionHolds 0#4 s.nzcv = true → valid (slot s.mem g) (story tr g) 0)
def phaseAt236 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0
def phaseAt245 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → ((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0
def phaseAt254 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 14#5).toNat = g → blank tr g)
def phaseAt256 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 14#5).toNat = g → blank tr g ∧ slotMode s.mem g = 1)
def phaseAt257 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 14#5).toNat = g → blank tr g ∧ slotMode s.mem g = 1 ∧ field s.mem g 4 = 0#32)
def phaseAt281 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → valid (slot s.mem g) (story tr g) 1
def phaseAt291 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)
def phaseAt292 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat) ∧ (conditionHolds 0#4 s.nzcv = true → (s.getX 15#5).toNat = (s.getX 25#5).toNat)
def phaseAt295 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat) ∧ (s.getX 16#5).toNat = (s.getX 15#5).toNat
def phaseAt296 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1)
def phaseAt297 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)
def phaseAt298 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g ∧ ((conditionHolds 0#4 s.nzcv = true) = (slotMode s.mem g = 2)))
def phaseAt299 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g ∧ slotMode s.mem g ≠ 2)
def phaseAt300 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 1 ∧ ¬ conditionHolds 1#4 s.nzcv = true)
def phaseAt301 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 1)
def phaseAt303 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 1 ∧ (s.getX 14#5).toNat = (field s.mem g 12).toNat + 0)
def phaseAt304 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 1 ∧ (s.getX 14#5).toNat = (field s.mem g 12).toNat + 1)
def phaseAt305 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → ((s.getX 14#5).setWidth 32).toNat < 5 → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat))
def phaseAt306 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → conditionHolds 3#4 s.nzcv = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat))
def phaseAt307 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → ((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)
def phaseAt308 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 2)
def phaseAt309 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (s.getX 0#5).toNat = (s.getX 16#5).toNat ∧ ((((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 2))
def phaseAt311 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (s.getX 0#5).toNat = (s.getX 16#5).toNat ∧ (s.getX 2#5).toNat = 47 ∧ ((((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 2))
def phaseAt316 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → (s.getX 0#5).toNat = (s.getX 2#5).toNat → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat))
def phaseAt317 (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → conditionHolds 0#4 s.nzcv = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat))
def historyAt (g : Nat) (tr : Trace) (i : Nat) (s : State) : Prop :=
  let k := i - 137
  let page := [[phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137],
    [phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt164, phaseAt164, phaseAt164, phaseAt167, phaseAt167],
    [phaseAt167, phaseAt167, phaseAt167, phaseAt172, phaseAt173, phaseAt174, phaseAt175, phaseAt176, phaseAt177, phaseAt177, phaseAt179, phaseAt180, phaseAt180, phaseAt180, phaseAt180, phaseAt184],
    [phaseAt184, phaseAt184, phaseAt187, phaseAt188, phaseAt187, phaseAt190, phaseAt191, phaseAt192, phaseAt192, phaseAt194, phaseAt194, phaseAt194, phaseAt194, phaseAt194, phaseAt199, phaseAt200],
    [phaseAt201, phaseAt201, phaseAt137, phaseAt204, phaseAt204, phaseAt204, phaseAt207, phaseAt207, phaseAt209, phaseAt209, phaseAt209, phaseAt209, phaseAt209, phaseAt204, phaseAt215, phaseAt216],
    [phaseAt204, phaseAt204, phaseAt204, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137],
    [phaseAt137, phaseAt137, phaseAt137, phaseAt236, phaseAt236, phaseAt236, phaseAt236, phaseAt236, phaseAt236, phaseAt236, phaseAt236, phaseAt236, phaseAt245, phaseAt245, phaseAt245, phaseAt245],
    [phaseAt245, phaseAt245, phaseAt245, phaseAt245, phaseAt245, phaseAt254, phaseAt254, phaseAt256, phaseAt257, phaseAt257, phaseAt257, phaseAt257, phaseAt137, phaseAt137, phaseAt137, phaseAt137],
    [phaseAt137, phaseAt137, phaseAt236, phaseAt236, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137, phaseAt137],
    [phaseAt281, phaseAt281, phaseAt281, phaseAt281, phaseAt281, phaseAt281, phaseAt281, phaseAt281, phaseAt281, phaseAt281, phaseAt291, phaseAt292, phaseAt291, phaseAt291, phaseAt295, phaseAt296],
    [phaseAt297, phaseAt298, phaseAt299, phaseAt300, phaseAt301, phaseAt301, phaseAt303, phaseAt304, phaseAt305, phaseAt306, phaseAt307, phaseAt308, phaseAt309, phaseAt309, phaseAt311, phaseAt311],
    [phaseAt311, phaseAt311, phaseAt311, phaseAt316, phaseAt317, phaseAt307, phaseAt307, phaseAt307, phaseAt291, phaseAt291, phaseAt291]].getD (k / 16) []
  page.getD (k % 16) (fun _ _ _ => False) g tr s
theorem claim137 (g tr s) : historyAt g tr 137 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim138 (g tr s) : historyAt g tr 138 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim139 (g tr s) : historyAt g tr 139 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim140 (g tr s) : historyAt g tr 140 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim141 (g tr s) : historyAt g tr 141 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim142 (g tr s) : historyAt g tr 142 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim143 (g tr s) : historyAt g tr 143 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim144 (g tr s) : historyAt g tr 144 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim145 (g tr s) : historyAt g tr 145 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim146 (g tr s) : historyAt g tr 146 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim147 (g tr s) : historyAt g tr 147 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim148 (g tr s) : historyAt g tr 148 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim149 (g tr s) : historyAt g tr 149 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim150 (g tr s) : historyAt g tr 150 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim151 (g tr s) : historyAt g tr 151 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim152 (g tr s) : historyAt g tr 152 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim153 (g tr s) : historyAt g tr 153 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim154 (g tr s) : historyAt g tr 154 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim155 (g tr s) : historyAt g tr 155 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim156 (g tr s) : historyAt g tr 156 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim157 (g tr s) : historyAt g tr 157 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim158 (g tr s) : historyAt g tr 158 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim159 (g tr s) : historyAt g tr 159 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim160 (g tr s) : historyAt g tr 160 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim161 (g tr s) : historyAt g tr 161 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim162 (g tr s) : historyAt g tr 162 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim163 (g tr s) : historyAt g tr 163 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim164 (g tr s) : historyAt g tr 164 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0 ∧ ((s.getX 10#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)) := rfl
theorem claim165 (g tr s) : historyAt g tr 165 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0 ∧ ((s.getX 10#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)) := rfl
theorem claim166 (g tr s) : historyAt g tr 166 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0 ∧ ((s.getX 10#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)) := rfl
theorem claim167 (g tr s) : historyAt g tr 167 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0 ∧ ((s.getX 28#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)) := rfl
theorem claim168 (g tr s) : historyAt g tr 168 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0 ∧ ((s.getX 28#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)) := rfl
theorem claim169 (g tr s) : historyAt g tr 169 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0 ∧ ((s.getX 28#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)) := rfl
theorem claim170 (g tr s) : historyAt g tr 170 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0 ∧ ((s.getX 28#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)) := rfl
theorem claim171 (g tr s) : historyAt g tr 171 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0 ∧ ((s.getX 28#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)) := rfl
theorem claim172 (g tr s) : historyAt g tr 172 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g ∧ readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) ((s.getX 0#5 + 11#64).setWidth 32 = 0#32) (slotMode s.mem g ≠ 2))) := rfl
theorem claim173 (g tr s) : historyAt g tr 173 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g ∧ readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) ((s.getX 9#5).setWidth 32 = 0#32) (slotMode s.mem g ≠ 2))) := rfl
theorem claim174 (g tr s) : historyAt g tr 174 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) ((s.getX 9#5).setWidth 32 = 0#32) (¬ conditionHolds 0#4 s.nzcv = true))) := rfl
theorem claim175 (g tr s) : historyAt g tr 175 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) ((s.getX 9#5).setWidth 32 = 0#32) (True))) := rfl
theorem claim176 (g tr s) : historyAt g tr 176 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) (conditionHolds 0#4 s.nzcv = true) (True))) := rfl
theorem claim177 (g tr s) : historyAt g tr 177 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) (False) (True))) := rfl
theorem claim178 (g tr s) : historyAt g tr 178 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → readResult (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5) (False) (True))) := rfl
theorem claim179 (g tr s) : historyAt g tr 179 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → incoming (slot s.mem g) (story tr g) tr g s.mem (s.getX 0#5).toNat)) := rfl
theorem claim180 (g tr s) : historyAt g tr 180 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → incoming (slot s.mem g) (story tr g) tr g s.mem (s.getX 3#5).toNat)) := rfl
theorem claim181 (g tr s) : historyAt g tr 181 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → incoming (slot s.mem g) (story tr g) tr g s.mem (s.getX 3#5).toNat)) := rfl
theorem claim182 (g tr s) : historyAt g tr 182 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → incoming (slot s.mem g) (story tr g) tr g s.mem (s.getX 3#5).toNat)) := rfl
theorem claim183 (g tr s) : historyAt g tr 183 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → incoming (slot s.mem g) (story tr g) tr g s.mem (s.getX 3#5).toNat)) := rfl
theorem claim184 (g tr s) : historyAt g tr 184 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ ((field s.mem g 8).toNat = verdict (story tr g).1))) := rfl
theorem claim185 (g tr s) : historyAt g tr 185 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ ((field s.mem g 8).toNat = verdict (story tr g).1))) := rfl
theorem claim186 (g tr s) : historyAt g tr 186 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ ((field s.mem g 8).toNat = verdict (story tr g).1))) := rfl
theorem claim187 (g tr s) : historyAt g tr 187 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (((s.getX 13#5).setWidth 32).toNat = verdict (story tr g).1))) := rfl
theorem claim188 (g tr s) : historyAt g tr 188 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (((s.getX 13#5).setWidth 32).toNat = verdict (story tr g).1 ∧ (conditionHolds 0#4 s.nzcv = true → verdict (story tr g).1 = pending)))) := rfl
theorem claim189 (g tr s) : historyAt g tr 189 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (((s.getX 13#5).setWidth 32).toNat = verdict (story tr g).1))) := rfl
theorem claim190 (g tr s) : historyAt g tr 190 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (¬ conditionHolds 1#4 s.nzcv = true → verdict (story tr g).1 = serve))) := rfl
theorem claim191 (g tr s) : historyAt g tr 191 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (verdict (story tr g).1 = serve))) := rfl
theorem claim192 (g tr s) : historyAt g tr 192 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ ((((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (verdict (story tr g).1 = serve)))) := rfl
theorem claim193 (g tr s) : historyAt g tr 193 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ ((((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (verdict (story tr g).1 = serve)))) := rfl
theorem claim194 (g tr s) : historyAt g tr 194 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 449 ∧ ((((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (verdict (story tr g).1 = serve)))) := rfl
theorem claim195 (g tr s) : historyAt g tr 195 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 449 ∧ ((((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (verdict (story tr g).1 = serve)))) := rfl
theorem claim196 (g tr s) : historyAt g tr 196 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 449 ∧ ((((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (verdict (story tr g).1 = serve)))) := rfl
theorem claim197 (g tr s) : historyAt g tr 197 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 449 ∧ ((((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (verdict (story tr g).1 = serve)))) := rfl
theorem claim198 (g tr s) : historyAt g tr 198 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 449 ∧ ((((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → reading (slot s.mem g) (story tr g) 0 ∧ (verdict (story tr g).1 = serve)))) := rfl
theorem claim199 (g tr s) : historyAt g tr 199 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → (s.getX 0#5).toNat = (s.getX 2#5).toNat → activePage (story tr g) = true)) := rfl
theorem claim200 (g tr s) : historyAt g tr 200 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → ¬ conditionHolds 1#4 s.nzcv = true → activePage (story tr g) = true)) := rfl
theorem claim201 (g tr s) : historyAt g tr 201 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → activePage (story tr g) = true)) := rfl
theorem claim202 (g tr s) : historyAt g tr 202 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → activePage (story tr g) = true)) := rfl
theorem claim203 (g tr s) : historyAt g tr 203 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim204 (g tr s) : historyAt g tr 204 s = (isConn tr g = true → ((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim205 (g tr s) : historyAt g tr 205 s = (isConn tr g = true → ((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim206 (g tr s) : historyAt g tr 206 s = (isConn tr g = true → ((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim207 (g tr s) : historyAt g tr 207 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0)) := rfl
theorem claim208 (g tr s) : historyAt g tr 208 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0)) := rfl
theorem claim209 (g tr s) : historyAt g tr 209 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 101 ∧ (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0)) := rfl
theorem claim210 (g tr s) : historyAt g tr 210 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 101 ∧ (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0)) := rfl
theorem claim211 (g tr s) : historyAt g tr 211 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 101 ∧ (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0)) := rfl
theorem claim212 (g tr s) : historyAt g tr 212 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 101 ∧ (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0)) := rfl
theorem claim213 (g tr s) : historyAt g tr 213 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 28#5).toNat ∧ (s.getX 2#5).toNat = 101 ∧ (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0)) := rfl
theorem claim214 (g tr s) : historyAt g tr 214 s = (isConn tr g = true → ((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim215 (g tr s) : historyAt g tr 215 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → (s.getX 9#5).setWidth 32 = 0#32 → valid (slot s.mem g) (story tr g) 0)) := rfl
theorem claim216 (g tr s) : historyAt g tr 216 s = (isConn tr g = true → (((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 28#5).toNat = g → conditionHolds 0#4 s.nzcv = true → valid (slot s.mem g) (story tr g) 0)) := rfl
theorem claim217 (g tr s) : historyAt g tr 217 s = (isConn tr g = true → ((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim218 (g tr s) : historyAt g tr 218 s = (isConn tr g = true → ((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim219 (g tr s) : historyAt g tr 219 s = (isConn tr g = true → ((s.getX 28#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim220 (g tr s) : historyAt g tr 220 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim221 (g tr s) : historyAt g tr 221 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim222 (g tr s) : historyAt g tr 222 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim223 (g tr s) : historyAt g tr 223 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim224 (g tr s) : historyAt g tr 224 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim225 (g tr s) : historyAt g tr 225 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim226 (g tr s) : historyAt g tr 226 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim227 (g tr s) : historyAt g tr 227 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim228 (g tr s) : historyAt g tr 228 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim229 (g tr s) : historyAt g tr 229 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim230 (g tr s) : historyAt g tr 230 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim231 (g tr s) : historyAt g tr 231 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim232 (g tr s) : historyAt g tr 232 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim233 (g tr s) : historyAt g tr 233 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim234 (g tr s) : historyAt g tr 234 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim235 (g tr s) : historyAt g tr 235 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim236 (g tr s) : historyAt g tr 236 s = (isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim237 (g tr s) : historyAt g tr 237 s = (isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim238 (g tr s) : historyAt g tr 238 s = (isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim239 (g tr s) : historyAt g tr 239 s = (isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim240 (g tr s) : historyAt g tr 240 s = (isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim241 (g tr s) : historyAt g tr 241 s = (isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim242 (g tr s) : historyAt g tr 242 s = (isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim243 (g tr s) : historyAt g tr 243 s = (isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim244 (g tr s) : historyAt g tr 244 s = (isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim245 (g tr s) : historyAt g tr 245 s = (isConn tr g = true → ((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim246 (g tr s) : historyAt g tr 246 s = (isConn tr g = true → ((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim247 (g tr s) : historyAt g tr 247 s = (isConn tr g = true → ((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim248 (g tr s) : historyAt g tr 248 s = (isConn tr g = true → ((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim249 (g tr s) : historyAt g tr 249 s = (isConn tr g = true → ((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim250 (g tr s) : historyAt g tr 250 s = (isConn tr g = true → ((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim251 (g tr s) : historyAt g tr 251 s = (isConn tr g = true → ((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim252 (g tr s) : historyAt g tr 252 s = (isConn tr g = true → ((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim253 (g tr s) : historyAt g tr 253 s = (isConn tr g = true → ((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim254 (g tr s) : historyAt g tr 254 s = (isConn tr g = true → (((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 14#5).toNat = g → blank tr g)) := rfl
theorem claim255 (g tr s) : historyAt g tr 255 s = (isConn tr g = true → (((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 14#5).toNat = g → blank tr g)) := rfl
theorem claim256 (g tr s) : historyAt g tr 256 s = (isConn tr g = true → (((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 14#5).toNat = g → blank tr g ∧ slotMode s.mem g = 1)) := rfl
theorem claim257 (g tr s) : historyAt g tr 257 s = (isConn tr g = true → (((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 14#5).toNat = g → blank tr g ∧ slotMode s.mem g = 1 ∧ field s.mem g 4 = 0#32)) := rfl
theorem claim258 (g tr s) : historyAt g tr 258 s = (isConn tr g = true → (((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 14#5).toNat = g → blank tr g ∧ slotMode s.mem g = 1 ∧ field s.mem g 4 = 0#32)) := rfl
theorem claim259 (g tr s) : historyAt g tr 259 s = (isConn tr g = true → (((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 14#5).toNat = g → blank tr g ∧ slotMode s.mem g = 1 ∧ field s.mem g 4 = 0#32)) := rfl
theorem claim260 (g tr s) : historyAt g tr 260 s = (isConn tr g = true → (((s.getX 14#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) ∧ ((s.getX 14#5).toNat = g → blank tr g ∧ slotMode s.mem g = 1 ∧ field s.mem g 4 = 0#32)) := rfl
theorem claim261 (g tr s) : historyAt g tr 261 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim262 (g tr s) : historyAt g tr 262 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim263 (g tr s) : historyAt g tr 263 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim264 (g tr s) : historyAt g tr 264 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim265 (g tr s) : historyAt g tr 265 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim266 (g tr s) : historyAt g tr 266 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim267 (g tr s) : historyAt g tr 267 s = (isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim268 (g tr s) : historyAt g tr 268 s = (isConn tr g = true → ((s.getX 0#5).toNat = g → False) → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim269 (g tr s) : historyAt g tr 269 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim270 (g tr s) : historyAt g tr 270 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim271 (g tr s) : historyAt g tr 271 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim272 (g tr s) : historyAt g tr 272 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim273 (g tr s) : historyAt g tr 273 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim274 (g tr s) : historyAt g tr 274 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim275 (g tr s) : historyAt g tr 275 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim276 (g tr s) : historyAt g tr 276 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim277 (g tr s) : historyAt g tr 277 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim278 (g tr s) : historyAt g tr 278 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim279 (g tr s) : historyAt g tr 279 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim280 (g tr s) : historyAt g tr 280 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 0) := rfl
theorem claim281 (g tr s) : historyAt g tr 281 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 1) := rfl
theorem claim282 (g tr s) : historyAt g tr 282 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 1) := rfl
theorem claim283 (g tr s) : historyAt g tr 283 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 1) := rfl
theorem claim284 (g tr s) : historyAt g tr 284 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 1) := rfl
theorem claim285 (g tr s) : historyAt g tr 285 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 1) := rfl
theorem claim286 (g tr s) : historyAt g tr 286 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 1) := rfl
theorem claim287 (g tr s) : historyAt g tr 287 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 1) := rfl
theorem claim288 (g tr s) : historyAt g tr 288 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 1) := rfl
theorem claim289 (g tr s) : historyAt g tr 289 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 1) := rfl
theorem claim290 (g tr s) : historyAt g tr 290 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) 1) := rfl
theorem claim291 (g tr s) : historyAt g tr 291 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) := rfl
theorem claim292 (g tr s) : historyAt g tr 292 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat) ∧ (conditionHolds 0#4 s.nzcv = true → (s.getX 15#5).toNat = (s.getX 25#5).toNat)) := rfl
theorem claim293 (g tr s) : historyAt g tr 293 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) := rfl
theorem claim294 (g tr s) : historyAt g tr 294 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) := rfl
theorem claim295 (g tr s) : historyAt g tr 295 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat) ∧ (s.getX 16#5).toNat = (s.getX 15#5).toNat) := rfl
theorem claim296 (g tr s) : historyAt g tr 296 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1)) := rfl
theorem claim297 (g tr s) : historyAt g tr 297 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g)) := rfl
theorem claim298 (g tr s) : historyAt g tr 298 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g ∧ ((conditionHolds 0#4 s.nzcv = true) = (slotMode s.mem g = 2)))) := rfl
theorem claim299 (g tr s) : historyAt g tr 299 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ ((s.getX 13#5).setWidth 32).toNat = slotMode s.mem g ∧ slotMode s.mem g ≠ 2)) := rfl
theorem claim300 (g tr s) : historyAt g tr 300 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 1 ∧ ¬ conditionHolds 1#4 s.nzcv = true)) := rfl
theorem claim301 (g tr s) : historyAt g tr 301 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 1)) := rfl
theorem claim302 (g tr s) : historyAt g tr 302 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 1)) := rfl
theorem claim303 (g tr s) : historyAt g tr 303 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 1 ∧ (s.getX 14#5).toNat = (field s.mem g 12).toNat + 0)) := rfl
theorem claim304 (g tr s) : historyAt g tr 304 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 1 ∧ (s.getX 14#5).toNat = (field s.mem g 12).toNat + 1)) := rfl
theorem claim305 (g tr s) : historyAt g tr 305 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → ((s.getX 14#5).setWidth 32).toNat < 5 → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat))) := rfl
theorem claim306 (g tr s) : historyAt g tr 306 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → conditionHolds 3#4 s.nzcv = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat))) := rfl
theorem claim307 (g tr s) : historyAt g tr 307 s = (isConn tr g = true → ((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) := rfl
theorem claim308 (g tr s) : historyAt g tr 308 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 2)) := rfl
theorem claim309 (g tr s) : historyAt g tr 309 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 16#5).toNat ∧ ((((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 2))) := rfl
theorem claim310 (g tr s) : historyAt g tr 310 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 16#5).toNat ∧ ((((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 2))) := rfl
theorem claim311 (g tr s) : historyAt g tr 311 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 16#5).toNat ∧ (s.getX 2#5).toNat = 47 ∧ ((((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 2))) := rfl
theorem claim312 (g tr s) : historyAt g tr 312 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 16#5).toNat ∧ (s.getX 2#5).toNat = 47 ∧ ((((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 2))) := rfl
theorem claim313 (g tr s) : historyAt g tr 313 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 16#5).toNat ∧ (s.getX 2#5).toNat = 47 ∧ ((((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 2))) := rfl
theorem claim314 (g tr s) : historyAt g tr 314 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 16#5).toNat ∧ (s.getX 2#5).toNat = 47 ∧ ((((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 2))) := rfl
theorem claim315 (g tr s) : historyAt g tr 315 s = (isConn tr g = true → (s.getX 0#5).toNat = (s.getX 16#5).toNat ∧ (s.getX 2#5).toNat = 47 ∧ ((((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → g < (s.getX 15#5).toNat ∧ valid (slot s.mem g) (story tr g) 1 ∧ slotMode s.mem g = 2))) := rfl
theorem claim316 (g tr s) : historyAt g tr 316 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → (s.getX 0#5).toNat = (s.getX 2#5).toNat → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat))) := rfl
theorem claim317 (g tr s) : historyAt g tr 317 s = (isConn tr g = true → (((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) ∧ ((s.getX 16#5).toNat = g → conditionHolds 0#4 s.nzcv = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat))) := rfl
theorem claim318 (g tr s) : historyAt g tr 318 s = (isConn tr g = true → ((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) := rfl
theorem claim319 (g tr s) : historyAt g tr 319 s = (isConn tr g = true → ((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) := rfl
theorem claim320 (g tr s) : historyAt g tr 320 s = (isConn tr g = true → ((s.getX 16#5).toNat = g → False) → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) := rfl
theorem claim321 (g tr s) : historyAt g tr 321 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) := rfl
theorem claim322 (g tr s) : historyAt g tr 322 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) := rfl
theorem claim323 (g tr s) : historyAt g tr 323 s = (isConn tr g = true → valid (slot s.mem g) (story tr g) (lagAt g (s.getX 15#5).toNat)) := rfl
theorem line137 : Line historyAt 137 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim137] at before
  simp only [book137] at old
  have ⟨b, top⟩ := old
  simp only [card137] at inv
  have True.intro := inv
  have f : fetch loopEnv s.pc = some 0xaa1303e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x13#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨138,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim138,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line138 : Line historyAt 138 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim138] at before
  simp only [book138] at old
  have ⟨b, top⟩ := old
  simp only [card138] at inv
  have True.intro := inv
  have f : fetch loopEnv s.pc = some 0xaa1b03e1 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1b#5 0x00#6 0x1f#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨139,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim139,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line139 : Line historyAt 139 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim139] at before
  simp only [book139] at old
  have ⟨b, top⟩ := old
  simp only [card139] at inv
  have True.intro := inv
  have f : fetch loopEnv s.pc = some 0xd2800802 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0040#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨140,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim140,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line140 : Line historyAt 140 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim140] at before
  simp only [book140] at old
  have ⟨b, top⟩ := old
  simp only [card140] at inv
  have True.intro := inv
  have f : fetch loopEnv s.pc = some 0x12800003 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movnW 0#2 0#16 3#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movnW] at h
  cases h
  refine ⟨141,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim141,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line141 : Line historyAt 141 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim141] at before
  simp only [book141] at old
  have ⟨b, top⟩ := old
  simp only [card141] at inv
  have True.intro := inv
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨142,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim142,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line142 : Line historyAt 142 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim142] at before
  simp only [book142] at old
  have ⟨b, top⟩ := old
  simp only [card142] at inv
  have True.intro := inv
  have f : fetch loopEnv s.pc = some 0xd2800105 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0008#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨143,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim143,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line143 : Line historyAt 143 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim143] at before
  simp only [book143] at old
  have ⟨b, top⟩ := old
  simp only [card143] at inv
  have True.intro := inv
  have f : fetch loopEnv s.pc = some 0xd28002c8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0016#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨144,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim144,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line144 : Line historyAt 144 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim144] at before
  simp only [book144] at old
  have ⟨b, top, tag⟩ := old
  have tag : (s.getX 8).toNat = 22 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨145,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim145,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  have c := os.2.1
  simp only [request,tag] at c
  have no : ev.acceptedAs g = false := by split at c <;> simp only [Step.acceptedAs,c]
  have ⟨live',same⟩ := sameStory after no (by split at c <;> simp only [received,c])
    (by split at c <;> simp only [sent,c]) (by split at c <;> simp only [ended,c])
    (by split at c <;> simp only [ticked,c])
  simp only [same]; refine before live'
theorem line145 : Line historyAt 145 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim145] at before
  simp only [book145] at old
  have ⟨b, top⟩ := old
  simp only [card145] at inv
  have wait := inv
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨146,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim146,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line146 : Line historyAt 146 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim146] at before
  simp only [book146] at old
  have ⟨b, top⟩ := old
  simp only [card146] at inv
  have wait := inv
  have f : fetch loopEnv s.pc = some 0x54fffeed := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff7#19 0xd#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨137,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim137,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev
  have untaken : ¬ conditionHolds 13#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨147,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim147,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line147 : Line historyAt 147 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim147] at before
  simp only [book147] at old
  have ⟨b, top⟩ := old
  simp only [card147] at inv
  have len := inv
  have f : fetch loopEnv s.pc = some 0xaa0003f6 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x16#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨148,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim148,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line148 : Line historyAt 148 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim148] at before
  simp only [book148] at old
  have ⟨b, top⟩ := old
  simp only [card148] at inv
  have batch := inv
  have f : fetch loopEnv s.pc = some 0xd2800017 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x17#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨149,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line149 : Line historyAt 149 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim149] at before
  simp only [book149] at old
  have ⟨b, top⟩ := old
  simp only [card149] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb1602ff := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x16#5 0x00#6 0x17#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨150,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim150,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line150 : Line historyAt 150 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim150] at before
  simp only [book150] at old
  have ⟨b, top⟩ := old
  simp only [card150] at inv
  have ⟨batch, cursor, cmp⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffe60 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff3#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨137,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim137,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev
  have untaken : ¬ conditionHolds 0#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨151,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim151,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line151 : Line historyAt 151 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim151] at before
  simp only [book151] at old
  have ⟨b, top⟩ := old
  simp only [card151] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd37ef6eb := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ubfm 0x3e#6 0x3d#6 0x17#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have masks : decodeBitMasks true 61#6 62#6 false = some (0xfffffffffffffffc#64, 0xffffffffffffffff#64) := rfl
  simp only [exec_ubfm, masks, BitVec.reduceToNat, lsl2] at h
  cases h
  refine ⟨152,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim152,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line152 : Line historyAt 152 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim152] at before
  simp only [book152] at old
  have ⟨b, top⟩ := old
  simp only [card152] at inv
  have ⟨batch, cursor, idx⟩ := inv
  have f : fetch loopEnv s.pc = some 0x9100096b := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x002#12 0x0b#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨153,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim153,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line153 : Line historyAt 153 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim153] at before
  simp only [book153] at old
  have ⟨b, top⟩ := old
  simp only [card153] at inv
  have ⟨batch, cursor, idx⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb86b7b6a := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x0b#5 true 0x1b#5 0x0a#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨154,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim154,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line154 : Line historyAt 154 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim154] at before
  simp only [book154] at old
  have ⟨b, top⟩ := old
  simp only [card154] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x910006f7 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x17#5 0x17#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨155,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim155,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line155 : Line historyAt 155 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim155] at before
  simp only [book155] at old
  have ⟨b, top⟩ := old
  simp only [card155] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb14015f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x14#5 0x00#6 0x0a#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨156,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim156,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line156 : Line historyAt 156 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim156] at before
  simp only [book156] at old
  have ⟨b, top⟩ := old
  simp only [card156] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000e40 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00072#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨270,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim270,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev
  cases h
  refine ⟨157,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim157,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line157 : Line historyAt 157 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim157] at before
  simp only [book157] at old
  have ⟨b, top⟩ := old
  simp only [card157] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb15014b := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x15#5 0x00#6 0x0a#5 0x0b#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨158,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim158,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line158 : Line historyAt 158 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim158] at before
  simp only [book158] at old
  have ⟨b, top⟩ := old
  simp only [card158] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100217f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x008#12 0x0b#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨159,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim159,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line159 : Line historyAt 159 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim159] at before
  simp only [book159] at old
  have ⟨b, top⟩ := old
  simp only [card159] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000823 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00041#19 0x3#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨224,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim224,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev
  cases h
  refine ⟨160,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim160,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line160 : Line historyAt 160 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim160] at before
  simp only [book160] at old
  have ⟨b, top⟩ := old
  simp only [card160] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb19015f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x19#5 0x00#6 0x0a#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨161,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim161,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line161 : Line historyAt 161 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim161] at before
  simp only [book161] at old
  have ⟨b, top⟩ := old
  simp only [card161] at inv
  have ⟨batch, cursor, cmp⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffe82 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff4#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev
  have untaken : ¬ conditionHolds 2#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨162,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim162,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line162 : Line historyAt 162 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim162] at before
  simp only [book162] at old
  have ⟨b, top⟩ := old
  simp only [card162] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x8b0a134c := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addShift 0x0a#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨163,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim163,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line163 : Line historyAt 163 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim163] at before
  simp only [book163] at old
  have ⟨b, top⟩ := old
  simp only [card163] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb87f698d := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x1f#5 false 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨164,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim164,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev,fun e ↦ modeLoaded (ptr.trans (by simp only [e]))⟩
theorem line164 : Line historyAt 164 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim164] at before
  simp only [book164] at old
  have ⟨b, top, zero⟩ := old
  simp only [card164] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710001bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨165,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim165,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line165 : Line historyAt 165 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim165] at before
  simp only [book165] at old
  have ⟨b, top, test⟩ := old
  simp only [card165] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffe00 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff0#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev.1
  cases h
  refine ⟨166,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim166,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line166 : Line historyAt 166 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim166] at before
  simp only [book166] at old
  have ⟨b, top, member⟩ := old
  simp only [card166] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0a03fc := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x0a#5 0x00#6 0x1f#5 0x1c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨167,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim167,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line167 : Line historyAt 167 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim167] at before
  simp only [book167] at old
  have ⟨b, top, member⟩ := old
  simp only [card167] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨168,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim168,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line168 : Line historyAt 168 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim168] at before
  simp only [book168] at old
  have ⟨b, top, member⟩ := old
  simp only [card168] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91400761 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm true 0x001#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨169,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim169,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line169 : Line historyAt 169 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim169] at before
  simp only [book169] at old
  have ⟨b, top, member⟩ := old
  simp only [card169] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2820002 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x1000#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨170,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim170,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line170 : Line historyAt 170 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim170] at before
  simp only [book170] at old
  have ⟨b, top, member⟩ := old
  simp only [card170] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28007e8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x003f#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨171,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim171,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line171 : Line historyAt 171 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim171] at before
  simp only [book171] at old
  have ⟨b, top, tag, member⟩ := old
  have tag : (s.getX 8).toNat = 63 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨172,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim172,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  simp only [tail171] at tail
  have arg : s.getX 0 = s.getX 28#5 := tail
  have modeEq : slotMode t.mem g = slotMode s.mem g := congrArg Prod.fst frame
  simp only [modeEq]
  have ⟨x,bx,_,_,nr,_,ptr',size,_⟩ :=
    blockAt (start := 167) (n := 4) trail pc (by decide +kernel) (by decide +kernel) readArgs_proof
  have call : request s = .read (s.getX 28#5).toNat 4096 := by
    simp only [request,nr,size,arg]; refine rfl
  have c := os.2.1.trans call
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have live' := (oldLive after no).1
  have prev := before live'
  refine ⟨fun miss ↦ ?_,fun hit ↦ ⟨prev.2 hit,?_⟩⟩
  · refine readOther after c miss prev.1
  · simp only [hit] at call
    refine clientRead os call ?_ live' prev.1
    have base : s.getX 27 = 268435456#64 := arena
    simp only [ptr',bx,base]; refine rfl
theorem line172 : Line historyAt 172 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim172] at before
  simp only [book172] at old
  have ⟨b, top, member⟩ := old
  simp only [card172] at inv
  have ⟨batch, cursor, client, ptr, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91002c09 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x00b#12 0x00#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨173,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim173,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line173 : Line historyAt 173 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim173] at before
  simp only [book173] at old
  have ⟨b, top, member⟩ := old
  simp only [card173] at inv
  have ⟨batch, cursor, client, ptr, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨174,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim174,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ?_⟩
  have ⟨w,again,parse⟩ := prev.2 e
  refine ⟨again,fun no ↦ parse (fun two ↦ no (Eq.mpr (testEQ _ 2#32) (w.trans two)))⟩
theorem line174 : Line historyAt 174 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim174] at before
  simp only [book174] at old
  have ⟨b, top, member⟩ := old
  simp only [card174] at inv
  have ⟨batch, cursor, client, ptr, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000520 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00029#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨215,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim215,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine ⟨prev.1,fun e ↦ (prev.2 e).1⟩
  cases h
  refine ⟨175,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim175,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,fun _ ↦ (prev.2 e).2 ‹_›⟩⟩
theorem line175 : Line historyAt 175 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim175] at before
  simp only [book175] at old
  have ⟨b, top, member⟩ := old
  simp only [card175] at inv
  have ⟨batch, cursor, client, ptr, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100013f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨176,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim176,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ?_⟩
  refine ⟨fun h ↦ (prev.2 e).1 ?_,(prev.2 e).2⟩
  refine BitVec.eq_of_toNat_eq (Eq.mp (testEQ _ 0#32) h)
theorem line176 : Line historyAt 176 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim176] at before
  simp only [book176] at old
  have ⟨b, top, member⟩ := old
  simp only [card176] at inv
  have ⟨batch, cursor, client, ptr, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffca0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffe5#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine (Decidable.em ((s.getX 28#5).toNat = g)).elim (fun e ↦ ?_) prev.1
    refine (prev.2 e).1 ‹_›
  cases h
  refine ⟨177,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim177,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ⟨fun h ↦ False.elim h,(prev.2 e).2⟩⟩
theorem line177 : Line historyAt 177 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim177] at before
  simp only [book177] at old
  have ⟨b, top, member⟩ := old
  simp only [card177] at inv
  have ⟨batch, cursor, client, ptr, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨178,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim178,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line178 : Line historyAt 178 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim178] at before
  simp only [book178] at old
  have ⟨b, top, member⟩ := old
  simp only [card178] at inv
  have ⟨batch, cursor, client, ptr, read⟩ := inv
  have f : fetch loopEnv s.pc = some 0x540004ed := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00027#19 0xd#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨217,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim217,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev.1
  have untaken : ¬ conditionHolds 13#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨179,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim179,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ (prev.2 e).2 True.intro (read untaken).1 (read untaken).2⟩
theorem line179 : Line historyAt 179 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim179] at before
  simp only [book179] at old
  have ⟨b, top, member⟩ := old
  simp only [card179] at inv
  have ⟨batch, cursor, client, ptr, nonempty, len⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0003e3 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨180,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim180,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line180 : Line historyAt 180 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim180] at before
  simp only [book180] at old
  have ⟨b, top, member⟩ := old
  simp only [card180] at inv
  have ⟨batch, cursor, client, ptr, nonempty, len⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91001180 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x004#12 0x0c#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨181,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim181,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line181 : Line historyAt 181 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim181] at before
  simp only [book181] at old
  have ⟨b, top, member⟩ := old
  simp only [card181] at inv
  have ⟨batch, cursor, client, ptr, nonempty, len, st⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91002181 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x008#12 0x0c#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨182,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim182,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line182 : Line historyAt 182 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim182] at before
  simp only [book182] at old
  have ⟨b, top, member⟩ := old
  simp only [card182] at inv
  have ⟨batch, cursor, client, ptr, nonempty, len, st, val⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91400762 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm true 0x001#12 0x1b#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨183,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim183,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line183 : Line historyAt 183 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim183] at before
  simp only [book183] at old
  have ⟨b, top, member⟩ := old
  simp only [card183] at inv
  have ⟨batch, cursor, client, ptr, nonempty, len, st, val, buf⟩ := inv
  have f : fetch loopEnv s.pc = some 0x94000090 := by simp only [pc]; decide +kernel
  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  have ⟨_,ret,_,_,fd,_,_,frame⟩ := parseReturn pc sp lit client len st val buf call
  refine ⟨184,by decide +kernel,ret,?_⟩
  have ⟨ls,ep,tm,n,ws,o,nd,start',run'⟩ := past
  have done := parseTransfer_proof ep n _ ws o tr s start'.1.1 run' pc
  simp only [boundary,bodyRun,pc] at call
  have ⟨k,log,r⟩ := call
  have ⟨_,_,_,_,parser,code,rest⟩ := done.2 k t log r
  have ⟨age',other⟩ := rest g hg
  simp only [claim184,fd]
  refine fun live' ↦ ⟨fun miss ↦ ?_,fun hit ↦ ?_⟩
  · have keep := other (fun e ↦ miss e.symm)
    simp only [slot,age',keep,frame g hg]
    refine (before live').1 miss
  · have ⟨one,young,ageEq,clean',feed',_⟩ := (before live').2 hit
    have eq : (s.xn 28).toNat = g := hit
    simp only [eq] at parser code
    have state := feed' s rfl
    refine ⟨⟨(frame _ hg).trans one,parser.trans state.symm,?_,?_,clean'⟩,code.trans (congrArg verdict state.symm)⟩
    · simp only [slot,age']; refine young
    · simp only [slot,age']; refine ageEq
theorem line184 : Line historyAt 184 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim184] at before
  simp only [book184] at old
  have ⟨b, top, member⟩ := old
  simp only [card184] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x8b1c134c := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addShift 0x1c#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨185,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim185,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line185 : Line historyAt 185 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim185] at before
  simp only [book185] at old
  have ⟨b, top, member⟩ := old
  simp only [card185] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨186,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim186,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line186 : Line historyAt 186 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim186] at before
  simp only [book186] at old
  have ⟨b, top, member⟩ := old
  simp only [card186] at inv
  have ⟨batch, cursor, client, ptr, idx⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb869798d := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x09#5 true 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨187,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim187,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,?_⟩⟩
  refine Eq.trans ?_ (prev.2 e).2
  have addr : (s.getX 12#5 + (s.getX 9#5 <<< 2)).toNat = 268443648 + 16*g + 8 := by
    simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; omega
  simp only [readField addr,BitVec.toNat_setWidth]; omega
theorem line187 : Line historyAt 187 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim187] at before
  simp only [book187] at old
  have ⟨b, top, member⟩ := old
  simp only [card187] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710001bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨188,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim188,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ?_⟩
  have ⟨wait,w⟩ := prev.2 e
  refine ⟨wait,w,fun h ↦ w.symm.trans (Eq.mp (testEQ _ 0#32) h)⟩
theorem line188 : Line historyAt 188 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim188] at before
  simp only [book188] at old
  have ⟨b, top, member⟩ := old
  simp only [card188] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffb20 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffd9#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine (Decidable.em ((s.getX 28#5).toNat = g)).elim (fun e ↦ ?_) prev.1
    refine .inl ⟨(prev.2 e).1,(prev.2 e).2.2 ‹_›⟩
  cases h
  refine ⟨189,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim189,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,(prev.2 e).2.1⟩⟩
theorem line189 : Line historyAt 189 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim189] at before
  simp only [book189] at old
  have ⟨b, top, member⟩ := old
  simp only [card189] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710005bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x001#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨190,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim190,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ?_⟩
  have ⟨wait,w⟩ := prev.2 e
  refine ⟨wait,fun h ↦ w.symm.trans ?_⟩
  refine Decidable.byContradiction (fun no ↦ h (Eq.mpr (testNE _ 1#32) no))
theorem line190 : Line historyAt 190 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim190] at before
  simp only [book190] at old
  have ⟨b, top, member⟩ := old
  simp only [card190] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0x540001c1 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x0000e#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨204,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim204,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev.1
  cases h
  refine ⟨191,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim191,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,(prev.2 e).2 ‹_›⟩⟩
theorem line191 : Line historyAt 191 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim191] at before
  simp only [book191] at old
  have ⟨b, top, member⟩ := old
  simp only [card191] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨192,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim192,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨True.intro,prev⟩
theorem line192 : Line historyAt 192 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim192] at before
  simp only [book192] at old
  have ⟨b, top, member⟩ := old
  simp only [card192] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0x100020e1 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .adr 0x0#2 0x00107#19 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_adr] at h
  cases h
  refine ⟨193,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim193,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line193 : Line historyAt 193 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim193] at before
  simp only [book193] at old
  have ⟨b, top, member⟩ := old
  simp only [card193] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2803822 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x01c1#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨194,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim194,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,rfl,prev.2⟩
theorem line194 : Line historyAt 194 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim194] at before
  simp only [book194] at old
  have ⟨b, top, member⟩ := old
  simp only [card194] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨195,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim195,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line195 : Line historyAt 195 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim195] at before
  simp only [book195] at old
  have ⟨b, top, member⟩ := old
  simp only [card195] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨196,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim196,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line196 : Line historyAt 196 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim196] at before
  simp only [book196] at old
  have ⟨b, top, member⟩ := old
  simp only [card196] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨197,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim197,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line197 : Line historyAt 197 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim197] at before
  simp only [book197] at old
  have ⟨b, top, member⟩ := old
  simp only [card197] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨198,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim198,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line198 : Line historyAt 198 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim198] at before
  simp only [book198] at old
  have ⟨b, top, tag, member⟩ := old
  have tag : (s.getX 8).toNat = 206 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨199,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim199,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  have call : request s = .sendto (s.getX 0#5).toNat (payload s (s.getX 1).toNat (s.getX 2).toNat) := by
    simp only [request,tag] at shape
    simp only [request,tag]
    split at shape <;> first | (simp only [‹_ ∧ _ ∧ _›,and_true,↓reduceIte]; refine rfl) | refine False.elim shape
  have c := os.2.1.trans call
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have live' := (oldLive after no).1
  have ⟨fd,size,prev⟩ := before live'
  simp only [fd] at c call
  refine ⟨fun miss ↦ sendOther after c miss (prev.1 miss),fun hit full ↦ ?_⟩
  simp only [hit] at call
  have len : (payload s (s.getX 1).toNat (s.getX 2).toNat).length = (s.getX 2#5).toNat := by
    simp only [payload,List.length_map,List.length_range]; refine rfl
  have ret := sendFull os call (by omega) (full.trans len.symm)
  have update := updatedSend os live' call ret
  have ⟨ls,ep,tm,n,ws,o,nd,start',run'⟩ := past
  have header := (headerAtSend_proof ep n _ ws o tr s start'.1.1 start'.2.2 run' pc).1
  have eq := (Call.sendto.inj (call.symm.trans header)).2
  simp only [update,eq]
  refine promotePage (prev.2 hit).1 (prev.2 hit).2
theorem line199 : Line historyAt 199 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim199] at before
  simp only [book199] at old
  have ⟨b, top, member⟩ := old
  simp only [card199] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb02001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x02#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨200,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim200,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e h ↦ prev.2 e ?_⟩
  simp only [loopFlags,cond_ne_mk,decide_eq_false_iff_not] at h
  refine congrArg BitVec.toNat (Decidable.byContradiction h)
theorem line200 : Line historyAt 200 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim200] at before
  simp only [book200] at old
  have ⟨b, top, member⟩ := old
  simp only [card200] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000221 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00011#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨217,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim217,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev.1
  cases h
  refine ⟨201,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim201,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ prev.2 e ‹_›⟩
theorem line201 : Line historyAt 201 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim201] at before
  simp only [book201] at old
  have ⟨b, top, member⟩ := old
  simp only [card201] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨202,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim202,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line202 : Line historyAt 202 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim202] at before
  simp only [book202] at old
  have ⟨b, top, member, mode⟩ := old
  simp only [card202] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb83f6989 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x1f#5 false 0x0c#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨203,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim203,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine (Decidable.em ((s.getX 28#5).toNat = g)).elim (fun hit ↦ ?_) (fun miss ↦ ?_)
  · refine .inr ⟨?_,prev.2 hit⟩
    refine (updateMode (w := s.getW 9#5) hg (ptr.trans (by simp only [hit]))).1.trans (congrArg BitVec.toNat mode)
  · simp only [storeMiss (p := s.getX 12#5) hg (by omega) (by omega)]; refine prev.1 miss
theorem line203 : Line historyAt 203 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim203] at before
  simp only [book203] at old
  have ⟨b, top, member⟩ := old
  simp only [card203] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x17ffffca := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x3ffffca#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨149,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line204 : Line historyAt 204 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim204] at before
  simp only [book204] at old
  have ⟨b, top, member⟩ := old
  simp only [card204] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨205,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim205,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line205 : Line historyAt 205 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim205] at before
  simp only [book205] at old
  have ⟨b, top, member⟩ := old
  simp only [card205] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000181 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x0000c#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨217,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim217,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev
  cases h
  refine ⟨206,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim206,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line206 : Line historyAt 206 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim206] at before
  simp only [book206] at old
  have ⟨b, top, member⟩ := old
  simp only [card206] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨207,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim207,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨True.intro,prev⟩
theorem line207 : Line historyAt 207 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim207] at before
  simp only [book207] at old
  have ⟨b, top, member⟩ := old
  simp only [card207] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x10002d21 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .adr 0x0#2 0x00169#19 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_adr] at h
  cases h
  refine ⟨208,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim208,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line208 : Line historyAt 208 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim208] at before
  simp only [book208] at old
  have ⟨b, top, member⟩ := old
  simp only [card208] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800ca2 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0065#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨209,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim209,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,rfl,prev.2⟩
theorem line209 : Line historyAt 209 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim209] at before
  simp only [book209] at old
  have ⟨b, top, member⟩ := old
  simp only [card209] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨210,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim210,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line210 : Line historyAt 210 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim210] at before
  simp only [book210] at old
  have ⟨b, top, member⟩ := old
  simp only [card210] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨211,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim211,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line211 : Line historyAt 211 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim211] at before
  simp only [book211] at old
  have ⟨b, top, member⟩ := old
  simp only [card211] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨212,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim212,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line212 : Line historyAt 212 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim212] at before
  simp only [book212] at old
  have ⟨b, top, member⟩ := old
  simp only [card212] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨213,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim213,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line213 : Line historyAt 213 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim213] at before
  simp only [book213] at old
  have ⟨b, top, tag, member⟩ := old
  have tag : (s.getX 8).toNat = 206 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨214,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim214,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  have call : request s = .sendto (s.getX 0#5).toNat (payload s (s.getX 1).toNat (s.getX 2).toNat) := by
    simp only [request,tag] at shape
    simp only [request,tag]
    split at shape <;> first | (simp only [‹_ ∧ _ ∧ _›,and_true,↓reduceIte]; refine rfl) | refine False.elim shape
  have c := os.2.1.trans call
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have live' := (oldLive after no).1
  have ⟨fd,size,prev⟩ := before live'
  simp only [fd] at c call
  refine fun miss ↦ sendOther after c miss (prev miss)
theorem line214 : Line historyAt 214 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim214] at before
  simp only [book214] at old
  have ⟨b, top, member⟩ := old
  simp only [card214] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x14000003 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x0000003#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨217,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim217,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line215 : Line historyAt 215 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim215] at before
  simp only [book215] at old
  have ⟨b, top, member⟩ := old
  simp only [card215] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100013f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨216,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim216,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ?_⟩
  refine fun h ↦ prev.2 e ?_
  refine BitVec.eq_of_toNat_eq (Eq.mp (testEQ _ 0#32) h)
theorem line216 : Line historyAt 216 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim216] at before
  simp only [book216] at old
  have ⟨b, top, member⟩ := old
  simp only [card216] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fff7a0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffbd#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine (Decidable.em ((s.getX 28#5).toNat = g)).elim (fun e ↦ ?_) prev.1
    refine prev.2 e ‹_›
  cases h
  refine ⟨217,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim217,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev.1
theorem line217 : Line historyAt 217 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim217] at before
  simp only [book217] at old
  have ⟨b, top, member⟩ := old
  simp only [card217] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1c03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1c#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨218,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim218,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line218 : Line historyAt 218 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim218] at before
  simp only [book218] at old
  have ⟨b, top, arg, member⟩ := old
  simp only [card218] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨219,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim219,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line219 : Line historyAt 219 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim219] at before
  simp only [book219] at old
  have ⟨b, top, tag, arg, member⟩ := old
  have tag : (s.getX 8).toNat = 57 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨220,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim220,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  have c := os.2.1
  simp only [request,tag] at c
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have miss := (oldLive after no).2
  simp only [Step.closes,c] at miss
  have ⟨live',same⟩ := sameStory after no (by simp only [received,c]) (by simp only [sent,c])
    (by simp only [ended,c]) (by simp only [ticked,c])
  simp only [same]
  refine before live' (fun eq ↦ ?_)
  have a : s.getX 0 = s.getX 28#5 := arg
  simp only [a] at miss
  refine Bool.false_ne_true (miss.symm.trans (beq_iff_eq.mpr eq))
theorem line220 : Line historyAt 220 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim220] at before
  simp only [book220] at old
  have ⟨b, top⟩ := old
  simp only [card220] at inv
  have ⟨batch, cursor, client⟩ := inv
  have f : fetch loopEnv s.pc = some 0x8b1c134c := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addShift 0x1c#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨221,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim221,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line221 : Line historyAt 221 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim221] at before
  simp only [book221] at old
  have ⟨b, top⟩ := old
  simp only [card221] at inv
  have ⟨batch, cursor, client, ptr⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb83f699f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x1f#5 false 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨222,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim222,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  have ⟨xs,nd,inXs,e,settle⟩ := b
  have bound := settle.2.2.1 _ inXs
  have member' := mem.mp live'
  simp only [e] at member'
  have miss : (s.getX 28#5).toNat ≠ g := fun eq ↦ absentErase _ nd (eq.symm ▸ member')
  simp only [storeMiss (p := s.getX 12#5) hg (by omega) (by omega)]
  refine prev
theorem line222 : Line historyAt 222 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim222] at before
  simp only [book222] at old
  have ⟨b, top⟩ := old
  simp only [card222] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x71000718 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨223,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim223,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line223 : Line historyAt 223 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim223] at before
  simp only [book223] at old
  have ⟨b, top⟩ := old
  simp only [card223] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x17ffffb6 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x3ffffb6#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨149,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line224 : Line historyAt 224 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim224] at before
  simp only [book224] at old
  have ⟨b, top⟩ := old
  simp only [card224] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0a03ef := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x0a#5 0x00#6 0x1f#5 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨225,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim225,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line225 : Line historyAt 225 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim225] at before
  simp only [book225] at old
  have ⟨b, top⟩ := old
  simp only [card225] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800010 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨226,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim226,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line226 : Line historyAt 226 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim226] at before
  simp only [book226] at old
  have ⟨b, top⟩ := old
  simp only [card226] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7101021f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x040#12 0x10#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨227,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim227,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line227 : Line historyAt 227 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim227] at before
  simp only [book227] at old
  have ⟨b, top⟩ := old
  simp only [card227] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fff640 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffb2#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev
  cases h
  refine ⟨228,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim228,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line228 : Line historyAt 228 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim228] at before
  simp only [book228] at old
  have ⟨b, top⟩ := old
  simp only [card228] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91000610 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x10#5 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨229,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim229,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line229 : Line historyAt 229 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim229] at before
  simp only [book229] at old
  have ⟨b, top⟩ := old
  simp only [card229] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0f03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x0f#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨230,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim230,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line230 : Line historyAt 230 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim230] at before
  simp only [book230] at old
  have ⟨b, top⟩ := old
  simp only [card230] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800001 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨231,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim231,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line231 : Line historyAt 231 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim231] at before
  simp only [book231] at old
  have ⟨b, top⟩ := old
  simp only [card231] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800002 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨232,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim232,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line232 : Line historyAt 232 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim232] at before
  simp only [book232] at old
  have ⟨b, top⟩ := old
  simp only [card232] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28024c9 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0126#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨233,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim233,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line233 : Line historyAt 233 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim233] at before
  simp only [book233] at old
  have ⟨b, top⟩ := old
  simp only [card233] at inv
  have ⟨batch, cursor, idx⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb8697b63 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x09#5 true 0x1b#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨234,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim234,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line234 : Line historyAt 234 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim234] at before
  simp only [book234] at old
  have ⟨b, top⟩ := old
  simp only [card234] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2801e48 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x00f2#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨235,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim235,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line235 : Line historyAt 235 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim235] at before
  simp only [book235] at old
  have ⟨b, top, tag⟩ := old
  have tag : (s.getX 8).toNat = 242 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨236,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim236,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  refine fun miss ↦ ?_
  have call : request s = .accept4 (s.getX 0).toNat := by
    simp only [request,tag] at shape
    simp only [request,tag]
    split at shape <;> first | simp only [‹_ ∧ _ ∧ _›,and_true,↓reduceIte] | refine False.elim shape
  have c := os.2.1.trans call
  have k := os.2.2.1
  have x : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  have no : ev.acceptedAs g = false := by
    cases r : ev.ret <;> simp only [Step.acceptedAs,c,r]
    simp only [kernelReply,call,r] at k
    simp only [x,r,(smallResult _ k.2.1).2] at miss
    refine neqBool miss
  have ⟨live',same⟩ := sameStory after no (by simp only [received,c]) (by simp only [sent,c])
    (by simp only [ended,c]) (by simp only [ticked,c])
  simp only [same]; refine before live'
theorem line236 : Line historyAt 236 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim236] at before
  simp only [book236] at old
  have ⟨b, top⟩ := old
  simp only [card236] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x000#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨237,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim237,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line237 : Line historyAt 237 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim237] at before
  simp only [book237] at old
  have ⟨b, top, sign⟩ := old
  simp only [card237] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fff50b := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffa8#19 0xb#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev (fun e ↦ ?_)
    have lt := Eq.mp sign ‹_›
    simp only [BitVec.toInt,BitVec.toNat_setWidth,e] at lt; omega
  cases h
  refine ⟨238,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim238,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line238 : Line historyAt 238 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim238] at before
  simp only [book238] at old
  have ⟨b, top⟩ := old
  simp only [card238] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd294ff11 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0xa7f8#16 0x11#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨239,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim239,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line239 : Line historyAt 239 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim239] at before
  simp only [book239] at old
  have ⟨b, top, cap⟩ := old
  simp only [card239] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb11031f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x11#5 0x00#6 0x18#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨240,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim240,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line240 : Line historyAt 240 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim240] at before
  simp only [book240] at old
  have ⟨b, top, test⟩ := old
  simp only [card240] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000362 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x0001b#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨267,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim267,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev
  cases h
  refine ⟨241,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim241,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line241 : Line historyAt 241 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim241] at before
  simp only [book241] at old
  have ⟨b, top, room⟩ := old
  simp only [card241] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91010229 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x040#12 0x11#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨242,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim242,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line242 : Line historyAt 242 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim242] at before
  simp only [book242] at old
  have ⟨b, top, room⟩ := old
  simp only [card242] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb09001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x09#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨243,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim243,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line243 : Line historyAt 243 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim243] at before
  simp only [book243] at old
  have ⟨b, top, room⟩ := old
  simp only [card243] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000302 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x00018#19 0x2#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨267,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim267,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev
  cases h
  refine ⟨244,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim244,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line244 : Line historyAt 244 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim244] at before
  simp only [book244] at old
  have ⟨b, top, room⟩ := old
  simp only [card244] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0003ee := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x00#5 0x00#6 0x1f#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨245,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim245,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line245 : Line historyAt 245 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim245] at before
  simp only [book245] at old
  have ⟨b, top, room⟩ := old
  simp only [card245] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28026c9 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0136#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨246,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim246,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line246 : Line historyAt 246 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim246] at before
  simp only [book246] at old
  have ⟨b, top, room⟩ := old
  simp only [card246] at inv
  have ⟨batch, cursor, idx⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb8297b6e := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x09#5 true 0x1b#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨247,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim247,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  have bd : (s.getX 27#5 + (s.getX 9#5 <<< 2)).toNat + 4 ≤ 268443648 := by
    simp only [arena,BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow,BitVec.reduceToNat]; omega
  simp only [storeMiss (p := s.getX 27#5 + (s.getX 9#5 <<< 2)) hg (by omega) (by omega)]; refine prev
theorem line247 : Line historyAt 247 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim247] at before
  simp only [book247] at old
  have ⟨b, top, room⟩ := old
  simp only [card247] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1303e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x13#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨248,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim248,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line248 : Line historyAt 248 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim248] at before
  simp only [book248] at old
  have ⟨b, top, room⟩ := old
  simp only [card248] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800021 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0001#16 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨249,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim249,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line249 : Line historyAt 249 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim249] at before
  simp only [book249] at old
  have ⟨b, top, room⟩ := old
  simp only [card249] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0e03e2 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x0e#5 0x00#6 0x1f#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨250,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim250,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line250 : Line historyAt 250 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim250] at before
  simp only [book250] at old
  have ⟨b, top, room⟩ := old
  simp only [card250] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91134363 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x4d0#12 0x1b#5 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨251,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim251,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line251 : Line historyAt 251 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim251] at before
  simp only [book251] at old
  have ⟨b, top, room⟩ := old
  simp only [card251] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28002a8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0015#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨252,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim252,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line252 : Line historyAt 252 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim252] at before
  simp only [book252] at old
  have ⟨b, top, tag, room⟩ := old
  have tag : (s.getX 8).toNat = 21 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨253,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim253,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  have c := os.2.1
  simp only [request,tag] at c
  have no : ev.acceptedAs g = false := by split at c <;> simp only [Step.acceptedAs,c]
  have ⟨live',same⟩ := sameStory after no (by split at c <;> simp only [received,c])
    (by split at c <;> simp only [sent,c]) (by split at c <;> simp only [ended,c])
    (by split at c <;> simp only [ticked,c])
  simp only [same]; refine before live'
theorem line253 : Line historyAt 253 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim253] at before
  simp only [book253] at old
  have ⟨b, top, room⟩ := old
  simp only [card253] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x8b0e134c := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addShift 0x0e#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addShift] at h
  cases h
  refine ⟨254,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim254,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  simp only [tail253] at tail
  refine ⟨prev,fun e ↦ e ▸ tail⟩
theorem line254 : Line historyAt 254 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim254] at before
  simp only [book254] at old
  have ⟨b, top, room, ptr⟩ := old
  simp only [card254] at inv
  have ⟨batch, cursor, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800029 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0001#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨255,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim255,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line255 : Line historyAt 255 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim255] at before
  simp only [book255] at old
  have ⟨b, top, mode, room, ptr⟩ := old
  simp only [card255] at inv
  have ⟨batch, cursor, idx, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb83f6989 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x1f#5 false 0x0c#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨256,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim256,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  have ⟨_,_,young,_⟩ := b
  refine ⟨fun miss ↦ ?_,fun hit ↦ ?_⟩
  · have diff : (s.getX 14#5).toNat ≠ g := miss
    simp only [storeMiss (p := s.getX 12#5) hg (by omega) (by omega)]
    refine prev.1 miss
  · refine ⟨prev.2 hit,?_⟩
    refine (updateMode (w := s.getW 9#5) hg (ptr.trans (by simp only [hit]))).1.trans (congrArg BitVec.toNat mode)
theorem line256 : Line historyAt 256 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim256] at before
  simp only [book256] at old
  have ⟨b, top, young, ptr⟩ := old
  simp only [card256] at inv
  have ⟨batch, cursor, idx, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨257,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim257,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  have addr : (s.getX 12#5 + (s.getX 9#5 <<< 2)).toNat = 268443648 + 16*(s.getX 14#5).toNat + 4 := by
    simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; omega
  refine ⟨fun miss ↦ ?_,fun hit ↦ ?_⟩
  · have diff : (s.getX 14#5).toNat ≠ g := miss
    simp only [storeMiss (p := s.getX 12#5 + (s.getX 9#5 <<< 2)) hg (by omega) (by omega)]
    refine prev.1 miss
  · refine init4 hg (addr.trans (by simp only [hit])) (prev.2 hit)
theorem line257 : Line historyAt 257 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim257] at before
  simp only [book257] at old
  have ⟨b, top, young, ptr⟩ := old
  simp only [card257] at inv
  have ⟨batch, cursor, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800049 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0002#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨258,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim258,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line258 : Line historyAt 258 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim258] at before
  simp only [book258] at old
  have ⟨b, top, young, ptr⟩ := old
  simp only [card258] at inv
  have ⟨batch, cursor, idx, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨259,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim259,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  have addr : (s.getX 12#5 + (s.getX 9#5 <<< 2)).toNat = 268443648 + 16*(s.getX 14#5).toNat + 8 := by
    simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; omega
  refine ⟨fun miss ↦ ?_,fun hit ↦ ?_⟩
  · have diff : (s.getX 14#5).toNat ≠ g := miss
    simp only [storeMiss (p := s.getX 12#5 + (s.getX 9#5 <<< 2)) hg (by omega) (by omega)]
    refine prev.1 miss
  · refine init8 hg (addr.trans (by simp only [hit])) (prev.2 hit)
theorem line259 : Line historyAt 259 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim259] at before
  simp only [book259] at old
  have ⟨b, top, young, ptr⟩ := old
  simp only [card259] at inv
  have ⟨batch, cursor, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800069 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0003#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨260,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim260,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line260 : Line historyAt 260 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim260] at before
  simp only [book260] at old
  have ⟨b, top, young, ptr⟩ := old
  simp only [card260] at inv
  have ⟨batch, cursor, idx, alloc⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829799f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x09#5 true 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨261,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim261,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  have addr : (s.getX 12#5 + (s.getX 9#5 <<< 2)).toNat = 268443648 + 16*(s.getX 14#5).toNat + 12 := by
    simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; omega
  refine (Decidable.em ((s.getX 14#5).toNat = g)).elim (fun hit ↦ ?_) (fun miss ↦ ?_)
  · refine init12 hg (addr.trans (by simp only [hit])) (prev.2 hit)
  · have diff : (s.getX 14#5).toNat ≠ g := miss
    simp only [storeMiss (p := s.getX 12#5 + (s.getX 9#5 <<< 2)) hg (by omega) (by omega)]
    refine prev.1 miss
theorem line261 : Line historyAt 261 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim261] at before
  simp only [book261] at old
  have ⟨b, top, young⟩ := old
  simp only [card261] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91000718 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨262,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim262,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line262 : Line historyAt 262 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim262] at before
  simp only [book262] at old
  have ⟨b, top, young⟩ := old
  simp only [card262] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x910005c9 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x0e#5 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨263,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim263,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line263 : Line historyAt 263 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim263] at before
  simp only [book263] at old
  have ⟨b, top, incfd⟩ := old
  simp only [card263] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb19013f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x19#5 0x00#6 0x09#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨264,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim264,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line264 : Line historyAt 264 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim264] at before
  simp only [book264] at old
  have ⟨b, top, incfd, ls⟩ := old
  simp only [card264] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffb49 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffda#19 0x9#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨226,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim226,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev
  cases h
  refine ⟨265,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim265,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line265 : Line historyAt 265 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim265] at before
  simp only [book265] at old
  have ⟨b, top, incfd, more⟩ := old
  simp only [card265] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0903f9 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x09#5 0x00#6 0x1f#5 0x19#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨266,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim266,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line266 : Line historyAt 266 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim266] at before
  simp only [book266] at old
  have ⟨b, top⟩ := old
  simp only [card266] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x17ffffd8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x3ffffd8#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨226,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim226,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line267 : Line historyAt 267 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim267] at before
  simp only [book267] at old
  have ⟨b, top⟩ := old
  simp only [card267] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨268,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim268,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line268 : Line historyAt 268 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim268] at before
  simp only [book268] at old
  have ⟨b, top, tag⟩ := old
  have tag : (s.getX 8).toNat = 57 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨269,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim269,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  have c := os.2.1
  simp only [request,tag] at c
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have miss := (oldLive after no).2
  simp only [Step.closes,c] at miss
  have ⟨live',same⟩ := sameStory after no (by simp only [received,c]) (by simp only [sent,c])
    (by simp only [ended,c]) (by simp only [ticked,c])
  simp only [same]
  refine before live' (fun eq ↦ ?_)
  refine Bool.false_ne_true (miss.symm.trans (beq_iff_eq.mpr eq))
theorem line269 : Line historyAt 269 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim269] at before
  simp only [book269] at old
  have ⟨b, top⟩ := old
  simp only [card269] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x17ffffd5 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x3ffffd5#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨226,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim226,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line270 : Line historyAt 270 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim270] at before
  simp only [book270] at old
  have ⟨b, top⟩ := old
  simp only [card270] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1403e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x14#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨271,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim271,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line271 : Line historyAt 271 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim271] at before
  simp only [book271] at old
  have ⟨b, top⟩ := old
  simp only [card271] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91100361 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x400#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨272,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim272,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line272 : Line historyAt 272 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim272] at before
  simp only [book272] at old
  have ⟨b, top⟩ := old
  simp only [card272] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800102 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0008#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨273,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim273,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line273 : Line historyAt 273 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim273] at before
  simp only [book273] at old
  have ⟨b, top⟩ := old
  simp only [card273] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28007e8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x003f#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨274,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim274,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line274 : Line historyAt 274 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim274] at before
  simp only [book274] at old
  have ⟨b, top, tag⟩ := old
  have tag : (s.getX 8).toNat = 63 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨275,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim275,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  have ⟨ls,ep,tm,n,ws,o,nd,start',run'⟩ := past
  have ⟨call,disjoint⟩ := (setupSurvives_proof ls ep tm n ws o tr s nd start'.1 run').2.2 start'.2.1 pc
  have c := os.2.1.trans call
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have live' := (oldLive after no).1
  have k := (prefixSafety_proof ep n _ ws o tr s start'.1.1.1 run').1
  have diff := disjoint g ((generations_proof ls ep tm tr g nd k).2.1.mpr live')
  refine readOther after c (fun e ↦ diff e.symm) (before live')
theorem line275 : Line historyAt 275 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim275] at before
  simp only [book275] at old
  have ⟨b, top⟩ := old
  simp only [card275] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x7100201f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x008#12 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have ⟨_, _, eq, ac⟩ := cmpOnly h
  cases ac
  cases eq
  refine ⟨276,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim276,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line276 : Line historyAt 276 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim276] at before
  simp only [book276] at old
  have ⟨b, top⟩ := old
  simp only [card276] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fff021 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ff81#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine prev
  cases h
  refine ⟨277,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim277,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line277 : Line historyAt 277 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim277] at before
  simp only [book277] at old
  have ⟨b, top⟩ := old
  simp only [card277] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800000 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨278,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim278,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line278 : Line historyAt 278 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim278] at before
  simp only [book278] at old
  have ⟨b, top⟩ := old
  simp only [card278] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91104361 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x410#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨279,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim279,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line279 : Line historyAt 279 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim279] at before
  simp only [book279] at old
  have ⟨b, top⟩ := old
  simp only [card279] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800e28 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0071#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨280,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim280,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line280 : Line historyAt 280 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim280] at before
  simp only [book280] at old
  have ⟨b, top, tag⟩ := old
  have tag : (s.getX 8).toNat = 113 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨281,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim281,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  have ⟨_,_,_,_,nr,clock,_⟩ :=
    blockAt (start := 277) (n := 3) trail pc (by decide +kernel) (by decide +kernel) clockArgs_proof
  have call : request s = .clockGettime := by simp only [request,nr,clock]; refine rfl
  have k := os.2.2.1
  have c := os.2.1.trans call
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have live' := (oldLive after no).1
  simp only [snocStory live' ev no]
  cases ev with
  | mk x r =>
    cases c
    cases r <;> simp only [kernelReply,call] at k <;> first | refine tickValid (before live') g _ | cases k.2
theorem line281 : Line historyAt 281 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim281] at before
  simp only [book281] at old
  have ⟨b, top⟩ := old
  simp only [card281] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1a03e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x1a#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨282,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim282,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line282 : Line historyAt 282 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim282] at before
  simp only [book282] at old
  have ⟨b, top⟩ := old
  simp only [card282] at inv
  have ⟨batch, cursor, tbl⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91100361 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x400#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨283,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim283,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line283 : Line historyAt 283 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim283] at before
  simp only [book283] at old
  have ⟨b, top⟩ := old
  simp only [card283] at inv
  have ⟨batch, cursor, tbl, out⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1903e2 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x19#5 0x00#6 0x1f#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨284,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim284,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line284 : Line historyAt 284 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim284] at before
  simp only [book284] at old
  have ⟨b, top⟩ := old
  simp only [card284] at inv
  have ⟨batch, cursor, tbl, out, count⟩ := inv
  have f : fetch loopEnv s.pc = some 0x9400009d := by simp only [pc]; decide +kernel
  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  have done := countProgress_proof s sp tbl out count
  simp only [boundary,bodyRun,pc] at call
  have ⟨k,log,r⟩ := call
  have ⟨_,ret,_,_,fp,_⟩ := done.2 k t log r
  refine ⟨285,by decide +kernel,ret,?_⟩
  have same : slot t.mem g = slot s.mem g := by
    refine slotExt hg fun a lo hi ↦ fp.2.2 a (fun h ↦ ?_)
    simp only [tick.slots.within] at h
    omega
  simp only [claim285,same]; refine before
theorem line285 : Line historyAt 285 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim285] at before
  simp only [book285] at old
  have ⟨b, top⟩ := old
  simp only [card285] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91110360 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x440#12 0x1b#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨286,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim286,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line286 : Line historyAt 286 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim286] at before
  simp only [book286] at old
  have ⟨b, top⟩ := old
  simp only [card286] at inv
  have ⟨batch, cursor, dest⟩ := inv
  have f : fetch loopEnv s.pc = some 0xf9420b61 := by simp only [pc]; decide +kernel
  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  simp only [boundary] at call
  cases call
  refine ⟨287,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim287,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line287 : Line historyAt 287 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim287] at before
  simp only [book287] at old
  have ⟨b, top⟩ := old
  simp only [card287] at inv
  have ⟨batch, cursor, dest⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2802009 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0100#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨288,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim288,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line288 : Line historyAt 288 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim288] at before
  simp only [book288] at old
  have ⟨b, top⟩ := old
  simp only [card288] at inv
  have ⟨batch, cursor, idx, dest⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb8697b62 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x09#5 true 0x1b#5 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨289,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim289,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line289 : Line historyAt 289 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim289] at before
  simp only [book289] at old
  have ⟨b, top⟩ := old
  simp only [card289] at inv
  have ⟨batch, cursor, dest⟩ := inv
  have f : fetch loopEnv s.pc = some 0x9400006f := by simp only [pc]; decide +kernel
  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)
  have done := renderProgress_proof s sp lit.2.1 dest
  simp only [boundary,bodyRun,pc] at call
  have ⟨k,log,r⟩ := call
  have ⟨_,ret,_,_,fp,_⟩ := done.2 k t log r
  refine ⟨290,by decide +kernel,ret,?_⟩
  have same : slot t.mem g = slot s.mem g := by
    refine slotExt hg fun a lo hi ↦ fp.2.2 a (fun h ↦ ?_)
    simp only [tick.render.within] at h
    omega
  simp only [claim290,same]; refine before
theorem line290 : Line historyAt 290 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim290] at before
  simp only [book290] at old
  have ⟨b, top⟩ := old
  simp only [card290] at inv
  have ⟨batch, cursor⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd280000f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨291,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim291,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  simp only [lagAt,BitVec.reduceToNat,Nat.not_lt_zero,↓reduceIte]; refine prev
theorem line291 : Line historyAt 291 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim291] at before
  simp only [book291] at old
  have ⟨b, top⟩ := old
  simp only [card291] at inv
  have ⟨batch, cursor, scan⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb1901ff := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x19#5 0x00#6 0x0f#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨292,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim292,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev,fun h ↦ ?_⟩
  simp only [loopFlags,cond_eq_mk,decide_eq_true_eq] at h
  refine congrArg BitVec.toNat h
theorem line292 : Line historyAt 292 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim292] at before
  simp only [book292] at old
  have ⟨b, top⟩ := old
  simp only [card292] at inv
  have ⟨batch, cursor, scan, cmp⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54ffee20 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ff71#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨149,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim149,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    have e := prev.2 ‹_›
    have lt := top g (mem.mp live')
    have ok := prev.1
    simp only [lagAt,e,lt,↓reduceIte] at ok; refine ok
  have untaken : ¬ conditionHolds 0#4 s.nzcv = true := ‹_›
  cases h
  refine ⟨293,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim293,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev.1
theorem line293 : Line historyAt 293 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim293] at before
  simp only [book293] at old
  have ⟨b, top⟩ := old
  simp only [card293] at inv
  have ⟨batch, cursor, scan⟩ := inv
  have f : fetch loopEnv s.pc = some 0x8b0f134c := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addShift 0x0f#5 0x04#6 0x1a#5 0x0c#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  have bound := water.1
  simp only [exec_addShift] at h
  cases h
  refine ⟨294,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim294,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line294 : Line historyAt 294 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim294] at before
  simp only [book294] at old
  have ⟨b, top, ptr, small⟩ := old
  simp only [card294] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa0f03f0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x0f#5 0x00#6 0x1f#5 0x10#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨295,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim295,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev,True.intro⟩
theorem line295 : Line historyAt 295 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim295] at before
  simp only [book295] at old
  have ⟨b, top, ptr, small⟩ := old
  simp only [card295] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x910005ef := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x0f#5 0x0f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨296,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim296,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  have n := prev.2
  have bd := water.1
  have inc : (s.getX 15#5 + 1#64).toNat = (s.getX 15#5).toNat + 1 := by
    simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega
  simp only [inc]
  refine ⟨fun miss ↦ ?_,fun hit ↦ ⟨by omega,?_⟩⟩
  · have diff : g ≠ (s.getX 15#5).toNat := fun e ↦ miss (n.trans e.symm)
    simp only [stepLag diff]; refine prev.1
  · have ok := prev.1
    simp only [lagAt,show ¬ g < (s.getX 15#5).toNat from by omega,↓reduceIte] at ok
    refine ok
theorem line296 : Line historyAt 296 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim296] at before
  simp only [book296] at old
  have ⟨b, top, ptr, small⟩ := old
  simp only [card296] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb87f698d := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x1f#5 false 0x0c#5 0x0d#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨297,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim297,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,(prev.2 e).2,modeLoaded (ptr.trans (by simp only [e]))⟩⟩
theorem line297 : Line historyAt 297 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim297] at before
  simp only [book297] at old
  have ⟨b, top, zero, ptr⟩ := old
  simp only [card297] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710009bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x002#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨298,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim298,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ?_⟩
  have ⟨lt,v,w⟩ := prev.2 e
  refine ⟨lt,v,w,(testEQ _ 2#32).trans ?_⟩
  simp only [w,BitVec.reduceToNat]
theorem line298 : Line historyAt 298 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim298] at before
  simp only [book298] at old
  have ⟨b, top, zero, test, ptr⟩ := old
  simp only [card298] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54000140 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x0000a#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨308,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim308,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine ⟨prev.1,fun e ↦ ?_⟩
    have ⟨lt,v,w,test⟩ := prev.2 e
    refine ⟨lt,v,Eq.mp test ‹_›⟩
  cases h
  refine ⟨299,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim299,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ?_⟩
  have ⟨lt,v,w,test⟩ := prev.2 e
  refine ⟨lt,v,w,fun two ↦ ‹¬ conditionHolds 0#4 s.nzcv = true› (Eq.mpr test two)⟩
theorem line299 : Line historyAt 299 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim299] at before
  simp only [book299] at old
  have ⟨b, top, zero, ptr⟩ := old
  simp only [card299] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710005bf := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x001#12 0x0d#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨300,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim300,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ?_⟩
  have ⟨lt,v,w,no⟩ := prev.2 e
  have modes := (b.2.2.2 _ hg).1 (mem.mp live')
  have one := modes.elim (fun h ↦ h) (fun two ↦ False.elim (no two))
  refine ⟨lt,v,one,fun h ↦ ?_⟩
  refine (Eq.mp (testNE _ 1#32) h) (w.trans one)
theorem line300 : Line historyAt 300 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim300] at before
  simp only [book300] at old
  have ⟨b, top, test, ptr⟩ := old
  simp only [card300] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffee1 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff7#19 0x1#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨291,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim291,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine (Decidable.em ((s.getX 16#5).toNat = g)).elim (fun e ↦ ?_) prev.1
    refine False.elim ((prev.2 e).2.2.2 ‹_›)
  cases h
  refine ⟨301,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim301,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ?_⟩
  have ⟨lt,v,one,_⟩ := prev.2 e
  refine ⟨lt,v,one⟩
theorem line301 : Line historyAt 301 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim301] at before
  simp only [book301] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card301] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800069 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0003#16 0x09#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨302,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim302,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line302 : Line historyAt 302 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim302] at before
  simp only [book302] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card302] at inv
  have ⟨batch, cursor, idx, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb869798e := by simp only [pc]; decide +kernel
  refine hopCPU (i := .ldrW 0x09#5 true 0x0c#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_ldrW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨303,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim303,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,(prev.2 e).2.1,(prev.2 e).2.2,?_⟩⟩
  have addr : (s.getX 12#5 + (s.getX 9#5 <<< 2)).toNat = 268443648 + 16*g + 12 := by
    simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; omega
  simp only [readField addr,BitVec.toNat_setWidth]; omega
theorem line303 : Line historyAt 303 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim303] at before
  simp only [book303] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card303] at inv
  have ⟨batch, cursor, idx, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x910005ce := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x001#12 0x0e#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨304,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim304,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e ↦ ?_⟩
  have ⟨lt,v,m,num⟩ := prev.2 e
  refine ⟨lt,v,m,?_⟩
  simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega
theorem line304 : Line historyAt 304 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim304] at before
  simp only [book304] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card304] at inv
  have ⟨batch, cursor, idx, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb829798e := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x09#5 true 0x0c#5 0x0e#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨305,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim305,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  have bound := b.2.2.1 _ member
  have addr : (s.getX 12#5 + (s.getX 9#5 <<< 2)).toNat = 268443648 + 16*(s.getX 16#5).toNat + 12 := by
    simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; omega
  refine ⟨fun miss ↦ ?_,fun hit young ↦ ?_⟩
  · have diff : (s.getX 16#5).toNat ≠ g := miss
    simp only [storeMiss (p := s.getX 12#5 + (s.getX 9#5 <<< 2)) hg (by omega) (by omega)]
    refine prev.1 miss
  · have ⟨lt,v,m,num⟩ := prev.2 hit
    simp only [lagAt,lt,↓reduceIte]
    refine ageWrite hg (addr.trans (by simp only [hit])) v m ?_ young
    have bound' : (field s.mem g 12).toNat < 5 := (validWaiting v m).2.2.1
    simp only [getW_eq,BitVec.toNat_setWidth]; omega
theorem line305 : Line historyAt 305 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim305] at before
  simp only [book305] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card305] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x710015df := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x005#12 0x0e#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨306,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim306,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e h ↦ prev.2 e (Eq.mp (testAge _) h)⟩
theorem line306 : Line historyAt 306 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim306] at before
  simp only [book306] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card306] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffe23 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7fff1#19 0x3#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨291,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim291,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine (Decidable.em ((s.getX 16#5).toNat = g)).elim (fun e ↦ ?_) prev.1
    refine prev.2 e ‹_›
  cases h
  refine ⟨307,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim307,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev.1
theorem line307 : Line historyAt 307 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim307] at before
  simp only [book307] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card307] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x1400000b := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x000000b#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨318,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim318,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line308 : Line historyAt 308 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim308] at before
  simp only [book308] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card308] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1003e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x10#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨309,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim309,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨True.intro,prev⟩
theorem line309 : Line historyAt 309 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim309] at before
  simp only [book309] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card309] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x91110361 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .addImm false 0x440#12 0x1b#5 0x01#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_addImm, getXSP_eq, setXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨310,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim310,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line310 : Line historyAt 310 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim310] at before
  simp only [book310] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card310] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28005e2 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x002f#16 0x02#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨311,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim311,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,rfl,prev.2⟩
theorem line311 : Line historyAt 311 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim311] at before
  simp only [book311] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card311] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2880803 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x4040#16 0x03#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨312,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim312,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line312 : Line historyAt 312 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim312] at before
  simp only [book312] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card312] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800004 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x04#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨313,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim313,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line313 : Line historyAt 313 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim313] at before
  simp only [book313] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card313] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800005 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0000#16 0x05#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨314,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim314,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line314 : Line historyAt 314 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim314] at before
  simp only [book314] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card314] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd28019c8 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x00ce#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨315,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim315,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line315 : Line historyAt 315 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim315] at before
  simp only [book315] at old
  have ⟨b, top, tag, member, ptr⟩ := old
  have tag : (s.getX 8).toNat = 206 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨316,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim316,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  have call : request s = .sendto (s.getX 0#5).toNat (payload s (s.getX 1).toNat (s.getX 2).toNat) := by
    simp only [request,tag] at shape
    simp only [request,tag]
    split at shape <;> first | (simp only [‹_ ∧ _ ∧ _›,and_true,↓reduceIte]; refine rfl) | refine False.elim shape
  have c := os.2.1.trans call
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have live' := (oldLive after no).1
  have ⟨fd,size,prev⟩ := before live'
  simp only [fd] at c call
  refine ⟨fun miss ↦ sendOther after c miss (prev.1 miss),fun hit full ↦ ?_⟩
  simp only [hit] at call
  have len : (payload s (s.getX 1).toNat (s.getX 2).toNat).length = (s.getX 2#5).toNat := by
    simp only [payload,List.length_map,List.length_range]; refine rfl
  have ret := sendFull os call (by omega) (full.trans len.symm)
  have update := updatedSend os live' call ret
  have ⟨lt,v,two⟩ := prev.2 hit
  simp only [update,lagAt,lt,↓reduceIte]
  refine wholeChunk v two _
theorem line316 : Line historyAt 316 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim316] at before
  simp only [book316] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card316] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xeb02001f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsShift 0x02#5 0x00#6 0x00#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsShift] at h
  cases h
  refine ⟨317,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim317,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine ⟨prev.1,fun e h ↦ prev.2 e ?_⟩
  simp only [loopFlags,cond_eq_mk,decide_eq_true_eq] at h
  refine congrArg BitVec.toNat h
theorem line317 : Line historyAt 317 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim317] at before
  simp only [book317] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card317] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0x54fffcc0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .bCond 0x7ffe6#19 0x0#4) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_bCond] at h
  split at h
  · cases h
    refine ⟨291,by decide +kernel,?_,?_⟩
    · simp only [pc_set,setW_eq,pc]; refine rfl
    simp only [claim291,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
    refine fun live' ↦ ?_
    have prev := before live'
    refine (Decidable.em ((s.getX 16#5).toNat = g)).elim (fun e ↦ ?_) prev.1
    refine prev.2 e ‹_›
  cases h
  refine ⟨318,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim318,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev.1
theorem line318 : Line historyAt 318 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim318] at before
  simp only [book318] at old
  have ⟨b, top, member, ptr⟩ := old
  simp only [card318] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xaa1003e0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .orrShift 0x10#5 0x00#6 0x1f#5 0x00#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_orrShift, BitVec.reduceToNat, BitVec.shiftLeft_zero, getX_31, BitVec.zero_or] at h
  cases h
  refine ⟨319,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim319,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line319 : Line historyAt 319 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim319] at before
  simp only [book319] at old
  have ⟨b, top, arg, member, ptr⟩ := old
  simp only [card319] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xd2800728 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .movz true 0x0#2 0x0039#16 0x08#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_movz, BitVec.reduceToNat, BitVec.shiftLeft_zero, Bool.false_eq_true, ↓reduceIte] at h
  cases h
  refine ⟨320,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim320,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line320 : Line historyAt 320 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim320] at before
  simp only [book320] at old
  have ⟨b, top, tag, arg, member, ptr⟩ := old
  have tag : (s.getX 8).toNat = 57 := tag
  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os
  refine ⟨321,by decide +kernel,?_,?_⟩
  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl
  simp only [claim321,frame,svcRegs os 2#5 (by decide +kernel),svcRegs os 9#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),svcRegs os 14#5 (by decide +kernel),svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 28#5 (by decide +kernel)]
  refine fun after ↦ ?_
  have c := os.2.1
  simp only [request,tag] at c
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have miss := (oldLive after no).2
  simp only [Step.closes,c] at miss
  have ⟨live',same⟩ := sameStory after no (by simp only [received,c]) (by simp only [sent,c])
    (by simp only [ended,c]) (by simp only [ticked,c])
  simp only [same]
  refine before live' (fun eq ↦ ?_)
  have a : s.getX 0 = s.getX 16#5 := arg
  simp only [a] at miss
  refine Bool.false_ne_true (miss.symm.trans (beq_iff_eq.mpr eq))
theorem line321 : Line historyAt 321 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim321] at before
  simp only [book321] at old
  have ⟨b, top, ptr⟩ := old
  simp only [card321] at inv
  have ⟨batch, cursor, scan, tick⟩ := inv
  have f : fetch loopEnv s.pc = some 0xb83f699f := by simp only [pc]; decide +kernel
  refine hopCPU (i := .strW 0x1f#5 false 0x0c#5 0x1f#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_strW, spMisaligned_eq, BitVec.reduceEq, decide_false, Bool.false_and, Bool.false_eq_true, getXSP_eq, ↓reduceIte, getX_31, BitVec.shiftLeft_zero, BitVec.add_zero] at h
  cases h
  refine ⟨322,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim322,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  have ⟨xs,nd,inXs,e,settle⟩ := b
  have bound := settle.2.2.1 _ inXs
  have member' := mem.mp live'
  simp only [e] at member'
  have miss : (s.getX 16#5).toNat ≠ g := fun eq ↦ absentErase _ nd (eq.symm ▸ member')
  simp only [storeMiss (p := s.getX 12#5) hg (by omega) (by omega)]
  refine prev
theorem line322 : Line historyAt 322 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim322] at before
  simp only [book322] at old
  have ⟨b, top⟩ := old
  simp only [card322] at inv
  have ⟨batch, cursor, scan⟩ := inv
  have f : fetch loopEnv s.pc = some 0x71000718 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .subsImmW false 0x001#12 0x18#5 0x18#5) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_subsImmW, getWSP_eq, getXSP_eq, BitVec.reduceEq, Bool.false_eq_true, ↓reduceIte, BitVec.reduceSetWidth, BitVec.reduceNot] at h
  cases h
  refine ⟨323,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim323,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev
theorem line323 : Line historyAt 323 := by
  refine fun s g tr pc hg cp before ↦ ?_
  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp
  have ⟨table,arena,sp,lit,water,trail⟩ := ctx
  simp only [claim323] at before
  simp only [book323] at old
  have ⟨b, top⟩ := old
  simp only [card323] at inv
  have ⟨batch, cursor, scan⟩ := inv
  have f : fetch loopEnv s.pc = some 0x17ffffe0 := by simp only [pc]; decide +kernel
  refine hopCPU (i := .b 0x3ffffe0#26) f rfl (by decide +kernel) ?_
  refine fun t a h ↦ ?_
  simp only [exec_b] at h
  cases h
  refine ⟨291,by decide +kernel,?_,?_⟩
  · simp only [pc_set,setW_eq,pc]; refine rfl
  simp only [claim291,setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]
  refine fun live' ↦ ?_
  have prev := before live'
  refine prev

theorem history137to148 : interval (Line historyAt) 137 148 :=
  unionInterval (unitInterval line137)
    (unionInterval (unitInterval line138)
    (unionInterval (unitInterval line139)
    (unionInterval (unitInterval line140)
    (unionInterval (unitInterval line141)
    (unionInterval (unitInterval line142)
    (unionInterval (unitInterval line143)
    (unionInterval (unitInterval line144)
    (unionInterval (unitInterval line145)
    (unionInterval (unitInterval line146)
    (unitInterval line147))))))))))

theorem history148to160 : interval (Line historyAt) 148 160 :=
  unionInterval (unitInterval line148)
    (unionInterval (unitInterval line149)
    (unionInterval (unitInterval line150)
    (unionInterval (unitInterval line151)
    (unionInterval (unitInterval line152)
    (unionInterval (unitInterval line153)
    (unionInterval (unitInterval line154)
    (unionInterval (unitInterval line155)
    (unionInterval (unitInterval line156)
    (unionInterval (unitInterval line157)
    (unionInterval (unitInterval line158)
    (unitInterval line159)))))))))))

theorem history137to160 : interval (Line historyAt) 137 160 :=
  unionInterval history137to148 history148to160

theorem history160to171 : interval (Line historyAt) 160 171 :=
  unionInterval (unitInterval line160)
    (unionInterval (unitInterval line161)
    (unionInterval (unitInterval line162)
    (unionInterval (unitInterval line163)
    (unionInterval (unitInterval line164)
    (unionInterval (unitInterval line165)
    (unionInterval (unitInterval line166)
    (unionInterval (unitInterval line167)
    (unionInterval (unitInterval line168)
    (unionInterval (unitInterval line169)
    (unitInterval line170))))))))))

theorem history171to183 : interval (Line historyAt) 171 183 :=
  unionInterval (unitInterval line171)
    (unionInterval (unitInterval line172)
    (unionInterval (unitInterval line173)
    (unionInterval (unitInterval line174)
    (unionInterval (unitInterval line175)
    (unionInterval (unitInterval line176)
    (unionInterval (unitInterval line177)
    (unionInterval (unitInterval line178)
    (unionInterval (unitInterval line179)
    (unionInterval (unitInterval line180)
    (unionInterval (unitInterval line181)
    (unitInterval line182)))))))))))

theorem history160to183 : interval (Line historyAt) 160 183 :=
  unionInterval history160to171 history171to183

theorem history137to183 : interval (Line historyAt) 137 183 :=
  unionInterval history137to160 history160to183

theorem history183to194 : interval (Line historyAt) 183 194 :=
  unionInterval (unitInterval line183)
    (unionInterval (unitInterval line184)
    (unionInterval (unitInterval line185)
    (unionInterval (unitInterval line186)
    (unionInterval (unitInterval line187)
    (unionInterval (unitInterval line188)
    (unionInterval (unitInterval line189)
    (unionInterval (unitInterval line190)
    (unionInterval (unitInterval line191)
    (unionInterval (unitInterval line192)
    (unitInterval line193))))))))))

theorem history194to206 : interval (Line historyAt) 194 206 :=
  unionInterval (unitInterval line194)
    (unionInterval (unitInterval line195)
    (unionInterval (unitInterval line196)
    (unionInterval (unitInterval line197)
    (unionInterval (unitInterval line198)
    (unionInterval (unitInterval line199)
    (unionInterval (unitInterval line200)
    (unionInterval (unitInterval line201)
    (unionInterval (unitInterval line202)
    (unionInterval (unitInterval line203)
    (unionInterval (unitInterval line204)
    (unitInterval line205)))))))))))

theorem history183to206 : interval (Line historyAt) 183 206 :=
  unionInterval history183to194 history194to206

theorem history206to218 : interval (Line historyAt) 206 218 :=
  unionInterval (unitInterval line206)
    (unionInterval (unitInterval line207)
    (unionInterval (unitInterval line208)
    (unionInterval (unitInterval line209)
    (unionInterval (unitInterval line210)
    (unionInterval (unitInterval line211)
    (unionInterval (unitInterval line212)
    (unionInterval (unitInterval line213)
    (unionInterval (unitInterval line214)
    (unionInterval (unitInterval line215)
    (unionInterval (unitInterval line216)
    (unitInterval line217)))))))))))

theorem history218to230 : interval (Line historyAt) 218 230 :=
  unionInterval (unitInterval line218)
    (unionInterval (unitInterval line219)
    (unionInterval (unitInterval line220)
    (unionInterval (unitInterval line221)
    (unionInterval (unitInterval line222)
    (unionInterval (unitInterval line223)
    (unionInterval (unitInterval line224)
    (unionInterval (unitInterval line225)
    (unionInterval (unitInterval line226)
    (unionInterval (unitInterval line227)
    (unionInterval (unitInterval line228)
    (unitInterval line229)))))))))))

theorem history206to230 : interval (Line historyAt) 206 230 :=
  unionInterval history206to218 history218to230

theorem history183to230 : interval (Line historyAt) 183 230 :=
  unionInterval history183to206 history206to230

theorem history137to230 : interval (Line historyAt) 137 230 :=
  unionInterval history137to183 history183to230

theorem history230to241 : interval (Line historyAt) 230 241 :=
  unionInterval (unitInterval line230)
    (unionInterval (unitInterval line231)
    (unionInterval (unitInterval line232)
    (unionInterval (unitInterval line233)
    (unionInterval (unitInterval line234)
    (unionInterval (unitInterval line235)
    (unionInterval (unitInterval line236)
    (unionInterval (unitInterval line237)
    (unionInterval (unitInterval line238)
    (unionInterval (unitInterval line239)
    (unitInterval line240))))))))))

theorem history241to253 : interval (Line historyAt) 241 253 :=
  unionInterval (unitInterval line241)
    (unionInterval (unitInterval line242)
    (unionInterval (unitInterval line243)
    (unionInterval (unitInterval line244)
    (unionInterval (unitInterval line245)
    (unionInterval (unitInterval line246)
    (unionInterval (unitInterval line247)
    (unionInterval (unitInterval line248)
    (unionInterval (unitInterval line249)
    (unionInterval (unitInterval line250)
    (unionInterval (unitInterval line251)
    (unitInterval line252)))))))))))

theorem history230to253 : interval (Line historyAt) 230 253 :=
  unionInterval history230to241 history241to253

theorem history253to265 : interval (Line historyAt) 253 265 :=
  unionInterval (unitInterval line253)
    (unionInterval (unitInterval line254)
    (unionInterval (unitInterval line255)
    (unionInterval (unitInterval line256)
    (unionInterval (unitInterval line257)
    (unionInterval (unitInterval line258)
    (unionInterval (unitInterval line259)
    (unionInterval (unitInterval line260)
    (unionInterval (unitInterval line261)
    (unionInterval (unitInterval line262)
    (unionInterval (unitInterval line263)
    (unitInterval line264)))))))))))

theorem history265to277 : interval (Line historyAt) 265 277 :=
  unionInterval (unitInterval line265)
    (unionInterval (unitInterval line266)
    (unionInterval (unitInterval line267)
    (unionInterval (unitInterval line268)
    (unionInterval (unitInterval line269)
    (unionInterval (unitInterval line270)
    (unionInterval (unitInterval line271)
    (unionInterval (unitInterval line272)
    (unionInterval (unitInterval line273)
    (unionInterval (unitInterval line274)
    (unionInterval (unitInterval line275)
    (unitInterval line276)))))))))))

theorem history253to277 : interval (Line historyAt) 253 277 :=
  unionInterval history253to265 history265to277

theorem history230to277 : interval (Line historyAt) 230 277 :=
  unionInterval history230to253 history253to277

theorem history277to288 : interval (Line historyAt) 277 288 :=
  unionInterval (unitInterval line277)
    (unionInterval (unitInterval line278)
    (unionInterval (unitInterval line279)
    (unionInterval (unitInterval line280)
    (unionInterval (unitInterval line281)
    (unionInterval (unitInterval line282)
    (unionInterval (unitInterval line283)
    (unionInterval (unitInterval line284)
    (unionInterval (unitInterval line285)
    (unionInterval (unitInterval line286)
    (unitInterval line287))))))))))

theorem history288to300 : interval (Line historyAt) 288 300 :=
  unionInterval (unitInterval line288)
    (unionInterval (unitInterval line289)
    (unionInterval (unitInterval line290)
    (unionInterval (unitInterval line291)
    (unionInterval (unitInterval line292)
    (unionInterval (unitInterval line293)
    (unionInterval (unitInterval line294)
    (unionInterval (unitInterval line295)
    (unionInterval (unitInterval line296)
    (unionInterval (unitInterval line297)
    (unionInterval (unitInterval line298)
    (unitInterval line299)))))))))))

theorem history277to300 : interval (Line historyAt) 277 300 :=
  unionInterval history277to288 history288to300

theorem history300to312 : interval (Line historyAt) 300 312 :=
  unionInterval (unitInterval line300)
    (unionInterval (unitInterval line301)
    (unionInterval (unitInterval line302)
    (unionInterval (unitInterval line303)
    (unionInterval (unitInterval line304)
    (unionInterval (unitInterval line305)
    (unionInterval (unitInterval line306)
    (unionInterval (unitInterval line307)
    (unionInterval (unitInterval line308)
    (unionInterval (unitInterval line309)
    (unionInterval (unitInterval line310)
    (unitInterval line311)))))))))))

theorem history312to324 : interval (Line historyAt) 312 324 :=
  unionInterval (unitInterval line312)
    (unionInterval (unitInterval line313)
    (unionInterval (unitInterval line314)
    (unionInterval (unitInterval line315)
    (unionInterval (unitInterval line316)
    (unionInterval (unitInterval line317)
    (unionInterval (unitInterval line318)
    (unionInterval (unitInterval line319)
    (unionInterval (unitInterval line320)
    (unionInterval (unitInterval line321)
    (unionInterval (unitInterval line322)
    (unitInterval line323)))))))))))

theorem history300to324 : interval (Line historyAt) 300 324 :=
  unionInterval history300to312 history312to324

theorem history277to324 : interval (Line historyAt) 277 324 :=
  unionInterval history277to300 history300to324

theorem history230to324 : interval (Line historyAt) 230 324 :=
  unionInterval history230to277 history277to324

theorem history137to324 : interval (Line historyAt) 137 324 :=
  unionInterval history137to230 history230to324

theorem observed {ls ep tm n ws s tr t} (nd : (ls ++ [ep,tm]).Nodup) (setup : serviceStart s tm)
    (run' : prefixRun ep n (ls ++ [ep,tm]) ws s tr t) {g} (hg : g < 43064) :
    Located (historyAt g tr) t := by
  refine walkHistory history137to324 nd setup hg n 0 [] s tr t ⟨rfl,rfl⟩
    ⟨137,by decide +kernel,setup.1.1.1,?_⟩ run'
  simp only [claim137]
  refine fun bad ↦ False.elim (Bool.false_ne_true bad)

theorem parserHistory_proof : parserHistory := by
  refine fun ls ep tm n ws s tr t nd setup run' pc ↦ ?_
  have here := locate (atBook ls ep tm n ws s tr t nd setup.1 run').1 pc (by omega)
  simp only [book183] at here
  have mem := here.2.2
  have obs := locate (observed nd setup run' (here.1.2.2.1 _ mem)) pc (by omega)
  simp only [claim183] at obs
  have ⟨one,young,_,_,fed,prior⟩ := (obs (List.mem_filter.mp mem).2).2 True.intro
  have ⟨h,last,live,st,v,age'⟩ := prior t rfl
  refine ⟨h,last,live,one,⟨st,v,young,age'.symm⟩,fed t rfl⟩

theorem servingSnapshot_proof : servingSnapshot := by
  refine snapshotFrom (fun ls ep tm n ws s tr t nd setup run' pc g hg live ↦ ?_)
  have obs := locate (observed nd setup run' hg) pc (by omega)
  simp only [claim284] at obs
  refine obs live

theorem waitingFrontier_proof : waitingFrontier := by
  refine fun ls ep tm n ws s tr t nd setup run' g mem one ↦ ?_
  have live := (List.mem_filter.mp mem).2
  have loc := (atBook ls ep tm n ws s tr t nd setup.1 run').1
  refine ⟨fun sites ↦ ?_,fun pc ↦ ?_⟩
  · refine sites.elim (fun pc ↦ ?_) (fun sites ↦ sites.elim (fun pc ↦ ?_) (fun sites ↦ sites.elim (fun pc ↦ ?_) (fun pc ↦ ?_)))
    · have here := locate loc pc (by omega)
      simp only [book137] at here
      have obs := locate (observed nd setup run' (here.1.2.2.1 _ mem)) pc (by omega)
      simp only [claim137] at obs
      refine validWaiting (obs live) one
    · have here := locate loc pc (by omega)
      simp only [book149] at here
      have obs := locate (observed nd setup run' (here.1.2.2.1 _ mem)) pc (by omega)
      simp only [claim149] at obs
      refine validWaiting (obs live) one
    · have here := locate loc pc (by omega)
      simp only [book171] at here
      have obs := locate (observed nd setup run' (here.1.2.2.1 _ mem)) pc (by omega)
      simp only [claim171] at obs
      refine validWaiting (obs live).1 one
    · have here := locate loc pc (by omega)
      simp only [book280] at here
      have obs := locate (observed nd setup run' (here.1.2.2.1 _ mem)) pc (by omega)
      simp only [claim280] at obs
      refine validWaiting (obs live) one
  · have here := locate loc pc (by omega)
    simp only [book291] at here
    have obs := locate (observed nd setup run' (here.1.2.2.1 _ mem)) pc (by omega)
    simp only [claim291] at obs
    refine validWaiting (obs live) one
