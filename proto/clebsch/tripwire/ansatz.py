"""His ansatz coordinates, recovered from his own Module 02 code (imported unchanged), and his convergence floor.

    python3 ansatz.py check            # P(x_opt) reproduces every captured gated placement (light, ~1 min)
    python3 ansatz.py floors OUT.json  # polish HIS V inside each ansatz from his x_opt: his convergence gap (tosh)

Every Module 02 placement is the optimum of his static V over a few parameters (his ansatz), not a free
equilibrium (physics worker, receipts/equil.json: unbalanced forces of 40-470 MeV/fm at all but 2H). So the judge
asks a model the question his code answered: inside his ansatz, where is the model's minimum?

* Seed blocks (build_seed_blocks, M02 l.144-252). His `minimize` and `minimize_scalar` are wrapped in the imported
  module (the names it looks up at call time) so each call's objective is recorded. The 3H, 3He and 4He objectives
  are `lambda x: eval_blk(*sp(x, ...))[0]`; their closures hold his `eval_blk` and `sp_a3` / `sp_4he`, so
  P(x) = eval_blk(*sp(x))[1] is his own map. The deuteron is `opt_dimer` (dl outer, ux inner, l.187-203): the final
  inner objective's closure holds `sp` at the final dl; P(dl, ux) = eval_blk(sp with b's phase = dl, ux)[1].
* Sections 11-12 (run_opt, l.345-353): `fn_spec(x) -> (nucs, u_xi)` is recorded from his `run_opt` (as
  ../wallchart/build_assemblies.py does); the optimisation is not rerun (x_opt is the captured one). P(x) places
  the nucleons as eval_assembly does (l.258-288): centre = xi u_ray + ploc, xi = contact scale + u_xi^2, frames
  frame_from_z_and_ref(spin, ref, gamma) at tau = 0. The three lines that turn nucs into centres are restated
  here (cited), since eval_assembly returns the centres only with its 2^(A-1)-cut audit.

His convergence floor: from his x_opt, Nelder-Mead (his method) on HIS V in the same coordinates, run to
convergence. The distance between P(x_opt) and P(x*) (pair distances, relative turns) and the drop in V are how far
his optimiser stopped from his own optimum: a model is never asked to agree more closely than that.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tripwire as T  # noqa: E402

CAPTURE = T.ROOT / "proto" / "clebsch" / "wallchart" / "data" / "assemblies_capture.json"
FLOORS = HERE / "ansatz-floors-v0.json"
NM = {"xatol": 1e-9, "fatol": 1e-11, "maxiter": 20000, "maxfev": 40000}   # OURS: "run to convergence"


def _load_m02():
    import importlib.util
    spec = importlib.util.spec_from_file_location("trefoil_02_ansatz", T.M02_FILE)
    M = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(M)
    return M


def _closure(f):
    return dict(zip(f.__code__.co_freevars, (c.cell_contents for c in (f.__closure__ or ()))))


def _nodes_to_state(M, nodes, centres=None):
    """eval_blk nodes (name, ip, cms, rf, sx, gm) -> state at tau = 0."""
    kinds = ["p" if n[1] else "n" for n in nodes]
    C = np.array([n[2] for n in nodes], float) if centres is None else np.asarray(centres, float)
    F = np.array([M.frame_from_z_and_ref(np.asarray(n[4], float), np.asarray(n[3], float), float(n[5]))
                  for n in nodes])
    return {"kinds": kinds, "C": C, "F": F, "names": [n[0] for n in nodes]}


class Ansatz:
    """P(x) -> state, with x_opt (his), for one placement."""

    def __init__(self, key, fn, x_opt, note, bounds=None):
        self.key, self.fn, self.x_opt, self.note, self.bounds = key, fn, np.asarray(x_opt, float), note, bounds

    def __call__(self, x):
        return self.fn(np.asarray(x, float))


def capture():
    """-> {('seed', name) | ('row', arch title): Ansatz}. Runs his build_seed_blocks (seconds) with recorded calls."""
    M = _load_m02()
    rp0, tp0 = M.build_arclength_tube(M.B_U_P, M.L_P, M.N_S)
    rn0, tn0 = M.build_arclength_tube(M.B_U_N, M.L_N, M.N_S)
    calls = []
    real_min, real_ms = M.minimize, M.minimize_scalar

    def rec_min(fun, x0, *a, **k):
        r = real_min(fun, x0, *a, **k)
        calls.append(("min", fun, r))
        return r

    def rec_ms(fun, *a, **k):
        r = real_ms(fun, *a, **k)
        calls.append(("ms", fun, r))
        return r

    M.minimize, M.minimize_scalar = rec_min, rec_ms
    try:
        blks, meta = M.build_seed_blocks(rp0, tp0, rn0, tn0)
    finally:
        M.minimize, M.minimize_scalar = real_min, real_ms
    out = {}
    mins = [c for c in calls if c[0] == "min"]
    for (_, fun, r), name, flag in zip(mins, ("3H", "3He", "4He"), (True, False, None)):
        cl = _closure(fun)
        eval_blk = cl["eval_blk"]
        sp = cl.get("sp_a3") or cl.get("sp_4he")
        if flag is None:
            fn = (lambda eb, s: lambda x: _nodes_to_state(M, eb(*s(x))[1]))(eval_blk, sp)
        else:
            fn = (lambda eb, s, f: lambda x: _nodes_to_state(M, eb(*s(x, f))[1]))(eval_blk, sp, flag)
        out[("seed", name)] = Ansatz(name, fn, r.x, f"build_seed_blocks: minimize over {len(r.x)} parameters "
                                                    f"(Nelder-Mead, maxiter {110 if flag is not None else 120})")
    # deuteron: the first inner (ux) call recorded after the first outer (dl) call is the final v_dl(dl*) of 'd'
    first_outer = next(i for i, c in enumerate(calls) if c[0] == "ms" and "v_dl" in _closure(c[1]))
    fin = next(c for c in calls[first_outer + 1:] if c[0] == "ms" and "sp" in _closure(c[1]))
    cl = _closure(fin[1])
    sp_fin, eval_blk = cl["sp"], cl["eval_blk"]

    def d_map(x, sp_fin=sp_fin, eval_blk=eval_blk):
        dl, ux = x
        sp = [sp_fin[0], sp_fin[1][:5] + (float(dl),)]
        return _nodes_to_state(M, eval_blk(sp, float(ux))[1])

    out[("seed", "d")] = Ansatz("d", d_map, [sp_fin[1][5], fin[2].x],
                                "build_seed_blocks opt_dimer: dl (8-point grid + bounded scalar), ux (bounded scalar)")
    # sections 11-12: record fn_spec, return the captured x_opt instead of optimising again
    cap = json.loads(CAPTURE.read_text())["m02"]["rows"]
    queue = list(cap)
    specs = []
    real_run_opt = M.run_opt

    def run_opt(fn_spec, seeds, rp0_, tp0_, rn0_, tn0_, maxit=45):
        row = queue.pop(0)
        x = np.asarray(row["x_opt"], float)
        specs.append((row["arch"], fn_spec, x, maxit, len(seeds)))
        return M.eval_assembly(*fn_spec(x), rp0_, tp0_, rn0_, tn0_, True), x

    M.run_opt = run_opt
    import contextlib
    import io
    try:
        reg = {"seed_blocks": meta, "tournaments": {}, "rearrangement_paths": {}}
        with contextlib.redirect_stdout(io.StringIO()):
            M.run_sec11_lithium_rings_and_12c(blks, rp0, tp0, rn0, tn0, reg)
            M.run_sec12_be9_b10_c14_tournaments(blks, rp0, tp0, rn0, tn0, reg)
    finally:
        M.run_opt = real_run_opt
    for arch, fn_spec, x, maxit, nseeds in specs:
        def place(z, fn_spec=fn_spec):
            nucs, u_xi = fn_spec(np.asarray(z, float))
            return _assembly_state(M, nucs, u_xi, rp0, tp0, rn0, tn0)
        out[("row", arch)] = Ansatz(arch, place, x, f"run_opt: Nelder-Mead, best of {nseeds} seeds, maxiter {maxit}")
    return out, M


def _assembly_state(M, nucs, u_xi, rp0, tp0, rn0, tn0):
    """Centres and frames as eval_assembly (M02 l.258-288) places them: xi = contact scale (inter-block pairs) *
    (1 + 1e-12) + u_xi^2, centre = xi (u_ray - mean u_ray) + ploc, frame at tau = 0."""
    n_tot = len(nucs)
    is_p = np.array([n[1] for n in nucs], bool)
    tags = [n[2] for n in nucs]
    u_rays = np.array([n[3] for n in nucs], float)
    u_rays -= np.mean(u_rays, axis=0, keepdims=True)
    dr_blk = np.array([n[4] for n in nucs], float)
    rt_arr = np.where(is_p, M.R_TP, M.R_TN)
    taus = np.linspace(0.0, 2.0 * np.pi / 3.0, M.N_TAU, endpoint=False)
    rloc = np.zeros((M.N_TAU, n_tot, M.N_S, 3))
    for k, (_, ip, _, _, ploc, rfk, sxk, gmk) in enumerate(nucs):
        r0 = rp0 if ip else rn0
        for it, tau in enumerate(taus):
            rm = M.frame_from_z_and_ref(sxk, rfk, gmk + tau)
            rloc[it, k] = ploc + (r0 @ rm.T)
    inter = [(i, j) for i in range(n_tot) for j in range(i + 1, n_tot) if tags[i] != tags[j]]
    iu, ju = np.array([p[0] for p in inter], int), np.array([p[1] for p in inter], int)
    xit = M.exact_steric_contact_scale(u_rays, rloc, iu, ju, rt_arr[iu] + rt_arr[ju]) * (1.0 + 1e-12)
    xi = xit + u_xi ** 2
    C = xi * u_rays + dr_blk
    F = np.array([M.frame_from_z_and_ref(np.asarray(n[6], float), np.asarray(n[5], float), float(n[7]))
                  for n in nucs])
    return {"kinds": ["p" if n[1] else "n" for n in nucs], "C": C, "F": F, "names": [n[0] for n in nucs],
            "blocks": [n[2] for n in nucs]}


def key_for(item):
    """Ansatz key of a gated placement item (or a static_v / ranking state with its variant label)."""
    nid = item["nuclide"]
    seeds = {"2H": "d", "3H": "3H", "3He": "3He", "4He": "4He"}
    if item["variant"] in ("m02-d", "m02-3H", "m02-3He", "m02-4He"):
        return ("seed", seeds[nid])
    return ("row", item.get("arch"))


def polish(energy, A, x0=None):
    """Nelder-Mead (his method) on energy(P(x)) from x0, run to convergence. -> x*, E(x*), E(x0), nfev."""
    from scipy.optimize import minimize
    x0 = A.x_opt if x0 is None else x0
    f = lambda x: energy(A(x))   # noqa: E731
    e0 = f(x0)
    best = None
    x = np.asarray(x0, float)
    for _ in range(3):              # restarts from the last point (NM can stall on a kink)
        r = minimize(f, x, method="Nelder-Mead", options={**NM, "initial_simplex": None} if False else NM)
        if best is None or r.fun < best.fun - 1e-12:
            best = r
            x = r.x
        else:
            break
    return best.x, float(best.fun), float(e0), int(best.nfev)


def his_energy(M):
    rp0, tp0 = M.build_arclength_tube(M.B_U_P, M.L_P, M.N_S)
    rn0, tn0 = M.build_arclength_tube(M.B_U_N, M.L_N, M.N_S)

    def E(st):
        nucs = [(f"x{q}", k == "p", f"x{q}", np.zeros(3), st["C"][q], st["F"][q][:, 1], st["F"][q][:, 2], 0.0)
                for q, k in enumerate(st["kinds"])]
        return float(M.eval_assembly(nucs, 0.0, rp0, tp0, rn0, tn0, False)) if len(nucs) > 1 else 0.0
    return E


def gated_placements():
    """(item-like dicts) for every gated Module 02 star placement, from assemblies.json (with its arch label)."""
    d = json.loads((T.ROOT / "proto/clebsch/wallchart/data/assemblies.json").read_text())
    out = []
    for n in d["nuclides"]:
        for v in n["variants"]:
            if v.get("default") and v["source"]["module"].startswith("trefoil_02") and len(v["trefoils"]) > 1:
                out.append({"nuclide": n["id"], "variant": v["key"], "arch": v["label"].strip(),
                            "state": {"kinds": [t["kind"] for t in v["trefoils"]],
                                      "C": [t["centre"] for t in v["trefoils"]],
                                      "F": [t["frame"] for t in v["trefoils"]],
                                      "names": [t["name"] for t in v["trefoils"]]}})
    return out


def cmd_check():
    A, M = capture()
    rows = []
    for it in gated_placements():
        a = A[key_for(it)]
        st = a(a.x_opt)
        dev = T.placement_deviation(T.as_state(st), it["state"])
        rows.append((it["nuclide"], a.key, len(a.x_opt), dev["max_dd"], dev["max_turn"]))
        print(f"{it['nuclide']:5s} {a.key:42s} n={len(a.x_opt)}  P(x_opt) vs capture: dd {dev['max_dd']:.2e} fm, "
              f"turn {dev['max_turn']:.2e} deg")
    return rows


def cmd_floors(out):
    A, M = capture()
    E = his_energy(M)
    res = {"about": "His convergence floor per gated star placement: Nelder-Mead on his static V inside his own "
                    "ansatz from his x_opt, run to convergence (ansatz.py). dd and turn are how far his optimiser "
                    "stopped from its own optimum (pair centre distances, relative turns); dV the energy left.",
           "nm_options": NM, "rows": {}}
    for it in gated_placements():
        a = A[key_for(it)]
        t0 = time.time()
        xs, e1, e0, nfev = polish(E, a)
        dev = T.placement_deviation(T.as_state(a(xs)), T.as_state(a(a.x_opt)))
        res["rows"][it["nuclide"]] = {"ansatz": a.key, "note": a.note, "n_params": len(a.x_opt),
                                      "x_opt": a.x_opt.tolist(), "x_star": xs.tolist(), "V_x_opt": e0,
                                      "V_x_star": e1, "dV_MeV": e1 - e0, "dd_fm": dev["max_dd"],
                                      "turn_deg": dev["max_turn"], "nfev": nfev,
                                      "seconds": round(time.time() - t0, 1)}
        print(it["nuclide"], json.dumps(res["rows"][it["nuclide"]]), flush=True)
    Path(out).write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "check":
        cmd_check()
    elif a and a[0] == "floors":
        cmd_floors(a[1] if len(a) > 1 else FLOORS)
    else:
        sys.exit(__doc__)
