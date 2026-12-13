namespace Quote

-- Residual slices may begin halfway through a code point. Only ED needs
-- lookahead; each of its two continuation bytes is itself safe to copy.
def cont (x : UInt8) := 128 ≤ x.toNat ∧ x.toNat < 192
def follows : Row → Prop
  | y :: z :: _ => cont y ∧ cont z
  | _ => False
def Safe : Row → Prop
  | [] => True
  | x :: xs => (x.toNat = 237 → follows xs) ∧ Safe xs

def pointED (y z : UInt8) := 53248 + y.toNat%64*64 + z.toNat%64
def triple (y z : UInt8) : Row :=
  if y.toNat ≥ 160 then Flight.uEscape (pointED y z) else [237,y,z]
def render : Row → Row
  | [] => []
  | x :: xs =>
    if x.toNat = 237 then
      match xs with
      | y :: z :: tail => triple y z ++ render tail
      | _ => []
    else if x.toNat < 128 then Flight.escapeCp x.toNat ++ render xs
    else x :: render xs

theorem dropSafe (a : Row) (k : Nat) (h : Safe a) : Safe (a.drop k) := by
  refine Nat.rec (motive := fun i => ∀ b, Safe b → Safe (b.drop i)) (fun _ ok => ok) ?_ k a h
  refine fun i ih b ok => ?_
  cases b with
  | nil => refine True.intro
  | cons x xs => refine ih xs ok.2

def Encodes (a b : Row) := ∀ t, Safe t → Safe (a ++ t) ∧ render (a ++ t) = b ++ render t

theorem renderOne (x : UInt8) (t : Row) (ne : x.toNat ≠ 237) :
    render (x::t) = if x.toNat < 128 then Flight.escapeCp x.toNat ++ render t else x::render t := by
  cases t with
  | nil => simp only [render,ite_eq_right ne]
  | cons y ys => cases ys <;> simp only [render,ite_eq_right ne]

theorem literalByte (x : UInt8) (hi : 128 ≤ x.toNat) (ne : x.toNat ≠ 237) :
    Encodes [x] [x] := by
  refine fun t ok => ⟨⟨?_,ok⟩,?_⟩
  · refine fun h => ?_
    refine False.elim (ne h)
  · simp only [List.cons_append,List.nil_append,renderOne x t ne,ite_eq_right (Nat.not_lt_of_ge hi)]

theorem literalCons (x : UInt8) (xs : Row) (hi : 128 ≤ x.toNat) (ne : x.toNat ≠ 237)
    (tail : Encodes xs xs) : Encodes (x :: xs) (x :: xs) := by
  refine fun t ok => ?_
  have ⟨safe,eq⟩ := tail t ok
  have ⟨both,head⟩ := literalByte x hi ne _ safe
  simp only [eq] at head
  refine ⟨both,head⟩

theorem contCons (x : UInt8) (xs : Row) (h : cont x)
    (tail : Encodes xs xs) : Encodes (x :: xs) (x :: xs) :=
  literalCons x xs h.1 (by have b := h.2; omega) tail

theorem octet (n : Nat) (h : n < 256) : n.toUInt8.toNat = n := Nat.mod_eq_of_lt h

theorem continuation (n : Nat) : cont ((128 + n%64).toUInt8) := by
  simp only [cont,octet _ (by omega : 128 + n%64 < 256)]
  and_intros <;> omega

theorem regularCp (c : Nat) (hi : 128 ≤ c) :
    Flight.escapeCp c = if Flight.isSurrogate c then Flight.uEscape c else Flight.utf8 c := by
  simp only [Flight.escapeCp,ite_eq_right (by omega : c ≠ 8),ite_eq_right (by omega : c ≠ 9),
    ite_eq_right (by omega : c ≠ 10),ite_eq_right (by omega : c ≠ 12),ite_eq_right (by omega : c ≠ 13),
    ite_eq_right (by omega : c ≠ 34),ite_eq_right (by omega : c ≠ 92),ite_eq_right (by omega : ¬ c < 32)]

theorem regularUtf (c : Nat) (hi : 128 ≤ c) (away : c < 55296 ∨ 57344 ≤ c) :
    Flight.escapeCp c = Flight.utf8 c := by
  have no : Flight.isSurrogate c = false := by
    simp only [Flight.isSurrogate,Bool.and_eq_false_imp,decide_eq_true_eq,decide_eq_false_iff_not]
    omega
  simp only [regularCp c hi,no,Bool.false_eq_true,ite_false]

theorem edUnit (c : Nat) (low : 53248 ≤ c) (high : c < 57344) :
    Encodes (Flight.utf8 c) (Flight.escapeCp c) :=
  let y := (128 + c / 64 % 64).toUInt8
  let z := (128 + c % 64).toUInt8
  by
    have hy : cont y := continuation _
    have hz : cont z := continuation _
    have ey : y.toNat = 128 + c / 64 % 64 := octet _ (by omega)
    have ez : z.toNat = 128 + c % 64 := octet _ (by omega)
    have bytes : Flight.utf8 c = [237,y,z] := by
      have firstByte : 224 + c/4096 = 237 := by omega
      simp only [Flight.utf8,ite_eq_right (by omega : ¬ c < 128),ite_eq_right (by omega : ¬ c < 2048),
        ite_eq_left (by omega : c < 65536),firstByte]
      refine rfl
    have out : triple y z = Flight.escapeCp c := by
      cases Decidable.em (y.toNat ≥ 160) with
      | inl yes =>
        have cp : pointED y z = c := by simp only [pointED,ey,ez]; omega
        have pair : Flight.isSurrogate c = true := by
          simp only [Flight.isSurrogate,decide_eq_true (by omega : 55296 ≤ c),
            decide_eq_true (by omega : c ≤ 57343)]
          refine rfl
        simp only [triple,ite_eq_left yes,cp,regularCp c (by omega),pair,ite_true]
      | inr no =>
        simp only [triple,ite_eq_right no,regularUtf c (by omega) (by omega),bytes]
    refine fun t ok => ?_
    have safe := (contCons y [z] hy (literalByte z hz.1 (by have h := hz.2; omega)) t ok).1
    simp only [bytes,List.cons_append,List.nil_append]
    refine ⟨⟨?_,safe⟩,?_⟩
    · refine fun _ => ?_
      refine ⟨hy,hz⟩
    · refine congrArg (fun b => b ++ render t) out

theorem wideUnit (c : Nat) (bound : c ≤ 1114111) (big : 128 ≤ c)
    (away : c < 53248 ∨ 57344 ≤ c) : Encodes (Flight.utf8 c) (Flight.escapeCp c) := by
  have outside : c < 55296 ∨ 57344 ≤ c := by
    cases away with
    | inl h => refine Or.inl (Nat.lt_trans h (by decide))
    | inr h => refine Or.inr h
  simp only [regularUtf c big outside,Flight.utf8,ite_eq_right (Nat.not_lt_of_ge big)]
  have empty : Encodes [] [] := by
    refine fun t ok => ?_
    refine ⟨ok,rfl⟩
  split
  · refine literalCons _ _ ?_ ?_ (contCons _ _ (continuation _) empty) <;>
        simp only [octet _ (by omega : 192 + c/64 < 256)] <;> omega
  · split
    · refine literalCons _ _ ?_ ?_ (contCons _ _ (continuation _) (contCons _ _ (continuation _) empty)) <;>
        simp only [octet _ (by omega : 224 + c/4096 < 256)] <;> omega
    · refine literalCons _ _ ?_ ?_ (contCons _ _ (continuation _)
        (contCons _ _ (continuation _) (contCons _ _ (continuation _) empty))) <;>
        simp only [octet _ (by omega : 240 + c/262144 < 256)] <;> omega

theorem narrowUnit (c : Nat) (small : c < 128) : Encodes (Flight.utf8 c) (Flight.escapeCp c) := by
  have e := octet c (Nat.lt_trans small (by decide))
  have ne : c.toUInt8.toNat ≠ 237 := by omega
  refine fun t ok => ?_
  simp only [Flight.utf8,ite_eq_left small,List.cons_append,List.nil_append]
  refine ⟨⟨?_,ok⟩,?_⟩
  · refine fun h => False.elim (ne h)
  · simp only [renderOne c.toUInt8 t ne,e,ite_eq_left small]

theorem codeUnit (c : Nat) (bound : c ≤ 1114111) : Encodes (Flight.utf8 c) (Flight.escapeCp c) := by
  cases Nat.lt_or_ge c 128 with
  | inl small => refine narrowUnit c small
  | inr big =>
    cases Nat.lt_or_ge c 53248 with
    | inl below => refine wideUnit c bound big (Or.inl below)
    | inr low =>
      cases Nat.lt_or_ge c 57344 with
      | inl high => refine edUnit c low high
      | inr above => refine wideUnit c bound big (Or.inr above)

theorem lawBytes (a : Row) (valid : Flight.wtf8Ok a = true) :
    Safe a ∧ render a = Flight.concatMap Flight.escapeCp (Flight.cps a) := by
  have lemmaAll : ∀ ps : List Nat, ps.all (fun c => decide (c ≤ 1114111)) = true →
      Encodes (Flight.concatMap Flight.utf8 ps) (Flight.concatMap Flight.escapeCp ps) := by
    refine List.rec (motive := fun ps : List Nat => ps.all (fun c => decide (c ≤ 1114111)) = true →
      Encodes (Flight.concatMap Flight.utf8 ps) (Flight.concatMap Flight.escapeCp ps)) ?_ ?_
    · refine fun _ t ok => ⟨ok,rfl⟩
    refine fun x xs ih h t ok => ?_
    simp only [List.all_cons,Bool.and_eq_true,decide_eq_true_eq] at h
    have ⟨safe,eq⟩ := ih h.2 t ok
    have ⟨both,head⟩ := codeUnit x h.1 _ safe
    simp only [Flight.concatMap,List.append_assoc]
    simp only [eq] at head
    refine ⟨both,head⟩
  simp only [Flight.wtf8Ok,Bool.and_eq_true,beq_iff_eq] at valid
  have h := lemmaAll (Flight.cps a) valid.1.1 [] True.intro
  simp only [valid.1.2,List.append_nil,render] at h
  refine h

end Quote
