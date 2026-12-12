"""Emit COHERE2 with G35 initialization and all-step speed telemetry."""
from hashlib import sha256
from pathlib import Path

base = Path(__file__).with_name("cohere2.c").read_bytes()
if sha256(base).hexdigest() != "9f597321bf9440dad55d7eb92353060ea818aaae04925530f8a6d0f20c45b392":
    raise SystemExit("expected COHERE2 source from 4c40a3f")
src = base.decode()
start = src.index("    double h=(double)L/n")
end = src.index("        prior[i]=*p;", start)
src = src[:start] + """    double h=(double)L/n, dt=1./rate, peak2=0;
    double scale=recipe<4 ? 1 : .5;
    double U=recipe%4==3 ? 0 : .9*scale;
    double S=(double[]){0,.4,-.4,.4}[recipe%4]*scale;
    m=h*h*exp(.16-.5);
    for (int i=0;i<n*n;i++) {
        Parcel *p=&a[i];
        p->x=(i%n+.5)*h; p->y=(i/n+.5)*h;
        double x=p->x-16, y=p->y-16;
        if (fabs(x)<8 && fabs(y)<6) p->u=copysign(U,x);
        p->v=S*tanh(L*sin(2*pi*x/L)/(2*pi*.8));
""" + src[end:]
src = src.replace("step<=32*rate", "step<=16*rate").replace("rate/4", "rate/8")
src = src.replace("if (!isfinite(p->u))", """double v2=p->u*p->u+p->v*p->v;
                if (v2>=1 && peak2<1)
                    fprintf(stderr,"hit %.17g %d %.17g\\n",(double)step/rate,i,sqrt(v2));
                if (v2>peak2) peak2=v2;
                if (!isfinite(p->u))""")
print(src.replace("return fflush(stdout)!=0;",
                  r'fprintf(stderr,"%.17g\n",sqrt(peak2)); return fflush(stdout)!=0;'))
