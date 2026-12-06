// Row d stores A[j+d,j]. The similarity reduction carries one out-of-band bulge.
#include <algorithm>
#include <array>
#include <cfloat>
#include <cfenv>
#include <cmath>
#include <limits>
#include <vector>
#include <mpfr.h>
#if defined(__x86_64__)
#include <xmmintrin.h>
#endif

static_assert(sizeof(double)==8 && std::numeric_limits<double>::is_iec559 &&
              FLT_EVAL_METHOD==0, "need native binary64");

extern "C" int strict_ready() {
    if (std::fegetround()!=FE_TONEAREST) return 0;
#if defined(__x86_64__)
    return (_mm_getcsr() & 0xe040)==0; // rounding, FTZ, DAZ
#elif defined(__aarch64__)
    unsigned long fpcr;
    asm volatile("mrs %0, fpcr" : "=r"(fpcr));
    return (fpcr & ((3ul<<22)|(1ul<<24)|3ul))==0;
#else
    return 0;
#endif
}

// Directed bounds rounded to binary64 must agree, including at underflow.
// Inputs to exp are themselves rounded doubles. Never call host libm exp.
class Exp {
    mpfr_t x, lo, hi;
public:
    Exp() { mpfr_init2(x,53); mpfr_init2(lo,80); mpfr_init2(hi,80); }
    ~Exp() { mpfr_clears(x,lo,hi,(mpfr_ptr)nullptr); }
    double operator()(double argument) {
        if (!std::isfinite(argument)) throw "bad exp argument";
        if (argument < -750) return 0; // exp(-750) < half the least subnormal
        mpfr_set_d(x,argument,MPFR_RNDN);
        for (int prec=80;prec<=2560;prec*=2) {
            mpfr_set_prec(lo,prec);
            mpfr_set_prec(hi,prec);
            mpfr_exp(lo,x,MPFR_RNDD);
            mpfr_exp(hi,x,MPFR_RNDU);
            double a=mpfr_get_d(lo,MPFR_RNDN), b=mpfr_get_d(hi,MPFR_RNDN);
            if (a==b) return a;
        }
        throw "ambiguous exp";
    }
};

extern "C" int strict_t(const double* bank,double* band) try {
    if (!strict_ready() || !bank || !band ||
        mpfr_get_emin()>-1100 || mpfr_get_emax()<1024) return 0;
    constexpr int nodes=960, n=2*nodes;
    const double mu=(938.272088*939.565420)/(938.272088+939.565420);
    const double k=(197.3269804*197.3269804)/(2*mu);
    std::array<double,nodes> r;
    for (int i=0;i<nodes;++i) r[i]=i*((24.-.02)/959)+.02;
    r.back()=24.;
    const double dr=r[1]-r[0], kd=k/(dr*dr);
    Exp exp;
    auto pocket=[&](double radius) {
        double sum=0,weighted=0;
        for (int a=0;a<5;++a) {
            double alpha=bank[32+a], fit=bank[72+a];
            double g=exp(-(radius*radius)*alpha);
            sum+=g*fit;
            weighted+=g*(alpha*fit);
        }
        double f=1/(1+std::max(0.,sum));
        return std::array<double,2>{f,2*weighted*(f*f)};
    };
    std::fill_n(band,3*n,0.);
    double left=pocket(.5*dr)[0];
    for (int i=0;i<nodes;++i) {
        double square=r[i]*r[i], vc=0, vt=0;
        for (int a=0;a<28;++a) {
            double g=exp(-square*bank[4+a]);
            vc+=g*bank[77+a];
            vt+=g*bank[133+a];
        }
        if (!i) vt=0;
        auto local=pocket(r[i]);
        double right=pocket(i+1<nodes ? .5*(r[i]+r[i+1]) : r[i]+.5*dr)[0];
        double ts=kd*(left+right)+k*local[1];
        double td=ts+6*k*local[0]/square;
        int j=2*i;
        band[j]=ts+vc;
        band[j+1]=td+vc-2*vt;
        band[n+j]=std::sqrt(8.)*vt;
        if (i+1<nodes) band[2*n+j]=band[2*n+j+1]=-kd*right;
        left=right;
    }
    return std::all_of(band,band+3*n,[](double x){return std::isfinite(x);});
} catch (...) { return 0; }

// Apply [c s; -s c] on rows p,q and its transpose on the columns.
static void reduce(std::vector<double>& a,int n) {
    double *d=a.data(), *e=d+n, *f=e+n;
    for (int i=0;i+2<n;++i) {
        double y=f[i];
        for (int p=i+1;y!=0 && p+1<n;p+=2) {
            int q=p+1;
            bool first=p==i+1;
            double& kept=first ? e[i] : f[p-2];
            double scale=std::max(std::abs(kept),std::abs(y));
            double u=kept/scale, v=y/scale, norm=std::sqrt(u*u+v*v);
            double c=u/norm,s=v/norm;
            kept=scale*norm;
            auto rotate=[&](double& x,double& z) {
                double t=c*x+s*z;
                z=c*z-s*x;
                x=t;
            };
            if (first) f[i]=0;
            else rotate(e[p-1],f[p-1]);
            double pp=d[p],pq=e[p],qq=d[q];
            double l=c*pp+s*pq, m=c*pq+s*qq;
            double h=c*pq-s*pp, k=c*qq-s*pq;
            d[p]=c*l+s*m;
            e[p]=c*m-s*l;
            d[q]=c*k-s*h;
            if (q+1<n) rotate(f[p],e[q]);
            y=0;
            if (q+2<n) rotate(y,f[q]);
        }
    }
}

extern "C" int strict_lowest(int n,const double* band,double* energy) try {
    if (!strict_ready() || !band || !energy || n<1 || n>19198) return 0;
    std::vector<double> a(band,band+3*n);
    auto finite=[](double x){return std::isfinite(x);};
    if (!std::all_of(a.begin(),a.end(),finite)) return 0;
    reduce(a,n);
    if (!std::all_of(a.begin(),a.end(),finite)) return 0;
    double low=a[0],high=a[0];
    for (int j=0;j<n;++j) {
        double radius=(j ? std::abs(a[n+j-1]) : 0)+(j+1<n ? std::abs(a[n+j]) : 0);
        low=std::min(low,a[j]-radius);
        high=std::min(high,a[j]); // Rayleigh quotient of a coordinate vector
    }
    low-=1; high+=1;
    // Sturm on the orthogonally reduced tridiagonal. Only index zero is
    // requested: any negative pivot suffices; exact splits restart the count.
    for (int iter=0;iter<160;++iter) {
        double mid=low+(high-low)*.5;
        if (mid==low || mid==high || high-low<1.e-12) {
            *energy=mid;
            return finite(mid);
        }
        double pivot=a[0]-mid;
        for (int j=1;j<n && pivot>0;++j) {
            double off=a[n+j-1];
            pivot=(a[j]-mid)-(off*off)/pivot;
        }
        if (std::isnan(pivot)) return 0;
        if (pivot<=0) high=mid; else low=mid;
    }
    return 0;
} catch (...) { return 0; }
