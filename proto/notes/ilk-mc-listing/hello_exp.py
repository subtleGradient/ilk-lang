"""hello.ilk experiment (2026-12-09): machine-code listings as the only source. No assembler, no compiler.

    python3 hello_exp.py words LISTING           listing -> words (hex), via the prototype re-assembler
    python3 hello_exp.py elf LISTING OUT         listing -> a static AArch64 Linux ELF executable
    python3 hello_exp.py run LISTING [N]         map the listing's words executable and call them as a cell:
                                                 long cell(uint8_t *buf); prints the return value and buf[:N]

Experimental tooling for proto/hello.ilk/ only. The real lister/assembler is task-ilk-mc-roundtrip's, and building
cells from listings inside `ilk` is task-ilk-mc-source's.
"""
import ctypes, mmap, os, platform, struct, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mclist_proto as mc  # noqa: E402


def words(path):
    cell, ws, kinds, annos = mc.parse(path)
    return cell, ws


def elf(ws, out):
    """Minimal static ELF64 (EM_AARCH64): one RX PT_LOAD of the whole file at 0x400000; entry is the first word."""
    base, ehsz, phsz = 0x400000, 64, 56
    code = struct.pack(f"<{len(ws)}I", *ws)
    entry = base + ehsz + phsz
    size = ehsz + phsz + len(code)
    eh = (b"\x7fELF" + bytes([2, 1, 1, 0]) + bytes(8)
          + struct.pack("<HHIQQQIHHHHHH", 2, 183, 1, entry, ehsz, 0, 0, ehsz, phsz, 1, 0, 0, 0))
    ph = struct.pack("<IIQQQQQQ", 1, 5, 0, base, base, size, size, 0x10000)
    with open(out, "wb") as f:
        f.write(eh + ph + code)
    os.chmod(out, 0o755)


def run(ws, n):
    code = struct.pack(f"<{len(ws)}I", *ws)
    libc = ctypes.CDLL(None)
    if platform.system() == "Darwin":
        MAP_JIT = 0x800
        libc.mmap.restype = ctypes.c_void_p
        libc.mmap.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_long]
        p = libc.mmap(None, 16384, 7, mmap.MAP_PRIVATE | mmap.MAP_ANON | MAP_JIT, -1, 0)
        assert p not in (None, ctypes.c_void_p(-1).value), "mmap MAP_JIT failed"
        libc.pthread_jit_write_protect_np(0)
        ctypes.memmove(p, code, len(code))
        libc.pthread_jit_write_protect_np(1)
        libc.sys_icache_invalidate(ctypes.c_void_p(p), ctypes.c_size_t(len(code)))
    else:
        # Linux: glibc exports no __clear_cache, so map the words from a file read+exec instead of copying them into
        # anonymous memory; the arm64 kernel syncs the I-cache when it maps an executable page.
        import tempfile
        libc.mmap.restype = ctypes.c_void_p
        libc.mmap.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_long]
        with tempfile.TemporaryFile() as f:
            f.write(code.ljust(4096, b"\0"))
            f.flush()
            p = libc.mmap(None, 4096, mmap.PROT_READ | mmap.PROT_EXEC, mmap.MAP_PRIVATE, f.fileno(), 0)
        assert p not in (None, ctypes.c_void_p(-1).value), "mmap failed"
    fn = ctypes.CFUNCTYPE(ctypes.c_long, ctypes.c_void_p)(p)
    buf = (ctypes.c_uint8 * 32)(*([0xAA] * 32))          # guard bytes past the 16 the cell may write
    r = fn(ctypes.addressof(buf))
    return r, bytes(buf)


GEN_OPEN = r'<ilk-gen use="([a-z0-9_]+)"((?: [a-z]+="[^"<>&]*")*)>'


def gen(path, write=False):
    """Re-run every <ilk-gen> block with gen.js and compare (or, with write, replace) its generated lines.
    Returns the list of blocks that differ, as (line number, use, committed lines, generated lines)."""
    import json, re, subprocess
    lines = open(path, encoding="utf-8").read().split("\n")
    out, diffs, i = [], [], 0
    here = os.path.dirname(os.path.abspath(__file__))
    doc = [dict(re.findall(r' ([a-z]+)="([^"]*)"', m.group(2)), use=m.group(1))
           for l in lines if (m := re.fullmatch(GEN_OPEN, l))]
    while i < len(lines):
        m = re.fullmatch(GEN_OPEN, lines[i])
        if not m:
            out.append(lines[i]); i += 1; continue
        start, j = i, i + 1
        while lines[j] != "</ilk-gen>":
            j += 1
        attrs = dict(re.findall(r' ([a-z]+)="([^"]*)"', m.group(2)))
        r = json.loads(subprocess.run(["node", os.path.join(here, "gen.js"), m.group(1), json.dumps(attrs), json.dumps(doc)],
                                      check=True, capture_output=True, text=True).stdout)
        new = mc.render(r["words"], list(r["kinds"]))
        old = lines[start + 1:j]
        if new != old:
            diffs.append((start + 1, m.group(1), old, new))
        out += [lines[start]] + (new if write else old) + ["</ilk-gen>"]
        i = j + 1
    if write and diffs:
        open(path, "w", encoding="utf-8").write("\n".join(out))
    return diffs


if __name__ == "__main__":
    cmd, path = sys.argv[1], sys.argv[2]
    if cmd in ("gen-check", "gen"):
        d = gen(path, write=(cmd == "gen"))
        for n, use, old, new in d:
            print(f"{path}:{n}: <ilk-gen use={use}> {'regenerated' if cmd == 'gen' else 'differs'}: "
                  f"{len(old)} committed line(s) vs {len(new)} generated")
        print(f"{path}: {'regenerated' if cmd == 'gen' else 'stale'} {len(d)} block(s)" if d else f"{path}: generators match")
        sys.exit(1 if d and cmd == "gen-check" else 0)
    cell, ws = words(path)
    if cmd == "words":
        print(cell, " ".join(f"{w:08x}" for w in ws))
    elif cmd == "elf":
        elf(ws, sys.argv[3])
        print(f"wrote {sys.argv[3]} ({64 + 56 + 4 * len(ws)} bytes)")
    elif cmd == "run":
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 16
        r, b = run(ws, n)
        print(f"{platform.system()} {platform.machine()}: returned {r}; buf = {b[:n]!r}; guard intact = {b[16:] == bytes([0xAA] * 16)}")
