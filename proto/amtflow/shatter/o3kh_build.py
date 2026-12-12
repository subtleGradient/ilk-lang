"""Specialize COHERE2 at build time. Emit C to stdout."""
from hashlib import sha256
from pathlib import Path

base = Path(__file__).with_name("cohere2.c").read_bytes()
if sha256(base).hexdigest() != "9f597321bf9440dad55d7eb92353060ea818aaae04925530f8a6d0f20c45b392":
    raise SystemExit("expected COHERE2 source from 4c40a3f")
src = base.decode()
start = src.index("    double h=(double)L/n")
end = src.index("        prior[i]=*p;", start)
src = src[:start] + """    const double h=(double)L/n, dt=1./rate, U=.75;
    const double pressure=recipe<4 ? .04 : .16;
    const int mode=recipe%4;
    const double sign=mode==3 ? -1 : 1, q=mode==1 ? .04 : .65;
    m=h*h*exp(pressure-.5);
    for (int i=0;i<n*n;i++) {
        Parcel *p=&a[i];
        p->x=(i%n+.5)*h; p->y=(i/n+.5)*h;
        double X=sign*2*pi*p->x/L, Y=2*pi*p->y/L;
        p->u=sign*U*tanh(L*sin(Y)/(2*pi*.55));
        if (mode) p->v=.06*U*(sin(4*X)+q*sin(2*X+.7)
                               +.11*cos(3*X+.2)+.09*sin(7*X-1));
""" + src[end:]
print(src.replace("step<=32*rate", "step<=96*rate").replace("rate/4", "rate/2"))
