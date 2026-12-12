"""Reuse G35's first-hit instrument and conservative solver; change launch only."""
import contextlib
import io
from pathlib import Path
import runpy

buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    runpy.run_path(str(Path(__file__).with_name("g35rim_build.py")))
src = buf.getvalue()
start = src.index("    double scale=")
end = src.index("        prior[i]=*p;", start)
print(src[:start] + """    if (recipe>6) return 1;
    const double b=recipe<=3 ? 2.5 : 4;
    const double orient=(recipe==3 || recipe==6) ? -1 : 1;
    m=h*h*exp(.12-.5);
    for (int i=0;i<n*n;i++) {
        Parcel *p=&a[i];
        p->x=(i%n+.5)*h; p->y=(i/n+.5)*h;
        double x=p->x-16, y=p->y-16;
        if (recipe!=1 && recipe!=4 && fabs(x)<6 && fabs(y)<5)
            p->u=copysign(.45,x);
        double side=y<0 ? 1 : -1;
        if (recipe && fabs(orient*side*x-b)<2 && fabs(y)>1 && fabs(y)<9)
            p->v=.45*side;
        if (hypot(p->u,p->v)>=1) stop("launch speed",i,hypot(p->u,p->v));
""" + src[end:])
