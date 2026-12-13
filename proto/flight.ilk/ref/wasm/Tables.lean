namespace Decimal
open IlkLean.Wasm Lit Flat

def addrG (k : Word) := 1024 + ((k + 324) <<< 4)
def g1 (m : Mem) (k : Word) := wide (readBytes m (addrG k).toNat 8)
def g0 (m : Mem) (k : Word) := wide (readBytes m ((addrG k).toNat+8) 8)

def Powers (m : Mem) := ∀ k : Word, -324 ≤ k.toInt → k.toInt ≤ 292 →
  g1 m k = g1 mem k ∧ g0 m k = g0 mem k

theorem tableKeep (m o : Mem) (tab : Table m) (keep : ∀ i, i < 200 → o i = m i) : Table o := by
  refine fun j lt => ?_; refine Eq.trans (b := readBytes m (2*j) 2) ?_ (tab j lt)
  simp only [readBytes,keep (2*j) (by omega),keep (2*j+1) (by omega)]

-- The last entry starts at 1024 + 16*616 and ends below the live stack.
theorem powersKeep (m o : Mem) (powers : Powers m) (same : ∀ i, i < 10896 → o i = m i) : Powers o := by
  refine fun k lo hi => ?_
  have idx : (addrG k).toNat < 10881 := by
    simp only [addrG,BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,show (↑(1024 : Nat) : Word).toNat = 1024 from rfl,
      show (324 : Word).toNat = 324 from rfl]
    simp only [BitVec.toInt] at lo hi; split at lo <;> omega
  have read : ∀ a, a+8 ≤ 10896 → readBytes o a 8 = readBytes m a 8 := by
    refine fun a h => ?_
    simp only [readBytes,Nat.add_assoc,Nat.reduceAdd,same a (by omega),same (a+1) (by omega),same (a+2) (by omega),
      same (a+3) (by omega),same (a+4) (by omega),same (a+5) (by omega),same (a+6) (by omega),same (a+7) (by omega)]
  simp only [g1,g0,read (addrG k).toNat (by omega),read ((addrG k).toNat+8) (by omega)]
  refine powers k lo hi

end Decimal
