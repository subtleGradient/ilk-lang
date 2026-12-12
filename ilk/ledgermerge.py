#!/usr/bin/env python3
"""ledgermerge: `ilk merge` and the git merge driver of ledger.json. Choose per record. Stdlib only; ilk's own modules
are imported only by a Judge, from the tree it judges.

    ilk.py merge PKG LEDGER [--base BASE]   bring LEDGER's evidence into PKG/../ledger.json (PKG: a package, or the
                                             folder holding ledger.json), judged against the files of this checkout
    tools/ilk-ledger-merge %O %A %B %P      git's merge driver for proto/ledger.json (.gitattributes: merge=ilk-ledger)

The rule (2026-12-11; one rule for a remote host's ledger, which tools/ilk-remote brings home, and for a git merge).
Each record key is decided on its own:
  1. A key that only one side has is kept. With a base (git), a key that one side deleted is deleted, but only when the
     other side left it as the base had it.
  2. Two equal records: kept.
  3. Same identity: two records about the same cell (the same `hash`) from the same check versions (the same
     `checks`), or two proof or ratify records with the same `inputs`, are valid or stale together. The one with the
     newer `checked` is kept. A nonreturning receipt also needs identical program,
     law and credit metadata for this fast path. No files are read.
  4. Otherwise each record is judged against the files here. Nothing is run. A cell record's hash is recomputed the
     way `ilk status` does it, with the record's own platform (os and arch from its key), its toolchain pin
     (`toolchains`) and, for a device cell, its `driver`. Its `checks` are compared with today's check versions. A
     proof record's `inputs` are compared with labels.proof_inputs, a ratify record's with ratify's manifest. Order:
     the hash (or inputs) holds and every needed check is at today's version; then the hash holds with more checks
     current; then stale (anything else, including a cell, column or package that no longer exists). Ties go to the
     newer record, then to ours. A valid record never loses to a stale one.
  5. A record that cannot be judged keeps ours and reports theirs as not taken; the merge exits 1. Examples: no
     toolchain pin, a device record with no driver, a file the hash needs is unreadable, a key of a kind this code
     doesn't know. Nothing is dropped silently: tools/ilk-remote keeps the fetched ledger and prints where it is,
     and git leaves the file conflicted, with theirs in stage 3 (`git show :3:proto/ledger.json`).
  After 3 or 4 the kept cell record gets the best `bounded` and `speed` entries of the two. A bounded entry counts
  only if it passed for the kept record's hash and, where files are judged, for today's bounded harness. A speed
  entry counts only for the cell's words today, where files are judged. The newer of those that count is used.
  Other sections: `toolchains` and `packages` are unions (a pin is keyed by its content); a `bud` measurement keeps
  the newer `at`; `history` is the union in time order.

Which files. For `ilk merge`, the checkout: tools/ilk-remote runs it after a remote run, and the files are those the
run was synced from. For the git driver, the worktree still holds HEAD's files, because git writes the merged files
after its drivers run. So the driver builds the merged tree itself: `git merge-tree --write-tree HEAD <theirs>`, with
theirs named by git's GITHEAD_<sha>. It extracts that tree to a temporary folder and judges there with that tree's
ilk code, so the check versions are the merged ones. If git names no other commit (a rebase or a cherry-pick), or the
two trees conflict in another file, there are no merged files to judge. Then a record that only one side changed
since the base is taken from that side, and any other contested record keeps ours: a conflict, reported.

The driver goes into .git/config through the repo hooks (.githooks/post-checkout, pre-commit: `tools/ilk-ledger-merge
--install`). The hooks are already enabled once per clone with `git config --local core.hooksPath .githooks`. Without
the driver, git falls back to its text merge: conflict markers, as before, but no record is lost silently.
"""
from __future__ import annotations

import contextlib
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
INNER = "ILK_LEDGER_MERGE_INNER"          # set while the driver asks git for the merged tree: a nested call conflicts
EXTRAS = ("bounded", "speed")             # entries of a cell record that another record of the same cell can lend


def kind(key: str) -> str:
    """cell | proof | ratify | other, from a ledger key <pkg>:<col>/<tier>@<platform|proof|ratify>."""
    if ":" not in key or "/" not in key or "@" not in key:
        return "other"
    tail = key.rsplit("@", 1)[1]
    return tail if tail in ("proof", "ratify") else "cell"


def same_identity(key: str, a: dict, b: dict) -> bool:
    """Rule 3: the two records stand or fall together, whatever the files."""
    k = kind(key)
    if k == "cell":
        return bool(a.get("hash")) and a.get("hash") == b.get("hash") and bool(a.get("checks")) and \
            a.get("checks") == b.get("checks")
    if k in ("proof", "ratify"):
        if "program" in a or "program" in b:
            if any(a.get(f) != b.get(f) for f in ("status", "program", "laws", "law_label", "earns")):
                return False
        return a.get("inputs") is not None and a.get("inputs") == b.get("inputs") and a.get("unread") == b.get("unread")
    return False


def when(rec: dict) -> str:
    return str(rec.get("checked", ""))


# ------------------------------------------------------------------------------------------------- judging

class Judge:
    """Reads the files of one tree with that tree's ilk code (`tool`: its ilk/ folder) and the ledger root `root`
    (the folder holding the packages and ledger.json). `level` is a sortable verdict, or None when it can't tell."""

    def __init__(self, tool, root, toolchains: dict):
        tool = Path(tool).resolve()
        have = sys.modules.get("ilk")
        if have is not None and Path(have.__file__).resolve().parent != tool:
            raise RuntimeError(f"ilk is already imported from {Path(have.__file__).parent}, not {tool}")
        if str(tool) not in sys.path:
            sys.path.insert(0, str(tool))
        import ilk
        import labels
        self.ilk, self.labels = ilk, labels
        self.root, self.toolchains = Path(root), toolchains
        self.progs, self.cache = {}, {}

    def prog(self, pkg: str):
        if pkg not in self.progs:
            path = self.root / f"{pkg}.ilk"
            self.progs[pkg] = self.ilk.parse(path) if (path / "spec.ilk").is_file() else None
        return self.progs[pkg]

    def cell(self, key: str):
        """(prog, column, tier, platform), or a reason it is no cell here."""
        sp = self.labels.split_key(key)
        if not sp:
            return f"{key} is no record key"
        pkg, col, tier, plat = sp
        prog = self.prog(pkg)
        if prog is None:
            return f"no package {pkg}.ilk here"
        c = next((c for c in prog.columns if c.name == col), None)
        if c is None or c.impl(tier) is None or prog.tiers.get(tier) is None or prog.tiers[tier].kind == "empty":
            return f"no cell {col}/{tier} in {pkg} here"
        return prog, c, tier, plat

    @contextlib.contextmanager
    def platform(self, plat: str, pin: dict, tier: str, driver):
        """ilk's build identity as the record's platform had it: its machine, its link flags, its toolchain pin and,
        for a device cell, its GPU driver (ilk.build_identity, ilk.device_identity). Restored afterwards."""
        ilk, once = self.ilk, self.ilk._ONCE
        osname, arch = plat.split("-", 1)
        keys = ("tools", ("device", tier))
        saved = {k: once[k] for k in keys if k in once}
        real, ld = ilk.platform, ilk.LDFLAGS

        class Machine:                                  # platform, with the record's machine
            def __getattr__(self, name):
                return getattr(real, name)

            def machine(self):
                return arch
        try:
            ilk.platform = Machine()
            ilk.LDFLAGS = [] if osname == "darwin" else ["-Wl,-Bsymbolic"]   # ilk.LDFLAGS on that os
            once["tools"] = pin
            if driver is not None:
                once[("device", tier)] = driver
            yield
        finally:
            ilk.platform, ilk.LDFLAGS = real, ld
            for k in keys:
                once.pop(k, None)
            once.update(saved)

    def cell_hash(self, key: str, rec: dict):
        """(hash for the current files on the record's platform, None) or (None, why it can't be told)."""
        got = self.cell(key)
        if isinstance(got, str):
            return None, got
        prog, c, tier, plat = got
        pin = self.toolchains.get(rec.get("toolchain"))
        if pin is None:
            return None, f"no toolchain pin {rec.get('toolchain')} in either ledger"
        device = prog.tiers[tier].kind == "device"
        if device and "driver" not in rec:
            return None, "a device record without its driver"
        try:
            with self.platform(plat, pin, tier, rec.get("driver") if device else None):
                return self.ilk.cell_hash(prog, c, tier), None
        except (Exception, SystemExit) as ex:  # noqa: BLE001 - die() raises SystemExit; a hash we can't recompute is unjudged
            return None, f"the hash can't be recomputed here ({type(ex).__name__}: {str(ex)[:120]})"

    def level(self, key: str, rec: dict):
        """(sortable verdict, note): (2, n) current, (1, n) hash holds but some checks changed, (0, 0) stale. None in
        place of the verdict when it can't be judged here."""
        k = kind(key)
        if k == "cell":
            got = self.cell(key)
            if isinstance(got, str):
                return (0, 0), got
            h, why = self.cell_hash(key, rec)
            if h is None:
                return None, why
            if h != rec.get("hash"):
                return (0, 0), "for other files than these"
            if not rec.get("checks"):
                return (0, 0), "names no checks"
            needs = self.ilk.needed_versions(got[1])
            gaps = self.ilk.version_gaps(rec, needs)
            n = len(needs) - len(gaps)
            return ((1, n), f"checks not current: {', '.join(sorted(gaps))}") if gaps else ((2, n), "current")
        if k == "proof":
            sp = self.labels.split_key(key)
            pkg = self.root / f"{sp[0]}.ilk"
            if not pkg.is_dir():
                return (0, 0), f"no package {sp[0]}.ilk here"
            cur = self.labels.proof_inputs(pkg, sp[1], sp[2])
            if cur is None:
                return (0, 0), "the proof can't be assembled from these files"
            profile = self.labels.program_profile(pkg, sp[1], sp[2])
            if profile and not self.labels.program_current(profile, cur, rec):
                return (0, 0), "nonreturning evidence missing, inconsistent or stale"
            return ((2, 0), "current") if cur[0] == rec.get("inputs") else ((0, 0), "for other files than these")
        if k == "ratify":
            pkg_name, col = key.split(":", 1)[0], key.split(":", 1)[1].split("/", 1)[0]
            pkg = self.root / f"{pkg_name}.ilk"
            if not (pkg / "laws" / f"{col}.ilk.lean").is_file():
                return (0, 0), f"no law {col} in {pkg_name} here"
            try:
                import ratify
                c = ratify.Ctx(pkg, col, ratify.load_settings(), ratify.gate_table())
                ok = rec.get("inputs") == ratify.sha(ratify.manifest_text(c, rec.get("unread", ())))
            except Exception as ex:  # noqa: BLE001 - an input it can't read: unjudged, not stale
                return None, f"the law's inputs can't be read here ({type(ex).__name__}: {str(ex)[:120]})"
            return ((2, 0), "current") if ok else ((0, 0), "for other inputs than these")
        return None, "a record of a kind this merge doesn't know"

    def bounded_holds(self, key: str, entry: dict) -> bool:
        got = self.cell(key)
        return not isinstance(got, str) and entry.get("check") == self.ilk.bounded_identity(got[1])

    def speed_holds(self, key: str, entry: dict) -> bool:
        got = self.cell(key)
        if isinstance(got, str):
            return False
        try:
            return entry.get("words") == self.ilk.cell_words(got[1].impl(got[2]))
        except (Exception, SystemExit):  # noqa: BLE001
            return False


# ------------------------------------------------------------------------------------------------- the rule

def carry(key: str, kept: dict, other: dict, judge) -> tuple:
    """(record, [what was carried]): the kept cell record with the best bounded and speed entries of the two."""
    out, notes = kept, []
    for field in EXTRAS:
        mine, theirs = kept.get(field), other.get(field)
        if not isinstance(theirs, dict) or theirs == mine:
            continue

        def counts(e):
            if not isinstance(e, dict):
                return False
            if field == "bounded":
                return e.get("status") == "pass" and e.get("hash") == kept.get("hash") and \
                    (judge is None or judge.bounded_holds(key, e))
            return judge is None or judge.speed_holds(key, e)
        stamp = (lambda e: str(e.get("checked", ""))) if field == "bounded" else (lambda e: str(e.get("at", "")))
        if counts(theirs) and (not counts(mine) or stamp(theirs) > stamp(mine)):
            out = dict(out) if out is kept else out
            out[field] = copy.deepcopy(theirs)
            notes.append(field)
    return out, notes


def decide(key, a, t, b, judge, has_base):
    """(record, source, why, ok) for a key both sides hold with different records. source: ours | theirs."""
    if same_identity(key, a, t):
        src, why = ("theirs", "same cell and checks, theirs newer") if when(t) > when(a) else \
                   ("ours", "same cell and checks, ours newer or as new")
        if kind(key) != "cell":
            why = why.replace("same cell and checks", "same inputs")
    elif judge is not None:
        (la, na), (lt, nt) = judge.level(key, a), judge.level(key, t)
        if la is None or lt is None:
            return a, "ours", f"not judged ({na if la is None else nt}): ours kept, theirs not taken", False
        if lt > la:
            src, why = "theirs", f"theirs {nt}, ours {na}"
        elif la > lt:
            src, why = "ours", f"ours {na}, theirs {nt}"
        elif when(t) > when(a):
            src, why = "theirs", f"both {na}; theirs newer"
        else:
            src, why = "ours", f"both {na}; ours newer or as new"
    elif has_base and a == b:
        src, why = "theirs", "no files to judge; only theirs changed it since the base"
    elif has_base and t == b:
        src, why = "ours", "no files to judge; only ours changed it since the base"
    else:
        return a, "ours", "no files to judge, and both changed it: ours kept, theirs not taken", False
    kept, other = (t, a) if src == "theirs" else (a, t)
    if kind(key) == "cell":
        kept, carried = carry(key, kept, other, judge)
        if carried:
            why += f"; {' and '.join(carried)} carried from {'ours' if src == 'theirs' else 'theirs'}"
    return kept, src, why, True


def merge(ours: dict, theirs: dict, base: "dict | None" = None, judge=None) -> tuple:
    """(merged ledger, report [(key, source, why)], ok). ok is False when a record could not be decided (rule 5)."""
    out = copy.deepcopy(ours)
    cells, oc, tc = {}, ours.get("cells", {}), theirs.get("cells", {})
    bc = (base or {}).get("cells", {})
    report, ok = [], True
    for key in [*oc, *(k for k in tc if k not in oc)]:        # ours' order, then theirs' new keys: small diffs
        a, t, b = oc.get(key), tc.get(key), bc.get(key)
        if a == t:
            if a is not None:
                cells[key] = a
        elif t is None:
            if base is not None and a == b:
                report.append((key, "theirs", "deleted by theirs, unchanged by ours"))
            else:
                cells[key] = a
        elif a is None:
            if base is not None and t == b:
                report.append((key, "ours", "deleted by ours, unchanged by theirs"))
            else:
                cells[key] = t
                report.append((key, "theirs", "only theirs has it"))
        else:
            rec, src, why, good = decide(key, a, t, b, judge, base is not None)
            cells[key] = rec
            ok &= good
            if rec != a or not good or src == "ours" and when(t) > when(a):
                report.append((key, src if good else "unjudged", why))
    out["cells"] = cells
    out.setdefault("toolchains", {})
    for k, v in theirs.get("toolchains", {}).items():
        out["toolchains"].setdefault(k, v)
    out.setdefault("packages", {})
    for k, v in theirs.get("packages", {}).items():
        out["packages"].setdefault(k, v)
    bud = out.setdefault("bud", {})
    for k, v in theirs.get("bud", {}).items():
        if k not in bud or str(v.get("at", "")) > str(bud[k].get("at", "")):
            bud[k] = v
    seen = {json.dumps(h, sort_keys=True) for h in out.setdefault("history", [])}
    out["history"] += [h for h in theirs.get("history", []) if json.dumps(h, sort_keys=True) not in seen]
    out["history"].sort(key=lambda h: str(h.get("at", "")))
    for k, v in theirs.items():                      # any other section: ours, else theirs
        out.setdefault(k, v)
    return out, report, ok


def contested(ours: dict, theirs: dict) -> list:
    """Keys both sides hold with different records that rule 3 doesn't settle: these need the files."""
    oc, tc = ours.get("cells", {}), theirs.get("cells", {})
    return [k for k in sorted(set(oc) & set(tc)) if oc[k] != tc[k] and not same_identity(k, oc[k], tc[k])]


def describe(report, ok, file=None) -> None:
    """Print what was taken and why, one line per record that changed or was refused, grouped by reason."""
    file = file or sys.stdout
    took = sum(src == "theirs" for _, src, _ in report)
    print(f"merge: {took} record(s) taken from theirs; {sum(src == 'unjudged' for _, src, _ in report)} not judged",
          file=file)
    groups = {}
    for key, src, why in report:
        groups.setdefault((src, why), []).append(key)
    for (src, why), keys in sorted(groups.items()):
        head = {"theirs": "took theirs", "ours": "kept ours", "unjudged": "NOT TAKEN"}[src]
        print(f"  {head} ({why}): {len(keys)}", file=file)
        for k in keys:
            print(f"    {k}", file=file)
    if not ok:
        print("merge: some records could not be judged here; ours were kept and theirs were not taken (see above)",
              file=file)


# ------------------------------------------------------------------------------------------------- git

def _git(*args, **kw):
    return subprocess.run(["git", *args], capture_output=True, **kw)


def merged_tree(path: str):
    """(folder holding the merged tree's files, None), or (None, why not). The caller removes the folder."""
    heads = [k[len("GITHEAD_"):] for k in os.environ if k.startswith("GITHEAD_")]
    if len(heads) != 1:
        return None, "git names no single other commit (a rebase, cherry-pick or octopus)"
    env = dict(os.environ, **{INNER: "1"})
    r = _git("merge-tree", "--write-tree", "--name-only", "HEAD", heads[0], env=env, text=True)
    lines = r.stdout.splitlines()
    if r.returncode not in (0, 1) or not lines:
        return None, f"git merge-tree failed: {r.stderr.strip()[:200]}"
    tree, conflicts = lines[0], []
    for ln in lines[1:]:
        if not ln.strip():
            break
        conflicts.append(ln.strip())
    others = [f for f in conflicts if f != path]
    if others:
        return None, f"the trees also conflict in {', '.join(others[:5])}"
    tmp = Path(tempfile.mkdtemp(prefix="ilk-ledger-merge-"))
    arch = subprocess.Popen(["git", "archive", tree], stdout=subprocess.PIPE)
    tar = subprocess.run(["tar", "-x", "-C", str(tmp)], stdin=arch.stdout, capture_output=True)
    arch.stdout.close()
    if arch.wait() != 0 or tar.returncode != 0:
        shutil.rmtree(tmp, ignore_errors=True)
        return None, "extracting the merged tree failed"
    return tmp, None


def driver(base_f: str, ours_f: str, theirs_f: str, path: str) -> int:
    """git's merge driver (%O %A %B %P): write the merge into %A; exit 0, or 1 for a conflict."""
    if os.environ.get(INNER):
        return 1
    try:
        led = [json.loads(Path(f).read_text()) if Path(f).stat().st_size else {"cells": {}, "history": []}
               for f in (base_f, ours_f, theirs_f)]
    except (OSError, ValueError) as ex:
        print(f"ilk-ledger-merge: {path}: not a ledger ({ex}); left to you", file=sys.stderr)
        return 1
    base, ours, theirs = led
    judge, tmp, why = None, None, ""
    if contested(ours, theirs):
        tmp, why = merged_tree(path)
        if tmp is not None:
            try:
                tc = {**theirs.get("toolchains", {}), **ours.get("toolchains", {})}
                judge = Judge(tmp / "ilk", (tmp / path).parent, tc)
            except Exception as ex:  # noqa: BLE001 - no judge: the base rule, and conflicts reported
                why = f"the merged tree's ilk can't judge ({type(ex).__name__}: {ex})"
    try:
        out, report, ok = merge(ours, theirs, base, judge)
    finally:
        if tmp is not None:
            shutil.rmtree(tmp, ignore_errors=True)
    Path(ours_f).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"ilk-ledger-merge: {path}" + (f" judged in the merged tree" if judge else
                                         f" (no merged files to judge: {why})" if why else ""), file=sys.stderr)
    describe(report, ok, sys.stderr)
    if not ok:
        print(f"ilk-ledger-merge: {path} is left conflicted. Theirs is `git show :3:{path}`. Once the other files "
              f"are merged, `python3 ilk/ilk.py merge {Path(path).parent} <that file>` judges them here, then git add.",
              file=sys.stderr)
    return 0 if ok else 1


def install() -> int:
    """Point git at the driver (idempotent); run by the repo hooks."""
    want = "tools/ilk-ledger-merge %O %A %B %P"
    r = _git("config", "--local", "--get", "merge.ilk-ledger.driver", text=True)
    if r.stdout.strip() != want:
        _git("config", "--local", "merge.ilk-ledger.name", "ilk ledger: choose per record (ilk/ledgermerge.py)")
        _git("config", "--local", "merge.ilk-ledger.driver", want)
    return 0


def compare(tree: str, merged: str, *inputs: str) -> int:
    """`ledgermerge.py --compare TREE MERGED IN...`: does MERGED keep every label of each IN that holds for the files
    of TREE (a checkout: its ilk/ and proto/)? A cell's label is earn_cell's rung (labels.toml) with its hash recomputed
    for its own platform; a proof or ratify record's is its judged level. Exit 1 on a label lost or a record not
    judged in MERGED that was judged in an input."""
    leds = [json.loads(Path(f).read_text()) for f in (merged, *inputs)]
    tc = {k: v for led in leds for k, v in led.get("toolchains", {}).items()}
    j = Judge(Path(tree) / "ilk", Path(tree) / "proto", tc)
    order = j.labels.cell_ladder()

    def rank(key, rec):
        if rec is None:
            return None
        if kind(key) != "cell":
            return j.level(key, rec)[0]
        got = j.cell(key)
        if isinstance(got, str):
            return (-1,)
        h, _ = j.cell_hash(key, rec)
        if h is None:
            return None
        top = j.labels.earn_cell(rec, h, checks=j.ilk.needed_versions(got[1]), bounded=j.ilk.bounded_identity(got[1]))[0]
        return (order.index(top.split(" (")[0]) if top.split(" (")[0] in order else -1,)
    lost, held, keys = [], {}, sorted({k for led in leds for k in led.get("cells", {})})
    for k in keys:
        m = rank(k, leds[0]["cells"].get(k))
        for i, led in enumerate(leds[1:]):
            r = rank(k, led["cells"].get(k))
            if r is not None and (m is None or m < r):
                lost.append((k, inputs[i], r, m))
        if m is not None and kind(k) == "cell" and m[0] >= 0:
            held[order[m[0]]] = held.get(order[m[0]], 0) + 1
    print(f"compare: {len(keys)} keys; merged labels: " + ", ".join(f"{n} {lab}" for lab, n in sorted(held.items(), key=lambda x: order.index(x[0]))))
    for k, f, r, m in lost:
        print(f"  LOST {k}: {f} has {r}, merged {m}")
    print(f"compare: {'every label of the inputs that holds here is kept' if not lost else f'{len(lost)} label(s) lost'}")
    return 1 if lost else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--install"]:
        sys.exit(install())
    if a[:1] == ["--compare"] and len(a) >= 4:
        sys.exit(compare(*a[1:]))
    if len(a) == 4:
        sys.exit(driver(*a))
    print(__doc__)
    sys.exit(2)
