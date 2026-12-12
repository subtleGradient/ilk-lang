"""Characteristic speeds of the historical MEET law. Diagnostic verdict only.

The law is material_sample.response as integrated by meet.py at 1aab784. For
each state (F, frozen Maxwell memory m) the first Piola tangent
A_iJkL = dP_iJ/dF_kL is taken three ways: complex step and central differences
of the unmodified response(), driven by moving the actual tetrahedron
vertices, and the closed form in MEET-CAUSAL.md. The full tangent carries the
initial (pre)stress. Reference acoustic tensor Q_ik(N) = A_iJkL N_J N_L gives
rho0 U^2; the current speed relative to the material is c = U/|F^-T N|,
cross-checked against the push-forward spatial tensor. No parameter is
changed. Checks raise explicitly, so `python -O` cannot skip them.

    python meet_causal.py [out.json]      # default: meet_causal.json here
"""
import hashlib
import json
import os
import platform
import sys
import tempfile
from pathlib import Path

import numpy as np

import material_sample as ms

HERE = Path(__file__).resolve().parent
# git blob ids of the historical law at 1aab784 (unchanged at fb7c062).
BLOBS = {"material_sample.py": "75ea80d963f886c22d376978a4dc96ea43e23239",
         "meet.py": "17c337ef4b61b81a2c579346a02f5188a171d4e9",
         "material_faces.py": "eb790bbd66d436fa9353f222b7548464c93506ae"}
UNIT = np.array([[0., 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]])
I3 = np.eye(3)
CS = 1e-30          # complex step
FD = 1e-6           # central difference step
DIRECTIONS = 1200   # reference normals on a hemisphere; Q(-N) = Q(N)


class Fail(Exception):
    pass


def need(ok, what):
    if not ok:
        raise Fail(what)


def blob(path):
    data = Path(path).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data)+data).hexdigest()


def hemisphere(m=DIRECTIONS):
    i = np.arange(m)+.5
    z = i/m
    phi = i*np.pi*(3-np.sqrt(5))
    r = np.sqrt(1-z*z)
    return np.vstack((np.column_stack((r*np.cos(phi), r*np.sin(phi), z)), I3))


# ---------------------------------------------------------------- the law
def law(x, ref, memory):
    """F and first Piola P exactly as meet.evaluate forms them (J = volume ratio)."""
    grad = ms.reference_gradient(ref)
    J = np.linalg.det(x[:, 1:]-x[:, :1])/np.linalg.det(ref[:, 1:]-ref[:, :1])
    F, strain, p = ms.deformation(x, ref, grad, J)
    P, _, _ = ms.response(F, J, p, strain-memory, np.zeros_like(x), grad)
    return F, P


def tangent(x, ref, memory, step=None):
    """dP_iJ/dF_kL [e,i,J,k,L]: displace every vertex by h E X, so dF = h E."""
    out = np.empty((len(x), 3, 3, 3, 3))
    for k in range(3):
        for L in range(3):
            E = np.zeros((3, 3))
            E[k, L] = 1
            dx = ref@E.T
            if step is None:
                out[..., k, L] = law(x+CS*1j*dx, ref, memory)[1].imag/CS
            else:
                out[..., k, L] = (law(x+step*dx, ref, memory)[1] -
                                  law(x-step*dx, ref, memory)[1])/(2*step)
    return out


def state(x, ref, memory):
    """J, pressure and the elastic tensor G = dev E - m that response() uses."""
    grad = ms.reference_gradient(ref)
    J = np.linalg.det(x[:, 1:]-x[:, :1])/np.linalg.det(ref[:, 1:]-ref[:, :1])
    F, strain, p = ms.deformation(x, ref, grad, J)
    return F, J, p, strain-memory


def closed_form(F, J, p, G, alpha):
    """A = J(1-p) F^-1_Ji F^-1_Lk + pJ F^-1_Jk F^-1_Li
         + 2a d_ik G_LJ + a F_iL F_kJ + a b_ik d_JL - (2a/3) F_iJ F_kL."""
    Fi = np.linalg.inv(F)
    b = F@F.swapaxes(1, 2)
    e = np.einsum
    A = (J*(1-p))[:, None, None, None, None]*e("eJi,eLk->eiJkL", Fi, Fi)
    A += (p*J)[:, None, None, None, None]*e("eJk,eLi->eiJkL", Fi, Fi)
    A += alpha*(2*e("ik,eLJ->eiJkL", I3, G)+e("eiL,ekJ->eiJkL", F, F)
                + e("eik,JL->eiJkL", b, I3)-2/3*e("eiJ,ekL->eiJkL", F, F))
    return A


def acoustic(F, J, G, N, alpha):
    """Closed-form Q(N) [e,d,i,k] and F^-T N [e,d,i], unit reference normals N [d,3]."""
    Fi = np.linalg.inv(F)
    a = np.einsum("eJi,dJ->edi", Fi, N)
    fN = np.einsum("eiJ,dJ->edi", F, N)
    b = F@F.swapaxes(1, 2)
    gNN = np.einsum("dJ,eJL,dL->ed", N, G, N)
    Q = J[:, None, None, None]*a[..., :, None]*a[..., None, :]
    Q += alpha*(2*gNN[..., None, None]*I3+b[:, None]+fN[..., :, None]*fN[..., None, :]/3)
    return Q, a


def speeds_from_tangent(A, F, J, N):
    """Reference route and spatial route from one tangent: (U^2, c^2 ref, c^2 spatial)."""
    Q = np.einsum("eiJkL,dJ,dL->edik", A, N, N)
    U2 = np.linalg.eigvalsh(Q)
    a = np.einsum("eJi,dJ->edi", np.linalg.inv(F), N)
    c2 = U2/np.sum(a*a, axis=-1)[..., None]
    n = a/np.linalg.norm(a, axis=-1)[..., None]
    spatial = np.einsum("ejJ,elL,eiJkL->eijkl", F, F, A)/J[:, None, None, None, None]
    q = np.einsum("eijkl,edj,edl->edik", spatial, n, n)
    c2s = J[:, None, None]*np.linalg.eigvalsh(q)     # rho = rho0/J, rho0 = 1
    return U2, c2, c2s


def compare(x, ref, memory, N):
    """Every route on the same states; returns the worst disagreements."""
    F, J, p, G = state(x, ref, memory)
    Acs = tangent(x, ref, memory)
    Afd = tangent(x, ref, memory, FD)
    Acf = closed_form(F, J, p, G, ms.ALPHA)
    scale = np.abs(Acs).max(axis=(1, 2, 3, 4))[:, None, None, None, None]
    U2, c2, c2s = speeds_from_tangent(Acs, F, J, N)
    Q, a = acoustic(F, J, G, N, ms.ALPHA)
    c2cf = np.linalg.eigvalsh(Q)/np.sum(a*a, axis=-1)[..., None]
    sym = np.abs(Acs-Acs.transpose(0, 3, 4, 1, 2)).max()
    return dict(
        closed_vs_complex=float((np.abs(Acf-Acs)/scale).max()),
        central_vs_complex=float((np.abs(Afd-Acs)/scale).max()),
        major_symmetry=float(sym),
        reference_vs_spatial_c2=float(np.abs(c2-c2s).max()),
        closed_vs_complex_c2=float(np.abs(c2cf-c2).max()),
    ), c2, U2


TOL = dict(closed_vs_complex=1e-12, central_vs_complex=1e-7, major_symmetry=1e-12,
           reference_vs_spatial_c2=1e-12, closed_vs_complex_c2=1e-12)


def check_errors(errors, where):
    for k, tol in TOL.items():
        need(errors[k] <= tol, f"{where}: {k} {errors[k]:.3e} > {tol:g}")


# ------------------------------------------------------------- rest state
def rest():
    N = hemisphere(200)
    x = UNIT[None].copy()
    errors, c2, U2 = compare(x, x, np.zeros((1, 3, 3)), N)
    check_errors(errors, "rest")
    a = ms.ALPHA
    want = np.array([a, a, 1+4*a/3])
    dev = float(np.abs(c2[0]-want).max())
    need(dev <= 1e-12, f"rest spectrum differs from (a, a, 1+4a/3) by {dev:.3e}")
    need(np.allclose(U2, c2, rtol=0, atol=1e-15), "reference and current speeds differ at F=I")
    fast = float(c2[0, :, 2].min())
    return dict(errors=errors, directions=len(N), predicted_c2_longitudinal=1+4*a/3,
                predicted_c2_transverse=a, worst_spectrum_deviation=dev,
                min_longitudinal_c2=fast, longitudinal_c=float(np.sqrt(fast)),
                margin_c2=fast-1)


# ------------------------------------------------- random anisotropic states
def random_states(count=64, seed=20261212):
    rng = np.random.default_rng(seed)
    q1, _ = np.linalg.qr(rng.normal(size=(count, 3, 3)))
    q2, _ = np.linalg.qr(rng.normal(size=(count, 3, 3)))
    stretch = rng.uniform(.6, 1.7, (count, 3))
    F = q1*stretch[:, None, :]@q2.swapaxes(1, 2)
    F *= np.sign(np.linalg.det(F))[:, None, None]
    m = rng.normal(scale=.3, size=(count, 3, 3))
    m = (m+m.swapaxes(1, 2))/2
    m -= np.trace(m, axis1=1, axis2=2)[:, None, None]*I3/3
    ref = np.broadcast_to(UNIT, (count, 4, 3)).copy()
    x = ref@F.swapaxes(1, 2)
    return x, ref, m


def anisotropic():
    N = hemisphere(400)
    x, ref, m = random_states()
    errors, c2, U2 = compare(x, ref, m, N)
    check_errors(errors, "random anisotropic")
    F, J, p, G = state(x, ref, m)
    fast, slow = c2[..., 2].max(axis=1), c2[..., 0].min(axis=1)
    shear = c2[..., 1].max(axis=1)
    return dict(errors=errors, states=len(x), directions=len(N),
                J_range=[float(J.min()), float(J.max())],
                max_fast_minus_J=float((fast-J).max()), min_fast_minus_J=float((fast-J).min()),
                max_second_c2_over_alpha=float((shear/ms.ALPHA).max()),
                min_slowest_c2=float(slow.min()),
                anisotropy_of_fast_c2=float((c2[..., 2].max(axis=1)-c2[..., 2].min(axis=1)).max()),
                superluminal_states=int((fast > 1).sum()))


# --------------------------------------------------------- historical run
def regenerate(seed=12102, rms=.2, dt=.00025):
    """Rerun meet.run unchanged in a scratch cwd; compare with the stored receipt."""
    import meet
    receipt = [json.loads(l) for l in (HERE/"receipts/meet-follow.jsonl").read_text().splitlines()]
    want = next(r for r in receipt if (r["seed"], r["rms"], r["dt"], r["allow"]) == (seed, rms, dt, True))
    cwd = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        try:
            got = json.loads(json.dumps(meet.run(seed, rms, dt, allow=True, follow=True, save=True)))
            data = np.load("meet-history.npz", allow_pickle=False)
            frames = [ms.read_frame(data, i) for i in
                      sorted(int(k.split("/")[0]) for k in data.files if k.endswith("/time"))]
            data.close()
        finally:
            os.chdir(cwd)
    need(sorted(got) == sorted(want), "regenerated keys differ from the receipt")
    worst = 0.

    def walk(a, b, key):
        nonlocal worst
        if isinstance(a, list):
            need(len(a) == len(b), f"{key}: length differs")
            for u, v in zip(a, b):
                walk(u, v, key)
        elif isinstance(a, float) and isinstance(b, float):
            worst = max(worst, abs(a-b)/max(abs(b), 1e-300))
        else:
            need(a == b, f"{key}: {a!r} != {b!r}")
    for k in want:
        walk(got[k], want[k], k)
    need(worst <= 1e-6, f"regenerated history drifts from the receipt by {worst:.3e}")
    return frames, dict(seed=seed, rms=rms, dt=dt, stop=got["stop"], trigger=got["trigger"],
                        released=got["released"], centers=got["centers"],
                        receipt_max_relative_difference=worst, frames=len(frames))


def scan(frames):
    N = hemisphere()
    rows, picks = [], []
    for f in frames:
        x, ref, m, v = f["x"], f["reference"], f["memory"], f["v"]
        F, J, p, G = state(x, ref, m)
        need((J > 0).all(), "inverted element in the stored history")
        asym = float(np.abs(m-m.swapaxes(1, 2)).max())
        trace = float(np.abs(np.trace(m, axis1=1, axis2=2)).max())
        need(asym <= 1e-12 and trace <= 1e-12, f"memory not symmetric traceless: {asym}, {trace}")
        fast = np.empty((len(x), len(N)))
        slow = np.empty_like(fast)
        lab = np.empty_like(fast)
        for s in range(0, len(N), 100):
            Q, a = acoustic(F, J, G, N[s:s+100], ms.ALPHA)
            lam = np.linalg.eigvalsh(Q)
            c2 = lam/np.sum(a*a, axis=-1)[..., None]
            n = a/np.linalg.norm(a, axis=-1)[..., None]
            fast[:, s:s+100] = c2[..., 2]
            slow[:, s:s+100] = c2[..., 0]
            # a corner state moving with v_c carries both +n and -n fronts
            flow = np.abs(np.einsum("eci,edi->ecd", v, n)).max(axis=1)
            lab[:, s:s+100] = flow+np.sqrt(np.maximum(c2[..., 2], 0))
        cmax = np.sqrt(fast.max(axis=1))
        e = int(cmax.argmax())
        rows.append(dict(time=float(f["time"]), seams=len(f["seams"]),
                         min_fast_c=float(np.sqrt(fast.max(axis=1).min())),
                         max_fast_c=float(cmax.max()), element=e, J_at_max=float(J[e]),
                         sqrt_J_at_max=float(np.sqrt(J[e])),
                         J_range=[float(J.min()), float(J.max())],
                         min_pressure=float(p.min()),
                         max_lab_signal=float(lab.max()), max_node_speed=float(np.linalg.norm(v, axis=2).max()),
                         min_slowest_c2=float(slow.min()), memory_asymmetry=asym, memory_trace=trace,
                         superluminal_elements=int((fast.max(axis=1) > 1).sum()), elements=len(x)))
        order = np.argsort(cmax)
        picks.append((f, sorted({e, int(J.argmax()), int(J.argmin()),
                                 int(np.abs(G).max(axis=(1, 2)).argmax()),
                                 int(np.abs(m).max(axis=(1, 2)).argmax()),
                                 int(slow.min(axis=1).argmin()), int(order[0])})))
    # verify the closed form against differences of response() on real stored elements
    worst = {k: 0. for k in TOL}
    count = 0
    for f, ids in picks:
        ids = np.array(ids)
        errors, _, _ = compare(f["x"][ids], f["reference"][ids], f["memory"][ids], hemisphere(200))
        check_errors(errors, f"history t={float(f['time'])}")
        worst = {k: max(worst[k], errors[k]) for k in worst}
        count += len(ids)
    return rows, dict(errors=worst, verified_elements=count)


def main(out):
    provenance = {name: blob(HERE/name) for name in BLOBS}
    need(provenance == BLOBS, f"law sources differ from 1aab784: {provenance}")
    import meet
    mesh, _ = meet.cube(1)
    need(np.allclose(mesh.mass, mesh.volumes(), rtol=0, atol=0), "rho0 is not 1")
    big, _ = meet.cube(4)
    F0, J0, p0, G0 = state(big.x, big.x.copy(), big.memory)
    need((F0 == I3).all() and (G0 == 0).all() and (big.memory == 0).all(),
         "historical start is not exactly F=I, m=0")
    report = dict(law="material_sample.response at 1aab784", alpha=ms.ALPHA, rho0=1, c=1,
                  blobs=provenance, host=platform.node(), machine=platform.machine(),
                  python=sys.version.split()[0], numpy=np.__version__,
                  threads=os.environ.get("OPENBLAS_NUM_THREADS"))
    report["rest"] = rest()
    report["anisotropic"] = anisotropic()
    frames, report["history"] = regenerate()
    report["history"]["frames_scan"], report["history"]["verification"] = scan(frames)
    runs = sum(len((HERE/"receipts"/name).read_text().splitlines())
               for name in ("meet.jsonl", "meet-follow.jsonl", "meet-work.jsonl"))
    rmin = report["rest"]["min_longitudinal_c2"]
    report["verdict"] = dict(
        rejected=bool(rmin-1 > 1e3*report["rest"]["errors"]["central_vs_complex"]+1e-9),
        reason="every MEET history starts at F=I, m=0, where the longitudinal characteristic "
               "of the law is sqrt(1+4 alpha/3) c > c in every direction",
        historical_receipt_runs=runs,
        rest_longitudinal_c=report["rest"]["longitudinal_c"],
        history_max_fast_c=max(r["max_fast_c"] for r in report["history"]["frames_scan"]),
        history_max_lab_signal=max(r["max_lab_signal"] for r in report["history"]["frames_scan"]),
        history_min_fast_c=min(r["min_fast_c"] for r in report["history"]["frames_scan"]))
    need(report["verdict"]["rejected"], "rest characteristic not above c beyond error")
    Path(out).write_text(json.dumps(report, indent=1, allow_nan=False)+"\n")
    print(json.dumps(report["verdict"], indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else HERE/"meet_causal.json")
