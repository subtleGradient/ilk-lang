"""Run the drafts in drafts.s on 3,000 random rounds each against their \\law in plain Python (AArch64 host, light):

    as drafts.s -o d.o && gcc -shared -nostdlib d.o -o d.so && python3 run.py ./d.so"""
import ctypes as C, random, sys
l=C.CDLL(sys.argv[1]); L=C.c_long; random.seed(1)
F=lambda n:(C.c_uint32*(n+8))(*([0xDEADBEEF]*(n+8)))
I=lambda v:(C.c_int32*(len(v)+1))(*v)
bad=n=0
for _ in range(3000):
    R,k,ldx=random.randrange(0,6),random.randrange(0,20),random.randrange(1,20); ldy=k+random.randrange(0,9)
    x=F(R*ldx)
    for i in range(R*ldx): x[i]=random.getrandbits(32)
    co=[random.randrange(ldx) for _ in range(k)]; y=F(R*ldy)
    l.gather(y,x,I(co),L(R),L(k),L(ldx),L(ldy))
    w=[x[r*ldx+co[t]] if t<k else 0 for r in range(R) for t in range(ldy)]+[0xDEADBEEF]*8
    bad+=list(y)!=w; n+=1
    M,N=random.randrange(0,8),random.randrange(0,20); ld=N+random.randrange(0,5)
    E=[-2**31,-1,0,1,2,2**31-1]; kb=[random.choice(E) for _ in range(M)]; qb=[random.choice(E) for _ in range(N)]
    b=F(M*ld); l.mask(b,I(kb),I(qb),L(M),L(N),L(ld))
    w=[0xDEADBEEF]*(M*ld+8)
    for j in range(M):
        for i in range(N): w[j*ld+i]=0 if kb[j]<=qb[i] else 0xFF800000
    bad+=list(b)!=w
    Z=random.randrange(0,40); lo=random.randrange(0,Z+1); hi=random.randrange(lo,Z+1); m=random.choice([0,-1,5]); xs=[random.choice([0,-1,5]) for _ in range(Z)]
    c=F(hi-lo); l.maskcols(c,I(xs),L(Z),L(lo),L(hi),L(m),L(hi-lo))
    p=[q for q in range(lo,hi) if xs[q]==m]; w=[v&0xffffffff for v in p+[-1]*(hi-lo-len(p))]+[0xDEADBEEF]*8
    bad+=list(c)!=w
print('rounds',n,'bad',bad)
