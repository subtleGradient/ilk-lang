import unittest

from score import accuracy, classification, delivery, observation_groups, provenance, score


class SyntheticPolicyTests(unittest.TestCase):
    valid = dict(prereg="intact", replay="verified")

    def test_guarded_boundaries(self):
        for error, status in [("0.7", "pass"), ("1.3", "unresolved"),
                              ("1.30000000000000000000000000000001", "miss")]:
            with self.subTest(error=error):
                self.assertEqual(accuracy(error, 0, ".3", 1, **self.valid)["status"], status)

    def test_unavailable_or_invalid(self):
        facts = dict(prediction=-4, reference=-7, epsilon=6, margin=0, **self.valid)
        for change, status in [({"margin": None}, "unresolved"), ({"replay": "broken"}, "invalid"),
                               ({"prereg": "violated"}, "invalid"), ({"replay": "unknown"}, "unresolved"),
                               ({"applicable": False}, "not-applicable")]:
            self.assertEqual(accuracy(**(facts | change)), {"status": status, "absolute_error": "3"})
        self.assertIsNone(accuracy()["absolute_error"])

    def test_fitted_miss_and_independent_axes(self):
        result = score(dict(prediction=2, reference=0, margin=0, epsilon=1, **self.valid),
                       dict(dependency="target-adjusted"),
                       {"gas": {"used": 2, "cap": 2}, "wall": {"used": 3, "cap": 2}},
                       derivation="supported", cross_check="supported")
        self.assertEqual(result["accuracy"]["status"], "miss")
        self.assertEqual(result["provenance"], "fitted")
        self.assertEqual(result["delivery"], {"gas": "pass", "wall": "miss"})
        self.assertEqual(result["derivation"], result["cross_check"])

    def test_posthoc_tolerance(self):
        result = score(dict(prediction=0, reference=0, margin=0, epsilon=1, **self.valid),
                       dict(exposure="posthoc-tolerance"))
        self.assertEqual(result["accuracy"]["status"], "invalid")
        self.assertEqual(result["provenance"], "known-data")

    def test_clean_provenance_requires_evidence(self):
        facts = dict(dependency="target-free", exposure="clear", disclosure="public")
        self.assertEqual(provenance(**facts), "retrospective")
        facts["disclosure"] = "witnessed-before-first-disclosure"
        self.assertEqual(provenance(**facts), "unknown")
        facts["external_witness"] = "synthetic independent timestamp receipt"
        self.assertEqual(provenance(**facts), "blind")
        for exposure in ("lookup/replay", "method/tolerance"):
            self.assertEqual(provenance(**(facts | {"exposure": exposure})), "known-data")
        facts["dependency"] = "exact-cancellation"
        self.assertEqual(provenance(**facts), "unknown")
        self.assertEqual(provenance(**facts, cancellation_proof="fixture lemma 1"), "blind")
        self.assertEqual(provenance(**(facts | {"dependency": "unknown"})), "unknown")

    def test_bound_validation(self):
        for bad in ("NaN", "Infinity", "-Infinity", "-0.1"):
            for key in ("epsilon", "margin"):
                with self.assertRaises(ValueError):
                    accuracy(**{key: bad})
            for key in ("used", "cap"):
                with self.assertRaises(ValueError):
                    delivery(**{key: bad})
        self.assertEqual(delivery(1), "unknown")
        self.assertEqual(delivery(applicable=False), "not-applicable")

    def test_classification_exact_sets(self):
        for predicted, expected, kind, match in [
                (["b", "a"], ["a", "b"], "ambiguous", "pass"),
                (["a"], ["a", "b"], "ambiguous", "miss"),
                (["a", "b"], ["a"], "unique", "miss"),
                (["a"], ["a"], "unique", "pass"),
                ([], [], "out-of-model", "pass"),
                (None, [], "out-of-model", "unknown"),
                ([], None, "unknown", "unknown")]:
            self.assertEqual(classification(predicted, expected), {"reference_class": kind, "exact_set": match})

    def test_shared_group(self):
        rows = [dict(cell=cell, group="shared-line", outcome="pass") for cell in ("D", "shift")]
        self.assertEqual(observation_groups(rows), {"shared-line": {"D": "pass", "shift": "pass"}})
        with self.assertRaises(ValueError):
            observation_groups(rows + rows)
