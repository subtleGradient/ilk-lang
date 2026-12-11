"""A float32 product in integers, against this host's FMUL .4S (AArch64 Linux; light). Scratch work for retro 2: it sizes the
definition the Lean model would need, and shows that FPCR matters. It is not the admission test.

    python3 fmul.py"""
import ctypes
import random
import subprocess
import tempfile
from pathlib import Path


def mul(a,b):  
    s=(a^b)&0x80000000; ea,eb=a>>23&255,b>>23&255; fa,fb=a&0x7fffff,b&0x7fffff
    na,nb=ea==255 and fa>0, eb==255 and fb>0
    if na or nb:
        for q in (0,1):
            for w,n,fr in ((a,na,fa),(b,nb,fb)):
                if n and (fr>>22)==q: return w|0x400000
    if ea==255 or eb==255:
        return 0x7fc00000 if (a&0x7fffffff)==0 or (b&0x7fffffff)==0 else s|0x7f800000
    ma,xa=(fa,1) if ea==0 else (fa|1<<23,ea); mb,xb=(fb,1) if eb==0 else (fb|1<<23,eb)
    m=ma*mb; e=xa+xb-300          # value = m*2^e
    if m==0: return s
    q=max(m.bit_length()-24+e,-149); sh=q-e   # quantum 2^q
    if sh<=0: n=m<<-sh
    else:
        n,r=m>>sh,m&((1<<sh)-1); h=1<<(sh-1); n+= r>h or (r==h and n&1)
    if n==1<<24: n>>=1; q+=1
    if n<1<<23: return s|n
    E=q+150
    return s|(0x7f800000 if E>=255 else E<<23|n&0x7fffff)


ASM = """.text
.globl go
go: mrs x9, fpcr
    msr fpcr, x4
1:  ld1 {v0.4s}, [x1], #16
    ld1 {v1.4s}, [x2], #16
    fmul v0.4s, v0.4s, v1.4s
    st1 {v0.4s}, [x0], #16
    subs x3, x3, #4
    b.gt 1b
    msr fpcr, x9
    ret
"""
random.seed(1)
EDGE = [0, 1, 2, 3, 0x400000, 0x7fffff, 0x800000, 0x800001, 0x3f800000, 0x3f800001, 0x3f7fffff, 0x3fc00000, 0x40000000, 0x20000000,
        0x1f800000, 0x1fffffff, 0x5f800000, 0x5f7fffff, 0x7f7fffff, 0x7f800000, 0x7f800001, 0x7fbfffff, 0x7fc00000, 0x7fc12345]
EDGE += [w | 1 << 31 for w in EDGE]
pairs = [(a, b) for a in EDGE for b in EDGE]
while len(pairs) < 1000000:                      # exponents chosen so that results land on every region and its edges
    e = random.choice([random.randrange(1, 255), random.randrange(1, 128)])
    target = random.choice([random.randrange(-30, 4), random.randrange(1, 254), random.randrange(252, 258)])
    o = min(254, max(0, target + 127 - e))
    f = lambda: random.choice([random.getrandbits(23), random.getrandbits(11) << 12, 0, 0x7fffff])
    pairs.append((random.getrandbits(1) << 31 | e << 23 | f(), random.getrandbits(1) << 31 | o << 23 | f()))
with tempfile.TemporaryDirectory() as d:
    (Path(d) / "f.s").write_text(ASM)
    subprocess.run(["gcc", "-shared", "-nostdlib", "-o", d + "/f.so", d + "/f.s"], check=True)
    go = ctypes.CDLL(d + "/f.so").go
    n = len(pairs)
    V = ctypes.c_uint32 * n
    A, B, Y = V(*[p[0] for p in pairs]), V(*[p[1] for p in pairs]), V()
    want = [mul(a, b) for a, b in pairs]
    for name, fpcr in (("default", 0), ("round to zero", 3 << 22), ("flush to zero", 1 << 24), ("default NaN", 1 << 25)):
        go(Y, A, B, ctypes.c_long(n), ctypes.c_long(fpcr))
        print(f"FPCR {name}: {sum(y != w for y, w in zip(Y, want))} of {n} differ from the integer definition")
sub = sum(0 < (w & 0x7fffffff) < 0x800000 for w in want)
print(f"results: {sub} subnormal, {sum((w & 0x7fffffff) == 0x7f800000 for w in want)} infinite, {sum((w & 0x7fffffff) > 0x7f800000 for w in want)} NaN")
