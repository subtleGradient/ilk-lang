// Unit support, periodic box of side 32. One particle per thread, sorted bins.
__device__ int cell(int x, int y, int z) {
    return ((x & 31)*32 + (y & 31))*32 + (z & 31);
}

extern "C" __global__ void index3(const double3 *x, int *key, int n) {
    int i = blockIdx.x*blockDim.x+threadIdx.x;
    if (i<n) key[i] = cell(int(x[i].x),int(x[i].y),int(x[i].z));
}

__device__ double offset(int c) { return c<0 ? 32. : c>=32 ? -32. : 0.; }

template<bool density>
__device__ void evaluate(const double3 *x, const int *begin, double *rho, double *g,
                         double3 *acc, double w, int n) {
    int i = blockIdx.x*blockDim.x+threadIdx.x;
    if (i>=n) return;
    double3 p=x[i];
    double sum=0, ax=0, ay=0, az=0, gi=density ? 0 : g[i];
    for(int a=int(p.x)-1;a<=int(p.x)+1;++a)
    for(int b=int(p.y)-1;b<=int(p.y)+1;++b)
    for(int c=int(p.z)-1;c<=int(p.z)+1;++c) {
        double px=p.x+offset(a), py=p.y+offset(b), pz=p.z+offset(c);
        int h=cell(a,b,c);
        for(int j=begin[h];j<begin[h+1];++j) {
            double dx=px-x[j].x, dy=py-x[j].y, dz=pz-x[j].z;
            double rr=dx*dx+dy*dy+dz*dz;
            if(rr>=1.) continue;
            double r=sqrt(rr), t=1-r, s=w*t*t*t;
            if(density) sum += s*t*(1+4*r);
            else {
                double f=20*s*(gi+g[j]);
                ax+=f*dx; ay+=f*dy; az+=f*dz;
            }
        }
    }
    if(density) {
        rho[i]=sum;
        g[i]=(.5+log(sum))/(sum*sum);
    } else acc[i]=make_double3(ax,ay,az);
}
#define KERNEL(name,flag) extern "C" __global__ void name(const double3 *x, const int *begin, \
    double *rho, double *g, double3 *acc, double w, int n) {evaluate<flag>(x,begin,rho,g,acc,w,n);}
KERNEL(density3,true)
KERNEL(force3,false)

// A covered cube is discarded only when one parcel covers the whole cube.
// Otherwise return nearest distance, truncated at 2, for adaptive subdivision.
extern "C" __global__ void probe(const double3 *x, const int *begin, const double3 *q,
                                 double *out, double covered, int n) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=n) return;
    double3 p=q[i];
    double best=4.;
    // Visit central cell first, then neighbours.
    for(int u=0;u<5;++u) for(int v=0;v<5;++v) for(int w=0;w<5;++w) {
        int a=int(p.x)+(u%2 ? -(u+1)/2 : u/2);
        int b=int(p.y)+(v%2 ? -(v+1)/2 : v/2);
        int c=int(p.z)+(w%2 ? -(w+1)/2 : w/2);
        int h=cell(a,b,c);
        double px=p.x+offset(a), py=p.y+offset(b), pz=p.z+offset(c);
        for(int j=begin[h];j<begin[h+1];++j) {
            double dx=px-x[j].x,dy=py-x[j].y,dz=pz-x[j].z;
            double rr=dx*dx+dy*dy+dz*dz;
            if(rr<=covered) {out[i]=0;return;}
            best=fmin(best,rr);
        }
    }
    out[i]=sqrt(best);
}
