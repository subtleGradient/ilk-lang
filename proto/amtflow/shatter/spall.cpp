// O2 development instrument, see ../SPALL.md. No forced separation or damping.
// g++ -std=c++17 -O3 spall.cpp -o spall
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <string_view>
#include <vector>

namespace {
constexpr double alpha = 1.0 / 137.035999084;
constexpr double m = 4 * alpha / 3, k = 1 - m;
const double s = std::sqrt(alpha), r = 2*s;
struct Link { double f, potential, g, w; };

Link law(double e) {
    if (e <= s) return {e, e*e/2, 1, e};
    if (e >= r) return {0, s*s, 0, 1.5*s};
    double h = r-e;
    return {h, s*s-h*h/2, h/s, 1.5*s-h*h/(2*s)};
}

double envelope(double x, int n) {
    if (std::abs(x) >= n/8.) return 0;
    double c = std::cos(4*std::acos(-1.)*x/n);
    return c*c*c*c;
}

// u_i at nodes, e_i and z_i in the link from i to i+1.
void run(int n, double E, double A, double offset, int sub, int L, int R, FILE *trace,
         int duration=100, int parallel=0, int knock=0) {
    const double dt = 1./sub, decay = std::exp(-dt*s);
    std::vector<double> e(n), z(n,E), u(n), force(n);
    double mean = 0;
    for (int i=0; i<n; ++i) {
        double x = i-offset;
        e[i] = A*(L*envelope(x+.5-n/4,n) + R*envelope(x+.5-3*n/4,n));
        u[i] = A*(-L*envelope(x-n/4,n) + (parallel ? -R : R)*envelope(x-3*n/4,n));
        mean += e[i]/n;
    }
    for (double &v:e) v += E-mean;
    if (parallel==2) {
        auto norm2 = [&]() {return std::inner_product(u.begin(),u.end(),u.begin(),0.);};
        double before=norm2(), drift=std::accumulate(u.begin(),u.end(),0.)/n;
        for (double &v:u) v-=drift;
        double scale = std::sqrt(before/norm2());
        for (double &v:u) v*=scale;
    }
    std::printf("%d,%.3g,%.3g,%.3g,%d,%d,%d,",n,E,A,offset,sub,L,R);
    if (*std::max_element(e.begin(),e.end()) >= s) {
        std::puts("inadmissible,,,,,,,,,,,,");
        return;
    }
    double initial = 0, p0 = 0, loss = 0, err = 0, perr = 0, maxkin = 0;
    double first = -1, lo = INFINITY, hi = 0, sum = 0, maxgap = 0;
    int born = -1, tracked = -1, count = 0, most = 0;
    bool intact = true, survived = true;
    double injected=0, afterMin=INFINITY, afterMax=0;
    for (int step=0; step<=duration*n*sub; ++step) {
        // Kick / drift / exact relaxation / drift / kick, symmetric in time.
        double ke=0, pe=0, p=0, gap=0;
        int open=0, which=-1;
        if (knock && step==1500*n*sub) {
            for (int i=0; i<n; ++i) {
                double dv=knock*.01*std::sin(2*std::acos(-1.)*i/n);
                injected+=dv*(u[i]+dv/2);
                u[i]+=dv;
            }
        }
        for (int i=0; i<n; ++i) {
            if (!(e[i]>-1) || !std::isfinite(e[i]+z[i]+u[i])) {
                std::printf("unresolved,%.8g,%d,,,,,,,,,,\n",step*dt,i);
                return;
            }
            Link b = law(e[i]);
            double dz = b.w-z[i];
            ke += u[i]*u[i]/2;
            pe += k*b.potential+m*dz*dz/2;
            p += u[i];
            if (e[i]>r) {
                ++open;
                if (e[i]-r>gap) {gap=e[i]-r; which=i;}
            }
            force[i] = k*b.f+m*b.g*dz;
        }
        if (!step) {initial=ke+pe; p0=p;}
        double d = std::abs(ke+pe+loss-initial-injected);
        err = std::max(err,initial==0 ? d : d/initial);
        perr = std::max(perr,std::abs(p-p0));
        if (open && born<0) {first=step*dt/n; born=which;}
        if (born>=0 && e[born]<=r) survived=false;
        if (knock && step>=1500*n*sub && born>=0) {
            afterMin=std::min(afterMin,e[born]-r);
            afterMax=std::max(afterMax,e[born]-r);
        }
        if (!survived && duration>100) {
            std::printf("reclosed,%.9g,%d,%d,%.9g,,,,,,%.9g,%.9g,%.9g,%.9g,,\n",
                first,born,most,maxgap,err,perr,initial,step*dt/n);
            return;
        }
        most=std::max(most,open);
        maxgap=std::max(maxgap,gap);
        if (step>=(duration-50)*n*sub) {
            if (!count) tracked=which;
            intact = intact && open==1 && which==tracked;
            ++count;
            sum += gap;
            lo=std::min(lo,gap);
            hi=std::max(hi,gap);
            maxkin=std::max(maxkin,ke);
        }
        if (trace && step%(step<=4*n*sub ? sub/2 : sub*n/4)==0) {
            std::fprintf(trace,"%.9g %.12g %.12g %.12g", step*dt,ke,pe,loss);
            for (int i=0;i<n;++i)
                std::fprintf(trace," %.10g %.10g %.10g",e[i],u[i],z[i]);
            std::fputc('\n',trace);
        }
        if (step==duration*n*sub) {
            double peak = initial==0 ? 0 : maxkin/initial;
            bool hit = survived && intact && born==tracked && first>=.125 && first<=.375
                && std::abs(born+.5-offset-n/2)<=n/8 && lo>=.25 && hi-lo<=.1*sum/count
                && peak<=.01 && err<=.01 && perr<1e-8;
            std::printf("%s,%.9g,%d,%d,%.9g,%d,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g",
                hit?"candidate":"control_or_miss",first,born,most,maxgap,intact?tracked:-1,
                lo,sum/count,hi,peak,err,perr,initial);
            if (duration>100) {
                // Sum without the gap work: the residual can be many orders
                // smaller than one ulp of the open-link potential.
                double residual=ke;
                for (int i=0; i<n; ++i) {
                    Link b = law(e[i]);
                    double dz=b.w-z[i];
                    residual += m*dz*dz/2;
                    if (i!=which) residual += k*b.potential;
                }
                double bound = open==1 && residual<k*s*s/2
                    ? std::sqrt(2*(n-1)*residual/k) : -1;
                std::printf(",%d,%.9g,%.9g",duration,bound,ke+pe);
            }
            if (knock) std::printf(",%.9g,%.9g,%.9g",injected,afterMin,afterMax);
            std::putchar('\n');
            break;
        }
        auto kick = [&]() {
            for (int i=0;i<n;++i)
                u[i] += dt*.5*(force[i]-force[i ? i-1 : n-1]);
        };
        auto drift = [&]() {
            for (int i=0;i<n;++i) {
                e[i] += dt*.5*(u[i+1==n ? 0 : i+1]-u[i]);
                if (!(e[i]>-1)) return false;
            }
            return true;
        };
        kick();
        if (!drift()) {std::puts("unresolved,,,,,,,,,,,,"); return;}
        for (int i=0;i<n;++i) {
            double w = law(e[i]).w, dz = w-z[i];
            z[i] = w-dz*decay;
            loss += m*.5*dz*dz*(1-decay*decay);
        }
        if (!drift()) {std::puts("unresolved,,,,,,,,,,,,"); return;}
        for (int i=0;i<n;++i) {
            Link b=law(e[i]);
            force[i]=k*b.f+m*b.g*(b.w-z[i]);
        }
        kick();
    }
}
}

int main(int argc,char **argv) {
    bool matched = argc==2 && std::string_view(argv[1])=="matched";
    bool knock = argc==2 && std::string_view(argv[1])=="knock";
    if (matched) std::printf("recipe,");
    if (knock) std::printf("sign,");
    std::printf("N,E,A,offset,sub,L,R,status,birth_N,link,max_count,max_gap,late_link,min,mean,max,kinetic_frac,book_error,dp,energy0%s%s\n",
        (argc==10 || knock)?",end_N,bound,energy_end":"",knock?",work,after_min,after_max":"");
    if (knock) {
        for (int sign : {-1,1}) for (int sub : {16,32}) {
            std::printf("%d,", sign);
            run(64,.02,.045,.25,sub,1,1,nullptr,3000,0,sign);
        }
    } else if (matched) {
        const char *names[]={"collide","parallel","parallel_zero_momentum","no_preload"};
        for (double pos:{.17,.39,.71}) for (int i=0;i<4;++i) {
            std::printf("%s,",names[i]);
            run(64, i==3 ? 0 : .02, .045, pos, 32, 1, 1, nullptr, 100, i==3 ? 0 : i);
        }
    } else if (argc==1) {
        for (int n:{64,128}) for(double e:{0.,.02,.04}) for(double a:{.03,.045,.06})
            run(n,e,a,.25,16,1,1,nullptr);
    } else if (argc>=8 && argc<=10) {
        int n=std::atoi(argv[1]), sub=std::atoi(argv[5]), duration=argc==10?std::atoi(argv[9]):100;
        if (n<8 || n%8 || sub<2 || sub%2 || duration<100 ||
            static_cast<double>(duration)*n*sub>2e9 || (argc==10 && duration==100)) return 2;
        bool save = argc>=9 && argv[8][0]!='-';
        FILE *trace = save ? std::fopen(argv[8],"w") : nullptr;
        if (save && !trace) return 1;
        run(n,std::atof(argv[2]),std::atof(argv[3]),std::atof(argv[4]),
            sub,std::atoi(argv[6]),std::atoi(argv[7]),trace,duration);
        if (trace && std::fclose(trace)) return 1;
    } else return 2;
}
