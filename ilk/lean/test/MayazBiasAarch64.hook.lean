-- SUPERSEDED as a law statement (2026-12-10): the law a proof proves is `law_aarch64` in
-- proto/mayaz.ilk/laws/bias.aarch64.ilk.lean. Unlike the statement below it also says that the run returns; this one
-- speaks only of runs that do, so it is true of a cell that never returns. Kept as the type-check of the shapes
-- against the model that test/hook_check.py runs.
-- The machine-level statement of the bias laws, as the HOOK in proto/mayaz.ilk/laws/bias.ilk.lean describes it,
-- written with the A64 model's names. A fragment, not a module: test/hook_check.py splices it after the law
-- file and the cell's words, as `ilk prove` would, and type-checks it. Nothing is proved here. It shows that
-- the law's shapes can be instantiated from a run directly, and it breaks if either side changes shape.
open IlkLean.A64

-- The cell at address `base`, only watched: the laws speak about the accesses the run reports.
def biasEnv (base : BitVec 64) : Env :=
  { base := base, code := Cell.MayazBiasAarch64.words, allow := allowAll }

def bias_machine_law : Prop :=
  ∀ (base : BitVec 64) (s₀ s₁ : State) (n : Nat) (log : List Access),
    Returns (biasEnv base) s₀ n s₁ log →
    let bg := (s₀.xn 0).toNat
    let bl := (s₀.xn 1).toNat
    let posA := (s₀.xn 2).toNat
    let segA := (s₀.xn 3).toNat
    let L := (s₀.xn 4).toNat
    let Lq := (s₀.xn 5).toNat
    let ld := (s₀.xn 6).toNat
    let sp := s₀.sp.toNat
    let pos : Nat → Int := fun i => (s₀.wordAt (posA + 4 * i)).toInt
    let seg : Nat → Int := fun i => (s₀.wordAt (segA + 4 * i)).toInt
    mayaz.bias.pre bg bl posA segA L Lq ld pos →
    mayaz.bias.pre_aarch64 bg bl posA segA L Lq ld sp →
      mayaz.bias.footprint bg bl posA segA L Lq ld sp (8 * Lq) (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      mayaz.bias.functional bg bl L Lq ld pos seg s₁.wordAt ∧
      mayaz.bias.returns s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat
