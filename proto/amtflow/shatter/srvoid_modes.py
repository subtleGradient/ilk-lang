"""Linear SRVOID spectrum and independent native force Jacobian checks."""
import json
import subprocess
import numpy as np

np.seterr(all="raise")
L, rho = 12, .46
b = np.exp(-.5)
A, B = 2/b**2, 4/(3*137.036*b)


def kernel(r, m, h):
    d = np.linalg.norm(r, axis=1)
    inside = d < h
    x, d = r[inside], d[inside]
    t = 1-d/h
    w = m*7/(np.pi*h*h)
    density = w*(1+sum(t**4*(1+4*d/h)))
    grad, H = np.zeros_like(r), np.zeros((len(r), 2, 2))
    grad[inside] = (-20*w/h**2*t**3)[:, None]*x
    H[inside] = (20*w/h**2*t**2)[:, None, None]*(
        3*np.einsum('ij,ik->ijk', x, x)/(h*d[:, None, None])
        - t[:, None, None]*np.eye(2))
    return density, grad, H


def generator(K, D):
    # Real amplitudes: displacement and q cosine, z sine.
    J = np.zeros((len(K), 5, 5))
    J[:, :2, 2:4] = np.eye(2)
    J[:, 2:4, :2] = -K-B*D[:, :, None]*D[:, None, :]
    J[:, 2:4, 4] = B*D
    J[:, 4, :2] = D
    J[:, 4, 4] = -1
    return J


def probe(n, J, shear):
    def response(axis, eps):
        text = subprocess.check_output(["./probe", str(n), "0", ".46", str(axis),
                                        str(shear[0]) if axis == 4 else "0",
                                        "1", "0", str(eps)], text=True)
        return np.array(list(map(float, text.split())))

    tests = []
    for eps in (1e-4, 1e-5):
        jac = np.column_stack([(response(i, eps)-response(i, -eps))/(2*eps)
                               for i in range(4)])
        err = np.max(abs(jac[:3, :3]-J[2:, [0, 1, 4]]))
        if err > 1e-7:
            raise ArithmeticError((n, eps, err, jac, J))
        test = dict(eps=eps, error=err, remote_ax=jac[3, 3])
        if shear:
            force = (response(4, eps)-response(4, -eps))/(2*eps)
            test["shear_ax"] = force[0]
            if np.max(abs(force[:3]-[shear[1]**2, 0, 0])) > 1e-6:
                raise ArithmeticError((n, eps, force, shear))
        tests.append(test)
    return tests


def run(n, Lbox=L):
    ny = n*7//6
    m = rho*Lbox**2/(n*ny)
    i, j = np.indices((n, ny)).reshape(2, -1)
    r = np.column_stack(((i+.5*(j % 2))*Lbox/n, j*Lbox/ny))
    r -= Lbox*np.rint(r/Lbox)
    r = r[(np.linalg.norm(r, axis=1) < 1) & (np.any(r != 0, axis=1))]
    R, g, H = kernel(r, m, .8)
    S, wide, W = kernel(r, m, 1.)
    f = (.5+np.log(R))/R**2+A/2
    curvature = -2*np.log(R)/R**3
    T = f*H-A/2*W

    def symbol(k):
        phase = np.einsum("ia,ja->ij", k, r)
        G = np.einsum("ij,ja->ia", np.sin(phase), g)
        K = np.einsum("ij,jab->iab", 4*np.sin(phase/2)**2, T)
        K += curvature*G[:, :, None]*G[:, None, :]
        return K, -G/R

    def longitudinal(k):
        K, D = symbol(k)
        roots = np.linalg.eigvals(generator(K, D))
        return roots[np.arange(len(k)), roots.imag.argmax(axis=1)]

    axes = np.eye(2)
    k0 = 2*np.pi/Lbox
    K, D = symbol(k0*axes)
    results = []
    for axis, e in enumerate(axes):
        x = r@e
        slope = np.einsum('i,ijk->jk', x*x, T)+curvature*np.outer(x@g, x@g)
        root = longitudinal(k0*e[None])[0]
        group = []
        for dk in (1e-4, 1e-5):
            pair = longitudinal((k0+np.array([-dk, dk]))[:, None]*e)
            group.append((pair[1]-pair[0]).imag/(2*dk))
        results.append(dict(slope2=[slope[axis, axis], slope[1-axis, 1-axis]],
                            phase=root.imag/k0, decay=-root.real, group=group,
                            transverse_K=K[axis, 1-axis, 1-axis]))

    # One representative per character, omitting uniform translation.
    modes = np.column_stack(((i+n//2) % n-n//2, (j+ny//2) % ny-ny//2))[1:]
    stiffness, strain = symbol(k0*modes)
    eig = np.linalg.eigvalsh(stiffness)
    growth = np.linalg.eigvals(generator(stiffness, strain)).real.max(axis=1)
    worst = growth.argmax()
    out = dict(L=Lbox, nx=n, ny=ny, R=R, S=S,
               pressure=-rho*np.sum(r*(f*g-A/2*wide))/2,
               axes=results, min_K=eig.min(), negative=int(sum(eig[:, 0] < 0)),
               max_real=growth[worst])
    shear = None
    if out["negative"]:
        assert modes[worst, 0] == 0
        out["mode"] = modes[worst].tolist()
        shear = (modes[worst, 1], growth[worst])
    if Lbox == L:
        out.update(remote_distance=(n//8)*L/n, probe=probe(n, generator(K, D)[0], shear))
    return out


if __name__ == "__main__":
    print(json.dumps([run(n) for n in (36, 48, 72, 96)]+[run(48, 16)],
                     indent=2, allow_nan=False))
