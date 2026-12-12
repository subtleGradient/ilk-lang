"""Run with ilk-python -O. Test both actual generator lineage and manufactured failures."""
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

import numpy as np

import meet_admission as admission
from material_faces import Material


def fan(lower, upper):
    # Three rim edges, originally one center, lower owner emitted first.
    vertices = [[0, 0, 0], [-1, -1, 0], [1, -1, 0], [0, 1, 0], [0, 0, -1], [0, 0, 1]]
    edges = [(1, 2), (2, 3), (3, 1)]
    mesh = Material(vertices, [[0, j, i, 4] for i, j in edges]+[[0, i, j, 5] for i, j in edges])
    mesh.release([(0, i, j) for i, j in edges])
    mesh.x[:3, 0] = lower
    mesh.x[3:, 0] = upper
    mesh.volumes()
    return mesh


class Geometry(unittest.TestCase):
    def test_mixed_sign_despite_positive_net(self):
        mesh = fan([0, 0, -.1], [.15, 0, -.09])
        self.assertGreater(mesh.mass.sum()-mesh.volumes().sum(), 0)
        # In the lower fan the right edge has z = -.1*(1-2*x-y).
        # The upper tip clears the bottom and left planes but not the right.
        self.assertAlmostEqual(mesh.x[3, 0, 2] - (-.1*(1-2*.15)), -.02)
        with self.assertRaisesRegex(ValueError, "unresolved contact"):
            admission.signed_opening(mesh)

    def test_other_centroid_is_not_an_orientation_reference(self):
        mesh = fan([0, 0, .8], [0, 0, -.8])
        # Owner 1's centroid and tip both lie behind owner 0's face.
        with self.assertRaisesRegex(ValueError, "unresolved contact"):
            admission.signed_opening(mesh)

    def test_contact_and_open_control(self):
        with self.assertRaisesRegex(ValueError, "unresolved contact"):
            admission.signed_opening(fan([0, 0, 0], [0, 0, 0]))
        mesh = fan([0, 0, -.1], [0, 0, .1])
        widths, gap = admission.signed_opening(mesh)
        self.assertGreater(min(widths), 0)
        self.assertAlmostEqual(mesh.mass.sum()-mesh.volumes().sum(), gap)


class Admission(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name)
        cls.params = dict(seed=12102, rms=.2, dt=.00025, allow=True, follow=True)
        cls.original = cls.root/"follow"
        admission.capture(cls.original, **cls.params)
        cls.raw = (cls.original/admission.HISTORY).read_bytes()
        cls.receipt = (cls.original/"run.json").read_bytes()

    def setUp(self):
        self.case = self.root/self._testMethodName
        self.case.mkdir()
        self.history = self.case/admission.HISTORY
        self.history.write_bytes(self.raw)
        self.sidecar = self.case/"run.json"
        self.sidecar.write_bytes(self.receipt)

    def rebind(self, **changes):
        body = json.loads(self.receipt)
        self.sidecar.write_bytes(admission.manifest(
            body["recipe"], dict(body["result"], **changes), self.history.read_bytes()))

    def refuse(self, reason):
        with self.assertRaisesRegex(ValueError, reason):
            admission.validate(self.case, **self.params)

    def test_follow(self):
        verdict = admission.validate(self.original, **self.params)
        self.assertFalse(verdict["causal_admission"])
        self.assertGreater(verdict["measured_c2"], 1)
        self.assertEqual((verdict["diagnostic"], verdict["center"], verdict["samples"]),
                         ("separated", 774, 17))
        self.assertEqual([s["step"] for s in verdict["observations"]], list(range(250, 281)))
        final = verdict["observations"][-1]
        self.assertAlmostEqual(final["gap"], 1.775454459429504e-5, delta=1e-12)
        self.assertGreater(final["radius"], 0)

    def test_tied_follow_and_missing_short_terminal(self):
        params = dict(self.params, allow=False, dt=.0005)
        path = self.case/"tied"
        admission.capture(path, **params)
        verdict = admission.validate(path, **params)
        self.assertEqual((verdict["diagnostic"], verdict["observations"]), ("tied", []))
        params["follow"] = False
        short = self.case/"short"
        admission.capture(short, **params)
        with self.assertRaisesRegex(ValueError, "no saved final"):
            admission.validate(short, **params)
        body = json.loads((short/"run.json").read_bytes())
        for changes, reason in ((dict(peak=1.), "speed"), (dict(error_after=.001), "final energy")):
            with self.assertRaisesRegex(ValueError, reason):
                admission.schedule(body["recipe"]["args"], dict(body["result"], **changes))

    def test_one_drift(self):
        params = dict(self.params, dt=.0005, follow=False)
        short = self.case/"short"
        admission.capture(short, **params)
        verdict = admission.validate(short, **params)
        self.assertEqual([s["step"] for s in verdict["observations"]], [126])

    def test_stale_or_unbound(self):
        with self.assertRaises(FileExistsError):
            admission.capture(self.case, **self.params)
        with self.assertRaisesRegex(ValueError, "stale"):
            admission.validate(self.case, **dict(self.params, seed=12103))
        self.history.write_bytes(self.raw+b"x")
        self.refuse("stale")
        self.history.write_bytes(self.raw)
        self.sidecar.write_bytes(self.receipt.replace(b'"separated"', b'"contact_unresolved"'))
        self.refuse("stale")
        self.sidecar.write_bytes(self.receipt.replace(b'"stop":', b'"stop":"speed","stop":'))
        self.refuse("ambiguous")
        self.sidecar.unlink()
        with self.assertRaises(FileNotFoundError):
            admission.validate(self.case, **self.params)

    def test_refuse_work_and_failed_stops_even_if_bound(self):
        with self.assertRaisesRegex(ValueError, "work timing"):
            admission.validate(self.case, **self.params, work=True)
        for stop in ("contact_unresolved", "speed", "energy", "end", None):
            self.rebind(stop=stop)
            self.refuse("unsupported stop")
        for changes, reason in ((dict(unresolved=True), "ambiguous"),
                                (dict(work=True), "recipe"), (dict(error=.001), "energy"),
                                (dict(peak=1.), "speed"), (dict(released=2), "release"),
                                (dict(time=.069), "stop time"), (dict(trace=[]), "trace")):
            self.rebind(**changes)
            self.refuse(reason)

    def test_rehashed_parent_and_unsampled_contact(self):
        self.rebind(centers=[775])
        self.refuse("wrong parent")
        trace = json.loads(self.receipt)["result"]["trace"]
        trace[0][2] = -trace[0][2]
        self.rebind(trace=trace)
        self.refuse("trace mismatch at step 250")

    def test_ambiguous_archive_members(self):
        for key in ("x.npy", "01/time.npy", "1/q.npy", "1/mass.npy", "17/x.npy"):
            self.history.write_bytes(self.raw)
            with ZipFile(self.history, "a") as out:
                out.writestr(key, b"")
            self.rebind()
            self.refuse("layout")
        self.history.write_bytes(self.raw)
        with ZipFile(self.history, "a") as out, self.assertWarns(UserWarning):
            out.writestr("1/time.npy", out.read("1/time.npy"))
        self.rebind()
        self.refuse("layout")

    def test_rehashed_invalid_lineage(self):
        with np.load(BytesIO(self.raw), allow_pickle=False) as data:
            fields = dict(data)
        for name, index, value in (("mass", 0, -1.), ("0/q", 0, 0.),
                                   ("1/v", (0, 0, 0), 1.), ("1/memory", (0, 0, 0), .01),
                                   ("2/x", (0, 0, 0), 8.), ("2/time", (), 0.),
                                   ("16/seams", (0, 0), -1)):
            with self.subTest(name=name):
                altered = fields[name].copy()
                altered[index] = value
                np.savez(self.history, **dict(fields, **{name: altered}))
                self.rebind()
                self.refuse("lineage")


if __name__ == "__main__":
    unittest.main(verbosity=2)
