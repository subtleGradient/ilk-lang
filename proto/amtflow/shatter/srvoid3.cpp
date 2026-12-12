// Full 3D SRVOID. Build with g++ -std=c++17 -O3 -ffp-contract=off.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
using std::min;
using std::max;
using std::isfinite;
constexpr int L=12, N=32000, C=L*L*L, cap=3000000;
constexpr double pi=3.141592653589793, h=.8;
struct V {
    double x,y,z;
    V operator+(V b) const {return {x+b.x,y+b.y,z+b.z};}
    V operator-(V b) const {return {x-b.x,y-b.y,z-b.z};}
    V operator*(double b) const {return {x*b,y*b,z*b};}
    double norm2() const {return x*x+y*y+z*z;}
};
struct State {V x[N],q[N]; double z[N],loss;};
struct Pair {V d; double tight,wide; int i,j;};
static State s,prior;
static Pair pairs[cap];
static V in[N],out[N],pos[N];
static double R[N],S[N],g[N],extra[N];
static int starts[C+1],id[N],count,n,rate,step;
static double m;
static FILE *frames;

static void save(const char *name,const State &a){
    FILE *f=fopen(name,"wb");
    if(!f || fwrite(&a,sizeof(a),1,f)!=1 || fclose(f)) exit(3);
}
[[noreturn]] static void stop(const char *what,int i,double v){
    fprintf(stderr,"unresolved %s=%.17g i=%d step=%d t=%.17g N=%d rate=%d\n",
            what,v,i,step,double(step)/rate,n,rate);
    save("prior.bin",prior);
    exit(2);
}
static double wrap(double x){return x-L*floor(x/L);}
static int cell(V x){return int(x.x)+L*(int(x.y)+L*int(x.z));}
static double speed(V q,V &v,int i){
    double d=q.norm2();
    if(!isfinite(d)) stop("q2",i,d);
    v=q*(1/sqrt(1+d));
    double w=v.norm2();
    if(!(w<1)) stop("speed2",i,w);
    return w;
}

static void density(){
    const double w=m*21/(2*pi),a=w/(h*h*h);
    int cursor[C]={};
    count=0;
    for(int i=0;i<n;i++){
        V p=s.x[i];
        if(!(p.x>=0&&p.x<L&&p.y>=0&&p.y<L&&p.z>=0&&p.z<L)) stop("position",i,p.norm2());
        cursor[cell(p)]++;
        R[i]=a; S[i]=w; in[i]=out[i]={};
    }
    for(int k=0;k<C;k++){ starts[k+1]=starts[k]+cursor[k]; cursor[k]=starts[k]; }
    for(int i=0;i<n;i++){
        int j=cursor[cell(s.x[i])]++;
        id[j]=i; pos[j]=s.x[i];
    }
    for(int k=0;k<C;k++){
        int X=k%L,Y=k/L%L,Z=k/(L*L);
        // Half of the neighboring cells plus the diagonal block.
        for(int f=0;f<=13;f++){
            int x=X+f%3-1,y=Y+f/3%3-1,z=Z+f/9-1;
            int other=(x+L)%L+L*((y+L)%L+L*((z+L)%L));
            V shift={x<0?12.:x>=L?-12.:0.,y<0?12.:y>=L?-12.:0.,z<0?12.:z>=L?-12.:0.};
            for(int ii=starts[k];ii<starts[k+1];ii++){
                int i=id[ii],last=f==13?ii:starts[other+1];
                V p=pos[ii]+shift;
                for(int jj=starts[other];jj<last;jj++){
                    V d=p-pos[jj];
                    double r2=d.norm2();
                    if(r2>=1) continue;
                    int j=id[jj];
                    double r=sqrt(r2),t=1-r,b=w*t*t*t,dw=b*t*(1+4*r),tight=0;
                    S[i]+=dw; S[j]+=dw;
                    if(r<h){
                        double u=1-r/h,bh=a*u*u*u,dr=bh*u*(1+4*r/h);
                        R[i]+=dr; R[j]+=dr; tight=20*bh/(h*h);
                    }
                    if(count==cap) stop("pairs",i,count);
                    pairs[count++]={d,tight,20*b,i,j};
                }
            }
        }
    }
}

int main(int argc,char **argv){
    if(argc!=6) return 1;
    int cells=atoi(argv[1]),excite=atoi(argv[3]),start=atoi(argv[4]),end=atoi(argv[5]);
    rate=atoi(argv[2]);
    if((cells!=16&&cells!=20)||(rate!=32&&rate!=64)||end<=start||start<0) return 1;
    n=4*cells*cells*cells;
    m=.46*C/n;
    double dt=1./rate,decay=exp(-dt/2),lost=-expm1(-dt),A=2*exp(1.),B=4*exp(.5)/(3*137.036);
    if(start){
        FILE *file=fopen("next.bin","rb");
        if(!file || fread(&s,sizeof(s),1,file)!=1 || fclose(file)) return 3;
        file=fopen("last.bin","rb");
        if(!file || fread(&prior,sizeof(prior),1,file)!=1 || fclose(file)) return 3;
    }else{
        int i=0;
        for(int z=0;z<cells*2;z++) for(int y=0;y<cells*2;y++)
        for(int x=(z+y)%2;x<cells*2;x+=2){
            s.x[i]=V{x+.5,y+.5,z+.5}*(6./cells);
            V p=(s.x[i]-V{6,6,6})*.25;
            double r2=p.norm2();
            if(excite && r2<1){
                double t=1-r2;
                V v=p*(.60*exp(-r2/t)/(t*t));
                if(!(v.norm2()<1)) stop("launch",i,v.norm2());
                s.q[i]=v*(1/sqrt(1-v.norm2()));
            }
            i++;
        }
        prior=s;
    }
    frames=fopen("frames",start?"ab":"wb");
    if(!frames) return 3;
    for(step=start?start*rate+1:0;step<=end*rate;step++){
        density();
        double K=0,E=0,M=0,vir=0,rmin=R[0],rmax=0,rmean=0,smin=S[0],smax=0,smean=0;
        double v2=0,vt2=0,vz2=0,drift=0;
        V momentum={};
        for(int i=0;i<n;i++){
            double r=R[i],l=log(r);
            if(!step) s.z[i]=l;
            double prev=l-s.z[i];
            if(step){
                s.loss+=m*.5*B*lost*prev*prev;
                s.z[i]+=prev*(1-decay);
            }
            extra[i]=B*prev/r;
            g[i]=(.5+l)/(r*r)+A/2;
            E+=m*(exp(.5)-(1.5+l)/r+A*(r-S[i])/2);
            M+=m*.5*B*(l-s.z[i])*(l-s.z[i]);
            rmin=min(rmin,r); rmax=max(rmax,r); rmean+=r;
            smin=min(smin,S[i]); smax=max(smax,S[i]); smean+=S[i];
        }
        for(int k=0;k<count;k++){
            const auto &p=pairs[k]; int i=p.i,j=p.j;
            double base=(g[i]+g[j])*p.tight-A*p.wide;
            double mem=(extra[i]+extra[j])*p.tight;
            V f=p.d*(base+mem),b=p.d*(base+mem*decay*decay);
            in[i]=in[i]+f; in[j]=in[j]-f;
            out[i]=out[i]+b; out[j]=out[j]-b;
            vir+=(base+mem*decay)*p.d.norm2();
        }
        for(int i=0;i<n;i++){
            if(step) s.q[i]=s.q[i]+in[i]*(.5*dt);
            V v;
            v2=max(v2,speed(s.q[i],v,i)); vz2=max(vz2,v.z*v.z);
            V d=s.x[i]-V{6,6,6};
            if(d.norm2()>0){
                V cross={d.y*v.z-d.z*v.y,d.z*v.x-d.x*v.z,d.x*v.y-d.y*v.x};
                vt2=max(vt2,cross.norm2()/d.norm2());
            }
            double q2=s.q[i].norm2();
            K+=m*q2/(sqrt(1+q2)+1);
            momentum=momentum+s.q[i]*m;
        }
        if(!isfinite(K+E+M+s.loss)) stop("energy",-1,K+E+M+s.loss);
        if(step%(rate/2)==0 && fwrite(s.x,sizeof(V),n,frames)!=(size_t)n) return 3;
        prior=s;
        for(int i=0;i<n;i++){
            double mid=log(R[i])-s.z[i];
            s.loss+=m*B*.5*lost*mid*mid;
            s.z[i]+=mid*(1-decay);
            s.q[i]=s.q[i]+out[i]*(.5*dt);
            V v;
            drift=max(drift,speed(s.q[i],v,i));
            V x=s.x[i]+v*dt;
            s.x[i]={wrap(x.x),wrap(x.y),wrap(x.z)};
        }
        printf("%d %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g\n",
               step,K,E,M,prior.loss,momentum.x,momentum.y,momentum.z,vir*m/(3*C),
               sqrt(v2),sqrt(drift),sqrt(vt2),sqrt(vz2),rmin,rmean/n,rmax,smin,smean/n,smax);
    }
    save("last.bin",prior); save("next.bin",s);
    return fclose(frames)!=0||fflush(stdout)!=0;
}
