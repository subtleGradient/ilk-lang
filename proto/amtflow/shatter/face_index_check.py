"""Frozen synthetic fixtures for FaceIndex; no simulator inputs or dynamics."""
import math

import numpy as np

if __package__:
    from .face_index import FaceIndex
else:
    from face_index import FaceIndex


TETRA = np.array([[0., 0., 0.], [1., 0., 0.], [0., 1., 0.], [0., 0., 1.]])
TRIS = np.array([[0, 2, 1], [0, 1, 3], [0, 3, 2], [1, 2, 3]])
CUBE = np.array([[0, 0, 0], [2, 0, 0], [2, 2, 0], [0, 2, 0],
                 [0, 0, 2], [2, 0, 2], [2, 2, 2], [0, 2, 2]])
FACES = np.array([[0, 2, 1], [0, 3, 2], [4, 5, 6], [4, 6, 7],
                  [0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5],
                  [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]])


def fixture(name, positions, faces, areas, normals, volume, size):
    speeds = np.arange(len(faces)) - .75
    for sign in (1, -1):
        indices = faces if sign == 1 else faces[:, ::-1]
        points = positions + [2**30, -17, 33]
        shell = FaceIndex(points, indices, speeds)
        points[:] = 0
        np.testing.assert_array_equal(shell.normal_speeds, speeds)
        np.testing.assert_equal(shell.nbytes, size)
        g = shell.geometry()
        np.testing.assert_allclose(g.areas, areas, rtol=1e-15, atol=0)
        np.testing.assert_allclose(g.normals, sign*normals, rtol=1e-15, atol=0)
        np.testing.assert_equal(g.signed_volume, sign*volume)
        stationary = FaceIndex(shell.positions, indices, np.zeros(len(faces)))
        for actual, expected in zip(stationary.geometry(), g):
            np.testing.assert_array_equal(actual, expected)
        print(name, "bytes", shell.nbytes, "area", math.fsum(g.areas),
              "signed volume", g.signed_volume)


def invalid():
    flipped = TRIS.copy()
    flipped[0] = flipped[0, ::-1]
    pinched = np.vstack((TETRA, -TETRA[1:]))
    cases = [
        (CUBE, FACES[:-1], "open edge"),
        (CUBE, FACES[1:], "open edge"),
        (TETRA, flipped, "directed edge"),
        (TETRA, np.vstack((TRIS, TRIS[0, ::-1])), "duplicate triangle"),
        (TETRA, np.vstack((TRIS, [0, 1, 1])), "repeated index"),
        (TETRA, TRIS - 1, "out of range"),
        (TETRA, TRIS + 2**32, "out of range"),
        (TETRA, TRIS.astype(float), "integer indices"),
        (pinched, np.vstack((TRIS, np.where(TRIS, TRIS+3, 0))), "nonmanifold"),
        (np.vstack((TETRA, TETRA+3)), np.vstack((TRIS, TRIS+4)), "connected"),
        (np.vstack((TETRA, [3, 3, 3])), TRIS, "unused vertex"),
        (TETRA[[0, 1, 2, 2]], TRIS, "coincident"),
        (np.vstack((TETRA[:3], [2, 0, 0])), TRIS, "zero triangle area"),
        (np.vstack((TETRA[:3], [1, 1, 0])), TRIS, "zero signed volume"),
        (np.vstack((TETRA[:3], [0, np.nan, 1])), TRIS, "nonfinite"),
    ]
    for points, faces, reason in cases:
        with np.testing.assert_raises_regex(ValueError, reason):
            FaceIndex(points, faces, np.zeros(len(faces)))
    with np.testing.assert_raises_regex(ValueError, "nonfinite"):
        FaceIndex(TETRA, TRIS, [0, 1, np.inf, 3])
    with np.testing.assert_raises_regex(ValueError, "one normal speed"):
        FaceIndex(TETRA, TRIS, [0, 1, 2])
    print("invalid inputs rejected", len(cases) + 2)


if __name__ == "__main__":
    x, y, z = np.eye(3)
    fixture("cube", CUBE, FACES, np.full(12, 2.),
            np.repeat([-z, z, -y, x, y, -x], 2, axis=0), 8., 432)
    fixture("tetra", TETRA, TRIS, [.5, .5, .5, math.sqrt(3)/2],
            np.array([-z, -y, -x, (x+y+z)/math.sqrt(3)]), 1/6, 176)
    invalid()
