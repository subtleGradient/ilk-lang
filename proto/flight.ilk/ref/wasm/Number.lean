namespace Decimal
open IlkLean.Wasm Lit
abbrev Bits := BitVec 64

theorem numDecoded : (decodeBody numBytes).getD [] = numBody :=
  ((Next.sameBody ((decodeBody numBytes).getD []) numBody).get (by decide +kernel)).down
def utoaBody := (decodeBody utoaBytes).getD []

def num : Func := ⟨[.i32,.i64],[.i32], [.i64,.i64,.i32,.i32,.i32,.i32,.i64,.i64,.i64,.i64,
  .i64,.i64,.i64,.i64,.i64,.i32,.i32,.i32,.i32,.i32,.f64],numBody⟩
def utoa : Func := ⟨[.i64,.i32],[.i32],[.i32,.i32,.i32,.i64],utoaBody⟩
def umulh : Func := ⟨[.i64,.i64],[.i64],List.replicate 6 .i64,(decodeBody umulhBytes).getD []⟩
def rop : Func := ⟨[.i64,.i64,.i64],[.i64],[.i64],(decodeBody ropBytes).getD []⟩
def stub : Func := ⟨[],[],[],[]⟩
def code := install ⟨[],[stub,stub,stub,utoa,umulh,rop,num],65536⟩ stub stub stub stub stub stub

theorem binding : install ⟨[],[stub,stub,stub,utoa,umulh,rop,{ num with body := (decodeBody numBytes).getD [] }],65536⟩
    stub stub stub stub stub stub = code := by
  simp only [numDecoded]; refine rfl

def mem : Mem := fun x =>
  if x < 200 then (pairsTable.getD x 0).toBitVec
  else if 288 ≤ x ∧ x < 347 then (litTable.getD (x-288) 0).toBitVec
  else if 1024 ≤ x ∧ x < 10896 then
    BitVec.ofNat 8 (((powersTable.getD ((x-1024)/512) []).getD ((x/16)%32) 0) / 256^(x%16))
  else 0
def trial (b : Bits) (fuel : Nat) := invoke code 13 [.i32 65536,.i64 b] ⟨[],[],[],mem,2⟩ fuel
def check (b : Bits) (fuel : Nat) : Bool :=
  let bs := Flight.numberText b.toNat
  match trial b fuel with
  | (.done [.i32 p] s, log) => p.toNat == 65536 + bs.length &&
      (List.range bs.length).all (fun j => (s.mem (65536+j)).toNat == Flight.byteAt bs j) &&
      log.all (fun w => (11776 ≤ w.addr && w.addr+w.len ≤ 11808) || (65536 ≤ w.addr && w.addr+w.len ≤ p.toNat))
  | _ => false

def mag (b : Bits) := b &&& 0x7fffffffffffffff
def inf : Bits := 0x7ff0000000000000

theorem mask (b k : Bits) (n : Nat) (value : k.toNat = 2^n-1)
    (low : ∀ j : Fin n, (2^n-1 : Nat).testBit j.val = true) :
    (b &&& k).toNat = b.toNat % 2^n := by
  refine Nat.eq_of_testBit_eq ?_
  refine fun i => ?_
  simp only [BitVec.toNat_and,value,Nat.testBit_and,Nat.testBit_mod_two_pow]
  cases Nat.lt_or_ge i n with
  | inl lt =>
    have bit : (2^n-1 : Nat).testBit i = true := low ⟨i,lt⟩
    simp [bit,lt]
  | inr ge =>
    have pos : 0 < 2^n := Nat.pow_pos (by decide)
    have bit : (2^n-1 : Nat).testBit i = false :=
      Nat.testBit_lt_two_pow (Nat.lt_of_lt_of_le (by omega : 2^n-1 < 2^n) (Nat.pow_le_pow_right (by decide) ge))
    simp [bit,Nat.not_lt_of_ge ge]

theorem magNat (b : Bits) : (mag b).toNat = b.toNat % 2^63 :=
  mask b 0x7fffffffffffffff 63 rfl (by decide +kernel)

theorem fields (b : Bits) : (mag b).toNat = Flight.expOf b.toNat * 2^52 + Flight.fracOf b.toNat := by
  simp only [magNat,Flight.expOf,Flight.fracOf]; omega

def retFrame (p : Word) (b : Bits) (pc : Nat) (ls : List Label) : Frame :=
  ⟨13,pc,[.i32 p,.i64 b,.i64 (mag b)] ++ (num.locals.drop 1).map ValTy.zero,ls,0,1⟩

def atNum (s : State) (p : Word) (b : Bits) (pc : Nat) (ls : List Label) (st : List Val) : State :=
  { s with frames := [retFrame p b pc ls], stack := st }

theorem nanRun (s : State) (p : Word) (b : Bits) (e : Flight.expOf b.toNat = 2047)
    (h : Flight.fracOf b.toNat ≠ 0) (bounds : fits s p 313 6 = true) :
    invoke code 13 [.i32 p,.i64 b] s 25 = finish s p 313 6 :=
  let a := atNum s p b 7 [] [.i32 (boolI32 (irel .geU (mag b) inf))]
  let t := atNum s p b 11 [⟨34,0,0⟩] [.i32 (boolI32 (irel .ne (mag b) inf))]
  let base : State := { s with stack := [], frames := [] }
  let frame := retFrame p b 16 [⟨18,0,0⟩,⟨34,0,0⟩]
  by
  have f := fields b
  have hi : inf.toNat = 0x7ff0000000000000 := rfl
  have ge : irel .geU (mag b) inf = true := by simp only [irel]; refine decide_eq_true (by omega)
  have ne : irel .ne (mag b) inf = true := by
    simp only [irel]; refine decide_eq_true ?_; refine fun eq => ?_
    have bad := congrArg BitVec.toNat eq; omega
  have x : invoke code 13 [.i32 p,.i64 b] s 25 = runGo code 18 a [] := rfl
  have y : runGo code 18 a [] = runGo code 14 t [] := by
    simp only [a,ge]; refine rfl
  have z : runGo code 14 t [] = finish s p 313 6 := by
    simp only [t,ne]
    have copy := internal ⟨[],[stub,stub,stub,utoa,umulh,rop,num],65536⟩ stub stub stub stub stub stub
      base frame p 313 6 1 [] bounds
    refine Eq.trans (b := runGo code 9 (active base frame p 313 6 0) []) rfl ?_
    refine Eq.trans copy rfl
  refine Eq.trans x (Eq.trans y z)

theorem nanText (s : State) (p : Word) (b : Bits) (e : Flight.expOf b.toNat = 2047)
    (h : Flight.fracOf b.toNat ≠ 0) (bounds : fits s p 313 6 = true)
    (table : holds s.mem 313 (IlkLean.Linux.ascii "\"$NaN\"")) :
    emitted p (Flight.numberText b.toNat) (invoke code 13 [.i32 p,.i64 b] s 25) := by
  simp only [nanRun s p b e h bounds,Flight.numberText,ite_eq_left e,ite_eq_left h]
  have out := emit ⟨[],[stub,stub,stub,utoa,umulh,rop,num],65536⟩ stub stub stub stub stub stub
    s p 313 6 _ rfl bounds table
  simp only [Lit.run,bounds,ite_true] at out
  refine out

theorem negZero : check 0x8000000000000000 40 = true := by decide +kernel
theorem one : check 0x3ff0000000000000 100 = true := by decide +kernel
theorem big : check 0x433fffffffffffff 450 = true := by decide +kernel
theorem posZero : check 0 40 = true := by decide +kernel
theorem posInf : check 0x7ff0000000000000 40 = true := by decide +kernel
theorem negInf : check 0xfff0000000000000 40 = true := by decide +kernel
theorem payload : check 0xfff0000000000001 25 = true := by decide +kernel
theorem negative : check 0xc024000000000000 120 = true := by decide +kernel
theorem splitLow : check 0x4197d783fc000000 300 = true := by decide +kernel
theorem splitHigh : check 0x4197d78400000000 300 = true := by decide +kernel

-- A normal binary64 with nonpositive exponent and no discarded mantissa bits.
def Exact (b : Bits) (n : Nat) := 1023 ≤ Flight.expOf b.toNat ∧ Flight.expOf b.toNat ≤ 1075 ∧
  Flight.mantOf b.toNat = n * 2^(1075-Flight.expOf b.toNat)

theorem layout (b : Bits) : f64Exp (mag b) = Flight.expOf b.toNat ∧
    f64Frac (mag b) = Flight.fracOf b.toNat ∧ f64Sign (mag b) = false := by
  simp only [f64Exp,f64Frac,f64Sign,magNat,Flight.expOf,Flight.fracOf]
  refine ⟨by omega,by omega,decide_eq_false (by omega)⟩

theorem exactTrunc (b : Bits) (n : Nat) (ok : Exact b n) :
    f64Trunc (mag b) = mag b ∧ f64TruncU64 (mag b) = some (BitVec.ofNat 64 n) := by
  have ⟨low,high,eq⟩ := ok
  have ⟨e,f,sign⟩ := layout b
  have nz : Flight.expOf b.toNat ≠ 0 := by omega
  simp only [Flight.mantOf,ite_eq_right nz] at eq
  have finite : decide (Flight.expOf b.toNat = 2047) = false := decide_eq_false (by omega)
  have clear : (mag b).toNat / 2^(1075-Flight.expOf b.toNat) * 2^(1075-Flight.expOf b.toNat) = (mag b).toNat := by
    have div : 2^(1075-Flight.expOf b.toNat) ∣ 2^52 := Nat.pow_dvd_pow 2 (by omega)
    have mant : 2^(1075-Flight.expOf b.toNat) ∣ Flight.fracOf b.toNat + 2^52 :=
      ⟨n,Eq.trans eq (Nat.mul_comm _ _)⟩
    have frac := (Nat.dvd_add_iff_left div).mpr mant
    refine Nat.div_mul_cancel ?_
    simp only [fields]; refine Nat.dvd_add (Nat.dvd_mul_left_of_dvd div _) frac
  simp only [f64Trunc,f64TruncU64,f64IsNaN,e,f,finite,Bool.false_and,Bool.or_self,sign,
    Bool.false_eq_true,ite_false,ite_eq_right (Nat.not_lt_of_ge low),ite_eq_right (by omega : ¬ Flight.expOf b.toNat ≥ 1087),clear]
  cases Decidable.em (Flight.expOf b.toNat ≥ 1075) with
  | inl ge =>
    have same : Flight.expOf b.toNat = 1075 := by omega
    simp only [same,Nat.sub_self,Nat.pow_zero,Nat.mul_one] at eq
    simp only [eq,same,Nat.sub_self,Nat.pow_zero,Nat.mul_one]
    refine ⟨rfl,rfl⟩
  | inr lt =>
    simp only [ite_eq_right lt,eq,Nat.mul_div_cancel _ (Nat.pow_pos (by decide : 0 < 2))]
    simp only [BitVec.ofNat_toNat,BitVec.setWidth_eq]; refine ⟨True.intro,True.intro⟩

def gate (x : Bits) := boolI32 (f64Lt x 0x4340000000000000) &&& boolI32 (f64Eq (f64Trunc x) x)

theorem fast (b : Bits) (n : Nat) (ok : Exact b n) : gate (mag b) = 1 := by
  have ⟨e,_,sign⟩ := layout b
  have high := ok.2.1
  have frac : Flight.fracOf b.toNat < 2^52 := Nat.mod_lt _ (by decide)
  have lt : f64Key (mag b) < f64Key 0x4340000000000000 := by
    have max : f64Key 0x4340000000000000 = 4845873199050653696 := rfl
    simp only [max]
    simp only [f64Key,sign,Bool.false_eq_true,ite_false,f64Mag,fields]; omega
  have no : f64IsNaN (mag b) = false := by
    simp only [f64IsNaN,e,decide_eq_false (by omega : Flight.expOf b.toNat ≠ 2047),Bool.false_and]
  simp only [gate,(exactTrunc b n ok).1,f64Lt,f64Eq,no,decide_eq_true lt]
  refine rfl

-- After sign handling, PC 67 reinterprets the absolute bits. Keep the
-- continuation frames and the prior store history abstract.
def point (s : State) (p : Word) (b : Bits) (pc : Nat) (st : List Val)
    (c : Bits := 0) (q : Word := 0) (ls : List Label := []) : State :=
  { s with stack := st, frames := ⟨13,pc,[.i32 p,.i64 b,.i64 (mag b),.i64 c,.i32 q] ++
    (List.replicate 3 (.i32 0) ++ List.replicate 9 (.i64 0) ++ List.replicate 5 (.i32 0) ++
    [.f64 (if pc ≤ 67 then 0 else mag b)]),ls,0,1⟩ :: s.frames }

-- A straight-line, store-free run accumulates one empty log per step.
def quiet : Nat → List Store → List Store
  | 0, log => log
  | n+1, log => quiet n (log ++ [])

theorem unpad (n : Nat) (log : List Store) : quiet n log = log := by
  refine Nat.rec (motive := fun k => ∀ xs, quiet k xs = xs) ?_ ?_ n log
  · refine fun _ => rfl
  · refine fun k ih xs => ?_; simp only [quiet,ih,List.append_nil]

theorem testGate (s : State) (p : Word) (b : Bits) (fuel : Nat) (log : List Store) :
    runGo code (fuel+11) (point s p b 67 []) log =
    runGo code fuel (point s p b 78 [.i32 (gate (mag b))]) log := by
  have h : runGo code (fuel+11) (point s p b 67 []) log =
      runGo code fuel (point s p b 78 [.i32 (gate (mag b))])
        (quiet 11 log) := rfl
  simp only [unpad] at h; refine h

theorem conversion (s : State) (p : Word) (b : Bits) : step code (point s p b 80 [.f64 (mag b)] 0 0 [⟨92,0,0⟩]) =
      match f64TruncU64 (mag b) with
      | some v => Outcome.next (point s p b 81 [.i64 v] 0 0 [⟨92,0,0⟩]) []
      | none => .trap "invalid conversion to integer" := rfl

theorem toDigits (s : State) (p : Word) (b : Bits) (n fuel : Nat) (log : List Store) (ok : Exact b n) :
    runGo code (fuel+15) (point s p b 67 []) log =
    runGo code fuel (point s p b 82 [.i32 11808,.i64 (BitVec.ofNat 64 n)] 0 0 [⟨92,0,0⟩]) log := by
  have conv := conversion s p b
  have h := testGate s p b (fuel+4) log
  simp only [fast b n ok] at h
  refine Eq.trans h ?_
  simp only [(exactTrunc b n ok).2] at conv
  refine Eq.trans (b := runGo code (fuel+2) (point s p b 80 [.f64 (mag b)] 0 0 [⟨92,0,0⟩]) ((log++[])++[])) rfl ?_
  have push : step code (point s p b 81 [.i64 (BitVec.ofNat 64 n)] 0 0 [⟨92,0,0⟩]) =
      Outcome.next (point s p b 82 [.i32 11808,.i64 (BitVec.ofNat 64 n)] 0 0 [⟨92,0,0⟩]) [] := rfl
  simp only [runGo,conv,push,List.append_nil]

theorem fallback (s : State) (p : Word) (b : Bits) (fuel : Nat) (log : List Store) (miss : gate (mag b) = 0) :
    runGo code (fuel+12) (point s p b 67 []) log = runGo code fuel (point s p b 92 []) log := by
  have h := testGate s p b (fuel+1) log
  simp only [miss] at h
  refine Eq.trans h (Eq.trans (b := runGo code fuel (point s p b 92 []) (log++[])) rfl ?_)
  simp only [List.append_nil]
-- At nonnegative decimal powers every candidate is integral. In units
-- of 2^(e-2) adjacent integers are at least four apart, beyond both
-- rounding endpoints (including the asymmetric power-of-two case).
theorem integerRound (m x s : Nat) (e p : Int) (neg : e ≤ 0) (pos : 0 ≤ p)
    (nz : 0 < x) (eq : m = x * Flight.pow2 (-e)) :
    Flight.roundsTo m e s p = decide (s * Flight.pow10 p = x) := by
  have den : 0 < Flight.pow2 (-e) := Nat.pow_pos (by decide)
  have scale : Flight.pow2 (-(e-2)) = Flight.pow2 (-e) * 4 := by
    have add : (-(e-2)).toNat = (-e).toNat + 2 := by omega
    simp only [Flight.pow2,add,Nat.pow_add]
  have one : Flight.pow2 (e-2) = 1 := by
    simp only [Flight.pow2,show (e-2).toNat = 0 from by omega]
  have ten : Flight.pow10 (-p) = 1 := by
    simp only [Flight.pow10,show (-p).toNat = 0 from by omega]
  have gt : 0 < m := Eq.symm eq ▸ Nat.mul_pos nz den
  simp only [Flight.roundsTo,Flight.cmpScaled,scale,one,ten,Nat.mul_one,← Nat.mul_assoc]
  have narrow : 4*m-2 ≤ 4*m-1 ∧ 4*m-1 < 4*m := ⟨by omega,by omega⟩
  have wide : 4*m-2 ≤ 4*m-2 ∧ 4*m-2 < 4*m := ⟨by omega,by omega⟩
  have lo : 4*m-2 ≤ (if m = 2^52 ∧ e > -1074 then 4*m-1 else 4*m-2) ∧
      (if m = 2^52 ∧ e > -1074 then 4*m-1 else 4*m-2) < 4*m := by
    cases Decidable.em (m = 2^52 ∧ e > -1074) with
    | inl h => simp only [ite_eq_left h]; refine narrow
    | inr h => simp only [ite_eq_right h]; refine wide
  have law : ∀ l : Nat, 4*m-2 ≤ l → l < 4*m →
      ((compare (s*Flight.pow10 p*Flight.pow2 (-e)*4) l == .gt ||
        (m%2 == 0 && compare (s*Flight.pow10 p*Flight.pow2 (-e)*4) l == .eq)) &&
       (compare (s*Flight.pow10 p*Flight.pow2 (-e)*4) (4*m+2) == .lt ||
        (m%2 == 0 && compare (s*Flight.pow10 p*Flight.pow2 (-e)*4) (4*m+2) == .eq))) =
      decide (s*Flight.pow10 p = x) := by
    refine fun l lower upper => ?_
    cases Nat.lt_trichotomy (s*Flight.pow10 p) x with
    | inl lt =>
      have small := Nat.mul_lt_mul_of_pos_right lt den
      simp only [Nat.compare_eq_lt.mpr (by omega : s*Flight.pow10 p*Flight.pow2 (-e)*4 < l),
        decide_eq_false (Nat.ne_of_lt lt)]
      simp
    | inr other =>
      cases other with
      | inl same =>
        simp only [same,← eq,Nat.compare_eq_gt.mpr (by omega : m*4 > l),
          Nat.compare_eq_lt.mpr (by omega : m*4 < 4*m+2)]
        simp
      | inr big =>
        have large := Nat.mul_lt_mul_of_pos_right big den
        simp only [Nat.compare_eq_gt.mpr (by omega : s*Flight.pow10 p*Flight.pow2 (-e)*4 > 4*m+2),
          decide_eq_false (Nat.ne_of_gt big)]
        simp
  refine law _ lo.1 lo.2
-- Preserve the decimal value across the law's trailing-zero removal.
def Represents (x : Nat) (sn : Nat × Int) := 0 < sn.1 ∧ (Flight.ndigits sn.1 : Int) ≤ sn.2 ∧
  sn.1 * Flight.pow10 (sn.2 - Flight.ndigits sn.1) = x

def adjusted (sp : Nat × Int) := (sp.1,sp.2 + (Flight.ndigits sp.1 : Int))

theorem stripped (fuel s : Nat) (p : Int) (pos : 0 ≤ p) (nz : 0 < s) :
    Represents (s * Flight.pow10 p) (adjusted (Flight.stripZeros fuel s p)) := by
  refine Nat.rec (motive := fun k => ∀ a q, 0 ≤ q → 0 < a →
    Represents (a * Flight.pow10 q) (adjusted (Flight.stripZeros k a q)))
    ?_ ?_ fuel s p pos nz
  · refine fun a q h n => ?_
    simp only [adjusted,Flight.stripZeros,Represents,Int.add_sub_cancel]
    refine ⟨n,by omega,True.intro⟩
  · refine fun k ih a q h n => ?_
    cases Decidable.em (a%10 = 0 ∧ a > 0) with
    | inr no =>
      simp only [adjusted,Flight.stripZeros,ite_eq_right no,Represents,Int.add_sub_cancel]
      refine ⟨n,by omega,True.intro⟩
    | inl yes =>
      have d := yes.1
      have mul : a/10 * 10 = a := by omega
      have next : (a/10)*Flight.pow10 (q+1) = a*Flight.pow10 q := by
        have add : (q+1).toNat = q.toNat+1 := by omega
        simp only [Flight.pow10,add,Nat.pow_succ,Nat.mul_comm (10^q.toNat) 10,← Nat.mul_assoc,mul]
      simp only [adjusted,Flight.stripZeros,ite_eq_left yes,← next]
      refine ih _ _ (by omega) (by omega)

theorem search (m x fuel k : Nat) (e n : Int) (neg : e ≤ 0) (nz : 0 < x)
    (eq : m = x * Flight.pow2 (-e)) (start : k ≤ n) (enough : n < (k : Int)+fuel) :
    Represents x (Flight.shortestAux m e m (Flight.pow2 (-e)) n fuel k) := by
  refine Nat.rec (motive := fun f => ∀ j : Nat, (j : Int) ≤ n → n < (j : Int)+f →
    Represents x (Flight.shortestAux m e m (Flight.pow2 (-e)) n f j)) ?_ ?_ fuel k start enough
  · refine fun j lo hi => ?_; have z : (Nat.zero : Nat) = 0 := rfl; refine False.elim (by omega)
  · refine fun f ih j lo hi => ?_
    have pos : 0 ≤ n-j := by omega
    have ten : Flight.pow10 (-(n-j)) = 1 := by
      simp only [Flight.pow10,show (-(n-j)).toNat = 0 from by omega]
    have den : 0 < Flight.pow2 (-e) := Nat.pow_pos (by decide)
    have unit : 0 < Flight.pow10 (n-j) := Nat.pow_pos (by decide)
    simp only [Flight.shortestAux,ten,Nat.mul_one,integerRound m x _ e (n-j) neg pos nz eq]
    have step : ∀ v : Nat, v = m / (Flight.pow2 (-e)*Flight.pow10 (n-j)) →
        (v+1)*Flight.pow10 (n-j) ≠ x := by
      refine fun v hv same => ?_
      have full : m = (v+1)*(Flight.pow2 (-e)*Flight.pow10 (n-j)) := by
        refine Eq.trans eq ?_
        simp only [← same,Nat.mul_assoc,Nat.mul_comm (Flight.pow10 (n-j)) (Flight.pow2 (-e))]
      simp only [full,Nat.mul_div_cancel _ (Nat.mul_pos den unit)] at hv; omega
    have bad := step _ rfl
    simp only [decide_eq_false bad,Bool.and_false,Bool.false_eq_true,ite_false]
    cases Decidable.em (m / (Flight.pow2 (-e)*Flight.pow10 (n-j)) * Flight.pow10 (n-j) = x) with
    | inl same =>
      have good : 0 < m / (Flight.pow2 (-e)*Flight.pow10 (n-j)) := by
        have pp : 0 < m / (Flight.pow2 (-e)*Flight.pow10 (n-j)) * Flight.pow10 (n-j) := same.symm ▸ nz
        refine (Nat.pos_of_mul_pos_right pp)
      simp only [decide_eq_true same,decide_eq_true good,Bool.and_self,ite_true]
      have res := stripped 20 _ _ pos good
      simp only [same] at res; refine res
    | inr no =>
      have lt : (j : Int) < n := by
        cases Int.lt_or_eq_of_le lo with
        | inl h => refine h
        | inr same =>
          have one : Flight.pow10 (n-j) = 1 := by simp only [← same,Int.sub_self]; refine rfl
          simp only [one,Nat.mul_one,eq,Nat.mul_div_cancel _ den] at no
          refine False.elim (no True.intro)
      simp only [decide_eq_false no,Bool.and_false,Bool.false_eq_true,ite_false]
      refine ih (j+1) (by omega) (by omega)
theorem width (k x f : Nat) (small : x < 10^k) (fuel : k ≤ f) (nonzero : 0 < x) :
    Flight.decAux (f+1) x = Flight.decAux f x ∧
    1 ≤ (Flight.decAux f x).length ∧ (Flight.decAux f x).length ≤ k := by
  refine Nat.rec (motive := fun i => ∀ a r : Nat, a < 10^i → i ≤ r → 0 < a →
    Flight.decAux (r+1) a = Flight.decAux r a ∧
    1 ≤ (Flight.decAux r a).length ∧ (Flight.decAux r a).length ≤ i) ?_ ?_ k x f small fuel nonzero
  · refine fun a r h _ n => ?_; simp only [Nat.pow_zero] at h; refine False.elim (by omega)
  · refine fun i ih a r h bound n => ?_
    cases r with
    | zero => cases bound
    | succ r =>
      cases Decidable.em (a < 10) with
      | inl lt =>
        simp only [Flight.decAux,ite_eq_left lt,List.length_singleton]
        refine ⟨True.intro,by omega,by omega⟩
      | inr big =>
        simp only [Nat.pow_succ] at h
        have ⟨same,lo,hi⟩ := ih (a/10) r (by omega) (by omega) (by omega)
        have step : ∀ t, Flight.decAux (t+1) a = Flight.decAux t (a/10) ++ [(48+a%10).toUInt8] := by
          refine fun t => ?_; simp only [Flight.decAux,ite_eq_right big]
        simp only [step,same,List.length_append,List.length_singleton]
        refine ⟨True.intro,by omega,by omega⟩

theorem pad (s k : Nat) (nz : 0 < s) (small : s * 10^k < 10^16) :
    Flight.dec (s*10^k) = Flight.dec s ++ Flight.zeros k := by
  refine Nat.rec (motive := fun i => s*10^i < 10^16 → Flight.dec (s*10^i) = Flight.dec s ++ Flight.zeros i)
    ?_ ?_ k small
  · refine fun _ => ?_; simp only [Nat.pow_zero,Nat.mul_one,Flight.zeros,List.append_nil]
  · refine fun i ih h => ?_
    simp only [Nat.pow_succ,← Nat.mul_assoc] at h ⊢
    have pos := Nat.mul_pos nz (Nat.pow_pos (by decide : 0 < 10) (n := i))
    have eq := (width 16 (s*10^i) 399 (by omega) (by decide) pos).1
    have step : Flight.dec (s*10^i*10) = Flight.dec (s*10^i) ++ [48] := by
      have big : ¬ s*10^i*10 < 10 := by omega
      have head : ∀ j, Flight.decAux (j+1) (s*10^i*10) = Flight.decAux j (s*10^i) ++ [48] := by
        refine fun j => ?_
        simp only [Flight.decAux,ite_eq_right big,Nat.mul_div_cancel _ (by decide : 0 < 10),Nat.mul_mod_left]
        refine rfl
      refine Eq.trans (head 399) (congrArg (fun xs => xs ++ [48]) eq.symm)
    have tail : ∀ j, Flight.zeros j ++ [48] = Flight.zeros (j+1) := by
      refine Nat.rec rfl ?_
      refine fun j prev => ?_; refine congrArg (List.cons 48) prev
    simp only [step,ih (by omega),List.append_assoc,tail]

theorem rendered (x : Nat) (sn : Nat × Int) (small : x < 10^16) (rep : Represents x sn) :
    Flight.toStringPos sn.1 sn.2 = Flight.dec x := by
  have ⟨nz,lo,eq⟩ := rep
  have digits := pad sn.1 (sn.2 - Flight.ndigits sn.1).toNat nz (Eq.symm eq ▸ small)
  have val : sn.1 * 10^(sn.2 - Flight.ndigits sn.1).toNat = x := eq
  simp only [val] at digits
  have n : 0 < x := eq ▸ Nat.mul_pos nz (Nat.pow_pos (by decide))
  have len : (Flight.dec x).length ≤ 16 := (width 16 x 400 small (by decide) n).2.2
  have z : ∀ i, (Flight.zeros i).length = i := by
    refine Nat.rec rfl ?_
    refine fun i ih => ?_; simp only [Flight.zeros,List.length_cons,ih]
  simp only [digits,List.length_append,z,Flight.ndigits] at len
  simp only [Flight.ndigits] at lo
  have cond : ((Flight.dec sn.1).length : Int) ≤ sn.2 ∧ sn.2 ≤ 21 := ⟨lo,by omega⟩
  simp only [Flight.toStringPos,ite_eq_left cond]; refine digits.symm

theorem integerLaw (b : Bits) (x : Nat) (ok : Exact b x) :
    Flight.numberText b.toNat = (if Flight.signOf b.toNat = 1 then [45] else []) ++ Flight.dec x := by
  have ⟨low,high,eq⟩ := ok
  have ne : Flight.expOf b.toNat ≠ 0 := by omega
  have frac : Flight.fracOf b.toNat < 2^52 := Nat.mod_lt _ (by decide)
  have span : 0 < Flight.mantOf b.toNat ∧ Flight.mantOf b.toNat < 2^53 := by
    simp only [Flight.mantOf,ite_eq_right ne]; refine ⟨by omega,by omega⟩
  have neg : Flight.exp2Of b.toNat ≤ 0 := by simp only [Flight.exp2Of,ite_eq_right ne]; omega
  have sh : (-(Flight.exp2Of b.toNat)).toNat = 1075-Flight.expOf b.toNat := by
    simp only [Flight.exp2Of,ite_eq_right ne]; omega
  have exact : Flight.mantOf b.toNat = x * Flight.pow2 (-Flight.exp2Of b.toNat) := by
    simp only [Flight.pow2,sh]; refine eq
  have den : 0 < Flight.pow2 (-Flight.exp2Of b.toNat) := Nat.pow_pos (by decide)
  have nz : 0 < x := Nat.pos_of_mul_pos_right (exact ▸ span.1)
  have small : x < 10^16 := by have le := Nat.mul_le_mul_left x den; omega
  have digits : 1 ≤ Flight.ndigits x ∧ Flight.ndigits x ≤ 16 := (width 16 x 400 small (by decide) nz).2
  have rep := search _ x 17 1 _ (Flight.ndigits x) neg nz exact (by omega) (by omega)
  have one : Flight.pow2 (Flight.exp2Of b.toNat) = 1 := by
    simp only [Flight.pow2,show (Flight.exp2Of b.toNat).toNat = 0 from by omega]
  have size : Flight.intDigits (Flight.mantOf b.toNat) (Flight.pow2 (-Flight.exp2Of b.toNat)) = Flight.ndigits x := by
    have le := Nat.mul_le_mul_right (Flight.pow2 (-Flight.exp2Of b.toNat)) nz
    simp only [Flight.intDigits,exact,ite_eq_left (by omega : x*Flight.pow2 (-Flight.exp2Of b.toNat) ≥ Flight.pow2 (-Flight.exp2Of b.toNat)),Nat.mul_div_cancel _ den]
  simp only [Flight.numberText,ite_eq_right (by omega : Flight.expOf b.toNat ≠ 2047),
    ite_eq_right (Nat.ne_of_gt span.1),Flight.shortest,one,Nat.mul_one,size,rendered x _ small rep]
-- Schubfach witnesses: nonintegral, asymmetric boundary at 2^53,
-- least subnormal and largest finite. Compare to the search, not V8.
theorem tenth : check 0x3fb999999999999a 1400 = true := by decide +kernel
theorem limit : check 0x4340000000000000 1600 = true := by decide +kernel
theorem tiny : check 1 1400 = true := by decide +kernel
theorem huge : check 0x7fefffffffffffff 1600 = true := by decide +kernel
def biased (b : Bits) := ((mag b) >>> 52).setWidth 32
def fraction (b : Bits) := mag b &&& 0xfffffffffffff

theorem biasedNat (b : Bits) : (biased b).toNat = Flight.expOf b.toNat := by
  simp only [biased,BitVec.toNat_setWidth,BitVec.toNat_ushiftRight,Nat.shiftRight_eq_div_pow,magNat,Flight.expOf]
  omega

theorem fracNat (b : Bits) : (fraction b).toNat = Flight.fracOf b.toNat := by
  refine Eq.trans (b := f64Frac (mag b)) ?_ (layout b).2.1
  refine mask (mag b) 0xfffffffffffff 52 rfl (by decide +kernel)

theorem unpack (s : State) (p : Word) (b : Bits) (fuel : Nat) (log : List Store) :
    runGo code (fuel + (if Flight.expOf b.toNat = 0 then 14 else 20)) (point s p b 92 []) log =
    runGo code fuel (point s p b 115 [] (BitVec.ofNat 64 (Flight.mantOf b.toNat))
      (BitVec.ofInt 32 (Flight.exp2Of b.toNat))) log :=
  let branch := point s p b 102 [.i32 (biased b)] (fraction b) (biased b)
  by
  have enter : ∀ f, runGo code (f+10) (point s p b 92 []) log = runGo code f branch log := by
    refine fun f => ?_
    refine Eq.trans (b := runGo code f branch (quiet 10 log)) rfl ?_
    simp only [unpad]
  have zero : (0 : Word).toNat = 0 := rfl
  cases Decidable.em (Flight.expOf b.toNat = 0) with
  | inl sub =>
    have z : biased b = 0 := BitVec.eq_of_toNat_eq (Eq.trans (biasedNat b) sub)
    have fr : BitVec.ofNat 64 (Flight.fracOf b.toNat) = fraction b := by
      simp only [← fracNat,BitVec.ofNat_toNat,BitVec.setWidth_eq]
    simp only [Flight.mantOf,Flight.exp2Of,ite_eq_left sub]
    refine Eq.trans (enter (fuel+4)) ?_
    simp only [branch,z,fr]
    refine Eq.trans (b := runGo code fuel (point s p b 115 [] (fraction b) (-1074)) (quiet 4 log)) rfl ?_
    simp only [unpad]; refine rfl
  | inr normal =>
    have nz : biased b ≠ 0 := by
      refine fun h => ?_; have bad := biasedNat b; simp only [h,zero] at bad; refine normal bad.symm
    have start : step code branch = if biased b ≠ 0 then
        Outcome.next (point s p b 103 [] (fraction b) (biased b) [⟨115,0,0⟩]) [] else
        Outcome.next (point s p b 112 [] (fraction b) (biased b) [⟨115,0,0⟩]) [] := rfl
    have c : fraction b ||| 0x10000000000000 = BitVec.ofNat 64 (Flight.mantOf b.toNat) := by
      have small : Flight.fracOf b.toNat < 2^52 := Nat.mod_lt _ (by decide)
      have k : (0x10000000000000 : Bits).toNat = 2^52 := rfl
      refine BitVec.eq_of_toNat_eq ?_
      simp only [BitVec.toNat_or,fracNat,k,Nat.or_two_pow_eq_add_of_lt small,Flight.mantOf,
        ite_eq_right normal,BitVec.toNat_ofNat]; omega
    have q : biased b - 1075 = BitVec.ofInt 32 (Flight.exp2Of b.toNat) := by
      have k : (1075 : Word).toNat = 1075 := rfl
      refine BitVec.eq_of_toNat_eq ?_
      simp only [Flight.exp2Of,ite_eq_right normal,BitVec.toNat_sub,k,biasedNat,BitVec.toNat_ofInt]; omega
    have tail : runGo code (fuel+9) (point s p b 103 [] (fraction b) (biased b) [⟨115,0,0⟩]) log =
        runGo code fuel (point s p b 115 [] (fraction b ||| 0x10000000000000) (biased b - 1075)) (quiet 9 log) := rfl
    simp only [ite_eq_right normal]
    refine Eq.trans (enter (fuel+10)) ?_
    simp only [c,q,unpad] at tail
    refine Eq.trans ?_ tail
    simp only [runGo,start,ite_eq_left nz,List.append_nil]
-- Dispatch through the sign store. At entry the caller has already
-- consumed the arguments; no live operands sit below the result.
def entry (s : State) (p : Word) (b : Bits) : State :=
  { s with frames := ⟨13,0,[.i32 p,.i64 b] ++ num.locals.map ValTy.zero,[],0,1⟩ :: s.frames,stack := [] }

def signed (s : State) (p : Word) (b : Bits) : State :=
  if Flight.signOf b.toNat = 1 then point { s with mem := writeBytes s.mem p.toNat 1 45 } (p+1) b 67 []
  else point s p b 67 []

theorem finite (s : State) (p : Word) (b : Bits) (fuel : Nat) (log : List Store)
    (finiteExp : Flight.expOf b.toNat < 2047) (nz : Flight.mantOf b.toNat ≠ 0)
    (room : inBounds s p.toNat 1 = true) :
    runGo code (fuel + (if Flight.signOf b.toNat = 1 then 23 else 15)) (entry s p b) log =
    runGo code fuel (signed s p b) (if Flight.signOf b.toNat = 1 then log ++ [⟨p.toNat,1⟩] else log) :=
  let a := point s p b 7 [.i32 (boolI32 (irel .geU (mag b) inf))]
  let z := point s p b 36 [.i32 (boolI32 (decide (mag b = 0)))]
  let t := point s p b 58 [.i32 (boolI32 (irel .ltS b 0))]
  by
  have hi : inf.toNat = 0x7ff0000000000000 := rfl
  have f := fields b
  have frac : Flight.fracOf b.toNat < 2^52 := Nat.mod_lt _ (by decide)
  have ge : irel .geU (mag b) inf = false := by simp only [irel]; refine decide_eq_false (by omega)
  have ne : mag b ≠ 0 := by
    refine fun h => ?_
    have zero : (0 : Bits).toNat = 0 := rfl
    simp only [h,zero] at f
    have e : Flight.expOf b.toNat = 0 := by omega
    simp only [Flight.mantOf,ite_eq_left e] at nz; refine nz (by omega)
  have sign : irel .ltS b 0 = decide (Flight.signOf b.toNat = 1) := by
    have zero : (0 : Bits).toInt = 0 := rfl
    simp only [irel,zero,Flight.signOf]
    simp only [BitVec.toInt]
    refine decide_eq_decide.mpr ?_
    cases Decidable.em (2 * b.toNat < 2^64) with
    | inl h => simp only [ite_eq_left h]; refine ⟨by omega,by omega⟩
    | inr h => simp only [ite_eq_right h]; refine ⟨by omega,by omega⟩
  have path : ∀ k, runGo code (k+14) (entry s p b) log = runGo code k t log := by
    refine fun k => ?_
    have x : runGo code (k+14) (entry s p b) log = runGo code (k+7) a (quiet 7 log) := rfl
    have y : runGo code (k+7) a log = runGo code (k+4) z (quiet 3 log) := by
      simp only [a,ge]; refine rfl
    have last : runGo code (k+4) z log = runGo code k t (quiet 4 log) := by
      simp only [z,decide_eq_false ne]; refine rfl
    simp only [unpad] at x y last
    refine Eq.trans x (Eq.trans y last)
  cases Decidable.em (Flight.signOf b.toNat = 1) with
  | inr pos =>
    simp only [signed,ite_eq_right pos]
    refine Eq.trans (path (fuel+1)) ?_
    simp only [t,sign,decide_eq_false pos]
    refine Eq.trans (b := runGo code fuel (point s p b 67 []) (log++[])) rfl ?_
    simp only [List.append_nil]
  | inl neg =>
    simp only [signed,ite_eq_left neg]
    refine Eq.trans (path (fuel+9)) ?_
    simp only [t,sign,decide_eq_true neg]
    have store : step code (point s p b 61 [.i32 45,.i32 p] 0 0 [⟨67,0,0⟩]) =
        if inBounds s p.toNat 1 then Outcome.next
          (point { s with mem := writeBytes s.mem p.toNat 1 45 } p b 62 [] 0 0 [⟨67,0,0⟩]) [⟨p.toNat,1⟩]
        else .trap "out of bounds store" := rfl
    have tail : runGo code (fuel+5) (point { s with mem := writeBytes s.mem p.toNat 1 45 } p b 62 [] 0 0 [⟨67,0,0⟩])
        (log ++ [⟨p.toNat,1⟩]) = runGo code fuel (point { s with mem := writeBytes s.mem p.toNat 1 45 } (p+1) b 67 [])
          (quiet 5 (log ++ [⟨p.toNat,1⟩])) := rfl
    refine Eq.trans (b := runGo code (fuel+6) (point s p b 61 [.i32 45,.i32 p] 0 0 [⟨67,0,0⟩]) (quiet 3 log)) rfl ?_
    simp only [unpad] at tail ⊢
    refine Eq.trans ?_ tail
    simp only [runGo,store,room,ite_true]
-- The caller's local 19 is still zero. $utoa writes backwards into
-- scratch; its returned pointer will be assigned at PC 83.
def digitsEntry (s : State) (p : Word) (b : Bits) (x : Nat) : State :=
  let caller := point s p b 83 [] 0 0 [⟨92,0,0⟩]
  { caller with frames := ⟨10,0,[.i64 (BitVec.ofNat 64 x),.i32 11808] ++ utoa.locals.map ValTy.zero,[],0,1⟩ :: caller.frames }

theorem exactEntry (s : State) (p : Word) (b : Bits) (x fuel : Nat) (log : List Store)
    (ok : Exact b x) (room : inBounds s p.toNat 1 = true) :
    Flight.numberText b.toNat = (if Flight.signOf b.toNat = 1 then [45] else []) ++ Flight.dec x ∧
    runGo code (fuel + (if Flight.signOf b.toNat = 1 then 39 else 31)) (entry s p b) log =
      if Flight.signOf b.toNat = 1 then
        runGo code fuel (digitsEntry { s with mem := writeBytes s.mem p.toNat 1 45 } (p+1) b x) (log ++ [⟨p.toNat,1⟩])
      else runGo code fuel (digitsEntry s p b x) log := by
  refine ⟨integerLaw b x ok,?_⟩
  have low := ok.1
  have high := ok.2.1
  have nz : Flight.mantOf b.toNat ≠ 0 := by
    simp only [Flight.mantOf,ite_eq_right (by omega : Flight.expOf b.toNat ≠ 0)]; omega
  have start := finite s p b (fuel+16) log (by omega) nz room
  have digits : ∀ a q xs, runGo code (fuel+16) (point a q b 67 []) xs = runGo code fuel (digitsEntry a q b x) xs := by
    refine fun a q xs => ?_
    refine Eq.trans (toDigits a q b x (fuel+1) xs ok) ?_
    refine Eq.trans (b := runGo code fuel (digitsEntry a q b x) (xs++[])) rfl ?_
    simp only [List.append_nil]
  cases Decidable.em (Flight.signOf b.toNat = 1) with
  | inl h => simp only [signed,ite_eq_left h,digits] at start ⊢; refine start
  | inr h => simp only [signed,ite_eq_right h,digits] at start ⊢; refine start

-- The other four special bit patterns, with arbitrary output address and
-- memory. Expose both the returned state and the complete store log.
theorem minusZero (s : State) (p : Word) (room : fits s p 342 5 = true) :
    invoke code 13 [.i32 p,.i64 0x8000000000000000] s 28 = finish s p 342 5 :=
  let base : State := { s with stack := [],frames := [] }
  let frame := retFrame p 0x8000000000000000 45 [⟨47,0,0⟩,⟨55,0,0⟩]
  by
    have copy := internal ⟨[],[stub,stub,stub,utoa,umulh,rop,num],65536⟩ stub stub stub stub stub stub
      base frame p 342 5 1 [] room
    refine Eq.trans (b := runGo code 9 (active base frame p 342 5 0) []) rfl ?_
    refine Eq.trans copy rfl

theorem minusInfinity (s : State) (p : Word) (room : fits s p 330 12 = true) :
    invoke code 13 [.i32 p,.i64 0xfff0000000000000] s 29 = finish s p 330 12 :=
  let base : State := { s with stack := [],frames := [] }
  let frame := retFrame p 0xfff0000000000000 26 [⟨28,0,0⟩,⟨34,0,0⟩]
  by
    have copy := internal ⟨[],[stub,stub,stub,utoa,umulh,rop,num],65536⟩ stub stub stub stub stub stub
      base frame p 330 12 1 [] room
    refine Eq.trans (b := runGo code 9 (active base frame p 330 12 0) []) rfl ?_
    refine Eq.trans copy rfl

theorem plusInfinity (s : State) (p : Word) (room : fits s p 319 11 = true) :
    invoke code 13 [.i32 p,.i64 0x7ff0000000000000] s 29 = finish s p 319 11 :=
  let base : State := { s with stack := [],frames := [] }
  let frame := retFrame p 0x7ff0000000000000 32 [⟨34,0,0⟩]
  by
    have copy := internal ⟨[],[stub,stub,stub,utoa,umulh,rop,num],65536⟩ stub stub stub stub stub stub
      base frame p 319 11 1 [] room
    refine Eq.trans (b := runGo code 9 (active base frame p 319 11 0) []) rfl ?_
    refine Eq.trans copy rfl

theorem plusZero (s : State) (p : Word) (room : inBounds s p.toNat 1 = true) :
    invoke code 13 [.i32 p,.i64 0] s 22 =
      (.done [.i32 (p+1)] { s with stack := [.i32 (p+1)],frames := [],mem := writeBytes s.mem p.toNat 1 48 },
        [⟨p.toNat,1⟩]) :=
  let a := atNum s p 0 49 [⟨55,0,0⟩] [.i32 48,.i32 p]
  by
    have store : step code a = if inBounds s p.toNat 1 then Outcome.next
      (atNum { s with mem := writeBytes s.mem p.toNat 1 48 } p 0 50 [⟨55,0,0⟩] []) [⟨p.toNat,1⟩]
      else .trap "out of bounds store" := rfl
    refine Eq.trans (b := runGo code 5 a []) rfl ?_
    simp only [runGo,store,room,ite_true]; refine rfl

-- Both $utoa pair loops use the same reciprocal. Prove it for the entire
-- i32 domain, independently of the decimal text examples.
theorem reciprocal (x q r : Nat) (fit : x < 2^32) (split : x = q*100+r) (rem : r < 100) :
    x * 1374389535 / 2^37 = q := by
  refine Nat.div_eq_of_lt_le ?_ ?_ <;> omega

theorem div100 (x : Nat) (fit : x < 2^32) :
    x * 1374389535 < 2^64 ∧ x * 1374389535 / 2^37 = x/100 := by
  refine ⟨by omega,reciprocal _ _ (x%100) fit (by omega) (Nat.mod_lt _ (by decide))⟩

end Decimal
