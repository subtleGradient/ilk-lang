"""Topology prototype only: tetrahedra conserve their own mass and state.

Each element owns four corner samples. Intact faces constrain matching corners
to one degree of freedom. Opening permission removes constraints, never matter.
"""
from collections import defaultdict
from itertools import combinations

import numpy as np


class Material:
    def __init__(self, vertices, cells, density=1.):
        self.cells = np.asarray(cells, dtype=int)
        self.x = np.array(vertices, dtype=float)[self.cells]
        self.v = np.zeros_like(self.x)
        self.memory = np.zeros((len(cells), 3, 3))
        self.mass = density*self.volumes()
        if not np.isfinite(self.mass).all() or not (self.mass > 0).all():
            raise ValueError("need positive finite element masses")
        self.faces = defaultdict(list)
        for c, tet in enumerate(self.cells):
            for ids in combinations(sorted(tet), 3):
                self.faces[ids].append(c)
                if len(self.faces[ids]) > 2:
                    raise ValueError("non-manifold input face")
        self.seams = set()

    def volumes(self):
        vol = np.linalg.det(self.x[:, 1:] - self.x[:, :1])/6
        if not np.isfinite(vol).all() or not (vol > 0).all():
            raise ArithmeticError("invalid signed volume", vol)
        return vol

    def release(self, faces):
        """Caller supplies the fracture decision; no traction or energy law here."""
        keys = {tuple(sorted(f)) for f in faces}
        if any(len(self.faces.get(f, ())) != 2 for f in keys):
            raise ValueError("only internal faces may separate")
        self.seams.update(keys)

    def refine_rest_face(self, face):
        """Add a tied face center to a uniform, undeformed rest mesh only."""
        if self.seams or self.v.any() or self.memory.any():
            raise ValueError("no transfer rule for loaded material")
        face = tuple(sorted(face))
        owners = self.faces.get(face, ())
        if len(owners) != 2:
            raise ValueError("expected interior triangle")
        vertices = np.empty((self.cells.max()+2,3))
        vertices[self.cells] = self.x
        if not np.array_equal(vertices[self.cells], self.x):
            raise ValueError("inconsistent intact corners")
        center = len(vertices)-1
        vertices[center] = vertices[list(face)].mean(axis=0)
        cells = []
        for i,tet in enumerate(self.cells):
            if i not in owners:
                cells.append(tet)
                continue
            # Replacing each original face vertex in turn preserves orientation.
            for vertex in face:
                cells.append(np.where(tet==vertex, center, tet))
        density = self.mass/self.volumes()
        if not np.allclose(density,density[0]):
            raise ValueError("expected uniform material")
        mesh = Material(vertices,cells,density[0])
        return mesh, [(*pair,center) for pair in combinations(face,2)]

    def corners(self, cell, face):
        return [4*cell+self.cells[cell].tolist().index(i) for i in face]

    def groups(self):
        """Connectivity of each vertex star, not of the whole material."""
        parent = list(range(self.cells.size))

        def root(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for face, owners in self.faces.items():
            if len(owners)==2 and face not in self.seams:
                left, right = (self.corners(c, face) for c in owners)
                for a,b in zip(left,right):
                    parent[root(b)] = root(a)
        return np.array([root(i) for i in range(len(parent))]).reshape(self.cells.shape)

    def jumps(self):
        """Paired material point offsets, not a claim about empty volume."""
        x = self.x.reshape(-1,3)
        for face in sorted(self.seams):
            a,b = (x[self.corners(c, face)] for c in self.faces[face])
            yield face, b-a

    def book(self):
        weights = self.mass[:,None,None]/4
        return np.r_[self.mass.sum(), (weights*self.v).sum(axis=(0,1)),
                     (weights*self.v**2).sum()/2]
