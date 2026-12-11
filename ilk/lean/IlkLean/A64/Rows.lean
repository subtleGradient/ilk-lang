-- Row-major matrices as arithmetic on natural numbers. Lemmas only; core Lean only; nothing here is trusted.
--
-- A matrix of R rows, `ld` words apart, at byte address b: cell (r, t) is the word at b + 4 (ld r + t). A loop that
-- fills it in row order has, on reaching (r, t), filled every cell "before (r, t)": r' < r, or r' = r and t' < t.
-- These are the facts such a loop's invariant needs. Products of two variables stay opaque to `omega`, so each
-- lemma hands it the one product fact it cannot find.
namespace IlkLean.A64

-- Row r of R rows ends inside the matrix.
theorem row_fits {R ld r : Nat} (hr : r < R) : ld * r + ld ≤ R * ld := by
  have h : ld * (r + 1) ≤ ld * R := Nat.mul_le_mul_left ld hr
  simp only [Nat.mul_succ, Nat.mul_comm ld R] at h
  refine h

-- Row r of R rows starts inside the matrix; or the matrix has no columns, and every row starts at its base. (A row
-- pointer `b + 4 (ld r)` then does not wrap: with `row_fits` alone, `omega` cannot rule out ld = 0 with ld r > 0.)
theorem row_starts {R ld r : Nat} (hr : r < R) : ld * r < R * ld ∨ ld * r = 0 :=
  (Nat.eq_zero_or_pos ld).elim (fun h ↦ Or.inr (by simp only [h, Nat.zero_mul])) (fun h ↦ Or.inl (by
    have hf := row_fits (ld := ld) hr
    omega))

-- A cell before (r, t) in row order has a smaller index.
theorem cell_before {ld r t r' t' : Nat} (ht' : t' < ld) (hc : r' < r ∨ (r' = r ∧ t' < t)) :
    ld * r' + t' < ld * r + t :=
  hc.elim (fun h ↦ by
    have hmul : ld * (r' + 1) ≤ ld * r := Nat.mul_le_mul_left ld h
    simp only [Nat.mul_succ] at hmul
    omega) (fun h ↦ by
    have e : r' = r := h.1
    have hlt : t' < t := h.2
    simp only [e]
    omega)

-- One more cell of row r: a cell before (r, t + 1) is before (r, t), or is (r, t) itself.
theorem before_succ {r t r' t' : Nat} (hc : r' < r ∨ (r' = r ∧ t' < t + 1)) :
    (r' < r ∨ (r' = r ∧ t' < t)) ∨ (r' = r ∧ t' = t) :=
  hc.elim (fun h ↦ Or.inl (Or.inl h)) (fun h ↦ (Nat.lt_succ_iff_lt_or_eq.mp h.2).elim
    (fun h1 ↦ Or.inl (Or.inr ⟨h.1, h1⟩)) (fun h2 ↦ Or.inr ⟨h.1, h2⟩))

-- A full row: a cell before (r + 1, 0) whose column is inside the row is before (r, ld).
theorem before_next_row {ld r r' t' : Nat} (ht' : t' < ld) (hc : r' < r + 1 ∨ (r' = r + 1 ∧ t' < 0)) :
    r' < r ∨ (r' = r ∧ t' < ld) :=
  hc.elim (fun h1 ↦ (Nat.lt_succ_iff_lt_or_eq.mp h1).elim Or.inl (fun e ↦ Or.inr ⟨e, ht'⟩))
    (fun h2 ↦ absurd h2.2 (Nat.not_lt_zero _))

end IlkLean.A64
