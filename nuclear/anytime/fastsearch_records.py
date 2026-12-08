"""The GPU kernel's CFG record for many configurations at once (OURS arithmetic, M05 03af72a formulas).

The record (gpu_proj_energy.h) is invariant under the choice of orthonormaliser c (c^T S c = I): it holds
c^-T f c^T for the pocket matrices f, plus basis-free quantities. We take the Cholesky c = L^-T, which is smooth in the
centres, and contract the four-index pocket integrals against D = S^-1 directly. It follows upstream's prep_su4_cfg
and isobaric_surface_projector line for line otherwise; fastsearch_gpu_check.py compares the two.
"""
import numpy as np


def records(m05, eng, points, b_w=1.43):
    """points [k, na, 3] -> records [k, 3na + 2na^2 + 9na + 3], and log det S [k]."""
    pts = np.asarray(points, float)
    pts = pts - pts.mean(axis=1, keepdims=True)
    k, na, _ = pts.shape
    b2 = b_w ** 2
    diff = pts[:, :, None, :] - pts[:, None, :, :]
    d2 = (diff ** 2).sum(-1)
    S = np.exp(-d2 / (4 * b2))
    L = np.linalg.cholesky(S)
    Li = np.linalg.inv(L)
    D = Li.transpose(0, 2, 1) @ Li                                          # S^-1 = c c^T
    mid = 0.5 * (pts[:, :, None, :] + pts[:, None, :, :]).reshape(k, na * na, 3)
    gap = ((mid[:, :, None, :] - mid[:, None, :, :]) ** 2).sum(-1).reshape(k, na, na, na, na)   # [i k j l]
    den = 1 + 2 * b2 * eng.al5
    weight = den ** -1.5
    rate = eng.al5 / den
    w_pp = np.zeros((k, na, na))
    w_nn = np.zeros((k, na, na))
    w_pn = np.zeros((k, na, na))
    for a in range(5):
        # raw[i j k l] = S_ik S_jl exp(-rate |m_ik - m_jl|^2) weight; here as T[(ik), (jl)]
        T = np.exp(-gap * rate[a]) * (S[:, :, :, None, None] * S[:, None, None, :, :]) * weight[a]
        direct = np.einsum("xikjl,xjl->xik", T, D)                           # d = b: sum_jl raw D_jl
        exchange = np.einsum("xikjl,xjk->xil", T, D)                         # b = b: sum_jk raw D_jk
        w_pp += eng.fits["s_pp"][a] * (2 * direct - exchange)
        w_nn += eng.fits["s_nn"][a] * (2 * direct - exchange)
        w_pn += eng.fits["s_pn"][a] * 2 * direct
    eye = np.eye(na)

    def pocket(raw):
        sym = 0.5 * (raw + raw.transpose(0, 2, 1))
        orb = Li @ sym @ Li.transpose(0, 2, 1)
        ev, vec = np.linalg.eigh(orb)
        full = (vec / (1 + ev)[:, None, :]) @ vec.transpose(0, 2, 1)
        ext = (vec / (1 + np.maximum(0.0, ev - eng.sig_a0))[:, None, :]) @ vec.transpose(0, 2, 1)
        if na == 1:
            return full, 0 * full, 0 * full
        return full, ext - full, eye - ext

    fp, dfp, dtp = pocket(w_pp + w_pn)
    fn, dfn, dtn = pocket(w_nn + w_pn)
    mp, mn, mt = m05.M_P, m05.M_N, 2 * na * (m05.M_P + m05.M_N)
    a1 = ((1 / (2 * mp) - 1 / (2 * mt)) * fp + (1 / (2 * mn) - 1 / (2 * mt)) * fn
          + ((0.25 - mp / mt) / (2 * mp)) * dfp + ((0.25 - mn / mt) / (2 * mn)) * dfn)
    a2 = ((0.25 - mp / mt) / (2 * mp)) * dtp + ((0.25 - mn / mt) / (2 * mn)) * dtn
    A1, A2 = L @ a1 @ Li, L @ a2 @ Li
    means = [0.25 * 2 * (np.trace(p, axis1=1, axis2=2) + np.trace(n, axis1=1, axis2=2)) / na
             for p, n in ((fp, fn), (dfp, dfn), (dtp, dtn))]
    # isobaric_surface_projector
    w_s = eng.fits["s_pp"] + eng.fits["s_nn"] + 2.0 * eng.fits["s_pn"]
    den5 = 1.0 + 2.0 * eng.b2 * eng.al5
    pref5, beff5 = den5 ** -1.5 * w_s, eng.al5 / den5
    r2 = d2 + 1e12 * eye
    dsig = -2.0 * (np.exp(-r2[..., None] * beff5) @ (pref5 * beff5))
    grad = (dsig[..., None] * diff).sum(axis=2)
    gnorm = np.linalg.norm(grad, axis=-1)
    gmag = (np.abs(dsig) * np.sqrt(np.where(r2 < 1e10, r2, 0.0))).sum(axis=2)
    zeta = np.where(gmag > 1e-12, gnorm / np.maximum(gmag, 1e-12), 0.0)
    nhat = np.where(gnorm[..., None] > 1e-12, grad / np.maximum(gnorm[..., None], 1e-12), 0.0)
    ptan = (zeta ** 2)[..., None, None] * (np.eye(3) - nhat[..., :, None] * nhat[..., None, :])
    out = np.concatenate([pts.reshape(k, -1), A1.reshape(k, -1), A2.reshape(k, -1), ptan.reshape(k, -1),
                          np.stack(means, axis=1)], axis=1)
    return out, 2 * np.log(np.diagonal(L, axis1=1, axis2=2)).sum(axis=1)
