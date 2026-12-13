"""Pointwise conditional affine diagnostic, not an evolution law.

Asymmetric Tensor Preprint §12, lines 1770–1798 and 1821–1825:
nondegenerate subcritical S, Γ = LC(S) + K, T = raised ∇A.
We use Γ itself in ∇ and expose the lift and closure as separate hypotheses.
"""
import numpy as np


def affine(u, du, *, lift, closure):
    """Return Γ[output, derivative, transported] from lower U and ∂[axis]U.

    lift: 'S' uses inverse S; 'eta' assumes Cartesian Minkowski (-+++).
    closure: 'metric' imposes ∇S=0; 'half' imposes K=T/2 instead.
    Caller supplies the domain and consistent derivative units. Singular
    systems raise LinAlgError; no continuation or free solution is chosen.
    """
    u, du = np.asarray(u, dtype=float), np.asarray(du, dtype=float)
    if u.shape != (4, 4) or du.shape != (4, 4, 4):
        raise ValueError("expected lower U[4,4], du[4,4,4] derivative first")
    if not (np.isfinite(u).all() and np.isfinite(du).all()):
        raise ValueError("nonfinite tensor or derivative")

    s, a = (u + u.T)/2, (u - u.T)/2
    ds, da = (du + du.swapaxes(1, 2))/2, (du - du.swapaxes(1, 2))/2
    return affine_split(s, a, ds, da, lift=lift, closure=closure)


def affine_split(s, a, ds, da, *, lift, closure):
    """As affine(), keeping lower symmetric and skew arrays separate for precision."""
    if lift not in ("S", "eta") or closure not in ("metric", "half"):
        raise ValueError((lift, closure))
    for even, odd, shape in ((s, a, (4, 4)), (ds, da, (4, 4, 4))):
        if even.shape != shape or odd.shape != shape:
            raise ValueError(f"expected split arrays of shape {shape}")
        if not (np.isfinite(even).all() and np.isfinite(odd).all()
                and np.array_equal(even, even.swapaxes(-1, -2))
                and np.array_equal(odd, -odd.swapaxes(-1, -2))):
            raise ValueError("invalid symmetric/skew split")
    inv = np.linalg.inv(s)
    upper = inv if lift == "S" else np.diag([-1., 1., 1., 1.])

    # Each column b is one basis connection. Move both lower-slot
    # corrections from the covariant derivative to the left of T = ∇^r A.
    g = np.eye(64).reshape(4, 4, 4, 64)

    def corrections(field):
        return (np.einsum("kdib,kj->dijb", g, field)
                + np.einsum("kdjb,ik->dijb", g, field))

    torsion = g - g.swapaxes(1, 2) + np.einsum("rd,dijb->rijb", upper, corrections(a))
    target = np.einsum("rd,dij->rij", upper, da)
    if closure == "metric":
        rows, rhs = corrections(s), ds
    else:
        rows = g + g.swapaxes(1, 2)
        # Twice LC^r_ij, retaining mixed entries and all time derivatives.
        rhs = np.einsum("rk,ijk->rij", inv, ds + ds.swapaxes(0, 1) - ds.transpose(1, 2, 0))

    # 24 skew equations and 40 symmetric equations.
    i, j = np.triu_indices(4, 1)
    k, l = np.triu_indices(4)
    matrix = np.vstack((torsion[:, i, j].reshape(24, 64), rows[:, k, l].reshape(40, 64)))
    vector = np.concatenate((target[:, i, j].ravel(), rhs[:, k, l].ravel()))
    gamma = np.linalg.solve(matrix, vector).reshape(4, 4, 4)
    if not np.isfinite(gamma).all():
        raise ArithmeticError("nonfinite affine solution")
    return gamma
