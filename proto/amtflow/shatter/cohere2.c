// COHERE2. Build with clang -std=c99 -O3 -ffp-contract=off cohere2.c -lm
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

enum { L=32, MAX=128*128 };
static const double pi=3.141592653589793;
typedef struct { double x,y,u,v,rho,ax,ay,g; } Parcel;
typedef struct { int i,j; double x,y; } Pair;
static Parcel a[MAX], prior[MAX];
static Pair pairs[MAX*48];
static int head[L*L], next[MAX], n, rate, recipe, step;
static double m;

static void stop(const char *what, int i, double value) {
    fprintf(stderr,"unresolved %s=%g parcel=%d N=%d case=%d step=%d t=%.17g\n",
            what,value,i,n,recipe,step,(double)step/rate);
    FILE *f=fopen("last.bin","wb");
    if (f) {
        fwrite(prior,sizeof(Parcel),n*n,f);
        fclose(f);
    }
    exit(2);
}

static int cell(int x,int y) {
    return ((y+L)%L)*L+(x+L)%L;
}

static double wrap(double x) {
    return x-L*floor(x/L);
}

static void force(void) {
    const double w=m*7/pi;
    int count=0;
    for (int k=0;k<L*L;k++) head[k]=-1;
    for (int i=0;i<n*n;i++) {
        Parcel *p=&a[i];
        if (!(p->x>=0 && p->x<L)) stop("x",i,p->x);
        if (!(p->y>=0 && p->y<L)) stop("y",i,p->y);
        p->rho=w;
        p->ax=p->ay=0;
        int ix=(int)p->x, iy=(int)p->y;
        for (int y=iy-1;y<=iy+1;y++)
        for (int x=ix-1;x<=ix+1;x++) {
            double px=p->x+(x<0 ? L : x>=L ? -L : 0);
            double py=p->y+(y<0 ? L : y>=L ? -L : 0);
            for (int j=head[cell(x,y)];j>=0;j=next[j]) {
                double dx=px-a[j].x, dy=py-a[j].y;
                double r2=dx*dx+dy*dy;
                if (r2>=1) continue;
                double r=sqrt(r2), t=1-r, s=w*t*t*t;
                double dw=s*t*(1+4*r);
                p->rho+=dw;
                a[j].rho+=dw;
                // -m grad W = 20s (dx,dy), valid even at coincidence.
                if (count==MAX*48) stop("pair count",i,count);
                pairs[count++]=(Pair){i,j,20*s*dx,20*s*dy};
            }
        }
        int k=cell(ix,iy);
        next[i]=head[k];
        head[k]=i;
    }
    for (int i=0;i<n*n;i++) {
        double r=a[i].rho;
        a[i].g=(0.5+log(r))/(r*r);
    }
    for (int k=0;k<count;k++) {
        Pair b=pairs[k];
        Parcel *p=&a[b.i], *q=&a[b.j];
        double g=p->g+q->g;
        p->ax+=g*b.x; q->ax-=g*b.x;
        p->ay+=g*b.y; q->ay-=g*b.y;
    }
}

int main(int argc,char **argv) {
    if (argc!=3) return 1;
    n=atoi(argv[1]); recipe=atoi(argv[2]);
    if ((n!=96 && n!=128) || recipe<0 || recipe>7) return 1;
    rate=n==96 ? 64 : 96;
    double h=(double)L/n, dt=1./rate, U=recipe==3 ? 1.6 : recipe ? 1 : 0;
    m=h*h;
    for (int i=0;i<n*n;i++) {
        Parcel *p=&a[i];
        p->x=(i%n+0.5)*h; p->y=(i/n+0.5)*h;
        double X=2*pi*p->x/L;
        if (recipe<4) {
            p->u=U*tanh(6*sin(2*pi*p->y/L));
            if (recipe>=2) p->v=.12*U*(sin(3*X)+.6*sin(5*X+1)+.4*cos(7*X-.3));
        } else {
            double s=recipe%2 ? 2.5 : 0;
            double sign=p->x<16 ? 1 : -1;
            if (p->x>=6 && p->x<26 && fabs(p->y-(16-sign*s))<5)
                p->u=sign*(recipe<6 ? 1.6 : 2.6);
        }
        prior[i]=*p;
    }
    force();
    for (step=0;step<=32*rate;step++) {
        if (step) {
            for (int i=0;i<n*n;i++) {
                Parcel *p=&a[i];
                prior[i]=*p;
                p->u+=.5*dt*p->ax; p->v+=.5*dt*p->ay;
                p->x=wrap(p->x+dt*p->u); p->y=wrap(p->y+dt*p->v);
            }
            force();
            for (int i=0;i<n*n;i++) {
                Parcel *p=&a[i];
                p->u+=.5*dt*p->ax; p->v+=.5*dt*p->ay;
                if (!isfinite(p->u)) stop("u",i,p->u);
                if (!isfinite(p->v)) stop("v",i,p->v);
            }
        }
        if (step%(rate/4)==0 && fwrite(a,sizeof(Parcel),n*n,stdout)!=(size_t)n*n)
            return 3;
    }
    return fflush(stdout)!=0;
}
