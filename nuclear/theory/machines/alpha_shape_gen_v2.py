"""V2 geometric seeds. Only the completed n-centre cloud is evaluated by M05."""

import itertools

import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation


def family(seed):
    return ("vertex", "compact", "vertex", "mixed")[seed % 4]


def _unit(x):
    return x / np.linalg.norm(x)


def _vertex_caps(points, hull, rng):
    centre = points.mean(axis=0)
    for i in sorted(hull.vertices):
        axis = _unit(points[i] - centre)
        first = _unit(np.cross(axis, np.eye(3)[np.argmin(abs(axis))]))
        second = np.cross(axis, first)
        angles = rng.uniform(0, 2*np.pi/3) + np.arange(3)*2*np.pi/3
        ring = np.cos(angles)[:, None]*first + np.sin(angles)[:, None]*second
        yield points[i] + np.sqrt(2/3)*axis + ring/np.sqrt(3)


def _edge_caps(points, hull):
    centre = points.mean(axis=0)
    edges = {tuple(sorted(edge)) for face in hull.simplices for edge in itertools.combinations(face, 2)}
    for i, j in sorted(edges):
        chord = points[j] - points[i]
        if abs(np.linalg.norm(chord)-1) > 1e-6:
            continue
        axis = _unit(chord)
        midpoint = (points[i] + points[j])/2
        normal = midpoint - centre
        outward = _unit(normal - axis*np.dot(axis, normal))
        tangent = np.cross(axis, outward)
        yield midpoint + outward/np.sqrt(2) + np.outer([0.5, -0.5], tangent)


def _face_caps(points, hull):
    centre = points.mean(axis=0)
    for face in sorted(tuple(sorted(face)) for face in hull.simplices):
        triangle = points[list(face)]
        if any(abs(np.linalg.norm(a-b)-1) > 1e-6 for a, b in itertools.combinations(triangle, 2)):
            continue
        base = triangle.mean(axis=0)
        normal = _unit(np.cross(triangle[1]-triangle[0], triangle[2]-triangle[0]))
        if np.dot(normal, base-centre) < 0:
            normal = -normal
        yield (base + np.sqrt(2/3)*normal)[None, :]


def start_points(count, seed, width=1.43):
    from alpha_shape_gen import start_points as compact_start

    if family(seed) == "compact":
        return compact_start(count, 10000 + seed)
    rng = np.random.default_rng([205, count, seed])
    points = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(8)
    while len(points) < count:
        hull = ConvexHull(points)
        remaining = count-len(points)
        candidates = [cap[:remaining] for cap in _vertex_caps(points, hull, rng)]
        if family(seed) == "mixed":
            candidates.extend(cap for cap in _edge_caps(points, hull) if len(cap) <= remaining)
            candidates.extend(_face_caps(points, hull))
        clearance = np.array([cdist(cap, points).min() for cap in candidates])
        eligible = np.flatnonzero(clearance >= 0.75)
        idx = rng.choice(eligible) if len(eligible) else np.argmax(clearance)
        points = np.vstack((points, candidates[idx]))
    points *= 2 * width * rng.uniform(0.9, 1.1)
    points += rng.normal(0, 0.08 * width, points.shape)
    return Rotation.random(random_state=rng).apply(points - points.mean(axis=0))
