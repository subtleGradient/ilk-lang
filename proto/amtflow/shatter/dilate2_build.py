"""Generate a scratch translation unit from bccdd8e, leaving originals intact."""
from pathlib import Path

source = Path("cohere2.c").read_text().replace("L=32,", "L=20,")
before, rest = source.split("    if (argc!=3)")
_, after = rest.split("        prior[i]=*p;", 1)
init = """
    if (argc!=6) return 1;
    n=atoi(argv[1]); recipe=atoi(argv[2]);
    double rho=atof(argv[3]), U=atof(argv[4]);
    int end=atoi(argv[5]);
    if ((n!=60 && n!=80) || recipe<0 || recipe>4) return 1;
    rate=n==60 ? 64 : 96;
    double h=(double)L/n, dt=1./rate;
    m=rho*h*h;
    for (int i=0;i<n*n;i++) {
        Parcel *p=&a[i];
        p->x=(i%n+0.5)*h; p->y=(i/n+0.5)*h;
        for (int side=-1;side<=1;side+=2) {
            if (!recipe || (recipe==1 && side==1) || (recipe==2 && side==-1)) continue;
            double x=(p->x-10-side*3.75-(recipe==4?.137:0))/3.5;
            double y=(p->y-10-(recipe==4?.219:0))/5;
            double s=x*x+y*y;
            if (s>=1) continue;
            double v=-2*U*exp(-s/(1-s))/((1-s)*(1-s));
            p->u+=v*x; p->v+=v*y*3.5/5;
        }
        prior[i]=*p;"""
Path("dilate2.c").write_text(before + init + after.replace("step<=32*rate", "step<=end*rate"))
