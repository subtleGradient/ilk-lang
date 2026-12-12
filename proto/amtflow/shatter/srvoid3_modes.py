"""Post-screen FCC rest diagnostic: transverse axial modes in continuous time."""
from itertools import product
from math import cos, exp, log, pi, sqrt


def axial(n):
    mass=.46*12**3/(4*n**3)
    points=[(i*6/n,j*6/n,k*6/n) for i,j,k in product(range(-4,5),repeat=3)
            if (i+j+k)%2==0 and (i*i+j*j+k*k)*(6/n)**2<1]
    def weight(r,h):
        return mass*21/(2*pi*h**3)*(1-r/h)**4*(1+4*r/h) if r<h else 0
    def yy(r,h,y):
        if r>=h or r==0:
            return 0  # no self displacement difference
        t=1-r/h
        return -20*mass*21/(2*pi*h**5)*(t**3-3*t*t*y*y/(h*r))
    neighbors=[(x,y,sqrt(x*x+y*y+z*z)) for x,y,z in points]
    R=sum(weight(r,.8) for _,_,r in neighbors)
    A=2*exp(1)
    g=(.5+log(R))/R**2+A/2
    stiffness=[(x,2*g*yy(r,.8,y)-A*yy(r,1,y)) for x,y,r in neighbors]
    modes=[sum(w*(1-cos(2*pi*j*x/12)) for x,w in stiffness) for j in range(1,n+1)]
    print(n,"R",R,"min squared frequency",min(modes),"mode",modes.index(min(modes))+1,
          "negative modes",sum(v<0 for v in modes))


for n in [16,20]:
    axial(n)
