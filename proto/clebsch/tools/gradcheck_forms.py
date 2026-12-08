import sys; sys.path.insert(0,"proto/clebsch/ref")
import numpy as np, spec as S
rng=np.random.default_rng(0); N,h=10,0.4
n=S.init(N,h,1,0); n[:,1:-1,1:-1,1:-1]+=0.05*rng.normal(size=(3,N-2,N-2,N-2)); n/=np.sqrt(S._dot(n,n))
smax=float(S.density(n,h,0,0)[1].max())
for form in (3.,4.,5.):
  for g in (0,0.5):
    z=0.6/smax
    G=S.grad(n,h,z,g,form); t=rng.normal(size=n.shape); t-=S._dot(t,n)*n
    t[:,[0,-1]]=0;t[:,:,[0,-1]]=0;t[:,:,:,[0,-1]]=0
    e=1e-6; fd=(S.energy(n+e*t,h,z,g,form)-S.energy(n-e*t,h,z,g,form))/(2*e); an=float((G*t).sum()*h**3)
    print("gradcheck form",form,"gamma",g,fd,an,"rel",abs(fd-an)/abs(fd))
