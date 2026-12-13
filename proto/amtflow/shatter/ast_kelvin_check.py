"""K: exact local jets for moving-loop circulation, no time integration."""
from fractions import Fraction as F
import unittest

from law_gradient_check import Jet, alpha, half, masses


def normal_jet(m, v, G, k, l, acc):
    """At the relaxed point use orthonormal body labels. Convective lab jet."""
    # d_t P = -P grad v along flow. Rows of P and psi_t give h.
    P = [Jet(G), Jet(1, -v*k), Jet(1, -v*l)]
    speed = Jet(v, acc)
    time = (-1)*speed*P[0]
    h = [P[0]*P[0]+(-1)*time*time, P[1]*P[1], P[2]*P[2]]
    s = (h[0]*h[1]*h[2])**half
    C = [s**F(2, 3)*x**(-1) for x in h]
    mean = sum(C)*F(1, 3)
    mu = alpha*s*s
    b = half*s*s+mu*half*(sum(C)+(-3))
    e = m*s+b
    enthalpy = (e+b)*s**(-1)
    W = [x**(-1)*(e+b+(-1)*mu*(y+(-1)*mean)) for x, y in zip(h, C)]
    T0 = (-1)*W[0]*time*P[0]
    Tij = [w*x*x+(-1)*e for w, x in zip(W, P)]
    reduced = [Tij[0]+(-1)*speed*T0, *Tij[1:]]
    n = P[0]*P[1]*P[2]
    return ((T0*(n*(1/G))**(-1)*(1/G)).dx, (enthalpy*speed*(n*s**(-1))).dx,
            [x.dx for x in reduced], s.dx)


def driven(w, a, b):
    """Independent lab stress coefficients on (x,y)=lambda*(a,b)."""
    x, y = Jet(0, a), Jet(0, b)
    V = [1+y, x+half*y*y, Jet(0)]
    H = [[0, 1, 0], [1, y, 0], [0, 0, 0]]
    # Leading change in the inverse body Gram from psi=X-t²V/2, psi_t=-tV.
    inv = [[H[i][j]+u*v for j, v in enumerate(V)] for i, u in enumerate(V)]
    tr = sum(inv[i][i] for i in range(3))
    pi = [[-alpha*(q+(-F(i == j, 3))*tr) for j, q in enumerate(row)]
          for i, row in enumerate(inv)]
    stress = [[w*u*v+pi[i][j]+(-F(i == j, 2))*tr for j, v in enumerate(V)]
              for i, u in enumerate(V)]
    # (T^0i)_3 = [w n2 V_i - div(T_sp)_2]/3; divide by lab density.
    n2 = -half*y
    shift = [(-2*w/3)*n2*u for u in V]
    boost = [sum(q*v for q, v in zip(row, V)) for row in pi]
    weight = [half*(w*sum(v*v for v in V)+(-1)*tr)*u for u in V]
    return stress, shift, boost, weight


class Kelvin(unittest.TestCase):
    def test_weight_and_virgin_controls(self):
        for m in masses:
            required = []
            for v, G in ((F(3, 5), F(5, 4)), (F(5, 13), F(13, 12))):
                def jet(a):
                    return normal_jet(m, v, G, F(1), F(0), a)
                acc = -jet(0)[0]/(jet(1)[0]-jet(0)[0])
                required.append(-G*G*acc/(v*jet(acc)[3]))
                self.assertEqual(required[-1], (1-2*alpha/3)/(m+1-2*alpha*v*v))
            self.assertNotEqual(*required)
        # Identity lab labels: normal boost removes one Lorentz factor
        # on each index of the proper normal pressure in the reduced flux.
        s, G = F(729, 1000), F(1000, 729)
        Cn, Ct = F(81, 100)*G**2, F(81, 100)
        self.assertEqual(Cn*Ct**2, 1)
        mu = alpha*s*s
        b = s*s/2+mu*(Cn+2*Ct-3)/2
        normal, tangent = b-2*mu*(Cn-Ct)/3, b+mu*(Cn-Ct)/3
        reduced = G**2*normal-(G**2-1)*normal
        self.assertEqual(tangent-reduced, mu*Ct*(G**2-1))
        self.assertGreater(tangent-reduced, 0)

    def test_unforced_relaxed(self):
        for m in masses:
            w = m+1
            for v, G in ((F(3, 5), F(5, 4)), (F(-5, 13), F(13, 12))):
                L = (1-2*alpha/3)*v*v/(w-(1+4*alpha/3)*v*v)
                for k, l in ((F(1), F(0)), (F(2), F(-1, 3)), (F(2), F(-2))):
                    def jet(a):
                        return normal_jet(m, v, G, k, l, a)
                    acc = -jet(0)[0]/(jet(1)[0]-jet(0)[0])
                    mt, pt, flux, ds = jet(acc)
                    self.assertEqual(mt, 0)
                    self.assertEqual(G*G*acc, L*(k+l))
                    self.assertEqual(ds, -v*(1+L)*(k+l))
                    self.assertEqual(pt, -G*v*(flux[0]-ds))
                    self.assertEqual(pt, -2*alpha*G*v*v*(1-2*L)*(k+l)/3)
                    self.assertEqual(flux[0]-flux[1], -2*alpha*v*(L*(k+l)-k))
                    self.assertEqual(flux[1]-flux[2], -2*alpha*v*(k-l))

    def test_torus_divergence(self):
        # Tube radius r=1+d, azimuthal radius R+r cos(theta); at theta=pi/2.
        # div radial stress = d_r S_r + sum k_i(S_r-S_i).
        for m in masses:
            v, G = F(3, 5), F(5, 4)
            L = (1-2*alpha/3)*v*v/(m+1-(1+4*alpha/3)*v*v)
            r, c = Jet(1), Jet(0, -1)
            k, l = r**(-1), c*F(1, 4)*(1+r*c*F(1, 4))**(-1)
            axial = L*(k+l)
            radial_derivative = (-L)*(k*k+l*l)
            radial = radial_derivative+k*(axial+(-1)*k)+l*(axial+(-1)*l)
            # Tangential divergence of Hess(distance) is grad(k+l).
            # Subtract its radial derivative before taking tangential derivative.
            residual = radial+k*k+l*l
            self.assertEqual(residual.dx, -L/2)
            self.assertNotEqual(2*alpha*v*residual.dx/G, 0)

    def test_gradient_drive_from_rest(self):
        for m in masses:
            w = m+1
            X, Y, Z = [driven(w, *n) for n in ((1, 0), (0, 1), (1, 1))]
            def curl(i):
                return X[i][1].dx-Y[i][0].dx
            def xy(i):
                return (Z[0][i][i].ddx-X[0][i][i].ddx-Y[0][i][i].ddx)/2
            curl_div = X[0][1][0].ddx-Y[0][0][1].ddx+xy(1)-xy(0)
            momentum = curl(1)-curl_div/3
            enthalpy = momentum-curl(2)
            velocity = (enthalpy-curl(3))/w
            self.assertEqual(momentum, -alpha/3)
            self.assertEqual(enthalpy, -4*alpha/3)
            self.assertEqual(velocity, (m-half-4*alpha/3)/w)


if __name__ == "__main__":
    unittest.main()
