"""Generic trefoil assembler: his physics, our enumeration. Writes data/assemblies_ours.json. UNRATIFIED.

    python3 assemble.py one 14 6 [--budget 600]      # one nuclide (Z, N), prints the top k
    python3 assemble.py validate                     # the 25 nuclides of assemblies.json, against his default
    python3 assemble.py targets                      # list the extension rings (no physics)
    python3 assemble.py run OUTDIR [--jobs J] [--shard I/M] [--budget 600] [--only validate|extend|all]
    python3 assemble.py collect OUTDIR...            # merge per-nuclide results into data/assemblies_ours.json

Physics comes only from Module 02 (repos/asymmetric-tensor/Nuclear Geometry/, upstream 22b2b43), imported unchanged
through build_assemblies.load: the tubes (build_arclength_tube), the seed blocks (build_seed_blocks: p, n, d, nn0,
3H, 3He, 4He), block placement (inst), the objective (eval_assembly: exact steric tube contact along block rays plus
u_xi^2, then the static V of eq. (Module 01 sec. 4 couplings)), and the optimiser (run_opt: Nelder-Mead from a list
of seeds, best kept). Nothing of his is re-implemented here.

What is ours (OURS in the output):
  * The core. Light nuclei: 1, 2 or 3 identical M02 blocks (4He, 3H, 3He, d) on a point, a line or a triangle.
    N = Z alpha cores of 4-14 alphas: the ray shapes of Module 05 (the stage-2A winner and every candidate of
    candidate_architectures) and, for 4-10 alphas, our free-shape v4 best basins (data/alpha_cores_v4.json). Each alpha
    is M02's 4He block. Rays are the alpha centres rescaled to unit mean radius; eval_assembly then pushes every block
    out to exact contact, as his own ring/tetrahedron builders do.
  * Core orientation, two modes: 'corot' (each core block turned by R_align(ray) @ E, E one shared Euler rotation;
    for rays in the xy plane this is exactly his rot_z(azimuth) @ euler_zyz(a1, b1, g1) of c12_closed_3a) and
    'par' (every core block turned by the same E, as Module 01's axis-parallel 16O).
  * Core +- blocks (NG Theorem l.1355-1368: a sealed anchor plus or minus a light block). Particles: the valence
    (dZ, dN), |dZ| + |dN| <= 4, one sign, partitioned into M02 blocks (n, p, d, nn0, 3H, 3He, 4He; pp as p + p), each
    placed on a surface site of the core: hull vertices (on top of a block), hull faces (dimples / poles), hull
    edges (bridges, waists), or the centre (hub). Sites are grouped by a symmetry signature; site sets for several
    blocks are the farthest-spread and the closest-packed choices within a class, and the far/near pair across
    classes. Holes: one or two core alphas replaced by what is left of them (4He - n = 3He, - p = 3H, - np = d,
    - pp = nn0, ...).
  * Valence parameters: a radius along the site ray (site r0 * exp(clip(u, -2.5, 1))) and an orientation
    R_align(site) @ euler_zyz(0, b, g), as his polar 2n and coax-d builders use (zn = 0.42 + exp(uz), rot_y(thn)).
  * Seeds and iterations: three seeds per candidate (identity; a quarter turn; a tilted one) and
    maxiter = max(45, 10 * dim) (his rows use 45 at 3-7 parameters).
  * Ranking: lowest V_static (his tournament criterion in sections 11-12), distinct architectures by label.
    Module 02 itself says the static ranking falsely favours deuteron rings until Module 04's antisymmetrisation
    (M02 l.15-19); the text's ground states (his default) are often not rank 1 here. Every result is a static draft.
"""
import itertools
import json
import math
import os
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
           "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_assemblies as BA  # noqa: E402

OUT = HERE / "data" / "assemblies_ours.json"
V4 = HERE / "data" / "alpha_cores_v4.json"
PROVENANCE = "OURS-assembler (his functions, our enumeration)"
TOPK = 5
ELEM = ["n", "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K",
        "Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"]

# block key -> (M02 seed name, Z, N)
BLOCKS = {"n": ("n", 0, 1), "p": ("p", 1, 0), "d": ("d", 1, 1), "nn": ("nn0", 0, 2), "t": ("3H", 1, 2),
          "h": ("3He", 2, 1), "a": ("4He", 2, 2)}
ZN2BLOCK = {(z, n): k for k, (_, z, n) in BLOCKS.items()}

M = None          # Module 02
CTX = None        # tubes, blocks, scales


def setup():
    global M, CTX
    if CTX is not None:
        return CTX
    M = BA.load(BA.M02)
    rp0, tp0 = M.build_arclength_tube(M.B_U_P, M.L_P, M.N_S)
    rn0, tn0 = M.build_arclength_tube(M.B_U_N, M.L_N, M.N_S)
    blks, meta = M.build_seed_blocks(rp0, tp0, rn0, tn0)
    scales = {"L_p": float(M.L_P), "L_n": float(M.L_N), "r_tp": float(M.R_TP), "r_tn": float(M.R_TN)}
    CTX = {"tubes": (rp0, tp0, rn0, tn0), "blks": {k: blks[v[0]] for k, v in BLOCKS.items()}, "meta": meta,
           "scales": scales}
    return CTX


def label(z, n):
    return f"{z + n}{ELEM[z]}"


# ----------------------------------------------------------------------------------------------------- geometry
def r_align(u):
    """Rotation taking x to u (identity for u = 0); for u in the xy plane it is rot_z(azimuth)."""
    nu = float(np.linalg.norm(u))
    if nu < 1e-9:
        return np.eye(3)
    u = np.asarray(u, float) / nu
    th, ph = math.acos(max(-1.0, min(1.0, u[2]))), math.atan2(u[1], u[0])
    return M.rot_z(ph) @ M.rot_y(th - 0.5 * math.pi)


def unit(v):
    v = np.asarray(v, float)
    n = np.linalg.norm(v)
    return v / n if n > 1e-12 else v * 0.0


def normalise_rays(pts):
    p = np.asarray(pts, float)
    p = p - p.mean(axis=0)
    rm = float(np.mean(np.linalg.norm(p, axis=1)))
    return p / rm if rm > 1e-9 else p


def dimension(p):
    if len(p) == 1:
        return 0, None
    s = np.linalg.svd(p - p.mean(0), full_matrices=False)
    sv, vt = s[1], s[2]
    rel = sv / sv[0]
    if len(rel) < 2 or rel[1] < 1e-3:
        return 1, vt
    if len(rel) < 3 or rel[2] < 1e-3:
        return 2, vt
    return 3, vt


def site_instances(rays):
    """Surface sites of a core of rays (unit mean radius): list of (kind, direction, r0)."""
    k = len(rays)
    out = []
    if k == 1:
        return out   # handled by direction patterns
    dim, vt = dimension(rays)
    has_centre = np.min(np.linalg.norm(rays, axis=1)) < 0.25
    if dim == 1:
        ax = vt[0]
        perp = [vt[1], np.cross(ax, vt[1])]
        rmax = float(np.max(np.abs(rays @ ax)))
        out += [("end", ax, 1.6 * rmax), ("end", -ax, 1.6 * rmax)]
        for w in perp + [-perp[0], -perp[1]]:
            out.append(("waist", w, 0.9))
    elif dim == 2:
        nrm = vt[2]
        out += [("face", nrm, 1.0), ("face", -nrm, 1.0)]
        # 2D hull in the plane
        e1, e2 = vt[0], vt[1]
        q = np.column_stack([rays @ e1, rays @ e2])
        hull = hull2d(q)
        for i in hull:
            out.append(("vertex", unit(rays[i]), 1.6 * np.linalg.norm(rays[i])))
        for a, b in zip(hull, hull[1:] + hull[:1]):
            mid = 0.5 * (rays[a] + rays[b])
            if np.linalg.norm(mid) > 1e-6:
                out.append(("edge", unit(mid), max(1.5 * np.linalg.norm(mid), 0.8)))
    else:
        from scipy.spatial import ConvexHull
        h = ConvexHull(rays)
        verts = sorted(set(h.vertices.tolist()))
        for i in verts:
            out.append(("vertex", unit(rays[i]), 1.6 * np.linalg.norm(rays[i])))
        faces = merge_coplanar(h, rays)
        for f in faces:
            c = rays[list(f)].mean(0)
            out.append(("face", unit(c), max(1.3 * np.linalg.norm(c), 0.9)))
        edges = set()
        for simp in h.simplices:
            for a, b in itertools.combinations(sorted(simp), 2):
                edges.add((a, b))
        for a, b in sorted(edges):
            if any(a in f and b in f and len(f) > 3 and not on_boundary(f, a, b, rays) for f in faces):
                continue
            mid = 0.5 * (rays[a] + rays[b])
            out.append(("edge", unit(mid), max(1.4 * np.linalg.norm(mid), 0.9)))
    if not has_centre:
        out.append(("centre", np.zeros(3), 0.0))
    return out


def hull2d(q):
    pts = sorted(range(len(q)), key=lambda i: (q[i][0], q[i][1]))

    def cross(o, a, b):
        return (q[a][0] - q[o][0]) * (q[b][1] - q[o][1]) - (q[a][1] - q[o][1]) * (q[b][0] - q[o][0])
    lo, hi = [], []
    for i in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], i) <= 1e-9:
            lo.pop()
        lo.append(i)
    for i in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], i) <= 1e-9:
            hi.pop()
        hi.append(i)
    return lo[:-1] + hi[:-1]


def merge_coplanar(h, rays):
    """Group hull simplices with the same plane into faces (sets of ray indices)."""
    groups = []
    for simp, eq in zip(h.simplices, h.equations):
        for g in groups:
            if np.allclose(g[0], eq, atol=1e-6):
                g[1].update(simp.tolist())
                break
        else:
            groups.append([eq, set(simp.tolist())])
    return [frozenset(g[1]) for g in groups]


def on_boundary(face, a, b, rays):
    """True if edge ab lies on the boundary polygon of a merged (coplanar) face."""
    idx = list(face)
    c = rays[idx].mean(0)
    n = np.cross(rays[idx[1]] - rays[idx[0]], rays[idx[2]] - rays[idx[0]])
    d = rays[b] - rays[a]
    side = np.cross(d, n)
    s = [(rays[i] - rays[a]) @ side for i in idx if i not in (a, b)]
    _ = c
    return all(x <= 1e-6 for x in s) or all(x >= -1e-6 for x in s)


def classify(sites, rays, maxper={"vertex": 3, "face": 4, "edge": 2, "end": 1, "waist": 1, "centre": 1}):
    """Group site instances by a symmetry signature; keep a few classes per kind."""
    classes = {}
    for kind, d, r0 in sites:
        pos = d * r0
        sig = tuple(np.round(np.sort(np.linalg.norm(rays - pos, axis=1)) * 8.0) / 8.0)
        classes.setdefault((kind, sig), []).append((kind, d, r0))
    by_kind = {}
    for (kind, sig), inst_ in classes.items():
        by_kind.setdefault(kind, []).append((sig, inst_))
    out = []
    for kind, lst in by_kind.items():
        # faces: deepest dimples first (smallest r0); vertices: most exposed first; edges: shortest first
        key = {"face": lambda s: s[1][0][2], "vertex": lambda s: -s[1][0][2], "edge": lambda s: s[1][0][2]}.get(
            kind, lambda s: 0)
        lst.sort(key=lambda s: (-len(s[1]), key(s)))
        for j, (sig, inst_) in enumerate(lst[:maxper.get(kind, 2)]):
            out.append((f"{kind}{j if len(lst) > 1 else ''}", inst_))
    return out


def pick(inst_, m, far=True):
    """m instances of one class: greedy farthest-spread (far) or closest-packed (near)."""
    if len(inst_) < m:
        return None
    dirs = [i[1] for i in inst_]
    chosen = [0]
    while len(chosen) < m:
        best, bv = None, None
        for j in range(len(inst_)):
            if j in chosen:
                continue
            ang = [float(np.dot(dirs[j], dirs[c])) for c in chosen]
            v = -max(ang) if far else sum(ang)
            if bv is None or v > bv + 1e-9:
                best, bv = j, v
        chosen.append(best)
    return [inst_[c] for c in chosen]


SINGLE_PATTERNS = {
    1: {"dir": [[0, 0, 1]]},
    2: {"anti": [[0, 0, 1], [0, 0, -1]], "perp": [[0, 0, 1], [1, 0, 0]],
        "tri": [[0, 0, 1], [math.sin(math.pi / 3), 0, math.cos(math.pi / 3)]]},
    3: {"ring": [[1, 0, 0], [-0.5, 0.8660254, 0], [-0.5, -0.8660254, 0]], "T": [[0, 0, 1], [0, 0, -1], [1, 0, 0]]},
    4: {"tet": [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]],
        "square": [[1, 0, 0], [0, 1, 0], [-1, 0, 0], [0, -1, 0]]},
}


def site_sets(rays, nv):
    """Distinct site sets for nv valence blocks: list of (descr, [(cls, dir, r0)])."""
    if nv == 0:
        return [("", [])]
    if len(rays) == 1:
        return [(name, [(name, unit(np.asarray(d, float)), 1.0) for d in dl])
                for name, dl in SINGLE_PATTERNS[nv].items()]
    classes = classify(site_instances(rays), rays)
    out = []
    if nv == 1:
        for cls, inst_ in classes:
            out.append((cls, [(cls,) + inst_[0][1:]]))
        return out
    for cls, inst_ in classes:
        for far in (True, False):
            s = pick(inst_, nv, far)
            if s is not None:
                out.append((f"{nv}x{cls}({'far' if far else 'near'})", [(cls,) + x[1:] for x in s]))
    if nv == 2:
        for (c1, i1), (c2, i2) in itertools.combinations(classes, 2):
            for far in (True, False):
                best, bv = None, None
                for a in i1:
                    for b in i2:
                        if np.linalg.norm(a[1]) < 1e-9 and np.linalg.norm(b[1]) < 1e-9:
                            continue
                        v = float(np.dot(a[1], b[1]))
                        v = -v if far else v
                        if np.allclose(a[1], b[1]):
                            continue
                        if bv is None or v > bv:
                            best, bv = (a, b), v
                if best:
                    out.append((f"{c1}+{c2}({'far' if far else 'near'})",
                                [(c1,) + best[0][1:], (c2,) + best[1][1:]]))
    # drop duplicates (same multiset of centre-site use, etc.)
    seen, res = set(), []
    for d, s in out:
        if sum(1 for x in s if np.linalg.norm(x[1]) < 1e-9) > 1:
            continue
        key = tuple(sorted(x[0] for x in s)) + (round(sum(float(np.dot(a[1], b[1])) for a, b in
                                                          itertools.combinations(s, 2)), 3),)
        if key in seen:
            continue
        seen.add(key)
        res.append((d, s))
    return res


# ------------------------------------------------------------------------------------------------------ cores
def alpha_shapes():
    """N = Z alpha cores: {count: [(name, provenance, rays)]}."""
    m05 = BA.load(BA.M05)
    cap = json.loads(BA.CAPTURE.read_text())["m05"]
    v4 = json.loads(V4.read_text())["cores"]
    out = {}
    for na in (4, 5, 6, 7, 8, 9, 10, 13, 14):
        win = cap[str(na)]["architecture"]
        lst = []
        for name, fn in m05.candidate_architectures(na):
            lst.append((("M05* " if name == win else "M05 ") + name,
                        "Module 05 candidate_architectures" + (" (stage-2A winner)" if name == win else ""),
                        normalise_rays(fn(1.0))))
        if str(na) in v4:
            lst.append(("v4 free-shape", f"lane/nuclear alpha-shape-gen v4 best basin ({v4[str(na)]['status']}; "
                                         "E_LOCV4 at M05 03af72a)", normalise_rays(v4[str(na)]["points"])))
        lst.sort(key=lambda t: not t[0].startswith("M05*"))
        out[na] = lst
    return out


def light_cores():
    """1-3 identical M02 blocks on a point, line or triangle."""
    out = []
    for bk in ("a", "t", "h", "d"):
        _, z, n = BLOCKS[bk]
        out.append((f"{bk}", z, n, [bk], normalise_rays([[0, 0, 0]]), f"one {BLOCKS[bk][0]} block"))
        out.append((f"{bk}2[line]", 2 * z, 2 * n, [bk] * 2, normalise_rays([[0, 0, -1], [0, 0, 1]]),
                    f"two {BLOCKS[bk][0]} blocks on a line"))
        tri = [[math.cos(a), math.sin(a), 0] for a in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
        out.append((f"{bk}3[tri]", 3 * z, 3 * n, [bk] * 3, normalise_rays(tri), f"three {BLOCKS[bk][0]} on a triangle"))
        if bk == "a":
            out.append(("a3[line]", 6, 6, ["a"] * 3, normalise_rays([[0, 0, -1], [0, 0, 0], [0, 0, 1]]),
                        "three 4He on a line"))
    return out


ALPHA = None


def cores_for(z, n):
    """Every core within one-sign reach (|dZ| + |dN| <= 4) of (Z, N): list of dicts."""
    global ALPHA
    if ALPHA is None:
        ALPHA = alpha_shapes()
    out = []
    a = z + n
    if a <= 16:
        for name, z0, n0, blocks, rays, prov in light_cores():
            out.append(dict(name=name, Z=z0, N=n0, blocks=blocks, rays=rays, prov=prov))
    for na, shapes in ALPHA.items():
        for sname, prov, rays in shapes:
            out.append(dict(name=f"{na}a[{sname}]", Z=2 * na, N=2 * na, blocks=["a"] * na, rays=rays, prov=prov,
                            na=na, winner=sname.startswith("M05*") or sname.startswith("v4")))
    res = []
    for c in out:
        dz, dn = z - c["Z"], n - c["N"]
        if abs(dz) + abs(dn) > 4 or (dz * dn < 0):
            continue
        if "na" in c and not c["winner"] and not (dz == 0 and dn == 0):
            continue      # non-winning M05 shapes only for the bare core itself
        res.append(dict(c, dZ=dz, dN=dn))
    return res


def partitions(dz, dn, maxblocks=4):
    """Multisets of valence blocks summing to (dz, dn) (both >= 0)."""
    keys = sorted(BLOCKS, key=lambda k: -(BLOCKS[k][1] + BLOCKS[k][2]))
    res = []

    def rec(z, n, start, cur):
        if z == 0 and n == 0:
            res.append(list(cur))
            return
        if len(cur) >= maxblocks:
            return
        for i in range(start, len(keys)):
            k = keys[i]
            _, bz, bn = BLOCKS[k]
            if bz <= z and bn <= n:
                rec(z - bz, n - bn, i, cur + [k])
    rec(dz, dn, 0, [])
    res.sort(key=lambda p: (len(p), p))
    return res


def hole_variants(core, dz, dn):
    """Replace one or two core alphas by what is left after removing (dz, dn) <= 0."""
    rz, rn = -dz, -dn
    rays = core["rays"]
    sig = [tuple(np.round(np.sort(np.linalg.norm(rays - r, axis=1)) * 8) / 8) for r in rays]
    cls = {}
    for i, s in enumerate(sig):
        cls.setdefault(s, []).append(i)
    reps = sorted(cls.values(), key=lambda v: (-len(v), v[0]))[:3]
    out = []
    # one alpha loses (rz, rn)
    left = ZN2BLOCK.get((2 - rz, 2 - rn))
    if left:
        for v in reps:
            out.append(([(v[0], left)], f"a{v[0]}->{left}"))
    # two alphas share the removal
    for (z1, n1) in [(i, j) for i in range(3) for j in range(3)]:
        z2, n2 = rz - z1, rn - n1
        if not (0 <= z2 <= 2 and 0 <= n2 <= 2) or (z1 + n1 == 0) or (z2 + n2 == 0) or (z1, n1) > (z2, n2):
            continue
        b1, b2 = ZN2BLOCK.get((2 - z1, 2 - n1)), ZN2BLOCK.get((2 - z2, 2 - n2))
        if not b1 or not b2:
            continue
        for v in reps[:2]:
            i = v[0]
            d = np.linalg.norm(rays - rays[i], axis=1)
            d[i] = np.inf
            j_near = int(np.argmin(d))
            d[i] = -np.inf
            j_far = int(np.argmax(d))
            for j, tag in ((j_near, "near"), (j_far, "far")):
                out.append(([(i, b1), (j, b2)], f"a{i}->{b1},a{j}->{b2}({tag})"))
    return out


# ------------------------------------------------------------------------------------------------- candidates
def candidates(z, n):
    """All candidate architectures for (Z, N), in priority order."""
    res = []
    for core in cores_for(z, n):
        dz, dn = core["dZ"], core["dN"]
        modes = ["corot", "par"] if len(core["rays"]) > 1 else ["corot"]
        if dz <= 0 and dn <= 0 and (dz, dn) != (0, 0):
            if "na" not in core and not all(b == "a" for b in core["blocks"]):
                continue
            for subs, descr in hole_variants(core, dz, dn):
                blocks = list(core["blocks"])
                for i, b in subs:
                    blocks[i] = b
                for mode in modes:
                    res.append(dict(core=core, blocks=blocks, mode=mode, valence=[], sites="",
                                    descr=f"{core['name']}/{mode} - ({-dz},{-dn}) [{descr}]",
                                    nblocks=len(subs), prio=(abs(dz) + abs(dn), len(subs))))
            continue
        for part in partitions(dz, dn):
            for sdescr, sset in site_sets(core["rays"], len(part)):
                assigns = {tuple(part)}
                if len(set(part)) > 1 and len(set(s[0] for s in sset)) > 1:
                    assigns.add(tuple(reversed(part)))
                for asg in sorted(assigns):
                    for mode in modes:
                        val = list(zip(asg, sset))
                        vd = " + ".join(f"{b}@{s[0]}" for b, s in val)
                        res.append(dict(core=core, blocks=list(core["blocks"]), mode=mode, valence=val,
                                        sites=sdescr, descr=f"{core['name']}/{mode}" + (f" + {vd}" if vd else "")
                                        + (f" {{{sdescr}}}" if sdescr and len(val) > 1 else ""),
                                        nblocks=len(part), prio=(abs(dz) + abs(dn), len(part))))
    res.sort(key=lambda c: (c["prio"][1], 0 if c["core"].get("winner", True) else 1, c["prio"][0]))
    return res


def spec_fn(c):
    blks = CTX["blks"]
    rays = c["core"]["rays"]
    nv = len(c["valence"])

    def fn(x):
        e = M.euler_zyz(x[0], x[1], x[2])
        nucs = []
        for i, (bk, u) in enumerate(zip(c["blocks"], rays)):
            r = (r_align(u) @ e) if c["mode"] == "corot" else e
            nucs += M.inst(f"c{i}", np.asarray(u, float), blks[bk], r)
        for j, (bk, site) in enumerate(c["valence"]):
            ur, b, g = x[3 + 3 * j: 6 + 3 * j]
            d = site[1]
            rad = site[2] * math.exp(float(np.clip(ur, -2.5, 1.0))) if np.linalg.norm(d) > 0 else 0.0
            nucs += M.inst(f"v{j}", d * rad, blks[bk], r_align(d) @ M.euler_zyz(0.0, b, g))
        return nucs, x[3 + 3 * nv]
    return fn, 4 + 3 * nv


def seeds(dim, nv):
    s0 = np.zeros(dim)
    s1 = np.zeros(dim)
    s1[1] = 0.5 * math.pi
    s2 = np.zeros(dim)
    s2[:3] = (0.4, 0.5 * math.pi, 0.4)
    for j in range(nv):
        s1[3 + 3 * j: 6 + 3 * j] = (0.3, 0.5 * math.pi, 0.0)
        s2[3 + 3 * j: 6 + 3 * j] = (-0.3, 0.0, 0.5)
    return [s0, s1, s2]


def optimise(c):
    fn, dim = spec_fn(c)
    rp0, tp0, rn0, tn0 = CTX["tubes"]
    maxit = max(45, 10 * dim)
    res, x = M.run_opt(fn, seeds(dim, len(c["valence"])), rp0, tp0, rn0, tn0, maxit)
    nucs, _ = fn(x)
    cms = res[9]
    tref = [dict(BA.node_record(nd[0], nd[1], cms[k], nd[5], nd[6], nd[7], M.frame_from_z_and_ref), block=nd[2])
            for k, nd in enumerate(nucs)]
    return {"V_static_MeV": float(res[0]), "L1_min_MeV": float(res[1]), "W_cut_MeV": float(res[3]),
            "R_cm_fm": float(res[6]), "min_d_over_rsum": float(res[8]), "x_opt": BA.arr(x), "maxiter": maxit,
            "dim": dim, "trefoils": tref}


def arch_key(c):
    """Distinct-architecture key: block multiset + core shape + site use (not the orientation mode)."""
    core = c["core"]
    shape = core["name"].split("[")[-1].rstrip("]") if "[" in core["name"] else "point"
    blocks = sorted(c["blocks"] + [b for b, _ in c["valence"]])
    return (" ".join(blocks), shape, c["descr"].split("/", 1)[1].split(" ", 1)[1] if " " in c["descr"] else "")


def solve(z, n, budget=600.0, k=TOPK, log=None):
    setup()
    t0 = time.time()
    cands = candidates(z, n)
    rows, timed_out = [], False
    for i, c in enumerate(cands):
        if time.time() - t0 > budget:
            timed_out = True
            break
        t1 = time.time()
        r = optimise(c)
        r.update(descr=c["descr"], core=c["core"]["name"], core_prov=c["core"]["prov"], mode=c["mode"],
                 blocks=c["blocks"], valence=[[b, s[0]] for b, s in c["valence"]], sites=c["sites"],
                 seconds=round(time.time() - t1, 2))
        rows.append(r)
        if log:
            print(f"  [{i + 1}/{len(cands)}] {r['V_static_MeV']:+10.2f}  {c['descr']}  ({r['seconds']} s)",
                  file=log, flush=True)
    rows.sort(key=lambda r: r["V_static_MeV"])
    # distinct architectures: one row per label without the mode, best V
    best = {}
    for r in rows:
        key = r["descr"].replace("/corot", "").replace("/par", "")
        if key not in best:
            best[key] = r
    ranked = sorted(best.values(), key=lambda r: r["V_static_MeV"])
    top = ranked[:k + 1]
    for i, r in enumerate(top):
        r["rank"] = i + 1
        r["gap_to_next"] = (top[i + 1]["V_static_MeV"] - r["V_static_MeV"]) if i + 1 < len(top) else None
    return {"Z": z, "N": n, "label": label(z, n), "n_candidates": len(rows), "n_enumerated": len(cands),
            "timed_out": timed_out, "seconds": round(time.time() - t0, 1), "top": top[:k],
            "all": [{"descr": r["descr"], "V": round(r["V_static_MeV"], 3)} for r in rows]}


# ------------------------------------------------------------------------------------------------- validation
# His default (star) architecture per covered nuclide, as a test on our candidate description, with his V_static
# where Module 02 computes it (assemblies.json energy). Module 01 (8Be, 16O) uses another evaluator; Module 05 has
# no V_static (Gaussian packets) -- those are architecture-only.
def _has(*subs):
    return lambda d: all(s in d for s in subs)


STAR = {
    (1, 0): ("p seed", None, lambda d: False),
    (1, 1): ("d seed", None, lambda d: False),
    (1, 2): ("3H seed", None, lambda d: False),
    (2, 1): ("3He seed", None, lambda d: False),
    (2, 2): ("4He seed", None, lambda d: False),
    (3, 3): ("Textbook a + d", "m02", lambda d: d.startswith("a/") and d.endswith("+ d@dir")),
    (3, 4): ("Textbook a + 3H", "m02", lambda d: d.startswith("a/") and d.endswith("+ t@dir")),
    (4, 3): ("Textbook a + 3He", "m02", lambda d: d.startswith("a/") and d.endswith("+ h@dir")),
    (4, 4): ("M01 8Be 2a", "m01", lambda d: d.startswith("a2[line]/") and "+" not in d or d == "a/corot + a@dir"),
    (4, 5): ("2x 4He + Waist Bridge n", "m02", lambda d: d.startswith("a2[line]/") and d.endswith("+ n@waist")),
    (5, 5): ("2x 4He + d(1+) Bridge", "m02", lambda d: d.startswith("a2[line]/") and d.endswith("+ d@waist")),
    (3, 8): ("3x 3H Ring + Polar 2n", "m02", _has("t3[tri]/", "n@face + n@face", "far")),
    (6, 6): ("Closed C3 3a Disphenoid Ring", "m02", lambda d: d in ("a3[tri]/corot", "a3[tri]/par")),
    (6, 8): ("3a Ring + Polar +-z 2n", "m02", _has("a3[tri]/", "n@face + n@face", "far")),
    (7, 7): ("Rearranged 3a + Coax d", "m02", lambda d: d.startswith("a3[tri]/") and
             (d.endswith("+ d@face") or d.endswith("+ d@centre"))),
    (8, 8): ("M01 16O 4a V_4 axis-parallel (T_d)", "m01", lambda d: d == "4a[M05* T_d Tetrahedron]/par"),
}
for _na, _nuc in BA.M05_CORES.items():
    if _na > 4:
        STAR[(2 * _na, 2 * _na)] = (f"M05 stage-2A winner ({_nuc})", "m05",
                                    (lambda na: lambda d: d.startswith(f"{na}a[M05* ") and "+" not in d
                                     and " - " not in d)(_na))
STAR[(26, 30)] = ("M05 2C: icosahedron 1a+12a + 2 B_2n in antipodal 3-fold dimples", "m05",
                  lambda d: d.startswith("13a[M05* I_h") and "nn@face" in d and "nn@face" in d.split("nn@face", 1)[1]
                  and "far" in d)


def his_v(z, n):
    data = json.loads(BA.OUT.read_text())
    for e in data["nuclides"]:
        if (e["Z"], e["N"]) == (z, n):
            v = e["variants"][0]
            return v.get("energy", {}).get("V_static_MeV"), v["label"], v["key"]
    return None, None, None


def validate_one(z, n, res):
    name, module, test = STAR[(z, n)]
    hv, hlabel, hkey = his_v(z, n)
    allrows = sorted(res["all"], key=lambda r: r["V"])
    distinct = []
    for r in allrows:
        key = r["descr"].replace("/corot", "").replace("/par", "")
        if key not in [x[0] for x in distinct]:
            distinct.append((key, r))
    hit = [(i + 1, r) for i, (_, r) in enumerate(distinct) if test(r["descr"])]
    out = {"Z": z, "N": n, "label": label(z, n), "his_default": name, "his_key": hkey, "module": module,
           "his_V_static": hv, "n_distinct": len(distinct)}
    if module is None:
        out["status"] = "trivial (single seed block, not enumerated)"
        return out
    if not hit:
        out["status"] = "MISS (his architecture not produced by the enumeration)"
        return out
    rank, r = hit[0]
    out.update(rank=rank, our_descr=r["descr"], our_V=r["V"], our_best=distinct[0][1])
    if hv is not None and module == "m02":
        out["dV"] = round(r["V"] - hv, 3)
        out["V_match"] = abs(r["V"] - hv) <= 0.01 * abs(hv) or r["V"] < hv
    out["status"] = ("rank 1" if rank == 1 else f"top {TOPK}" if rank <= TOPK else f"rank {rank}")
    return out


# --------------------------------------------------------------------------------------------------- targets
def covered():
    data = json.loads(BA.OUT.read_text())
    return sorted((e["Z"], e["N"]) for e in data["nuclides"])


def known_nuclides():
    """(Z, N) of every ground state in the measured census (only Z, N and existence are read)."""
    import csv
    p = BA.ROOT / "nuclear" / "cards" / "data" / "measured" / "nuclides.csv"
    out = set()
    with open(p) as f:
        for r in csv.DictReader(f):
            if r["kind"] == "ground":
                out.add((int(r["Z"]), int(r["N"])))
    return out


def targets():
    seeds_ = set(covered()) | {(2 * na, 2 * na) for na in (4, 5, 6, 7, 8, 9, 10, 13, 14)}
    known = known_nuclides()
    out = {}
    for (z0, n0) in seeds_:
        for dz in range(-4, 5):
            for dn in range(-4, 5):
                if abs(dz) + abs(dn) > 4:
                    continue
                z, n = z0 + dz, n0 + dn
                if z < 1 or n < 0 or z + n < 5 or z > 28 or z + n > 56 or (z, n) not in known:
                    continue
                if (z, n) in seeds_:
                    continue
                ring = abs(dz) + abs(dn)
                out[(z, n)] = min(out.get((z, n), 9), ring)
    return sorted(out.items(), key=lambda t: (t[1], t[0][0] + t[0][1], t[0]))


# ---------------------------------------------------------------------------------------------------- running
def run_one(args):
    z, n, budget, outdir, kind = args
    setup()
    path = Path(outdir) / f"{z:02d}-{n:02d}.json"
    if path.exists():
        return str(path), "cached"
    logp = Path(outdir) / f"{z:02d}-{n:02d}.log"
    with open(logp, "w") as log:
        print(f"{label(z, n)} (Z={z}, N={n}) budget {budget} s", file=log, flush=True)
        try:
            res = solve(z, n, budget, log=log)
        except Exception as e:     # noqa: BLE001
            import traceback
            traceback.print_exc(file=log)
            res = {"Z": z, "N": n, "label": label(z, n), "error": repr(e)}
    res["kind"] = kind
    if kind == "validate" and "error" not in res:
        res["validation"] = validate_one(z, n, res)
    res["host"] = os.uname().nodename
    path.write_text(json.dumps(res) + "\n")
    return str(path), res.get("seconds")


def run(outdir, jobs, shard, budget, only):
    from multiprocessing import Pool
    Path(outdir).mkdir(parents=True, exist_ok=True)
    work = []
    if only in ("validate", "all"):
        work += [(z, n, budget, outdir, "validate") for (z, n) in covered() if STAR[(z, n)][1] is not None]
    if only in ("extend", "all"):
        work += [(z, n, budget, outdir, "extend") for (z, n), _ in targets()]
    # longest first (A descending) for load balance, then shard round-robin
    work.sort(key=lambda w: -(w[0] + w[1]))
    i, m = shard
    work = work[i::m]
    print(f"{len(work)} nuclides on {jobs} workers, budget {budget} s each", flush=True)
    t0 = time.time()
    with Pool(jobs, initializer=setup, maxtasksperchild=4) as pool:
        for path, secs in pool.imap_unordered(run_one, work):
            print(f"  {time.time() - t0:7.0f} s  {path}  {secs}", flush=True)
    print(f"done in {time.time() - t0:.0f} s", flush=True)


# ---------------------------------------------------------------------------------------------------- collect
OURS_NOTES = [
    "Placement by Module 02's own functions, unchanged (inst, eval_assembly, run_opt, build_seed_blocks). The "
    "enumeration of cores, sites, partitions, orientation modes and seeds is ours (assemble.py docstring).",
    "Ranked by Module 02's static V (no Pauli antisymmetrisation, no kinetic energy). Module 02 itself says this "
    "ranking favours deuteron rings that Module 04 overturns (M02 l.15-19). Treat every rank as a static draft.",
    "Alpha-core shapes: Module 05 candidate_architectures (its Gaussian-packet tournament) and our v4 free-shape "
    "basins (E_LOCV4 at M05 03af72a). Here each alpha is M02's 4He trefoil block and the ray shape is pushed to "
    "tube contact; Module 05 says nothing about trefoil orientation.",
]


def collect(dirs):
    setup()
    res = {}
    for d in dirs:
        for p in sorted(Path(d).glob("*.json")):
            r = json.loads(p.read_text())
            res[(r["Z"], r["N"])] = r
    val = {k: r["validation"] for k, r in res.items() if r.get("validation")}
    reproduced = {k for k, v in val.items() if v.get("rank", 99) <= TOPK and v.get("V_match", True)}
    nuclides, unresolved = [], []
    for (z, n), r in sorted(res.items()):
        if "error" in r or r.get("timed_out") or not r.get("top"):
            unresolved.append({"Z": z, "N": n, "label": label(z, n),
                               "reason": r.get("error") or ("timeout" if r.get("timed_out") else "no candidates"),
                               "n_candidates": r.get("n_candidates"), "n_enumerated": r.get("n_enumerated"),
                               "seconds": r.get("seconds"),
                               "partial_best": (r["top"][0]["descr"], r["top"][0]["V_static_MeV"])
                               if r.get("top") else None})
            continue
        variants = []
        for t in r["top"]:
            v1 = t["V_static_MeV"]
            gap = t["gap_to_next"]
            large = gap is not None and gap >= max(10.0, 0.005 * abs(v1))
            tier = "rough"
            if t["rank"] == 1 and large and (z, n) in reproduced and val[(z, n)].get("rank") == 1:
                tier = "reproduces-paper"
            key = "ours-" + "".join(ch for ch in t["descr"].lower() if ch.isalnum())[:40]
            v = BA.variant(key, t["descr"], label(z, n), t["trefoils"], CTX["scales"],
                           {"module": BA.M02, "function": "run_opt / eval_assembly / inst (unchanged)",
                            "upstream": BA.UPSTREAM, "core": t["core_prov"]},
                           ["NG Theorem l.1355-1368 (anchor +- block)"], ours=OURS_NOTES,
                           extra={"energy": {"V_static_MeV": v1}, "rank": t["rank"], "V_static": v1,
                                  "gap_to_next": gap, "n_candidates": r["n_candidates"],
                                  "provenance": PROVENANCE, "tier": tier,
                                  "opt": {"x_opt": t["x_opt"], "maxiter": t["maxiter"], "dim": t["dim"],
                                          "min_d_over_rsum": t["min_d_over_rsum"], "W_cut_MeV": t["W_cut_MeV"]}},
                           default=(t["rank"] == 1))
            variants.append(v)
        e = {"id": label(z, n), "Z": z, "N": n, "A": z + n, "label": label(z, n), "variants": variants,
             "n_candidates": r["n_candidates"], "n_enumerated": r["n_enumerated"], "seconds": r["seconds"],
             "host": r.get("host"), "kind": r.get("kind")}
        if (z, n) in val:
            e["validation"] = val[(z, n)]
        nuclides.append(e)
    data = {
        "about": "Nuclei as assemblies of (2,3) trefoil nucleons: our enumeration of cores and valence blocks, each "
                 "candidate placed and scored by Module 02's own functions. UNRATIFIED. Built by assemble.py.",
        "provenance": PROVENANCE, "paper": BA.TEX, "upstream": BA.UPSTREAM,
        "curve": json.loads(BA.OUT.read_text())["curve"], "specified": BA.SPECIFIED, "ours": BA.OURS_ALL + OURS_NOTES,
        "questions": BA.QUESTIONS, "tiers": {
            "rough": "default; draw blurred with a warning",
            "reproduces-paper": "rank 1 here, gap to rank 2 >= max(10 MeV, 0.5% |V|), and the enumeration "
                                "reproduced the paper's default for this nuclide at rank 1"},
        "validation_summary": summarise(val),
        "nuclides": nuclides, "unresolved": unresolved,
    }
    OUT.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print(f"wrote {OUT}: {len(nuclides)} nuclides, {len(unresolved)} unresolved, "
          f"{OUT.stat().st_size / 1e6:.1f} MB")
    return data


def summarise(val):
    rows = sorted(val.values(), key=lambda v: (v["Z"] + v["N"], v["Z"]))
    s = {"tested": len(rows), "rank1": sum(v.get("rank") == 1 for v in rows),
         "topk": sum(v.get("rank", 99) <= TOPK for v in rows),
         "miss": sum("MISS" in v["status"] for v in rows),
         "V_match_m02": f"{sum(bool(v.get('V_match')) for v in rows)}/{sum('dV' in v for v in rows)}",
         "rows": [{k: v.get(k) for k in ("label", "his_default", "module", "status", "rank", "n_distinct",
                                         "his_V_static", "our_V", "dV", "V_match", "our_descr")}
                  | {"our_rank1": (v.get("our_best") or {}).get("descr")} for v in rows]}
    return s


def main(argv):
    if not argv:
        print(__doc__)
        return
    cmd = argv[0]
    opt = {}
    args = []
    it = iter(argv[1:])
    for a in it:
        if a.startswith("--"):
            opt[a[2:]] = next(it)
        else:
            args.append(a)
    budget = float(opt.get("budget", 600))
    if cmd == "one":
        z, n = int(args[0]), int(args[1])
        setup()
        cands = candidates(z, n)
        print(f"{label(z, n)}: {len(cands)} candidates")
        res = solve(z, n, budget, log=sys.stdout)
        for t in res["top"]:
            print(f"  #{t['rank']} {t['V_static_MeV']:+10.2f}  gap {t['gap_to_next']}  {t['descr']}")
        if (z, n) in STAR:
            print(json.dumps(validate_one(z, n, res), indent=1, default=str))
    elif cmd == "count":
        setup()
        for z, n in [tuple(map(int, a.split(","))) for a in args]:
            print(label(z, n), len(candidates(z, n)))
    elif cmd == "targets":
        t = targets()
        by = {}
        for (z, n), ring in t:
            by.setdefault(ring, []).append(label(z, n))
        for ring, lst in sorted(by.items()):
            print(f"ring {ring}: {len(lst)}: {' '.join(lst)}")
        print(f"total {len(t)}")
    elif cmd == "run":
        sh = tuple(map(int, opt.get("shard", "0/1").split("/")))
        run(args[0], int(opt.get("jobs", 4)), sh, budget, opt.get("only", "all"))
    elif cmd == "collect":
        collect(args)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
