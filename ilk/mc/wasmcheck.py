#!/usr/bin/env python3
"""wasmcheck: the WebAssembly listings against the real tools and engines. Run it on tosh (tools/ilk-remote), never on gold.

    eval "$(tools/wasm-toolchain env)"; python3 ilk/mc/wasmcheck.py [producers] [rows] [random N] [engines] [--out DIR]

The tools are the pinned releases of tools/wasm-toolchain (wasm-tools, WABT, Binaryen, wasi-sdk, SpiderMonkey's js shell);
Node, Chromium and WebKitGTK's jsc are the host's. Each part prints what it checked and every disagreement; the exit code
is 1 if any part disagreed.

  producers  every module the tools make for the hello program: the listing's own bytes; its text through `wasm-tools
             parse` and `wat2wasm`; those bytes through `wasm-tools print | parse`, `wasm2wat | wat2wasm` and `wasm-opt` at
             each level; the C hello through clang at each level, with -g, --strip-all, --emit-relocs and -flto. Each must
             read, render and read back as the same bytes (and as a listing file through `ilk fmt --from`). The object file
             (`clang -c`) must be refused for its padded section sizes. The committed bin/wasm32-wasi/hello.wasm must be the
             listing's bytes.
  rows       every row of wasm.toml, in modules of its own with varied immediates: our text through `wasm-tools parse`
             and `wat2wasm --no-check` must give our bytes (wasm-tools' name section aside), and `wasm-tools print` of our
             bytes must be our text once its comments are dropped and its hex floats read (wasm.render_lines(plain=True)).
  random N   N random modules (test_wasm.Gen) both ways the same; with non-canonical bytes in them, the tools must read our
             text, annotations ignored, as the canonical bytes.
  engines    the hello in Node (node:wasi), Chromium (headless, a page with a small WASI shim), SpiderMonkey and JavaScriptCore
             (their shells, the same shim): each must print the greeting.
"""
import base64
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import mclist  # noqa: E402
import test_wasm  # noqa: E402
import wasm  # noqa: E402

HELLO = ROOT / "proto/hello.ilk/demo/hello.wasi.ilk.wasm.htm"
HELLO_BIN = ROOT / "proto/hello.ilk/bin/wasm32-wasi/hello.wasm"
GREETING = "Hello from WebAssembly machine code!"
JSC = os.environ.get("JSC", "/usr/lib/webkit2gtk-4.1/jsc")
HELLO_C = '#include <stdio.h>\nint main(void) { puts("Hello from C"); return 0; }\n'
SHIM = r"""
function wasiRun(bytes, out) {
  let mem = null, text = '';
  const imports = { wasi_snapshot_preview1: { fd_write(fd, iovs, n, nwritten) {
    const v = new DataView(mem.buffer);
    let total = 0;
    for (let i = 0; i < n; i++) {
      const p = v.getUint32(iovs + 8 * i, true), len = v.getUint32(iovs + 8 * i + 4, true);
      for (let k = 0; k < len; k++) text += String.fromCharCode(v.getUint8(p + k));
      total += len;
    }
    v.setUint32(nwritten, total, true);
    return 0;
  } } };
  const inst = new WebAssembly.Instance(new WebAssembly.Module(bytes), imports);
  mem = inst.exports.memory;
  inst.exports._start();
  out(text);
}
"""
FAILS = []
KNOWN = __import__("collections").Counter()     # limits of a tool, seen and set aside: how often


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, **kw)


def fail(part, msg):
    FAILS.append((part, msg))
    print(f"  DISAGREE {part}: {msg}")


def body_text(b, plain=False):
    return "\n".join("  " * i + t for i, t, _ in wasm.render_lines(wasm.decode(b), plain)) + "\n"


def roundtrip_ok(b):
    lines, again, errs = test_wasm.roundtrip(b)
    return (again == b and not errs), (errs[:2] if errs else "bytes differ" if again != b else "")


def no_names(b):
    """b without its `name` custom section (wasm-tools parse writes one for the $L labels)."""
    m = wasm.decode(b)
    m.fields = [f for f in m.fields if not (isinstance(f, wasm.Field) and f.kind == "custom" and f.v[0] == b"name")]
    return wasm.encode(m)


def tool_bytes(text, td, name="t"):
    """(wasm-tools parse bytes, wat2wasm bytes) of a text, or the tool's error."""
    p = Path(td) / f"{name}.wat"
    p.write_text(text)
    out = {}
    r = run(["wasm-tools", "parse", str(p), "-o", str(p.with_suffix(".wt.wasm"))])
    out["wasm-tools"] = no_names(p.with_suffix(".wt.wasm").read_bytes()) if r.returncode == 0 else r.stderr.decode()[:300]
    r = run(["wat2wasm", "--no-check", str(p), "-o", str(p.with_suffix(".wabt.wasm"))])
    out["wat2wasm"] = p.with_suffix(".wabt.wasm").read_bytes() if r.returncode == 0 else r.stderr.decode()[:300]
    return out


def normalize_print(text):
    """wasm-tools print's text in our plain form: comments dropped, floats and strings in our spelling."""
    out = []
    for line in text.splitlines():
        parts = re.split(r'("(?:[^"\\]|\\.)*")', line)            # comments only outside strings
        for k in range(0, len(parts), 2):
            parts[k] = re.sub(r"\s*\(;[^;]*;\)", "", parts[k])
            if ";;" in parts[k]:
                parts[k] = re.sub(r"\s*;;.*$", "", parts[k])
                parts = parts[:k + 1]
                break
        line = "".join(parts).rstrip()
        line = re.sub(r"\b(f32|f64)\.const ([^\s)]+)", lambda m: f"{m[1]}.const {wasm.fnum(wasm._float(m[2], 0, int(m[1][1:])), int(m[1][1:]))}", line)
        line = re.sub(r'"(?:[^"\\]|\\.)*"', lambda m: wasm.wstr(wasm.unstring(m[0], 0)), line)
        if line.strip():
            out.append(line)
    return "\n".join(out) + "\n"


def agree_print(part, b, td, name="p"):
    if any(f.v[2] == 12 for f in wasm.decode(b).of("custom")):
        KNOWN.update(("wasm-tools print names a custom section after the data count section `(after <the section before>)`, "
                  "which wasm-tools parse puts elsewhere; the listing writes `(before code)`: such modules are not compared in print",))
        return True
    p = Path(td) / f"{name}.wasm"
    p.write_bytes(b)
    r = run(["wasm-tools", "print", str(p)])
    if r.returncode:
        fail(part, f"wasm-tools print refused: {r.stderr.decode()[:200]}")
        return False
    theirs, ours = normalize_print(r.stdout.decode()), body_text(b, plain=True)
    if theirs != ours:
        a, c = theirs.splitlines(), ours.splitlines()
        k = next((i for i, (x, y) in enumerate(zip(a, c)) if x != y), min(len(a), len(c)))
        fail(part, f"print line {k + 1}: wasm-tools `{a[k] if k < len(a) else ''}` / ours `{c[k] if k < len(c) else ''}`")
        return False
    return True


def canonical(b: bytes) -> bytes:
    """The bytes the text tools make from our text: every `(@bytes …)` dropped, and the data count section only where
    an instruction needs it (wasm-tools and WABT ignore `(@datacount)`)."""
    m = wasm.decode(b)
    for x in m.fields:
        if isinstance(x, wasm.Func):
            x.type_raw = x.locals_raw = None
            for ins in x.body:
                ins.raw = None
            continue
        x.raw = None
        if x.kind in ("global", "elem", "data"):
            for ins in x.v[2] or []:
                ins.raw = None
    dc = wasm.needs_datacount(m)
    m.fields = [x for x in m.fields if not (isinstance(x, wasm.Field) and x.kind == "datacount") or dc]
    return wasm.encode(m)


def wabt_same(got: bytes, want: bytes) -> bool:
    """WABT's bytes and ours differ only in WABT's three known choices (see KNOWN)."""
    try:
        a, m = wasm.decode(canonical(got)), wasm.decode(want)
    except wasm.Bad:
        return False
    types = [f.v for f in m.of("type")]
    for f in m.funcs():
        f.body = [x for k, x in enumerate(f.body) if not (x.op.name == "else" and k + 1 < len(f.body) and f.body[k + 1].op.name == "end")]
        for ins in f.body:
            t = ins.imm[0] if ins.op.imm == "bt" else None
            if isinstance(t, int) and t < len(types) and not types[t][0] and len(types[t][1]) <= 1:
                ins.imm = (types[t][1][0] if types[t][1] else "",)
    return wasm.encode(a) == canonical(wasm.encode(m))


def placed_early(b: bytes) -> bool:
    """A custom section stands before the module's last other section."""
    m = wasm.decode(b)
    present = [wasm.SECB["code" if isinstance(f, wasm.Func) else f.kind] for f in m.fields
               if isinstance(f, wasm.Func) or f.kind != "custom"]
    last = max(present, key=wasm.ORDER.index) if present else 0
    return any(f.v[2] != last for f in m.of("custom"))


def agree_parse(part, b, td, want=None, name="t"):
    """Our text (canonical, annotations included) through both text tools must give `want` (default b)."""
    want = want if want is not None else b
    ok = True
    text = body_text(b)
    for tool, got in tool_bytes(text, td, name).items():
        if tool == "wat2wasm" and placed_early(b):
            KNOWN.update(("WABT 1.0.42 puts every custom section last, whatever its place says, and refuses `(before first)` and "
                      "`(after func)`: its bytes are not compared for a module with a custom section before its last section",))
            continue
        if tool == "wat2wasm" and isinstance(got, bytes) and got != want and wabt_same(got, want):
            KNOWN.update(("WABT 1.0.42 writes a table index of 64 to 127 as a two-byte LEB128, `block (type N)` as the short block "
                      "type when type N has no params and at most one result, and no `else` when its branch is empty (wasm-tools "
                      "writes what the text says): modules that differ only so are counted as agreeing",))
            continue
        if got != want:
            ok = False
            if os.environ.get("WASMCHECK_KEEP") and isinstance(got, bytes):
                k = Path(os.environ["WASMCHECK_KEEP"])
                k.mkdir(parents=True, exist_ok=True)
                stem = re.sub(r"\W+", "_", f"{part}_{tool}")
                (k / f"{stem}.wat").write_text(text)
                (k / f"{stem}.theirs.wasm").write_bytes(got)
                (k / f"{stem}.ours.wasm").write_bytes(want)
            fail(part, f"{tool}: " + (got if isinstance(got, str) else f"{len(got)} bytes, ours {len(want)}; first difference at "
                                      f"{next((i for i, (x, y) in enumerate(zip(got, want)) if x != y), min(len(got), len(want)))}"))
    return ok


# ------------------------------------------------------------------------------------------------ parts

def producers(td):
    print("producers: every module the tools make for the hello program")
    lst = mclist.read_file(HELLO, "wasm")
    ours = bytes(lst.words)
    td = Path(td)
    mods = {"ilk (the listing)": ours}
    if not HELLO_BIN.is_file() or HELLO_BIN.read_bytes() != ours:
        fail("producers", f"{HELLO_BIN.relative_to(ROOT)} is not the listing's bytes: `ilk words {HELLO.relative_to(ROOT)} -o {HELLO_BIN.relative_to(ROOT)}`")
    for tool, got in tool_bytes(body_text(ours), td, "hello").items():
        mods[f"{tool} of the listing's text"] = got if isinstance(got, bytes) else b""
        if got != ours:
            fail("producers", f"{tool} of the listing's text is not the listing's bytes")
    (td / "h.wasm").write_bytes(ours)
    (td / "hn.wasm").write_bytes((td / "hello.wt.wasm").read_bytes())       # with wasm-tools' name section
    mods["wasm-tools parse, with its name section"] = (td / "hn.wasm").read_bytes()
    run(["wasm-tools", "print", str(td / "hn.wasm"), "-o", str(td / "hp.wat")])
    run(["wasm-tools", "parse", str(td / "hp.wat"), "-o", str(td / "hp.wasm")])
    mods["wasm-tools print | parse"] = (td / "hp.wasm").read_bytes()
    run(["wasm2wat", str(td / "h.wasm"), "-o", str(td / "hw.wat")])
    run(["wat2wasm", "--debug-names", str(td / "hw.wat"), "-o", str(td / "hw.wasm")])
    mods["wasm2wat | wat2wasm --debug-names"] = (td / "hw.wasm").read_bytes()
    for lvl in ("-O0", "-O1", "-O2", "-O3", "-O4", "-Os", "-Oz"):
        r = run(["wasm-opt", lvl, "--all-features", str(td / "hn.wasm"), "-o", str(td / f"ho{lvl}.wasm")])
        mods[f"wasm-opt {lvl}"] = (td / f"ho{lvl}.wasm").read_bytes() if not r.returncode else b""
    run(["wasm-as", "--all-features", str(td / "hp.wat"), "-o", str(td / "has.wasm")])
    if (td / "has.wasm").is_file():
        mods["wasm-as (Binaryen) of wasm-tools print"] = (td / "has.wasm").read_bytes()
    (td / "hello.c").write_text(HELLO_C)
    cflags = {f"clang {o}": [o] for o in ("-O0", "-O1", "-O2", "-O3", "-Os", "-Oz")}
    cflags.update({"clang -O2 -g": ["-O2", "-g"], "clang -Oz --strip-all": ["-Oz", "-Wl,--strip-all"],
                   "clang -O2 --emit-relocs": ["-O2", "-Wl,--emit-relocs"], "clang -O2 -flto": ["-O2", "-flto"],
                   "clang -O0 -g --no-entry -nostdlib": None})
    for name, fl in cflags.items():
        out = td / (re.sub(r"\W+", "_", name) + ".wasm")
        if fl is None:
            (td / "bare.c").write_text("__attribute__((export_name(\"add\"))) int add(int a, int b) { return a + b; }\n")
            r = run(["clang", "--target=wasm32", "-O0", "-g", "-nostdlib", "-Wl,--no-entry", str(td / "bare.c"), "-o", str(out)])
        else:
            r = run(["clang", "--target=wasm32-wasip1", *fl, str(td / "hello.c"), "-o", str(out)])
        if r.returncode:
            fail("producers", f"{name} did not build: {r.stderr.decode()[:200]}")
            continue
        mods[name] = out.read_bytes()
    n = 0
    for name, b in mods.items():
        if not b:
            fail("producers", f"{name}: no module")
            continue
        try:
            ok, why = roundtrip_ok(b)
        except wasm.Bad as ex:
            ok, why = False, f"refused at byte {ex.at}: {ex}"
        r = run(["wasm-tools", "validate", "--features", "all", "-"], input=b)
        valid = "valid" if r.returncode == 0 else "INVALID"
        lst_path = td / (re.sub(r"\W+", "_", name) + ".ilk.wasm.htm")
        if ok:
            p = td / "m.wasm"
            p.write_bytes(b)
            if mclist.from_module(str(p), str(lst_path), quiet=True) or bytes(mclist.read_file(lst_path, "wasm").words) != b:
                ok, why = False, "the listing file does not read back"
            n += ok
        print(f"  {'ok  ' if ok else 'FAIL'} {name}: {len(b)} bytes, {valid}" + ("" if ok else f": {why}"))
        if not ok:
            fail("producers", f"{name}: {why}")
    r = run(["clang", "--target=wasm32-wasip1", "-O2", "-c", str(td / "hello.c"), "-o", str(td / "hello.o")])
    try:
        wasm.decode((td / "hello.o").read_bytes())
        fail("producers", "the relocatable object was not refused")
    except wasm.Bad as ex:
        print(f"  ok   clang -c (relocatable object): refused at byte {ex.at}, as it must be: {str(ex)[:70]}...")
    print(f"producers: {n} of {len(mods)} modules round-trip exactly")
    return mods


def rows(td):
    print("rows: every row of wasm.toml, both ways, against wasm-tools and WABT")
    g = test_wasm.Gen(random.Random(5), 0)
    by_code = wasm.table()[0]
    n = bad = 0
    for code, op in sorted(by_code.items()):
        m = g.module(0, 0)
        body = []
        for _ in range(6):                               # varied immediates; blocks are closed again
            imm = g.imm(op, 1, 5)
            if op.cls == "vfp":                          # its constant is printed as four numbers: the tools must read them back
                body.append(wasm.Ins(wasm.table()[1]["v128.const"][0], (b"".join(g.imm(wasm.table()[1]["f32.const"][0], 1, 5)[0]
                                                                                .to_bytes(4, "little") for _ in range(4)),)))
            body.append(wasm.Ins(op, imm))
            if op.name in ("block", "loop", "if"):
                body.append(wasm.Ins(wasm.table()[1]["end"][0]))
        if op.name in ("else", "end"):
            body = [wasm.Ins(wasm.table()[1]["if"][0], ("",)), wasm.Ins(wasm.table()[1]["else"][0]), wasm.Ins(wasm.table()[1]["end"][0])]
        blk = wasm.Ins(wasm.table()[1]["block"][0], ("",))
        f = wasm.Func(0, [], [blk] + body + [wasm.Ins(wasm.table()[1]["end"][0])])
        m.fields.insert(next(i for i, x in enumerate(m.fields) if isinstance(x, wasm.Field) and x.kind == "data"), f)
        m.fields = [x for x in m.fields if not (isinstance(x, wasm.Field) and x.kind == "datacount")]
        if op.name in ("memory.init", "data.drop"):
            m.fields.insert(m.fields.index(f), wasm.Field("datacount", len(m.of("data"))))
        b = wasm.encode(m)
        ok = agree_parse(f"row {op.name}", b, td, want=canonical(b), name="row") & agree_print(f"row {op.name}", b, td, name="row")
        n += 1
        bad += not ok
    print(f"rows: {n} rows, {bad} disagree")


def rand(td, count):
    print(f"random: {count} random modules, both ways")
    r = random.Random(77)
    bad = 0
    for i in range(count):
        odd = 0 if i % 2 == 0 else 0.1
        m = test_wasm.Gen(r, odd).module(3, 25)
        if any(f.rest is not None for f in m.funcs()):
            for f in m.funcs():
                if f.rest is not None:
                    f.rest = None
                    depth = 0
                    for x in f.body:
                        depth += x.op.name in ("block", "loop", "if")
                        depth -= x.op.name == "end"
                    f.body += [wasm.Ins(wasm.table()[1]["end"][0])] * depth
        b = wasm.encode(m)
        want = canonical(b)
        ok = agree_parse(f"random {i}", b, td, want=want)
        if odd == 0:
            ok &= agree_print(f"random {i}", b, td)
        bad += not ok
    print(f"random: {count} modules, {bad} disagree")


def engines(td):
    print("engines: the hello on V8 (Node, Chromium), SpiderMonkey and JavaScriptCore")
    b = bytes(mclist.read_file(HELLO, "wasm").words)
    td = Path(td)
    (td / "hello.wasm").write_bytes(b)
    res = {}
    js = ("import { WASI } from 'node:wasi'; import { readFileSync } from 'node:fs';\n"
          "const w = new WASI({ version: 'preview1', args: [], env: {} });\n"
          f"const m = await WebAssembly.compile(readFileSync({json.dumps(str(td / 'hello.wasm'))}));\n"
          "const i = await WebAssembly.instantiate(m, w.getImportObject()); w.start(i);\n")
    (td / "run.mjs").write_text(js)
    r = run(["node", str(td / "run.mjs")])
    res[f"Node {run(['node', '--version']).stdout.decode().strip()} (V8, node:wasi)"] = r.stdout.decode() + r.stderr.decode()
    arr = "new Uint8Array([" + ",".join(map(str, b)) + "])"
    shell = SHIM + f"wasiRun({arr}, (t) => print(t.replace(/\\n$/, '')));\n"
    (td / "shell.js").write_text(shell)
    js_shell = shutil.which("js")
    if js_shell:
        r = run([js_shell, str(td / "shell.js")])
        res[f"SpiderMonkey {run([js_shell, '--version']).stdout.decode().strip()} (js shell)"] = r.stdout.decode() + r.stderr.decode()
    if Path(JSC).is_file():
        r = run([JSC, str(td / "shell.js")])
        res[f"JavaScriptCore ({JSC})"] = r.stdout.decode() + r.stderr.decode()
    page = ("<!doctype html><meta charset=utf-8><title>hello</title><pre id=o>not run</pre><script>" + SHIM +
            f"wasiRun(Uint8Array.from(atob('{base64.b64encode(b).decode()}'), (c) => c.charCodeAt(0)), "
            "(t) => { document.getElementById('o').textContent = t; });</script>")
    (td / "hello.html").write_text(page)
    chrome = shutil.which("chromium") or shutil.which("google-chrome")
    if chrome:
        r = run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--dump-dom", (td / "hello.html").as_uri()], timeout=60)
        m = re.search(r'<pre id="o">(.*?)</pre>', r.stdout.decode(), re.S)
        res[f"{run([chrome, '--version']).stdout.decode().strip()} (headless, V8)"] = m[1] if m else r.stderr.decode()[-300:]
    for name, out in res.items():
        ok = GREETING in out
        print(f"  {'ok  ' if ok else 'FAIL'} {name}: {out.strip()[:80]!r}")
        if not ok:
            fail("engines", name)


def main(argv):
    parts = [a for a in argv if not a.startswith("--") and not a.isdigit()] or ["producers", "rows", "random", "engines"]
    count = next((int(a) for a in argv if a.isdigit()), 200)
    for t in ("wasm-tools", "wat2wasm", "wasm-opt", "clang", "node"):
        if not shutil.which(t):
            sys.exit(f"wasmcheck: `{t}` is not on PATH: eval \"$(tools/wasm-toolchain env)\" first")
    print(run(["wasm-tools", "--version"]).stdout.decode().strip(), "| wabt", run(["wat2wasm", "--version"]).stdout.decode().strip(),
          "|", run(["wasm-opt", "--version"]).stdout.decode().strip(), "|", run(["clang", "--version"]).stdout.decode().splitlines()[0])
    with tempfile.TemporaryDirectory() as td:
        if "producers" in parts:
            producers(td)
        if "rows" in parts:
            rows(td)
        if "random" in parts:
            rand(td, count)
        if "engines" in parts:
            engines(td)
    for k, n in sorted(KNOWN.items()):
        print(f"known ({n} times): {k}")
    print(f"wasmcheck: {len(FAILS)} disagreement(s)")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
