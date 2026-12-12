"""Run via zoo3_check. Each JSON line is a planted instrument receipt."""
import json
from pathlib import Path

import numpy as np

import srvoid3_score as detector
from zoo3 import BOX, CASES, Fixture
from zoo3_map import build_input_map
import topo


def check_lines(case, curves, mask):
    # Test the actual polygons, not a knot label supplied to the instrument.
    det = [topo.determinant(line) for line in curves]
    expected = {"trefoil+": 3, "trefoil-": 3, "figure-eight": 5}.get(case, 1)
    assert det == [expected]*len(curves), (case, det)
    for line in curves:
        idx = np.floor(line*len(mask)/BOX).astype(int) % len(mask)
        assert mask[tuple(idx.T)].all()
    result = dict(det=det)
    if len(curves) == 2:
        link = topo.linking(*curves)
        assert abs(abs(link) - (case == "hopf")) < 1e-8, link
        result["link"] = round(link, 6)
    if case in ("trefoil+", "trefoil-", "twisted-unknot"):
        wr = topo.writhe(curves[0])
        if case == "twisted-unknot":
            assert abs(wr) > .5, wr
        else:
            assert (wr if case == "trefoil+" else -wr) > 3, wr
        result["writhe"] = round(wr, 6)
    return result


def euler(mask):
    """V - E + F - C for the union of closed voxels, including seam identifications."""
    def project(a, axis):
        return a | np.roll(a, 1, axis)

    faces = [project(mask, i) for i in range(3)]
    edges = [project(faces[i], (i+1) % 3) for i in range(3)]
    vertices = project(edges[0], 2)
    return vertices.sum() - sum(e.sum() for e in edges) + sum(f.sum() for f in faces) - mask.sum()


def check_volume(case, mask, count):
    # The native flood assumes exactly 96^3 contiguous bools.
    assert mask.shape == (detector.M,)*3 and mask.dtype == np.bool_ and mask.flags.c_contiguous
    size = int(mask.sum())
    # Solid tori, the empty complex and the full 3-torus all have chi = 0.
    assert euler(mask) == 0, case
    winds = case in ("full", "hollow", "wrap-x", "wrap-y", "wrap-z")
    for corners in (0, 1):
        labels, span = detector.flood(mask.ravel(), corners)
        assert np.array_equal(labels != 0, mask.ravel())
        assert span == [size if winds else 0, 0], (case, corners, span)
        assert (labels < 0).sum() == span[0]
        assert len(np.unique(labels[labels != 0])) == count, (case, corners)
    if case in ("empty", "full"):
        assert size == (mask.size if case == "full" else 0)
    if case.startswith("wrap-"):
        axis = "xyz".index(case[-1])
        assert np.all(mask, axis=axis).sum() == 12
    if case == "seam-ring":
        original = Fixture("ring").mask()
        assert np.array_equal(mask, np.roll(original, len(mask)//2, (0, 1, 2)))
    return size


def check_vortex(fixture, mask):
    x = (np.arange(fixture.n)+.5)*BOX/fixture.n - BOX/2
    assert np.array_equal(mask.all(axis=2), np.hypot.outer(x, x) < .75)
    try:
        fixture.velocity([[6, 6]])
    except ValueError:
        pass
    else:
        raise AssertionError("velocity inside hollow core")
    t = np.arange(128)*2*np.pi/128
    unit = np.column_stack((np.cos(t), np.sin(t)))
    for r in (1., 2.):
        v = fixture.velocity(BOX/2 + r*unit)
        tangent = r*unit[:, ::-1]*[-1, 1]
        assert np.all(v[:, 2] == 0)
        gamma = 2*np.pi*np.mean(np.sum(v[:, :2]*tangent, axis=1))
        assert abs(gamma-2*np.pi) < 1e-12
    return float(gamma)


def refused(recipes, rows, reason):
    try:
        build_input_map(recipes, rows)
    except ValueError as e:
        assert str(e).startswith(reason), e
    else:
        raise AssertionError("map admitted invalid provenance")


def check(fixture):
    case = fixture.case
    path = Path(case, "run.json")
    path.parent.mkdir()
    path.write_text(json.dumps(fixture.recipe))
    recipe = json.loads(path.read_text())
    assert recipe["kind"] == "planted" and recipe["synthetic"] is True
    tracks, prev, sizes = [], [], []
    row = dict(recipe)
    for frame in fixture.frames:
        mask = fixture.mask(frame)
        absent = case == "empty" or (case == "replacement" and frame == 2)
        components = 0 if absent else 2 if case in ("unlinked", "hopf") else 1
        sizes.append(check_volume(case, mask, components))
        if case == "hollow":
            row["circulation"] = check_vortex(fixture, mask)
        if case == "replacement":
            events = [(set(np.flatnonzero(mask)), [])] if mask.any() else []
            prev = detector.link(tracks, prev, events, frame)
        curves = fixture.curves(frame)
        if case in ("ring", "seam-ring", "unlinked", "hopf", "trefoil+", "trefoil-",
                    "figure-eight", "twisted-unknot", "replacement"):
            assert len(curves) == components
            if frame == 0:
                row.update(check_lines(case, curves, mask))
    if case == "replacement":
        assert sizes == [sizes[0], sizes[0], 0, sizes[0], sizes[0]]
        assert np.array_equal(fixture.mask(0), fixture.mask(3))
        row["tracks"] = [[entry[0] for entry in track] for track in tracks]
        assert row["tracks"] == [[0, 1], [3], [4]]
    row["void_cells"] = sizes
    refused({recipe["run_id"]: recipe}, [row], "row refused")
    print(json.dumps(dict(row, map="refused"), allow_nan=False), flush=True)


def check_gate():
    # Schema-only control in memory. A mixed batch must fail even after a valid prefix.
    ok = dict(run_id="control", kind="evidence", synthetic=False)
    fixture = Fixture("ring").recipe
    recipes = {"control": ok, fixture["run_id"]: fixture}
    assert build_input_map(recipes, [ok]) == {"control": [ok]}
    for bad in (dict(ok, kind="planted"), dict(ok, synthetic=True), {"run_id": "control"}):
        refused(recipes, [ok, bad], "row refused")
    refused(recipes, [dict(ok, run_id=fixture["run_id"])], "recipe refused")


if __name__ == "__main__":
    if not __debug__ or not topo.STRICT:
        raise SystemExit("requires assertions and strict arithmetic")
    check_gate()
    for name in CASES:
        check(Fixture(name))
