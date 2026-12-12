"""Adversarial admission checks. No issuance, evidence, detector or evolution."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import ensemble3
from record3 import canonical, digest
from zoo3 import CASES, Fixture
from zoo3_map import _identity, _index, _verify_binding, build_input_map


def _seal(spec):
    return dict(spec, sha256=digest(canonical(spec)))


class Custody(unittest.TestCase):
    def setUp(self):
        # Positive *binding* control only. Use real, retired E3 dev bytes as
        # test content. Never issue a seed or install a production trust pin.
        self.content = Path(__file__).with_name("ensemble3_tosh.jsonl").read_bytes().splitlines()[0]
        launch = json.loads(self.content)
        self.key = "e3:" + digest(self.content)
        self.freeze = digest(b"non-authorizing development test")
        meta = dict(run_id=self.key, generator=ensemble3.VERSION, kind="development", synthetic=True)
        self.recipe = _seal(dict(meta, freeze=self.freeze, drive=launch["recipe"]))
        binding = dict(meta, recipe_sha256=self.recipe["sha256"], content_sha256=digest(self.content))
        self.rows = [dict(binding, sample=i) for i in (0, 1)]
        self.entry = dict(binding, launch=deepcopy(launch), rows_sha256=digest(canonical(self.rows)))
        self.ledger = dict(schema="e3-custody/1", freeze=self.freeze, runs=[self.entry])

    def test_development_binding_is_not_authority(self):
        raw = canonical(self.ledger)
        freeze, index = _index(raw, {digest(raw)})
        drive = _verify_binding(freeze, index[self.key], self.recipe, self.rows, self.content)
        self.assertEqual((drive.purpose, drive.seed), ("development", 0))
        with self.assertRaisesRegex(ValueError, "row refused"):
            build_input_map({self.key: self.recipe}, self.rows, ledger=raw,
                            contents={self.key: self.content})
        with self.assertRaisesRegex(ValueError, "no trusted"):
            _index(raw+b" ", {digest(raw)})
        self.ledger["runs"].append(self.entry)
        duplicate = canonical(self.ledger)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            _index(duplicate, {digest(duplicate)})

    def test_joint_relabel(self):
        for case in CASES:
            for generator in (None, "sim", "ZOO3", "zoo3", ensemble3.VERSION):
                forged = dict(Fixture(case).recipe, kind="evidence", synthetic=False)
                if generator is None:
                    del forged["generator"]
                else:
                    forged["generator"] = generator
                with self.subTest(case=case, generator=generator), self.assertRaisesRegex(
                        ValueError, "run namespace" if generator == ensemble3.VERSION else "unknown generator"):
                    build_input_map({forged["run_id"]: forged}, [dict(forged)])

    def test_renamed_and_self_hashed(self):
        # Even replacing every label, run ID, payload AND digest cannot mint custody.
        attack = dict(Fixture("ring").recipe, kind="evidence", synthetic=False,
                      run_id=self.key, generator=ensemble3.VERSION)
        spec = _seal(dict(attack, freeze=self.freeze, drive=self.recipe["drive"]))
        content = canonical(Fixture("ring").recipe)
        row = dict(attack, recipe_sha256=spec["sha256"], content_sha256=digest(content))
        self.ledger["runs"] = [dict(row, launch=self.entry["launch"], rows_sha256=digest(canonical([row])))]
        for ledger in (None, {}, self.ledger, canonical(self.ledger)):
            with self.assertRaisesRegex(ValueError, "no trusted"):
                build_input_map({self.key: spec}, [row], ledger=ledger, contents={self.key: content})
        # Fault injection: even mistakenly pinning this attack cannot upgrade block zero.
        raw = canonical(self.ledger)
        with patch("zoo3_map._TRUSTED_LEDGERS", frozenset({digest(raw)})):
            with self.assertRaisesRegex(ValueError, "no fresh"):
                build_input_map({self.key: spec}, [row], ledger=raw, contents={self.key: content})
            with self.assertRaisesRegex(ValueError, "content hash"):
                build_input_map({self.key: spec}, [row], ledger=raw, contents={})
        with self.assertRaisesRegex(ValueError, "recipe hash"):
            _verify_binding(self.freeze, self.entry, spec, [row], content)
        with self.assertRaisesRegex(ValueError, "recipe refused"):
            build_input_map({self.key: self.recipe}, [row])
        with self.assertRaisesRegex(ValueError, "row refused"):
            build_input_map({self.key: spec}, [row, self.rows[0]])
        for prefix in ("planted:", "ZOO3:", "zoo3:", " e3:", "E3:"):
            with self.assertRaisesRegex(ValueError, "namespace"):
                _identity(dict(row, run_id=prefix+digest(content)), "row")

    def test_swaps_and_replays(self):
        for payload in (None, b"", self.content+b"x", digest(self.content)):
            with self.assertRaisesRegex(ValueError, "content hash"):
                _verify_binding(self.freeze, self.entry, self.recipe, self.rows, payload)
        for rows in (self.rows[:1], self.rows[::-1], self.rows*2, [dict(self.rows[0], sample=3)]):
            with self.assertRaisesRegex(ValueError, "row batch"):
                _verify_binding(self.freeze, self.entry, self.recipe, rows, self.content)
        for field in ("recipe_sha256", "content_sha256", "run_id", "generator"):
            rows = [dict(self.rows[0], **{field: "wrong"}), self.rows[1]]
            entry = dict(self.entry, rows_sha256=digest(canonical(rows)))
            with self.assertRaisesRegex(ValueError, "row binding"):
                _verify_binding(self.freeze, entry, self.recipe, rows, self.content)
        for field in ("freeze", "generator", "sha256", "run_id", "drive"):
            with self.assertRaises(ValueError):
                _verify_binding(self.freeze, self.entry, dict(self.recipe, **{field: "wrong"}),
                                self.rows, self.content)

    def test_launch_custody(self):
        launch = self.entry["launch"]
        for change in (dict(version="sim"), dict(block=1), dict(modes=digest(b"wrong")),
                       dict(recipe=dict(launch["recipe"], purpose="fresh")),
                       dict(status="rejected"), dict(status="unresolved"), dict(break_enabled=False)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                _verify_binding(self.freeze, dict(self.entry, launch=dict(launch, **change)),
                                self.recipe, self.rows, self.content)


def check():
    result = unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Custody))
    if not result.wasSuccessful():
        raise AssertionError("provenance checks failed")


if __name__ == "__main__":
    check()
