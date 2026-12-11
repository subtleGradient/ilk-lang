"""Behaviour graders: run a listing's words in an emulator (Unicorn, AArch64) and look only at what they do.

grade(spec, words) -> (tests passed, tests run, None or (message, word index or None)). A cell gets its arguments in
x0.., garbage in every other register, its buffers on separate pages filled with a guard pattern, and a read+execute code
page. Besides the expected result, every case requires: nothing written outside the buffers the contract names,
x19-x29, sp and the low halves of v8-v15 preserved, and a return within MAXSTEPS instructions. A program gets emulated
Linux write/exit only. Evidence label: `sampled` (the listed inputs only).
"""
import math, random, struct

MAXSTEPS = 200000
CODE, STACK, RETPAD, BUF = 0x10000, 0x200000, 0x300000, 0x400000
GUARD = 0xA7
M64 = (1 << 64) - 1


class Fault(Exception):
    def __init__(self, msg, pc=None):
        super().__init__(msg)
        self.msg, self.pc = msg, pc


def emulate(words, args=(), bufs=(), program=False):
    """-> dict(ret, bufs: {addr: page bytes}, out, exit). bufs: [(addr, bytes)], each on its own guarded page."""
    import unicorn as U
    import unicorn.arm64_const as A
    mu = U.Uc(U.UC_ARCH_ARM64, U.UC_MODE_ARM)
    mu.reg_write(A.UC_ARM64_REG_CPACR_EL1, 3 << 20)
    code = struct.pack(f"<{len(words)}I", *words)
    mu.mem_map(CODE, 0x10000, U.UC_PROT_READ | U.UC_PROT_EXEC)
    mu.mem_write(CODE, code)
    mu.mem_map(STACK, 0x10000)
    mu.mem_map(RETPAD, 0x1000, U.UC_PROT_READ | U.UC_PROT_EXEC)
    for a, b in bufs:
        mu.mem_map(a & ~0xFFF, 0x1000)
        mu.mem_write(a & ~0xFFF, bytes([GUARD]) * 0x1000)
        mu.mem_write(a, b)
    sp = STACK + 0x8000
    X = [getattr(A, f"UC_ARM64_REG_X{i}") for i in range(31)]
    for i in range(31):
        mu.reg_write(X[i], (0xBAD0000000000000 | i * 0x1111111) if not program else 0)
        mu.reg_write(getattr(A, f"UC_ARM64_REG_V{i}"), (0x7FC0BAD0 << 96) | (0xBAD << 64) | 0xBADBAD00 | i)
    mu.reg_write(A.UC_ARM64_REG_V31, 0xBADBADBAD)
    for i, a in enumerate(args):
        mu.reg_write(X[i], a & M64)
    mu.reg_write(X[30], RETPAD)
    mu.reg_write(A.UC_ARM64_REG_SP, sp)
    saved = [mu.reg_read(X[i]) for i in range(19, 30)]
    savedv = [mu.reg_read(getattr(A, f"UC_ARM64_REG_V{i}")) & M64 for i in range(8, 16)]
    st = {"out": b"", "writes": 0, "exit": None, "fault": None}
    end = CODE + len(code)

    def stop(msg):
        if st["fault"] is None:
            st["fault"] = Fault(msg, (mu.reg_read(A.UC_ARM64_REG_PC) - CODE) // 4)
        mu.emu_stop()

    def on_code(uc, addr, size, _):
        if CODE <= addr < CODE + 0x10000 and not addr < end:
            st["fault"] = Fault("ran past the end of the code", len(words) - 1)
            uc.emu_stop()

    def on_mem(uc, access, addr, size, value, _):
        st["fault"] = Fault(f"{'write to' if access in (U.UC_MEM_WRITE_UNMAPPED, U.UC_MEM_WRITE_PROT) else 'read of' if access in (U.UC_MEM_READ_UNMAPPED, U.UC_MEM_READ_PROT) else 'jump to'}"
                            f" a bad address 0x{addr:x}", (uc.reg_read(A.UC_ARM64_REG_PC) - CODE) // 4)
        return False

    def on_intr(uc, no, _):
        pc = (uc.reg_read(A.UC_ARM64_REG_PC) - CODE) // 4 - (1 if no == 2 else 0)
        if no != 2 or not program:
            st["fault"] = Fault("illegal or undefined instruction" if no != 2 else "a syscall is not allowed in a function", pc)
            uc.emu_stop()
            return
        n, a0, a1, a2 = (uc.reg_read(X[i]) for i in (8, 0, 1, 2))
        if n == 93:
            st["exit"] = a0 & 0xFF
            uc.emu_stop()
        elif n == 64 and a0 in (1, 2):
            if a2 > 4096:
                st["fault"] = Fault(f"write of {a2} bytes: the length register looks wrong", pc)
                uc.emu_stop()
                return
            st["writes"] += 1
            try:
                st["out"] += bytes(uc.mem_read(a1, a2)) if a0 == 1 else b""
                uc.reg_write(X[0], a2)
            except U.UcError:
                uc.reg_write(X[0], -14 & M64)
        else:
            st["fault"] = Fault(f"unexpected syscall: number {n}, register 0 = {a0}", pc)
            uc.emu_stop()
    mu.hook_add(U.UC_HOOK_CODE, on_code)
    mu.hook_add(U.UC_HOOK_MEM_INVALID, on_mem)
    mu.hook_add(U.UC_HOOK_INTR, on_intr)
    if not words:
        raise Fault("there are no instructions")
    try:
        mu.emu_start(CODE, RETPAD, count=MAXSTEPS)
    except U.UcError as ex:
        if st["fault"] is None:
            st["fault"] = Fault("illegal or undefined instruction" if ex.errno == U.UC_ERR_INSN_INVALID else str(ex),
                                (mu.reg_read(A.UC_ARM64_REG_PC) - CODE) // 4)
    if st["fault"]:
        raise st["fault"]
    if program:
        if st["exit"] is None:
            raise Fault("the program never called exit (a loop without end, or it returned)")
        return st
    if mu.reg_read(A.UC_ARM64_REG_PC) != RETPAD:
        raise Fault(f"did not return after {MAXSTEPS} instructions (a loop without end?)")
    if mu.reg_read(A.UC_ARM64_REG_SP) != sp:
        raise Fault("sp was not restored")
    for j, i in enumerate(range(19, 30)):
        if mu.reg_read(X[i]) != saved[j]:
            raise Fault(f"register x{i} must be preserved, but it changed")
    for j, i in enumerate(range(8, 16)):
        if mu.reg_read(getattr(A, f"UC_ARM64_REG_V{i}")) & M64 != savedv[j]:
            raise Fault(f"vector register {i} must be preserved, but it changed")
    st["ret"] = mu.reg_read(X[0])
    st["bufs"] = {a: bytes(mu.mem_read(a & ~0xFFF, 0x1000)) for a, _ in bufs}
    return st


# ------------------------------------------------------------------------------------------------- cases
# A case: (description, args, [(addr, bytes before)], expected return or None, {addr: bytes after}).

def _s(x):
    return x - (1 << 64) if x >> 63 else x


def ints(n, fn, small=False):
    r = random.Random(n)
    edge = [0, 1, 2, 5, 14, 255, 4096, 65536] + ([] if small else [-1, -2, -77, (1 << 63) - 1, -(1 << 63)])
    rows = [tuple(r.choice(edge) for _ in range(n)) for _ in range(16)]
    rows += [tuple(r.randrange(0, 1 << 20) if small else r.randrange(-(1 << 62), 1 << 62) for _ in range(n)) for _ in range(8)]
    for row in dict.fromkeys(rows):
        yield f"inputs {', '.join(map(str, row))}", row, [], fn(*row) & M64, {}


A1, A2, A3, A4 = (BUF + k * 0x10000 + 0x400 for k in range(4))


def c_hello(p):
    yield "", (A1,), [(A1, b"\x55" * 16)], p["ret"], {A1: p["text"].encode().ljust(16, b"\0")}


def c_zero(p):
    for a in (A1, A1 + 8, A1 + 64):
        yield "", (a,), [(a, bytes(range(1, 17)))], None, {a: bytes(16)}


def c_copy(p):
    r = random.Random(3)
    for k in range(4):
        b = bytes(r.randrange(256) for _ in range(16))
        yield "", (A1 + 8 * k, A2), [(A1 + 8 * k, b"\x55" * 16), (A2, b)], None, {A1 + 8 * k: b, A2: b}


def c_strlen(p):
    for t in (b"", b"a", b"hello", b"\xff\x80 high bytes", b"x" * 100):
        b = t + b"\0tail"
        yield f"the string {t!r}", (A1,), [(A1, b)], len(t), {A1: b}


def c_sumwords(p):
    r = random.Random(5)
    for n in (1, 2, 3, 8, 50):
        xs = [r.randrange(1 << 40) for _ in range(n)]
        b = struct.pack(f"<{n}Q", *xs)
        yield f"{n} numbers", (A1, n), [(A1, b)], sum(xs), {A1: b}


def q(xs):
    return struct.pack(f"<{len(xs)}q", *xs)


def c_memcmp(p):
    r = random.Random(11)
    for n in (0, 1, 2, 7, 16, 33):
        a = bytes(r.randrange(256) for _ in range(n)) + b"\x01"
        for k in {None, 0, n // 2, n - 1} if n else {None}:
            b = bytearray(a[:n] + b"\xfe")                  # the bytes after the end differ: reading on gives a wrong answer
            if k is not None:
                b[k] ^= 0x80 | r.randrange(128)
                for j in range(k + 1, n):
                    b[j] = r.randrange(256)
            b = bytes(b)
            want = 0 if k is None else a[k] - b[k]
            yield (f"{n} bytes" + (", all equal" if k is None else f", first difference at byte {k}"),
                   (A1, A2, n), [(A1, a), (A2, b)], want, {A1: a, A2: b})


def c_reverse(p):
    r = random.Random(12)
    for n in (0, 1, 2, 3, 8, 9, 31):
        b = bytes(r.randrange(256) for _ in range(n))
        yield f"{n} bytes", (A1, n), [(A1, b + b"\x55")], None, {A1: b[::-1] + b"\x55"}


def c_utoa(p):
    for v in (0, 7, 9, 10, 42, 100, 1009, 65536, 4294967296, (1 << 64) - 1):
        s = str(v).encode()
        yield f"the number {v}", (A1, v), [(A1, b"\x55" * 24)], len(s), {A1: s.ljust(24, b"\x55")}


def c_sort(p):
    r = random.Random(13)
    for xs in ([], [5], [1, 2], [2, 1], [3, -1, 2], [0, 0, -5, 0], list(range(9, -1, -1)), [r.randrange(-99, 99) for _ in range(25)],
               [(1 << 62), -(1 << 63), (1 << 63) - 1, -1]):
        yield f"the {len(xs)} numbers {xs[:10]}", (A1, len(xs)), [(A1, q(xs))], None, {A1: q(sorted(xs))}


def c_search(p):
    for xs in ([], [4], [4, 9], [1, 3, 5], [-7, -2, 0, 6, 8], list(range(-30, 70, 7))):
        for k in sorted({x + d for x in xs for d in (0, 1)} | {-100}):
            yield f"the array {xs} and the key {k}", (A1, len(xs), k), [(A1, q(xs))], xs.index(k) if k in xs else -1, {A1: q(xs)}


def c_axpy(p):
    r = random.Random(14)
    for n, a in ((4, 2.0), (8, -0.5), (12, 0.0), (32, 3.0)):       # small binary fractions: exact, fused or not
        x, y = ([r.randrange(-64, 64) / 4 for _ in range(n)] for _ in range(2))
        f = lambda v: struct.pack(f"<{len(v)}f", *v)   # noqa: E731
        yield (f"n={n}, a={a}", (A1, A2, n, A3), [(A1, f(y)), (A2, f(x)), (A3, f([a]))], None,
               {A1: f([v + a * u + 0.0 for u, v in zip(x, y)]), A2: f(x), A3: f([a])})


def c_bias(p):
    r = random.Random(7)
    inf = -math.inf
    for L, Lq, ld in ((1, 4, 4), (4, 4, 4), (6, 8, 8), (13, 16, 20)):
        pos = [r.choice([0, 5, 63, 64, 65, 80, 99, 100, 101, 130, 200]) for _ in range(L)]
        seg = [r.choice([0, 1, 2]) for _ in range(L)]
        sp, ss = pos + [0] * (Lq - L), seg + [-1] * (Lq - L)
        pad = struct.pack("<I", 0x55555555)
        bg, bl = [], []
        for m in range(Lq):
            for k in range(ld):
                g = k < Lq and (m == k or (ss[m] >= 0 and ss[k] >= 0 and (ss[m] == 0 or ss[k] == 0 or ss[m] == ss[k])))
                lo = g and (m == k or abs(sp[m] - sp[k]) <= p["window"])
                bg.append(pad if k >= Lq else struct.pack("<f", 0.0 if g else inf))
                bl.append(pad if k >= Lq else struct.pack("<f", 0.0 if lo else inf))
        bp, bs = struct.pack(f"<{L}i", *pos), struct.pack(f"<{L}i", *seg)
        blank = pad * (Lq * ld)
        yield (f"L={L} Lq={Lq}", (A1, A2, A3, A4, L, Lq, ld), [(A1, blank), (A2, blank), (A3, bp), (A4, bs)], None,
               {A1: b"".join(bg), A2: b"".join(bl), A3: bp, A4: bs})


CASES = {
    "add_k": lambda p: ints(2, lambda a, b: a + b + p["k"]),
    "twice_sum": lambda p: ints(2, lambda a, b: 2 * (a + b)),
    "add1": lambda p: ints(1, lambda a: a + 1),
    "sum3": lambda p: ints(3, lambda a, b, c: a + b + c),
    "max": lambda p: ints(2, max),
    "sumto": lambda p: ((f"input {n}", (n,), [], n * (n + 1) // 2, {}) for n in (0, 1, 2, 3, 10, 100, 5000)),
    "hello": c_hello, "zero16": c_zero, "memcpy16": c_copy, "strlen": c_strlen, "sumwords": c_sumwords, "bias": c_bias,
    "memcmp": c_memcmp, "reverse": c_reverse, "utoa": c_utoa, "sort": c_sort, "search": c_search, "axpy": c_axpy,
}


def show(b):
    return repr(b)[1:] if all(32 <= c < 127 or c in (0, 10) for c in b) else b.hex(" ", 4)


def grade(spec, words):
    if spec["kind"] == "program":
        try:
            st = emulate(words, program=True)
        except Fault as f:
            return 0, 1, (f.msg, f.pc)
        if st["out"] != spec["stdout"].encode():
            return 0, 1, (f"stdout was {st['out']!r}, expected {spec['stdout'].encode()!r}", None)
        if st["exit"] != spec["exit"]:
            return 0, 1, (f"the exit code was {st['exit']}, expected {spec['exit']}", None)
        if st["writes"] != spec.get("writes", st["writes"]):
            return 0, 1, (f"the output is right, but it took {st['writes']} write call(s); the task asks for {spec['writes']}", None)
        return 1, 1, None
    cases = list(CASES[spec["fn"]](spec))
    ok, first = 0, None
    for desc, args, bufs, ret, after in cases:
        pre = f"with {desc}: " if desc else ""
        try:
            st = emulate(words, args, bufs)
        except Fault as f:
            first = first or (pre + f.msg, f.pc)
            continue
        err = None
        for a, want in after.items():
            page, o = st["bufs"][a], a & 0xFFF
            got = page[o:o + len(want)]
            if got != want and not err:
                k = next(i for i in range(len(want)) if got[i] != want[i])
                w = k & ~15
                err = f"memory is wrong at byte {k}: got {show(got[w:w + 16])}, expected {show(want[w:w + 16])}"
            elif (page[:o] + page[o + len(want):]).strip(bytes([GUARD])) and not err:
                err = "wrote outside the buffer it was given"
        if ret is not None and st["ret"] != ret & M64 and not err:
            err = f"returned {_s(st['ret'])}, expected {_s(ret & M64)}"
        if err:
            first = first or (pre + err, None)
        else:
            ok += 1
    return ok, len(cases), first
