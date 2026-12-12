"""Rest lattice checks for the equal-range G35 and G35D discretizations."""
import itertools
import json
import numpy as np


def lattice(dim, n):
    h = 32 / n
    mean = np.exp(-.34)
    mass = mean * h**dim
    weight = mass * (7 if dim == 2 else 10.5) / np.pi
    # Include one extra neighbour shell for the independent displacement test.
    offsets = range(-n//32-1, n//32+2)
    r = h*np.array(list(itertools.product(offsets, repeat=dim)))
    radius = np.linalg.norm(r, axis=1)
    inside = radius < 1
    t = np.where(inside, 1-radius, 0.)
    rho = weight*np.sum(t**4*(1+4*radius))
    g = (.5+np.log(rho))/rho**2
    curvature = -2*np.log(rho)/rho**3
    gradient = -20*weight*t[:, None]**3*r
    diagonal = np.tile(-20*weight*t[:, None]**3, (1,dim))
    ok = (radius>0) & inside
    diagonal[ok] += (60*weight*t[ok]**2/radius[ok])[:,None]*r[ok]**2
    pressure = -mean*g*np.sum(r*gradient)/dim
    x = r[:,0]
    slope2 = curvature*(x@gradient)**2 + g*((x*x)@diagonal)
    k = (2*np.pi/32)*np.arange(1,n//2+1)
    phase = k[:, None]*x
    omega2 = curvature*(np.sin(phase)@gradient)**2 + 2*g*((1-np.cos(phase))@diagonal)

    # Independent total-energy test: displace every layer, recompute every
    # density from scratch. Average cos²=1/2 over the box's fundamental.
    theta = 2*np.pi*np.arange(n)[:, None]/n
    change = np.cos(theta+phase[0])-np.cos(theta)

    def energy(axis, amplitude):
        dr = np.broadcast_to(r, (n,*r.shape)).copy()
        dr[:,:,axis] += amplitude*change
        rr = np.linalg.norm(dr, axis=2)
        densities = weight*np.where(rr<1, (1-rr)**4*(1+4*rr), 0.).sum(axis=1)
        return np.mean(np.exp(.5)-(1.5+np.log(densities))/densities)

    test = []
    for j in range(2):
        def second(a):
            return 2*(energy(j,a)+energy(j,-a)-2*energy(j,0.))/a**2
        test.append((4*second(.005)-second(.01))/3)
    residual = float(np.max(np.abs(test-omega2[0,:2])))
    if residual > 1e-7:
        raise ArithmeticError((dim,n,residual))
    return dict(dim=dim,N=n,rho=rho,pressure=pressure,slope2=slope2[:2].tolist(),
                min_omega2=omega2.min(axis=0)[:2].tolist(),
                fundamental_error=residual,bulk_squared_speed=1/mean)


if __name__ == "__main__":
    print(json.dumps([lattice(dim,n) for dim in (2,3) for n in (96,128,160,256)], indent=1))
