-- status: UNRATIFIED
/-! # The formal law for `hello:hello` (experiment, 2026-12-09)

`hello` is the smallest useful cell: given a buffer of at least 16 bytes, it writes the greeting
"Hello, world!" and a newline into its first 14 bytes, zeros into the next 2, and returns 14, the greeting's
length. This package has no C and no assembly. Its only implementation is the machine-code listing
`../impl/aarch64/hello.ilk.a64.htm`, written by hand.

This file only states things; it holds no proofs. -/

/-- The greeting, as bytes: "Hello, world!\n". -/
def greeting : List Nat := [72, 101, 108, 108, 111, 44, 32, 119, 111, 114, 108, 100, 33, 10]

/-- The bytes the cell leaves in `buf[0:16]`: the greeting, then zero padding to 16. -/
def expected (i : Nat) : Nat := greeting.getD i 0

/-- Functional law over one run: `byte a` reads the memory after the run, `ret` is x0 at return. -/
def functional (buf : Nat) (byte : Nat → Nat) (ret : Nat) : Prop :=
  ret = greeting.length ∧ ∀ i, i < 16 → byte (buf + i) = expected i

/-- Footprint law: writes only `buf[0:16]`, reads nothing outside the cell itself. -/
def footprint (buf : Nat) (writes reads : Nat → Prop) (inCell : Nat → Prop) : Prop :=
  (∀ a, writes a → buf ≤ a ∧ a < buf + 16) ∧ (∀ a, reads a → inCell a)

/-! HOOK (lawdd-a64): instantiate `functional` and `footprint` from `IlkLean.A64` `Returns` over the listing's words,
as `bias` does. The model does not yet admit `adr` or the non-post-indexed `ld1`/`st1` this cell uses, so today
the cell can earn `sampled`, not `proved`. -/

/-- A closed law, checked by the kernel: the greeting is 14 bytes long and is padded to the 16 the cell writes. -/
def worked_example : Prop :=
  greeting.length = 14 ∧ expected 13 = 10 ∧ expected 14 = 0 ∧ expected 15 = 0
