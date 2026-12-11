"""Cross-check of dllm:gather's law: `pre` and `functional`, decided in Lean, against NumPy running spec.ilk's `\\law`.

    python3 xcheck.py LAWFILE SCOPE...      (cwd = repo root; NumPy and Lean, so a dev host; `ilk ratify`'s calling form)
    python3 xcheck.py --mutants LAWFILE SCOPE...     also edit LAWFILE as MUTANTS says: each edit must be caught

Cases: every shape and every cols of each scope file, and every shape of the column's `\\ev` line with seeded cols. x holds
distinct words, among them -0.0, NaNs with payloads (one signaling), infinities and a subnormal. For each case:
  - rank 2 is the text of `\\law`, executed on float32 arrays (`ilk check` uses float64, which cannot show a NaN's bits);
  - its y is placed in a memory of words by rows of ldy, every other word poison, and `functional` must hold there;
  - with one bit of one word of y changed it must fail: every word for a scope case, the corner words for an `\\ev` one;
  - `pre` must hold of the case's sizes, cols and addresses.
Then PRE, a list written by hand: calls just inside and just outside `pre`.

Not covered: `footprint` (a run is needed to say anything about it) and law_aarch64's binding of registers and of x's
rows. The proof and the bounded run cover those.

Exit 0 all as expected, 1 a difference, 2 broken. The last line is JSON."""
from __future__ import annotations

import importlib.util
import itertools
import json
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PKG = HERE.parent.parent
ROOT = PKG.parent.parent
POISON = 0x7FC0DEAD
SPECIAL = [0x80000000, 0x7F800001, 0xFFC12345, 0x00000001, 0x7F800000, 0xFF800000, 0x00000000, 0xFFFFFFFF]
sys.path.insert(0, str(ROOT / "ilk"))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


ilk = load("ilk_tool", ROOT / "ilk" / "ilk.py")
prove = load("ilk_prove", ROOT / "ilk" / "prove.py")
COL = next(c for c in ilk.parse(PKG).columns if c.name == "gather")

# Edits of the law's text, each of which must be caught.
MUTANTS = {
    "stride: ldx for ldy": ("word (y + 4 * (ldy * r + t))", "word (y + 4 * (ldx * r + t))"),
    "one column too many copied": ("if t < n then x r", "if t ≤ n then x r"),
    "padding is -0.0": ("BitVec 32 := 0x00000000#32", "BitVec 32 := 0x80000000#32"),
    "last row not promised": ("r < R → t < ldy →", "r < R - 1 → t < ldy →"),
    "padding not promised": ("r < R → t < ldy →", "r < R → t < n →"),
    "pre lets n pass ldy": ("n ≤ ldy ∧", "n ≤ ldy + 1 ∧"),
    "pre lets cols reach ldx": ("cols t < ldx)", "cols t ≤ ldx)"),
    "pre refuses n = 0": ("n ≤ ldy ∧", "0 < n ∧ n ≤ ldy ∧"),
}
# The law's `functional` does not take ldx, so the stride edit also adds it as an argument, here and in the driver.
STRIDE = [("def functional (", "def functional (ldx : Nat) (")], [("functional y R", "functional ldx y R"),
                                                                 ("instance (y R n ldy", "instance (ldx y R n ldy")]

# (y, x, colsA, R, n, ldx, ldy, cols, does pre hold): sizes in elements, addresses in bytes
T = 2 ** 64
PRE = [
    (0, 64, 128, 2, 2, 8, 8, [0, 7], True),              # the buffers touch, none overlap
    (0, 128, 128, 2, 2, 8, 8, [0, 7], True),             # x and cols may overlap: both are only read
    (0, 128, 192, 2, 2, 8, 8, [0, 8], False),            # column ldx
    (0, 128, 192, 2, 2, 8, 8, [-1, 0], False),           # NumPy would count from the end
    (0, 128, 192, 2, 3, 8, 2, [0, 1, 2], False),         # more columns than a row of y holds
    (0, 124, 192, 2, 2, 8, 16, [0, 7], False),           # y overlaps x
    (64, 1024, 60, 2, 2, 8, 8, [0, 7], False),           # y overlaps cols
    (T - 128, 0, 64, 2, 2, 8, 16, [0, 7], True),         # y ends exactly at the top of memory
    (T - 124, 0, 64, 2, 2, 8, 16, [0, 7], False),        # y wraps
    (0, T - 60, 128, 2, 2, 8, 8, [0, 7], False),         # x wraps
    (0, 128, T - 4, 2, 2, 8, 8, [0, 7], False),          # cols wraps
    (4096, 0, 64, 0, 2, 8, 8, [0, 7], True),             # no rows
    (4096, 0, 64, 3, 0, 8, 8, [], True),                 # no columns: all padding
    (4096, 0, 64, 3, 0, 0, 8, [], True),                 # nothing to choose from
    (2, 65, 193, 2, 2, 8, 8, [0, 7], False),             # y and x share one byte
    (1, 129, 193, 2, 2, 8, 8, [0, 7], True),             # unaligned is allowed
]

# The driver reads the cases from a file of little-endian u32 words.
DRIVER = """
instance {a b : Nat} {P : Nat → Nat → Prop} [∀ r t, Decidable (P r t)] : Decidable (∀ r t, r < a → t < b → P r t) :=
  decidable_of_iff (∀ r, r < a → ∀ t, t < b → P r t)
    ⟨fun h r t hr ht => h r hr t ht, fun h r hr t ht => h r t hr ht⟩
instance (y R n ldy : Nat) (x : Nat → Nat → BitVec 32) (cols : Nat → Int) (word : Nat → BitVec 32) :
    Decidable (functional y R n ldy x cols word) := by delta functional; infer_instance
instance (y x c R n ldx ldy : Nat) (cols : Nat → Int) : Decidable (pre y x c R n ldx ldy cols) := by
  delta pre; infer_instance
def u32 (b : ByteArray) (i : Nat) : Nat :=
  (b.get! (4*i)).toNat + 256 * (b.get! (4*i+1)).toNat + 65536 * (b.get! (4*i+2)).toNat + 16777216 * (b.get! (4*i+3)).toNat
def poison : BitVec 32 := %(poison)d#32
def mem (b : ByteArray) (off len base flip : Nat) (a : Nat) : BitVec 32 :=
  if a < base ∨ a %% 4 ≠ 0 ∨ base + 4 * len ≤ a then poison
  else
    let i := (a - base) / 4
    let w := BitVec.ofNat 32 (u32 b (off + i))
    if i + 1 = flip then w ^^^ (1#32 <<< (i %% 32)) else w
def cases (path : String) : IO Unit := do
  let b ← IO.FS.readBinFile path
  let mut p := 0
  while 4 * p < b.size do
    let R := u32 b p; let n := u32 b (p+1); let ldx := u32 b (p+2); let ldy := u32 b (p+3); let nf := u32 b (p+4)
    let flips := (List.range nf).map fun i => u32 b (p + 5 + i)
    let c := p + 5 + nf
    let xo := c + n
    let yo := xo + R * ldx
    let cols : Nat → Int := fun t => if t < n then u32 b (c + t) else -1
    let x : Nat → Nat → BitVec 32 := fun r k => if r < R ∧ k < ldx then BitVec.ofNat 32 (u32 b (xo + r * ldx + k)) else poison
    let y := 4096
    let holds := fun flip => decide (functional y R n ldy x cols (mem b yo (R * ldy) y flip))
    let xa := y + 4 * (R * ldy)
    let bad := (flips.filter fun i => holds (i + 1)).length
    IO.println s!"={decide (pre y xa (xa + 4 * (R * ldx)) R n ldx ldy cols)} {holds 0} {bad}"
    p := yo + R * ldy
def onePre (y x c R n ldx ldy : Nat) (cols : List Int) : IO Unit :=
  IO.println s!"?{decide (pre y x c R n ldx ldy (fun t => cols.getD t 0))}"
""" % {"poison": POISON}


def rank2(x, cols, R, n, ldx, ldy):
    """y[R, ldy] as words: the lines of `\\law` in spec.ilk, executed as they stand."""
    env = {"np": np, "y": np.full((R, ldy), POISON, np.uint32).view(np.float32), "x": x.view(np.float32), "cols": cols,
           "R": R, "n": n, "ldx": ldx, "ldy": ldy}
    exec("\n".join(ln.strip() for ln in COL.cell("law").splitlines() if ln.strip()), env)
    return env["y"].view(np.uint32)


def words(count, start):
    """`count` distinct words (the factor is odd), the special ones spread among them, from a moving start."""
    w = (np.arange(start + 1, start + count + 1, dtype=np.uint64) * 0x9E3779B9 % 2 ** 32).astype(np.uint32)
    k = min(count, len(SPECIAL))
    w[:k] = np.roll(np.array(SPECIAL, np.uint32), start)[:k]
    return w


def shapes(scopes):
    """(R, n, ldx, ldy, cols, whole): the scopes' cases, then the shapes of `\\ev` with cols drawn from [0, ldx)."""
    for sc in scopes:
        s = sc["sets"]
        for n, ldx in itertools.product(s["n"], s["ldx"]):
            for cols in itertools.product(range(ldx), repeat=n):
                for R, ldy in itertools.product(s["R"], s["ldy"]):
                    if n <= ldy:
                        yield R, n, ldx, ldy, cols, True
    rng = np.random.default_rng(20261211)
    for ev in ilk.parse_ev(COL.cell("ev")):
        enum, derived = {}, []
        for d in ev["domain"]:
            if "∈" in d:
                k, v = d.split("∈")
                enum[k.strip()] = [int(i) for i in v.strip().strip("{}").split(",")]
            elif "~" not in d:
                derived.append([i.strip() for i in d.split("=", 1)])
        for combo in itertools.product(*enum.values()):
            env = dict(zip(enum, combo))
            for k, v in derived:
                env[k] = eval(v, {"ceil32": lambda i: (i + 31) // 32 * 32}, env)
            yield env["R"], env["n"], env["ldx"], env["ldy"], tuple(rng.integers(0, env["ldx"], env["n"])), False


def build(scopes):
    """([label], the case file's bytes, words compared, flips)"""
    labels, out, cells, nflips = [], [], 0, 0
    for k, (R, n, ldx, ldy, cols, whole) in enumerate(shapes(scopes)):
        cols = np.array(cols, np.int32)
        x = words(R * ldx, k).reshape(R, ldx)
        y = rank2(x, cols, R, n, ldx, ldy)
        flips = range(y.size) if whole else sorted({0, n - 1, n, ldy - 1, ldy, y.size - 1} & set(range(y.size)))
        labels.append(f"R={R} n={n} ldx={ldx} ldy={ldy} cols={cols.tolist()[:8]}")
        out.append(np.concatenate([np.array([R, n, ldx, ldy, len(flips), *flips], np.uint32), cols.astype(np.uint32),
                                   x.reshape(-1), y.reshape(-1)]).astype("<u4").tobytes())
        cells += y.size
        nflips += len(flips)
    return labels, b"".join(out), cells, nflips


def run(law_text, case_file, labels, driver=DRIVER):
    """The differences found (a list of lines), or exit 2 when Lean does not accept the file."""
    lake = prove.find_tool("lake")
    if not lake:
        sys.exit("xcheck: Lean not found")
    pres = [f"#eval onePre {y} {x} {c} {R} {n} {ldx} {ldy} {list(cols)}" for y, x, c, R, n, ldx, ldy, cols, _ in PRE]
    with tempfile.TemporaryDirectory(prefix="gather-xcheck-") as tmp:
        f = Path(tmp) / "xcheck.lean"
        f.write_text("\n".join([prove.PRELUDE.strip(), "namespace dllm.gather", law_text, "end dllm.gather",
                                "open dllm.gather", "namespace xcheck", driver, f'#eval cases "{case_file}"', *pres,
                                "end xcheck"]) + "\n")
        r = subprocess.run([lake, "env", "lean", str(f)], cwd=prove.LEAN_DIR, capture_output=True, text=True)
    out = r.stdout.splitlines()
    got, pre = [ln[1:] for ln in out if ln[:1] == "="], [ln[1:] for ln in out if ln[:1] == "?"]
    if r.returncode or len(got) != len(labels) or len(pre) != len(PRE):
        print("\n".join(ln[:300] for ln in (r.stdout + r.stderr).splitlines() if ln[:1] not in ("=", "?"))[:3000])
        print(f"xcheck: broken: {len(got)} verdicts of {len(labels)}, {len(pre)} of {len(PRE)}")
        sys.exit(2)
    diffs = []
    for label, line in zip(labels, got):
        p, holds, bad = line.split()
        if p != "true":
            diffs.append(f"pre refuses {label}")
        if holds != "true":
            diffs.append(f"functional is false on rank 2's y: {label}")
        if bad != "0":
            diffs.append(f"functional is still true with one bit of y changed, in {bad} places: {label}")
    return diffs + [f"pre is {g}, expected {str(c[-1]).lower()}: {c[:-1]}" for c, g in zip(PRE, pre) if g != str(c[-1]).lower()]


def main(argv):
    mutants = "--mutants" in argv
    law, *scope_files = [a for a in argv[1:] if a != "--mutants"]
    law_text, scopes = Path(law).read_text(), [tomllib.loads(Path(p).read_text()) for p in scope_files]
    labels, data, cells, nflips = build(scopes)
    slipped = 0
    subprocess.run([prove.find_tool("lake") or "lake", "build"], cwd=prove.LEAN_DIR, capture_output=True)
    with tempfile.TemporaryDirectory(prefix="gather-cases-") as tmp:
        f = Path(tmp) / "cases.bin"
        f.write_bytes(data)
        diffs = run(law_text, f, labels)
        for d in diffs[:5]:
            print("DIFF", d)
        for name, (old, new) in MUTANTS.items() if mutants else ():
            if law_text.count(old) != 1:
                sys.exit(f"xcheck: mutant {name!r}: its text occurs {law_text.count(old)} times in the law")
            edited, driver = law_text.replace(old, new), DRIVER
            if name.startswith("stride"):
                for a, b in STRIDE[0]:
                    edited = edited.replace(a, b)
                for a, b in STRIDE[1]:
                    driver = driver.replace(a, b)
            found = run(edited, f, labels, driver)
            slipped += not found
            print(f"mutant {name}: {f'caught, {len(found)} differences, first: {found[0]}' if found else 'SLIPS'}")
    print(json.dumps({"cases": len(labels) + len(PRE), "words": cells, "flips": nflips, "pre": len(PRE),
                      "differ": len(diffs), **({"mutants": len(MUTANTS), "slipped": slipped} if mutants else {})}))
    return 1 if diffs or slipped else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
