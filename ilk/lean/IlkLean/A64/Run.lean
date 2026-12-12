-- Runs of the model, taken apart and put together. Lemmas about `step`, `run`, `Returns` (Sem.lean) and `events`
-- (Abi.lean) that hold for every cell, and the two predicates a proof about a cell is written with: `Runs` (exactly
-- n instructions, every instruction's event allowed by a predicate) and `Reaches` (some number of instructions).
-- Core Lean only.
--
-- Nothing here is trusted: every statement is checked by the kernel against the definitions in Sem.lean.
import IlkLean.A64.Sem
import IlkLean.A64.Abi

namespace IlkLean.A64

-- The log of one more instruction in front of a run's log.
def logOf (acc : Option Access) (l : List Access) : List Access :=
  match acc with
  | some a => a :: l
  | none => l

-- A run of n + 1 instructions is one step and then a run of n.
theorem run_succ_ok {env : Env} {n : Nat} {s s₂ : State} {log : List Access} :
    run env (n + 1) s = .ok (s₂, log) ↔
      ∃ s₁ acc l, step env s = .ok (s₁, acc) ∧ run env n s₁ = .ok (s₂, l) ∧ log = logOf acc l := by
  simp only [run]
  refine ⟨fun h ↦ ?_, fun h ↦ ?_⟩
  · cases hs : step env s with
    | error f => simp only [hs] at h; cases h
    | ok p =>
      cases p with
      | mk s₁ acc =>
        simp only [hs] at h
        cases hr : run env n s₁ with
        | error f => simp only [hr] at h; cases h
        | ok q =>
          cases q with
          | mk s'' l =>
            simp only [hr] at h
            cases h
            refine ⟨s₁, acc, l, rfl, hr, rfl⟩
  · have ⟨s₁, acc, l, hs, hr, hl⟩ := h
    simp only [hs]
    simp only [hr, hl]
    refine rfl

-- Bridge (3): a run of a + b instructions is a run of a, then a run of b, and the logs append.
theorem run_add_ok {env : Env} : ∀ (a b : Nat) (s s₂ : State) (log : List Access),
    run env (a + b) s = .ok (s₂, log) →
      ∃ s₁ l₁ l₂, run env a s = .ok (s₁, l₁) ∧ run env b s₁ = .ok (s₂, l₂) ∧ log = l₁ ++ l₂
  | 0, b, s, s₂, log, h => by
    simp only [Nat.zero_add] at h
    refine ⟨s, [], log, rfl, h, rfl⟩
  | a + 1, b, s, s₂, log, h => by
    have h' : run env (a + b + 1) s = .ok (s₂, log) := Nat.add_right_comm a 1 b ▸ h
    have ⟨s₁, acc, l, hs, hr, hl⟩ := run_succ_ok.mp h'
    have ⟨s', l₁, l₂, h₁, h₂, hl'⟩ := run_add_ok a b s₁ s₂ l hr
    refine ⟨s', logOf acc l₁, l₂, run_succ_ok.mpr ⟨s₁, acc, l₁, hs, h₁, rfl⟩, h₂, ?_⟩
    simp only [hl, hl']
    cases acc with
    | none => refine rfl
    | some x => refine rfl

theorem run_add_of {env : Env} : ∀ (a b : Nat) (s s₁ s₂ : State) (l₁ l₂ : List Access),
    run env a s = .ok (s₁, l₁) → run env b s₁ = .ok (s₂, l₂) → run env (a + b) s = .ok (s₂, l₁ ++ l₂)
  | 0, b, s, s₁, s₂, l₁, l₂, h₁, h₂ => by
    cases h₁
    simp only [Nat.zero_add]
    refine h₂
  | a + 1, b, s, s₁, s₂, l₁, l₂, h₁, h₂ => by
    have ⟨s', acc, l, hs, hr, hl⟩ := run_succ_ok.mp h₁
    have e : a + 1 + b = a + b + 1 := Nat.add_right_comm a 1 b
    simp only [e]
    refine run_succ_ok.mpr ⟨s', acc, l ++ l₂, hs, run_add_of a b s' s₁ s₂ l l₂ hr h₂, ?_⟩
    simp only [hl]
    cases acc with
    | none => refine rfl
    | some x => refine rfl

-- A step that succeeds fetched a word of the cell and executed it.
theorem step_ok {env : Env} {s s' : State} {acc : Option Access} (h : step env s = .ok (s', acc)) :
    ∃ w, fetch env s.pc = some w ∧ exec (decode w) s = .ok (s', acc) := by
  simp only [step] at h
  cases hf : fetch env s.pc with
  | none => simp only [hf] at h; cases h
  | some w =>
    simp only [hf] at h
    refine ⟨w, rfl, ?_⟩
    cases he : exec (decode w) s with
    | error f => simp only [he] at h; cases h
    | ok p =>
      cases p with
      | mk s₁ a =>
        simp only [he] at h
        cases a with
        | none => cases h; refine rfl
        | some x =>
          refine (Decidable.em (env.allow x = true)).elim (fun hal ↦ ?_) (fun hal ↦ ?_)
          · simp only [hal, ↓reduceIte] at h
            cases h
            refine rfl
          · simp only [hal] at h
            cases h

-- A run that goes on for more instructions has not left the cell: the PC it stands at holds one of the cell's words.
theorem run_fetch_of_lt {env : Env} {n k : Nat} {s s₁ s₂ : State} {l₁ l₂ : List Access}
    (hn : run env n s = .ok (s₁, l₁)) (hk : run env k s = .ok (s₂, l₂)) (hlt : n < k) :
    fetch env s₁.pc ≠ none := by
  have hk' : run env (n + (k - n - 1 + 1)) s = .ok (s₂, l₂) := by
    have e : n + (k - n - 1 + 1) = k := by omega
    simp only [e]
    refine hk
  have ⟨t, l, l', ht, hr, _⟩ := run_add_ok n (k - n - 1 + 1) s s₂ l₂ hk'
  simp only [hn] at ht
  cases ht
  have ⟨u, acc, m, hs, _, _⟩ := run_succ_ok.mp hr
  have ⟨w, hw, _⟩ := step_ok hs
  simp only [hw]
  refine fun hc ↦ ?_
  cases hc

/-! ## Events -/

theorem events_succ {env : Env} {n : Nat} {s s₁ : State} {acc : Option Access} (h : step env s = .ok (s₁, acc)) :
    events env (n + 1) s = { sp := s.sp, spNext := s₁.sp, acc := acc } :: events env n s₁ := by
  simp only [events, h]

-- The events of a + b instructions are those of the first a, then those of the next b.
theorem events_add {env : Env} : ∀ (a b : Nat) (s s₁ : State) (l₁ : List Access),
    run env a s = .ok (s₁, l₁) → events env (a + b) s = events env a s ++ events env b s₁
  | 0, b, s, s₁, l₁, h => by
    cases h
    simp only [Nat.zero_add, events, List.nil_append]
  | a + 1, b, s, s₁, l₁, h => by
    have ⟨s', acc, l, hs, hr, _⟩ := run_succ_ok.mp h
    have e : a + 1 + b = a + b + 1 := Nat.add_right_comm a 1 b
    simp only [e, events_succ hs, events_add a b s' s₁ l hr, List.cons_append]

-- Every access in a run's log is the access of one of its events.
theorem log_events {env : Env} : ∀ (n : Nat) (s s' : State) (log : List Access),
    run env n s = .ok (s', log) → ∀ x, x ∈ log → ∃ e, e ∈ events env n s ∧ e.acc = some x
  | 0, s, s', log, h, x, hx => by
    cases h
    refine absurd hx List.not_mem_nil
  | n + 1, s, s', log, h, x, hx => by
    have ⟨s₁, acc, l, hs, hr, hl⟩ := run_succ_ok.mp h
    simp only [events_succ hs]
    cases hl
    cases acc with
    | none =>
      have ⟨e, he, hx'⟩ := log_events n s₁ s' l hr x hx
      refine ⟨e, List.mem_cons_of_mem _ he, hx'⟩
    | some y =>
      cases hx with
      | head => refine ⟨_, List.mem_cons_self, rfl⟩
      | tail _ hm =>
        have ⟨e, he, hx'⟩ := log_events n s₁ s' l hr x hm
        refine ⟨e, List.mem_cons_of_mem _ he, hx'⟩

/-! ## Runs and Reaches -/

-- `Runs env G n s Q`: from `s` the cell runs exactly `n` instructions without a fault, the event of every
-- instruction satisfies `G`, and the state it reaches satisfies `Q`.
def Runs (env : Env) (G : Event → Prop) (n : Nat) (s : State) (Q : State → Prop) : Prop :=
  ∃ s' log, run env n s = .ok (s', log) ∧ (∀ e, e ∈ events env n s → G e) ∧ Q s'

-- `Runs` continued from the result of one step taken with SP at `sp`.
def RunsFrom (env : Env) (G : Event → Prop) (n : Nat) (sp : BitVec 64) (r : Except Fault (State × Option Access))
    (Q : State → Prop) : Prop :=
  match r with
  | .ok (s', acc) => G { sp := sp, spNext := s'.sp, acc := acc } ∧ Runs env G n s' Q
  | .error _ => False

theorem runs_zero (env : Env) (G : Event → Prop) (s : State) (Q : State → Prop) : Runs env G 0 s Q = Q s := by
  refine propext ⟨fun h ↦ ?_, fun hq ↦ ⟨s, [], rfl, fun _ ha ↦ absurd ha List.not_mem_nil, hq⟩⟩
  have ⟨s', log, hr, _, hq⟩ := h
  cases hr
  refine hq

-- One instruction of symbolic execution: the equation a proof rewrites with.
theorem runs_succ (env : Env) (G : Event → Prop) (n : Nat) (s : State) (Q : State → Prop) :
    Runs env G (n + 1) s Q = RunsFrom env G n s.sp (step env s) Q := by
  refine propext ⟨fun h ↦ ?_, fun h ↦ ?_⟩
  · have ⟨s', log, hr, hg, hq⟩ := h
    have ⟨s₁, acc, l, hs, hr', hl⟩ := run_succ_ok.mp hr
    simp only [events_succ hs] at hg
    simp only [hs, RunsFrom]
    refine ⟨hg _ List.mem_cons_self, s', l, hr', fun e he ↦ hg e (List.mem_cons_of_mem _ he), hq⟩
  · cases hs : step env s with
    | error f => simp only [hs] at h; refine h.elim
    | ok p =>
      cases p with
      | mk s₁ acc =>
        simp only [hs, RunsFrom] at h
        have ⟨he, s', l, hr, hg, hq⟩ := h
        refine ⟨s', logOf acc l, run_succ_ok.mpr ⟨s₁, acc, l, hs, hr, rfl⟩, fun e hm ↦ ?_, hq⟩
        simp only [events_succ hs] at hm
        cases hm with
        | head => refine he
        | tail _ hm' => refine hg e hm'

theorem runsFrom_ok (env : Env) (G : Event → Prop) (n : Nat) (sp : BitVec 64) (s' : State) (acc : Option Access)
    (Q : State → Prop) :
    RunsFrom env G n sp (.ok (s', acc)) Q = (G { sp := sp, spNext := s'.sp, acc := acc } ∧ Runs env G n s' Q) := rfl

-- `Reaches env G s Q`: `Runs`, for some number of instructions.
def Reaches (env : Env) (G : Event → Prop) (s : State) (Q : State → Prop) : Prop :=
  ∃ n, Runs env G n s Q

theorem reaches_here {env : Env} {G : Event → Prop} {s : State} {Q : State → Prop} (h : Q s) :
    Reaches env G s Q :=
  ⟨0, s, [], rfl, fun _ ha ↦ absurd ha List.not_mem_nil, h⟩

-- A block, then whatever is reached from its end.
theorem reaches_runs {env : Env} {G : Event → Prop} {n : Nat} {s : State} {P Q : State → Prop}
    (h : Runs env G n s P) (hn : ∀ s', P s' → Reaches env G s' Q) : Reaches env G s Q := by
  have ⟨s₁, l₁, hr₁, hg₁, hp⟩ := h
  have ⟨m, s₂, l₂, hr₂, hg₂, hq⟩ := hn s₁ hp
  refine ⟨n + m, s₂, l₁ ++ l₂, run_add_of n m s s₁ s₂ l₁ l₂ hr₁ hr₂, fun e he ↦ ?_, hq⟩
  simp only [events_add n m s s₁ l₁ hr₁] at he
  cases List.mem_append.mp he with
  | inl h₁ => refine hg₁ e h₁
  | inr h₂ => refine hg₂ e h₂

theorem reaches_trans {env : Env} {G : Event → Prop} {s : State} {P Q : State → Prop}
    (h : Reaches env G s P) (hn : ∀ s', P s' → Reaches env G s' Q) : Reaches env G s Q :=
  h.elim (fun _ hr ↦ reaches_runs hr hn)

/-! ## The stack discipline of a leaf cell with one frame

Three stretches: no access at all until SP is down (`quietEvent`), SP pinned at the frame's lowest byte while the
frame is in use (`frameEvent`), and no access again once SP goes back up. From that shape follow both stack clauses
of Abi.lean, for any cell. -/

def quietEvent (e : Event) : Prop :=
  e.acc = none

-- SP is `F` before and after the instruction, and its access, if any, satisfies `A`.
def frameEvent (F : Nat) (A : Access → Prop) (e : Event) : Prop :=
  e.sp.toNat = F ∧ e.spNext.toNat = F ∧ ∀ a, e.acc = some a → A a

theorem quietEvent_none (sp spn : BitVec 64) : quietEvent { sp := sp, spNext := spn, acc := none } = True :=
  propext ⟨fun _ ↦ trivial, fun _ ↦ rfl⟩

theorem frameEvent_none (F : Nat) (A : Access → Prop) (sp spn : BitVec 64) :
    frameEvent F A { sp := sp, spNext := spn, acc := none } = (sp.toNat = F ∧ spn.toNat = F) :=
  propext ⟨fun h ↦ ⟨h.1, h.2.1⟩, fun h ↦ ⟨h.1, h.2, fun _ ha ↦ nomatch ha⟩⟩

theorem frameEvent_some (F : Nat) (A : Access → Prop) (sp spn : BitVec 64) (a : Access) :
    frameEvent F A { sp := sp, spNext := spn, acc := some a } = (sp.toNat = F ∧ spn.toNat = F ∧ A a) :=
  propext ⟨fun h ↦ ⟨h.1, h.2.1, h.2.2 a rfl⟩, fun h ↦ ⟨h.1, h.2.1, fun b hb ↦ by cases hb; refine h.2.2⟩⟩

theorem quiet_not_touches {e : Event} (h : quietEvent e) (a : Nat) : ¬ e.touches a :=
  fun ht ↦ ht.elim
    (fun hl ↦ hl.2.elim (fun acc hacc ↦ nomatch (h ▸ hacc.1 : (none : Option Access) = some acc)))
    (fun hs ↦ hs.2.elim (fun acc hacc ↦ nomatch (h ▸ hacc.1 : (none : Option Access) = some acc)))

-- No access outside the frame stretch, and inside it SP = F with every accessed stack byte at or above F:
-- the run never touches the inactive region.
theorem respectsStack_of_phases {P M Q : List Event} {limit F : Nat} (hP : ∀ e, e ∈ P → quietEvent e)
    (hQ : ∀ e, e ∈ Q → quietEvent e)
    (hM : ∀ e, e ∈ M → e.sp.toNat = F ∧ e.spNext.toNat = F ∧
      ∀ acc, e.acc = some acc → ∀ a, a < 2 ^ 64 → acc.touches (BitVec.ofNat 64 a) → limit ≤ a → F ≤ a) :
    respectsStack limit (P ++ (M ++ Q)) := by
  refine fun e he a hla ↦ ?_
  have quiet : quietEvent e → (e.loads a → e.sp.toNat ≤ a) ∧ (e.stores a → e.spNext.toNat ≤ a) :=
    fun hq ↦ ⟨fun hl ↦ absurd (Or.inl hl) (quiet_not_touches hq a), fun hs ↦ absurd (Or.inr hs) (quiet_not_touches hq a)⟩
  cases List.mem_append.mp he with
  | inl h => refine quiet (hP e h)
  | inr h =>
    cases List.mem_append.mp h with
    | inr h' => refine quiet (hQ e h')
    | inl h' =>
      have ⟨h1, h2, h3⟩ := hM e h'
      refine ⟨fun hl ↦ ?_, fun hs ↦ ?_⟩
      · have ⟨hlt, acc, hacc, _, ht⟩ := hl
        simp only [h1]
        refine h3 acc hacc a hlt ht hla
      · have ⟨hlt, acc, hacc, _, ht⟩ := hs
        simp only [h2]
        refine h3 acc hacc a hlt ht hla

-- A cell with no frame at all: SP never moves, so the whole run is the middle stretch.
theorem respectsStack_of_fixed {M : List Event} {limit F : Nat}
    (hM : ∀ e, e ∈ M → e.sp.toNat = F ∧ e.spNext.toNat = F ∧
      ∀ acc, e.acc = some acc → ∀ a, a < 2 ^ 64 → acc.touches (BitVec.ofNat 64 a) → limit ≤ a → F ≤ a) :
    respectsStack limit M := by
  have h := respectsStack_of_phases (P := []) (Q := []) (limit := limit) (F := F)
    (fun _ he ↦ absurd he List.not_mem_nil) (fun _ he ↦ absurd he List.not_mem_nil) hM
  simp only [List.nil_append, List.append_nil] at h
  refine h

-- The same shape holds the frame: every access to a frame byte is in the middle stretch, where SP ≤ lo.
theorem holdsFrame_of_phases {P M Q : List Event} {lo hi : Nat} (hP : ∀ e, e ∈ P → quietEvent e)
    (hQ : ∀ e, e ∈ Q → quietEvent e) (hM : ∀ e, e ∈ M → e.sp.toNat ≤ lo) : holdsFrame lo hi (P ++ (M ++ Q)) :=
  fun a hlo _ ↦ ⟨P, M, Q, rfl, fun x hx ↦ quiet_not_touches (hP x hx) a, fun x hx ↦ quiet_not_touches (hQ x hx) a,
    fun x hx ↦ Nat.le_trans (hM x (List.mem_of_mem_drop hx)) hlo⟩

/-! ## A cell that carries data after its instructions

A listing may end in data words (a table the cell reads through `adr`). The decoder still makes something of each
of them, so the closed checks over "every instruction of the cell" (`keepsX`, `keepsV` in Frame.lean) would be about
words that never run. A proof therefore runs the instructions alone (`pre`), and these lemmas carry the run over to
the whole cell (`pre ++ post`): a run that never leaves the first words is the same run with more words after them. -/

theorem fetch_prefix {base : BitVec 64} {pre post : List (BitVec 32)} {al al' : Access → Bool} {pc : BitVec 64}
    {w : BitVec 32} (h : fetch { base := base, code := pre, allow := al } pc = some w) :
    fetch { base := base, code := pre ++ post, allow := al' } pc = some w := by
  simp only [fetch] at h
  simp only [fetch]
  refine (Decidable.em ((pc - base).toNat % 4 = 0)).elim (fun hm ↦ ?_) (fun hm ↦ ?_)
  · simp only [hm, ↓reduceIte] at h
    simp only [hm, ↓reduceIte]
    refine (Decidable.em ((pc - base).toNat / 4 < pre.length)).elim (fun hlt ↦ ?_) (fun hge ↦ ?_)
    · simp only [List.getElem?_append_left hlt]
      refine h
    · have hn : pre[(pc - base).toNat / 4]? = none := List.getElem?_eq_none (by omega)
      simp only [hn] at h
      cases h
  · simp only [hm, ↓reduceIte] at h
    cases h

theorem step_prefix {base : BitVec 64} {pre post : List (BitVec 32)} {al : Access → Bool} {s s' : State}
    {acc : Option Access} (h : step { base := base, code := pre, allow := al } s = .ok (s', acc)) :
    step { base := base, code := pre ++ post, allow := al } s = .ok (s', acc) := by
  have ⟨w, hw, _⟩ := step_ok h
  simp only [step, hw] at h
  simp only [step, fetch_prefix (post := post) (al' := al) hw]
  refine h

theorem run_prefix {base : BitVec 64} {pre post : List (BitVec 32)} {al : Access → Bool} :
    ∀ (n : Nat) (s s' : State) (log : List Access),
      run { base := base, code := pre, allow := al } n s = .ok (s', log) →
      run { base := base, code := pre ++ post, allow := al } n s = .ok (s', log)
  | 0, s, s', log, h => h
  | n + 1, s, s', log, h => by
    have ⟨s₁, acc, l, hs, hr, hl⟩ := run_succ_ok.mp h
    refine run_succ_ok.mpr ⟨s₁, acc, l, step_prefix hs, run_prefix n s₁ s' l hr, hl⟩

theorem events_prefix {base : BitVec 64} {pre post : List (BitVec 32)} {al : Access → Bool} :
    ∀ (n : Nat) (s s' : State) (log : List Access),
      run { base := base, code := pre, allow := al } n s = .ok (s', log) →
      events { base := base, code := pre ++ post, allow := al } n s =
        events { base := base, code := pre, allow := al } n s
  | 0, s, s', log, h => rfl
  | n + 1, s, s', log, h => by
    have ⟨s₁, acc, l, hs, hr, hl⟩ := run_succ_ok.mp h
    simp only [events_succ hs, events_succ (step_prefix (post := post) hs), events_prefix n s₁ s' l hr]

-- An address at least the cell's length past its base holds none of its words.
theorem fetch_none_of_far {env : Env} {pc : BitVec 64} (h : 4 * env.code.length ≤ (pc - env.base).toNat) :
    fetch env pc = none := by
  simp only [fetch]
  refine (Decidable.em ((pc - env.base).toNat % 4 = 0)).elim (fun hm ↦ ?_) (fun hm ↦ ?_)
  · simp only [hm, ↓reduceIte]
    refine List.getElem?_eq_none (by omega)
  · simp only [hm, ↓reduceIte]

-- A run that reaches the return address from the cell's first word is a call, if the return address is not one
-- of the cell's own words: no earlier instruction can have stood there, because the run went on from each of them.
theorem returns_of_run {env : Env} {s₀ s₁ : State} {n : Nat} {log : List Access} (hpc : s₀.pc = env.base)
    (hr : run env n s₀ = .ok (s₁, log)) (hret : s₁.pc = s₀.getX 30) (hout : fetch env (s₀.getX 30) = none) :
    Returns env s₀ n s₁ log := by
  refine ⟨hpc, hr, hret, fun k s l hk hrk he ↦ ?_⟩
  have hf := run_fetch_of_lt hrk hr hk
  simp only [he] at hf
  refine hf hout

-- A call is unique: the same entry state returns after the same number of instructions, in the same state, with
-- the same accesses. So a law proved of the run that exists holds of every run that `Returns` describes.
theorem returns_unique {env : Env} {s₀ s₁ s₂ : State} {n m : Nat} {l₁ l₂ : List Access}
    (h₁ : Returns env s₀ n s₁ l₁) (h₂ : Returns env s₀ m s₂ l₂) : n = m ∧ s₁ = s₂ ∧ l₁ = l₂ := by
  have ⟨_, hr₁, hp₁, hf₁⟩ := h₁
  have ⟨_, hr₂, hp₂, hf₂⟩ := h₂
  refine (Decidable.em (n < m)).elim (fun hlt ↦ ?_) (fun hlt ↦ ?_)
  · refine absurd hp₁ (hf₂ n s₁ l₁ hlt hr₁)
  · refine (Decidable.em (m < n)).elim (fun hgt ↦ ?_) (fun hgt ↦ ?_)
    · refine absurd hp₂ (hf₁ m s₂ l₂ hgt hr₂)
    · have e : n = m := by omega
      cases e
      simp only [hr₁] at hr₂
      cases hr₂
      refine ⟨rfl, rfl, rfl⟩

end IlkLean.A64
