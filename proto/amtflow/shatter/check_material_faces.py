"""Kinematic unit checks, NOT an experiment or a fracture criterion."""
from itertools import product
import numpy as np
from material_faces import Material


def intact():
    # Fully filled octahedron: one interior vertex and six exterior vertices.
    vertices = np.vstack((np.zeros(3), np.eye(3), -np.eye(3)))
    cells = []
    for signs in product((0,3),repeat=3):
        tet = [0, *(i+side for i,side in enumerate(signs,1))]
        if sum(signs)%2:
            tet[1],tet[2] = tet[2],tet[1]
        cells.append(tet)
    return Material(vertices,cells)


def check():
    m = intact()
    assert len(np.unique(m.groups())) == 7
    assert not m.seams and not m.memory.any() and not m.v.any()
    assert np.isclose(m.volumes().sum(),4/3)
    before = m.book()
    # One isolated facet: every corner is still joined around the crack front.
    internal = [face for face,owners in m.faces.items() if len(owners)==2]
    refined, pieces = m.refine_rest_face(internal[0])
    np.testing.assert_allclose(refined.book(),before)
    assert len(np.unique(refined.groups()))==8
    refined.release(pieces)
    groups = refined.groups()
    assert len(np.unique(groups))==9
    centers = refined.cells==pieces[0][-1]
    assert len(np.unique(groups[centers]))==2
    # Pull each center towards its own opposite apex. The two pyramids
    # vacated have half of each parent tetrahedron's volume.
    for i,tet in enumerate(refined.cells):
        if centers[i].any():
            apex = next(j for j,k in enumerate(tet) if k not in internal[0] and k!=pieces[0][-1])
            refined.x[i,centers[i]] = (refined.x[i,centers[i]]+refined.x[i,apex])/2
    assert np.isclose(4/3-refined.volumes().sum(),1/6)
    np.testing.assert_allclose(refined.book(),before)
    m.release(internal[:1])
    assert len(np.unique(m.groups()))==7
    m.release(internal)
    assert len(np.unique(m.groups()[:,0]))==8
    assert all(not jump.any() for _,jump in m.jumps())
    np.testing.assert_array_equal(before,m.book())
    original = m.x.copy()
    # Manufactured displacement only: every element stays in its own octant,
    # so volumes cannot overlap. Exterior triangles never move.
    m.x[:,0] = m.x[:,1:].sum(axis=1)/6
    assert all(np.linalg.norm(jump[0])>0 for _,jump in m.jumps())
    gap = 4/3-m.volumes().sum()
    assert np.isclose(gap,2/3)
    np.testing.assert_array_equal(m.book(),before)
    m.x[:] = original
    assert len(m.seams)==12 and all(not jump.any() for _,jump in m.jumps())
    assert np.isclose(m.volumes().sum(),4/3)
    # Nonzero momentum and stored memory are untouched by a topology change.
    m = intact()
    m.v[:] = np.arange(3)
    m.memory[:] = np.diag([1,-1,0])
    before, memory = m.book(), m.memory.copy()
    m.release(internal)
    np.testing.assert_array_equal(m.book(),before)
    np.testing.assert_array_equal(m.memory,memory)
    print("PASS: intact, tied crack front, refined single facet, release, empty volume",gap,
          "recontact without rebonding, conserved state")


if __name__=="__main__":
    check()
