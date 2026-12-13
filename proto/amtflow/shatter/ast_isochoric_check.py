"""Exact local implication checks; domains and expectations in AST-ISOCHORIC.md."""
import sympy as s


def zero(expr):
    residual = s.simplify(expr)
    if residual != 0:
        raise AssertionError(residual)


def skew():
    t, x, y, z = coords = s.symbols("t x y z", real=True)
    radius = s.sqrt(x*x + y*y)
    a, b, alpha = s.symbols("a b alpha", positive=True)
    eta = s.diag(-1, 1, 1, 1)
    A = s.zeros(4)
    A[3, 0], A[0, 3] = alpha*b, -alpha*b
    q0 = 1 - a*a - b*b/alpha
    for sign in (-1, 1):
        grad = s.Matrix([s.diff(sign*a*radius, i) for i in coords[1:]])
        v = grad + s.Matrix([0, 0, b])
        zero(sum(v[i].diff(coords[i+1]) for i in range(3)) - sign*a/radius)
        q = s.simplify(1 - grad.dot(grad) - b*b/alpha)
        zero(q - q0)
        U = s.diag(-q, 1/q, 1/q, 1/q) + A
        for tensor in (A, U, eta*U*eta):
            for j in range(4):
                zero(sum(tensor[i, j].diff(coords[i]) for i in range(4)))
        for coord in coords:
            if A.diff(coord) != s.zeros(4):
                raise AssertionError("nonconstant skew")
    print("skew: opposite divergences, same conserved tensor")


def radial():
    r, magnitude = s.symbols("r magnitude", positive=True)

    def div(speed, measure=1):
        return (measure*r**2*speed).diff(r)/(measure*r**2)

    for sign in (-1, 1):
        v = sign*magnitude/r**2
        gamma = 1/s.sqrt(1-v*v)
        zero(div(v))
        zero(div(gamma*v) + 2*gamma**3*v**3/r)
        zero(div((1/gamma)*gamma*v))
        zero(div(v**3) + 4*v**3/r)
        reverse = v/s.sqrt(1+v*v)
        zero(div(reverse) - 2*reverse**3/r)
        zero(div(s.sqrt(1+v*v)*reverse))

        q = 1-v*v
        ut = 1/s.sqrt(q-v*v/q)
        for residual in (div(v, q**(-s.Rational(3, 2))), div(ut*v, 1/q)):
            zero(s.sign(residual.subs({r: 1, magnitude: s.S.Half})) + sign)
    print("radial: both signs, flat and loaded measures")


def compressible():
    r, omega, t, x = s.symbols("r omega t x", real=True)
    gamma = 1/s.sqrt(1-r*r*omega**2)
    p = gamma**4
    zero(p.diff(r) - 4*p*gamma**2*r*omega**2)
    # (t,r,phi,z) cylindrical coordinates; no radial or axial current.
    for density in (1, gamma**3):
        zero((r*density*gamma).diff(t)/r)
        zero((r*density*gamma*omega).diff(s.Symbol("phi"))/r)
    speed = 1/s.sqrt(3)
    dn = s.sin(x-speed*t)
    dv, de, dp = speed*dn, 4*dn, 4*dn/3
    zero(dn.diff(t) + dv.diff(x))
    zero(de.diff(t) + 4*dv.diff(x))
    zero(4*dv.diff(t) + dp.diff(x))
    zero(dv.diff(x).subs({x: 0, t: 0}) - speed)
    print("compressible: rotation and sound")


if __name__ == "__main__":
    skew()
    radial()
    compressible()
