// Independent fixed-formula row bounds, band bisection and endpoint inertia.
#include "interval.hpp"
#include <array>
#include <cfenv>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

using Band = std::array<std::vector<double>,3>; // lower: A[j+d,j]
using Cell = std::array<I,4>; // S, D, tensor mixing, forward radial neighbor

static std::vector<double> read_words(const char* path, int count) {
    static_assert(sizeof(double)==8 && std::numeric_limits<double>::is_iec559, "binary64 required");
    unsigned short endian=1;
    if (!*reinterpret_cast<unsigned char*>(&endian)) throw std::runtime_error("little endian required");
    std::ifstream f(path,std::ios::binary);
    std::vector<double> words(count);
    if (!f.read(reinterpret_cast<char*>(words.data()), count*8) || f.peek()!=EOF)
        throw std::runtime_error("wrong binary array length");
    for (double x : words) if (!std::isfinite(x)) throw std::runtime_error("nonfinite word");
    return words;
}

static std::array<I,2> pocket(const std::vector<double>& v, const I& r) {
    I density, slope;
    for (int a=0; a<5; ++a) {
        I term=exponential(-r*r*v[32+a])*v[72+a];
        density=density+term;
        slope=slope+term*v[32+a];
    }
    I f=1/(1+positive_part(density));
    return {f,2*slope*f*f};
}

static Cell trefoil(const std::vector<double>& v, int i) {
    I start=decimal(".02"), h=(24-start)/959, r=start+i*h;
    I hc=decimal("197.3269804"), p=decimal("938.272088"), n=decimal("939.565420");
    I k=hc*hc/(2*p*n/(p+n));
    I vc,vt;
    for (int a=0; a<28; ++a) {
        I gaussian=exponential(-r*r*v[4+a]);
        vc=vc+gaussian*v[77+a];
        if (i!=0) vt=vt+gaussian*v[133+a];
    }
    auto local=pocket(v,r);
    I left=pocket(v,i==0 ? h/2 : r-h/2)[0];
    I right=pocket(v,r+h/2)[0];
    I diag=k*((left+right)/(h*h)+local[1])+vc;
    return {diag,diag+6*k*local[0]/(r*r)-2*vt,root(8)*vt,-k*right/(h*h)};
}

#ifdef WITH_AV18
static Cell argonne(const I& r, const I& h) {
#include "av.generated.hpp"
}
#endif

static double assembly_bound(const Band& b, char method, const char* bank) {
    int n=b[0].size();
    std::vector<I> rows(n);
    auto compare=[&](int d, int j, const I& exact) {
        I err=upper_abs(exact-b[d][j]);
        rows[j]=rows[j]+err;
        if (d) rows[j+d]=rows[j+d]+err;
    };
    if (method=='P') {
        for (int j=0; j<n; ++j) {
            compare(0,j,j<3 ? 1 : 5);
            for (int d=1; d<=2 && j+d<n; ++d) compare(d,j,j/3==(j+d)/3 ? -1 : 0);
        }
    } else {
        auto v=method=='T' ? read_words(bank,385) : std::vector<double>{};
        for (int i=0; i<n/2; ++i) {
            Cell cell;
            if (method=='T') cell=trefoil(v,i);
            else {
#ifdef WITH_AV18
                I h=I(1)/200;
                cell=argonne((i+1)*h,h);
#else
                throw std::runtime_error("no AV18 interval projection");
#endif
            }
            int j=2*i;
            compare(0,j,cell[0]);
            compare(0,j+1,cell[1]);
            compare(1,j,cell[2]);
            if (j+2<n) {
                compare(1,j+1,0);
                compare(2,j,cell[3]);
                compare(2,j+1,cell[3]);
            }
        }
    }
    double bound=0;
    for (const auto& row : rows) bound=std::max(bound,upper_abs(row));
    return bound;
}

static int pivot_sign(double x) {
    if (!std::isfinite(x) || x==0) throw std::runtime_error("singular floating pivot");
    return x>0 ? 1 : -1;
}
static int pivot_sign(const I& x) {
    if (!sign(x)) throw std::runtime_error("uncertain MPFR interval pivot");
    return sign(x);
}
// Eliminate the top-left scalar of the trailing Schur complement. Only
// two modified diagonals and one first subdiagonal need to travel forward.
template<class N> static int inertia(const Band& b, double shift) {
    int n=b[0].size(), below=0;
    N pivot=N(b[0][0])-shift, next=N(b[0][1])-shift, cross=b[1][0];
    for (int j=0; j<n; ++j) {
        below+=pivot_sign(pivot)<0;
        if (j+1==n) break;
        N multiplier=cross/pivot;
        N reduced=next-multiplier*cross;
        if (j+2<n) {
            N far=b[2][j];
            next=N(b[0][j+2])-shift-far*far/pivot;
            cross=N(b[1][j+1])-multiplier*far;
        }
        pivot=reduced;
    }
    return below;
}

static double independent_lowest(const Band& b) {
    int n=b[0].size();
    double low=b[0][0], high=b[0][0];
    for (int j=0; j<n; ++j) {
        double radius=0;
        for (int d=1; d<=2; ++d) {
            if (j>=d) radius+=std::abs(b[d][j-d]);
            if (j+d<n) radius+=std::abs(b[d][j]);
        }
        low=std::min(low,b[0][j]-radius);
        high=std::max(high,b[0][j]+radius);
    }
    low-=1; high+=1;
    for (int i=0; i<100 && high-low>1.e-10; ++i) {
        double mid=(low+high)/2;
        int count;
        try { count=inertia<double>(b,mid); }
        catch (const std::runtime_error&) {
            mid=low+(high-low)*.49;
            count=inertia<double>(b,mid);
        }
        if (count==0) low=mid;
        else high=mid;
    }
    if (high-low>1.e-10) throw std::runtime_error("independent bisection stalled");
    return (low+high)/2;
}

int main(int argc, char** argv) try {
    if (argc!=7 || std::fegetround()!=FE_TONEAREST) throw std::runtime_error("usage: method n matrix E bank small-synthetic");
    char method=argv[1][0];
    int n=std::stoi(argv[2]);
    if (!(method=='T' && n==1920) && !(method=='C' && n==19198) &&
        !(method=='P' && (n==19198 || (n==10 && std::string(argv[6])=="test"))))
        throw std::runtime_error("unexpected method/dimension");
    auto words=read_words(argv[3],3*n);
    Band b;
    for (int d=0; d<3; ++d) b[d].assign(words.begin()+d*n,words.begin()+(d+1)*n);
    double energy=std::stod(argv[4]);
    if (!std::isfinite(energy)) throw std::runtime_error("nonfinite energy");
    double ba=assembly_bound(b,method,argv[5]);
    double low=energy-4.e-9, high=energy+4.e-9;
    std::cout<<std::setprecision(17);
    // Flush completed checks separately even if an endpoint is ambiguous.
    std::cout<<"{\"ba\":"<<ba<<"}"<<std::endl;
    int left, right;
    const char* order="forward";
    try {
        left=inertia<I>(b,low);
        right=inertia<I>(b,high);
    } catch (const std::runtime_error& why) {
        // A symmetric reversal preserves inertia. The reverse recurrence
        // may avoid interval blow-up or an uncertain leading minor.
        std::cerr<<"forward interval elimination: "<<why.what()<<std::endl;
        Band reverse=b;
        for (int d=0; d<3; ++d)
            std::reverse(reverse[d].begin(),reverse[d].begin()+n-d);
        left=inertia<I>(reverse,low);
        right=inertia<I>(reverse,high);
        order="reverse";
    }
    std::cout<<"{\"low\":"<<low<<",\"high\":"<<high<<",\"counts\":["<<left<<","<<right
             <<"],\"order\":\""<<order<<"\",\"mpfr_bits\":256}"<<std::endl;
    double other=independent_lowest(b);
    std::cout<<"{\"independent\":"<<other<<"}"<<std::endl;
    return 0;
} catch(const std::exception& e) {
    std::cerr<<e.what()<<std::endl;
    return 2;
}
