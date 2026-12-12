// Exact distances below 1/2 by rasterizing a cube about every center.
// Caller must query the full periodic tree where squared distance >=1/4.
#include <algorithm>
#include <cmath>
#include <vector>
extern "C" void near3(int n,const double *p,double *d){
    constexpr int M=96;
    std::fill(d,d+M*M*M,1.);
    for(int i=0;i<n;i++,p+=3){
        int x0=std::floor(p[0]*8),y0=std::floor(p[1]*8),z0=std::floor(p[2]*8);
        for(int x=x0-4;x<=x0+4;x++){
            double dx=(x+.5)/8-p[0];
            for(int y=y0-4;y<=y0+4;y++){
                double dy=(y+.5)/8-p[1],r2=dx*dx+dy*dy;
                if(r2>=.25) continue;
                double *b=d+((x+M)%M*M+(y+M)%M)*M;
                for(int z=z0-4;z<=z0+4;z++){
                    double dz=(z+.5)/8-p[2];
                    double &a=b[(z+M)%M];
                    a=std::min(a,r2+dz*dz);
                }
            }
        }
    }
}

// Lift every component into Z³. Reaching the same voxel at another lift
// witnesses a periodic winding. Signed labels also flag half-box extent.
struct Lift {int x,y,z;};
extern "C" int flood(const unsigned char *mask,int *label,int corners,int *extent){
    constexpr int M=96;
    auto key=[](Lift p){
        auto mod=[](int x){return (x%96+96)%96;};
        return (mod(p.x)*96+mod(p.y))*96+mod(p.z);
    };
    std::vector<Lift> lift(M*M*M);
    std::vector<int> queue;
    int id=0,winding=0,broad=0;
    for(int root=0;root<M*M*M;root++){
        if(!mask[root] || label[root]) continue;
        queue.clear();
        queue.push_back(root);
        label[root]=++id;
        Lift lo=lift[root]={root/M/M,root/M%M,root%M},hi=lo;
        bool winds=false;
        for(size_t i=0;i<queue.size();i++){
            Lift p=lift[queue[i]];
            lo={std::min(lo.x,p.x),std::min(lo.y,p.y),std::min(lo.z,p.z)};
            hi={std::max(hi.x,p.x),std::max(hi.y,p.y),std::max(hi.z,p.z)};
            for(int dx=-1;dx<=1;dx++) for(int dy=-1;dy<=1;dy++)
            for(int dz=-1;dz<=1;dz++){
                if(!corners && dx*dx+dy*dy+dz*dz!=1) continue;
                Lift q={p.x+dx,p.y+dy,p.z+dz};
                int j=key(q);
                if(!mask[j]) continue;
                if(!label[j]){
                    lift[j]=q; label[j]=id; queue.push_back(j);
                }else if(lift[j].x!=q.x || lift[j].y!=q.y || lift[j].z!=q.z) winds=true;
            }
        }
        int span=std::max({hi.x-lo.x,hi.y-lo.y,hi.z-lo.z})+1;
        if(winds) winding+=queue.size();
        else if(span>=M/2) broad+=queue.size();
        if(winds || span>=M/2)
            for(int j:queue) label[j]=-id;
    }
    extent[0]=winding; extent[1]=broad;
    return id;
}
