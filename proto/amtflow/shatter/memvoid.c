// MEMVOID. One force assembly per point: combine adjacent Verlet kicks.
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { L=12, MAX=48*56 };
typedef struct { double x,y,u,v,z; } Point;
typedef struct { int i,j; double x,y,shorter,wider; } Pair;
static Point a[MAX], prior[MAX];
static Pair list[MAX*100];
static int head[L*L], next[MAX], count, step, rate, size;
static double m,B,A,h=.8, loss, R[MAX], S[MAX], g[MAX], ax[MAX], ay[MAX];

static void stop(const char *why,int i,double value) {
    fprintf(stderr,"%s %.17g parcel %d step %d t %.17g\n",why,value,i,step,(double)step/rate);
    FILE *f=fopen("prior.bin","wb");
    if(f){ fwrite(prior,sizeof(Point),size,f); fclose(f); }
    exit(2);
}

static double wrap(double x){ return x-L*floor(x/L); }

static void density(void){
    double w=m*7/3.141592653589793;
    count=0;
    for(int k=0;k<L*L;k++) head[k]=-1;
    for(int i=0;i<size;i++){
        Point p=a[i];
        if(!(p.x>=0 && p.x<L)) stop("x",i,p.x);
        if(!(p.y>=0 && p.y<L)) stop("y",i,p.y);
        int ix=p.x, iy=p.y;
        S[i]=w; R[i]=w/(h*h);
        ax[i]=ay[i]=0;
        for(int y=iy-1;y<=iy+1;y++)
        for(int x=ix-1;x<=ix+1;x++){
            double px=p.x+(x<0?L:x>=L?-L:0),py=p.y+(y<0?L:y>=L?-L:0);
            for(int j=head[(y+L)%L*L+(x+L)%L];j>=0;j=next[j]){
                double dx=px-a[j].x,dy=py-a[j].y,r2=dx*dx+dy*dy;
                if(r2>=1) continue;
                double r=sqrt(r2), t=1-r, s=w*t*t*t, dw=s*t*(1+4*r);
                S[i]+=dw; S[j]+=dw;
                double narrow=0;
                if(r<h){
                    double u=1-r/h,v=w*u*u*u/(h*h), dr=v*u*(1+4*r/h);
                    R[i]+=dr; R[j]+=dr;
                    narrow=20*v/(h*h);
                }
                if(count==MAX*100) stop("pairs",i,count);
                list[count++]=(Pair){i,j,dx,dy,narrow,20*s};
            }
        }
        next[i]=head[iy*L+ix]; head[iy*L+ix]=i;
    }
}

static void launch(int nx,int ny,int mode,double U,int shift){
    for(int i=0;i<size;i++){
        Point *p=a+i;
        p->x=(i%nx+.25+.5*((i/nx)%2))*L/nx;
        p->y=(i/nx+.5)*L/ny;
        for(int j=-1;j<=1;j++){
            if(!mode || (mode==4)!=(j==0) || (mode==1 && j>0) || (mode==2 && j<0)) continue;
            double rx=j?2.1:4,ry=j?3:4;
            double x=(p->x-6-j*2.25-(shift?.137:0))/rx,y=(p->y-6-(shift?.219:0))/ry;
            double s=x*x+y*y;
            if(s>=1) continue;
            double v=(j?-2:2)*U*exp(-s/(1-s))/((1-s)*(1-s));
            p->u+=v*x; p->v+=v*y*rx/ry;
        }
    }
}

int main(int argc,char **argv){
    if(argc!=8) return 1;
    int nx=atoi(argv[1]), mode=atoi(argv[2]), shift=atoi(argv[5]), end=atoi(argv[7]);
    if(nx!=36 && nx!=48) return 1;
    int ny=nx*7/6;
    size=nx*ny; rate=nx==36?48:72;
    double b=exp(-.5),dt=1./rate, decay=exp(-dt/2), lost=-expm1(-dt);
    double rho=atof(argv[3]), U=atof(argv[4]);
    m=rho*L*L/size; A=2/(b*b); B=atoi(argv[6])?4/(3*137.036*b):0;
    launch(nx,ny,mode,U,shift);
    double previous[MAX], strain[MAX];
    FILE *f=fopen("frames","wb");
    if(!f) return 1;
    for(step=0;step<=end*rate;step++){
        int sample=step%(rate/2)==0;
        density();
        // At arrival z still holds the preceding midpoint value.
        double K=0,E=0,M=0,px=0,py=0,virial=0;
        for(int i=0;i<size;i++){
            double l=log(R[i]);
            if(!step) a[i].z=l;
            strain[i]=l-a[i].z;
            if(step){
                loss+=m*B*.5*lost*strain[i]*strain[i];
                a[i].z+=strain[i]*(1-decay);
            }
            double mid=l-a[i].z;
            // The incoming and outgoing accelerations differ only in memory.
            previous[i]=B*strain[i]/R[i];
            g[i]=(.5+l)/(R[i]*R[i])+A/2;
            if(sample){
                E+=m*(exp(.5)-(1.5+l)/R[i]+A*(R[i]-S[i])/2);
                M+=m*B*.5*mid*mid;
            }
        }
        // Accumulate the two endpoint half kicks separately for exact samples.
        double bx[MAX]={0},by[MAX]={0};
        for(int k=0;k<count;k++){
            Pair p=list[k]; int i=p.i,j=p.j;
            double base=(g[i]+g[j])*p.shorter-A*p.wider;
            double extra=(previous[i]+previous[j])*p.shorter;
            double first=base+extra, second=base+extra*decay*decay;
            if(sample) virial+=(base+extra*decay)*(p.x*p.x+p.y*p.y);
            ax[i]+=first*p.x; ax[j]-=first*p.x;
            ay[i]+=first*p.y; ay[j]-=first*p.y;
            bx[i]+=second*p.x; bx[j]-=second*p.x;
            by[i]+=second*p.y; by[j]-=second*p.y;
        }
        for(int i=0;i<size;i++){
            Point *p=a+i;
            if(step){ p->u+=dt*.5*ax[i]; p->v+=dt*.5*ay[i]; }
            if(!isfinite(p->u)) stop("u",i,p->u);
            if(!isfinite(p->v)) stop("v",i,p->v);
            if(!isfinite(p->z)) stop("z",i,p->z);
            if(sample){
                K+=m*.5*(p->u*p->u+p->v*p->v);
                px+=m*p->u; py+=m*p->v;
            }
        }
        if(sample){
            printf("%.8g %.16g %.16g %.16g %.16g %.16g %.16g %.16g\n",
                   step*dt,K,E,M,loss,px,py,m*virial/(2*L*L));
            if(fwrite(a,sizeof(Point),size,f)!=(size_t)size) return 3;
        }
        if(step==end*rate) break;
        memcpy(prior,a,sizeof(Point)*size);
        for(int i=0;i<size;i++){
            Point *p=a+i;
            double mid=log(R[i])-p->z;
            loss+=m*B*.5*lost*mid*mid;
            p->z+=mid*(1-decay);
            p->u+=dt*.5*bx[i]; p->v+=dt*.5*by[i];
            p->x=wrap(p->x+dt*p->u); p->y=wrap(p->y+dt*p->v);
        }
    }
    return fclose(f)!=0;
}
