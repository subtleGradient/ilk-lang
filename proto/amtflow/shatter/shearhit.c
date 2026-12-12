// cc -std=c99 -O3 -ffp-contract=off shearhit.c -lm -o shearhit
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct { double v,g; } Pair;
enum { N=16*512 };
static Pair state[N], trial[N], stage[N], k[4][N];
static double stress[N];
static int n,r,sign;
static double amp,rate,dt;
static int product;

static double bump(double z) {
    return fabs(z)<1 ? amp*exp(-z*z/(1-z*z)) : 0;
}

static Pair exact(int i,double t) {
    double x=(double)i/r-8;
    double f=bump(x+1.5-t), h=sign*bump(x-1.5+t);
    return (Pair){f+h,h-f};
}

// Exact stress relaxation; book the two dissipations independently of streaming.
static double stream(void) {
    double d=exp(-rate*dt/2), loss=0;
    for(int i=0;i<n;i++){
        Pair l=state[i?i-1:n-1], h=state[i+1==n?0:i+1];
        double f=(l.v-d*l.g)/2, b=(h.v+d*h.g)/2;
        trial[i]=(Pair){f+b,d*(b-f)};
        loss+=l.g*l.g+(b-f)*(b-f);
    }
    return -loss*expm1(-rate*dt)/(2*r);
}

typedef struct { const char *why; int i,stage; double value; } Stop;

static Stop inspect(Pair *p,int j) {
    for(int i=0;i<n;i++){
        double v=p[i].v,g=p[i].g;
        if(!isfinite(v)) return (Stop){"V",i,j,v};
        if(!isfinite(g)) return (Stop){"G",i,j,g};
        if(fabs(v)>=1) return (Stop){product?"domain":"hit",i,j,v};
        if(!product) continue;
        Pair l=p[i?i-1:n-1];
        if(fabs(v-l.v)>=.05) return (Stop){"jumpV",i,j,v-l.v};
        if(fabs(g-l.g)>=.05) return (Stop){"jumpG",i,j,g-l.g};
        double q=1-v*v, cfl=(fabs(v*g)+sqrt(v*v*g*g+q))*dt*r;
        if(!(cfl<1)) return (Stop){"CFL",i,j,cfl};
        stress[i]=q*g;
    }
    return (Stop){0};
}

static Stop soften(double *exchange) {
    const double w[]={1,2,2,1};
    *exchange=0;
    for(int j=0;j<4;j++){
        for(int i=0;i<n;i++){
            Pair a=state[i];
            if(j){
                double h=j==3?dt:dt/2;
                a.v+=h*k[j-1][i].v;
                a.g+=h*k[j-1][i].g;
            }
            stage[i]=a;
        }
        Stop s=inspect(stage,j+1);
        if(s.why) return s;
        double power=0;
        for(int i=0;i<n;i++){
            int l=i?i-1:n-1, ll=l?l-1:n-1;
            int h=i+1==n?0:i+1, hh=h+1==n?0:h+1;
            double dv=(8*(stress[h]-stress[l])+stress[ll]-stress[hh])*r/12;
            double dg=(8*(stage[h].v-stage[l].v)+stage[ll].v-stage[hh].v)*r/12;
            k[j][i]=(Pair){dv,dg};
            power-=stage[i].v*dv*stage[i].g*stage[i].g;
        }
        *exchange+=dt*w[j]*power/(6*r);
    }
    for(int i=0;i<n;i++){
        trial[i]=state[i];
        for(int j=0;j<4;j++){
            trial[i].v+=dt*w[j]*k[j][i].v/6;
            trial[i].g+=dt*w[j]*k[j][i].g/6;
        }
    }
    return (Stop){0};
}

static void run(void) {
    n=16*r;
    dt=1.0/(r*(product?8:1));
    for(int i=0;i<n;i++) state[i]=exact(i,0);
    double peak=0,center=0,err=0,near=0,loss=0,work=0,e0=0,res=0;
    for(int step=0;;step++){
        double t=step*dt,load=0,e=0,m=0;
        for(int i=0;i<n;i++){
            Pair a=state[i];
            double u=a.v*a.v;
            load+=u;
            e+=u+(product?1-u:1)*a.g*a.g;
            m=fmax(m,fabs(a.v));
            if(!product && rate==0){
                Pair b=exact(i,t);
                err=fmax(err,fmax(fabs(a.v-b.v),fabs(a.g-b.g)));
            }
        }
        e/=2*r;
        if(!step) e0=e;
        res=fmax(res,fabs(e+loss-work-e0)/e0);
        peak=fmax(peak,m);
        center=fmax(center,fabs(state[n/2].v));
        Stop s={"end",n/2,0,0};
        double change=0;
        if(t<3){
            if(product) s=soften(&change);
            else { change=stream(); s=(Stop){0}; }
            if(!s.why) s=inspect(trial,5);
        }
        if(s.why){
            printf("%s,%g,%.2f,%d,%d,%s,%d,%.12g,%.12g,%d,%.12g,%.12g,"
                   "%.12g,%.12g,%.12g,%.12g,%.12g,%.12g,%.12g,%.12g,%.6g,%.6g\n",
                   product?"product":rate?"Maxwell":"elastic",rate,amp,sign,r,
                   s.why,step,t,dt,s.stage,(double)s.i/r-8,s.value,peak,center,
                   near,load/r,e0,e,loss,work,res,err);
            if(product && s.stage){
                char name[128];
                snprintf(name,sizeof name,"safe-%.2f-%d-%d.bin",amp,sign,r);
                FILE *f=fopen(name,"wb");
                if(!f || fwrite(state,sizeof(Pair),n,f)!=(size_t)n || fclose(f)) exit(1);
            }
            return;
        }
        if(m*m>=.9) near+=dt;
        if(product) work+=change;
        else loss+=change;
        for(int i=0;i<n;i++) state[i]=trial[i];
    }
}

int main(void) {
    puts("law,rate,A,s,r,status,step,t,dt,stage,x,value,peak,center,near,load,E0,E,loss,work,maxResidual,exactError");
    double rates[]={0,.1,1,10,0};
    for(int j=0;j<5;j++){
        rate=rates[j];
        product=j==4;
        for(int a=0;a<2;a++){
            amp=a?.65:.45;
            for(sign=1;sign>=-1;sign--)
                for(r=64;r<=512;r*=2) run();
        }
    }
}
