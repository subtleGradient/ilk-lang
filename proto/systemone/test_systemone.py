"""Contract tests for POST /v1/systemone, ported from refs/mayaz-src/tests/server/test_systemone.py (pytest + the
toy ONNX model) to stdlib unittest over HTTP against the ILK MayaZ-17M primitive, plus the published TypeSafe
contract (legend, structured criteria, error shapes, zstd bodies) and, when TYPESAFE_SDK_PYTHON names a Python
with typesafe-sdk installed, an end-to-end run of the real SDK client (sdk_e2e.py).

    proto/.venv-ref/bin/python -m unittest proto/systemone/test_systemone.py -v
"""
import json
import math
import os
import shutil
import subprocess
import sys
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import server  # noqa: E402
from server import choice_confidence, score_confidence  # noqa: E402

STATE = "Policy: refunds need a receipt and purchase within 30 days. Bought 12 days ago, no receipt."
CHOICE = {"type": "choice", "instructions": "Which action is requested?",
          "criteria": {"refund": "Return money already charged", "cancel": "End a subscription",
                       "status": "Learn delivery progress"}}
NOUL = {"type": "noul", "instructions": "Is the refund permitted?",
        "criteria": {"false": "A condition is missing.", "true": "Every condition is met."}}
SCORE = {"type": "score", "instructions": "How severe is the problem?",
         "criteria": ["Cosmetic only", "One user impaired", "Many users blocked", "Data loss"]}

SRV = APP = URL = None


def setUpModule():
    global SRV, APP, URL
    SRV, APP = server.serve("127.0.0.1", 0, engine=os.environ.get("MAYAZ_ENGINE", "cpu"), handles=2)
    URL = f"http://127.0.0.1:{SRV.server_address[1]}"
    threading.Thread(target=SRV.serve_forever, daemon=True).start()


def tearDownModule():
    SRV.shutdown()
    SRV.server_close()
    APP.pool.close()


def http(method, path, body=None, raw=None, headers=None):
    data = raw if raw is not None else (None if body is None else json.dumps(body).encode())
    h = {"Content-Type": "application/json", **(headers or {})}
    req = urllib.request.Request(URL + path, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


def post(questions, state=STATE):
    return http("POST", "/v1/systemone", {"model": "mayaz", "state": state, "questions": questions})


def decide(qtype, question, options):
    return http("POST", "/decide", {"type": qtype, "state": STATE, "question": question,
                                    "options": [{"key": k, "description": d} for k, d in options]})[1]


class Reference(unittest.TestCase):
    """The vendored contract tests, one for one."""

    def test_choice_matches_decide_and_harness_contract(self):
        s, body = post({"decision": CHOICE})
        self.assertEqual(s, 200)
        a = body["answers"]["decision"]
        self.assertTrue(a["type"] == "choice" and a["choice"] in CHOICE["criteria"])
        self.assertEqual(set(a["probabilities"]), set(CHOICE["criteria"]))
        self.assertLess(abs(sum(a["probabilities"].values()) - 1), 1e-3)
        ref = decide("choice", CHOICE["instructions"], list(CHOICE["criteria"].items()))
        self.assertEqual(a["choice"], ref["choice"])
        for k, v in ref["probabilities"].items():
            self.assertTrue(math.isclose(a["probabilities"][k], v, abs_tol=1e-6))
        self.assertTrue(body["usage"]["input_tokens"] > 0 and body["usage"]["output_tokens"] == 0)
        self.assertTrue(body["model"] and {"server_ms", "rss_mb", "hwm_mb"} <= set(body["runtime"]))

    def test_noul_returns_p_yes_as_a_float(self):
        a = post({"decision": NOUL})[1]["answers"]["decision"]
        ref = decide("noul", NOUL["instructions"], [("true", NOUL["criteria"]["true"]),
                                                    ("false", NOUL["criteria"]["false"])])
        self.assertTrue(a["type"] == "noul" and isinstance(a["noul"], float) and 0 <= a["noul"] <= 1)
        self.assertTrue(math.isclose(a["noul"], ref["probabilities"]["true"], abs_tol=1e-6))

    def test_noul_without_criteria_uses_the_training_defaults(self):
        a = post({"decision": {"type": "noul", "instructions": "The customer is angry."}})[1]
        self.assertTrue(0 <= a["answers"]["decision"]["noul"] <= 1)

    def test_score_levels_are_string_indices_and_score_is_the_expectation(self):
        a = post({"decision": SCORE})[1]["answers"]["decision"]
        self.assertTrue(a["type"] == "score" and set(a["probabilities"]) == {"0", "1", "2", "3"})
        exp = sum(int(k) * v for k, v in a["probabilities"].items())
        self.assertTrue(math.isclose(a["score"], exp, abs_tol=1e-9) and 0 <= a["confidence"] <= 1)

    def test_several_questions_share_one_state(self):
        one = {q: post({q: body})[1]["answers"][q] for q, body in (("c", CHOICE), ("n", NOUL))}
        both = post({"c": CHOICE, "n": NOUL})[1]["answers"]
        self.assertEqual(both["c"]["choice"], one["c"]["choice"])
        self.assertTrue(math.isclose(both["n"]["noul"], one["n"]["noul"]))

    def test_json_state_is_accepted(self):
        self.assertEqual(post({"decision": NOUL}, state={"order": {"days": 12, "receipt": False}})[0], 200)

    def test_malformed_questions_return_422(self):
        for q in [
            {"type": "choice", "instructions": "x"},                                         # no criteria
            {"type": "choice", "instructions": "x", "criteria": {"a": "only one"}},           # 1 label
            {"type": "score", "instructions": "x", "criteria": [str(i) for i in range(11)]},  # > 10 levels
            {"type": "noul", "instructions": "x", "criteria": {"maybe": "?"}},                # unknown noul key
            {"type": "predict", "instructions": "x"},                                         # unknown type
            {"type": "choice", "instructions": "x", "criteria": {"<OPT>": "a", "b": "b"}},    # reserved token
        ]:
            with self.subTest(q=q):
                self.assertEqual(post({"decision": q})[0], 422)

    def test_too_many_questions_return_422(self):
        self.assertEqual(post({f"q{i}": NOUL for i in range(51)})[0], 422)

    def test_confidence_formulas_match_typesafe_docs(self):
        self.assertAlmostEqual(choice_confidence(0.6, 3), 0.4)
        self.assertAlmostEqual(score_confidence([0.0, 0.57, 0.43]), 1 - 0.43 / (2 / 3))

    def test_runtime_reports_the_execution_provider_and_defaults_to_cpu(self):
        if APP.pool.engine != "cpu":
            self.skipTest("MAYAZ_ENGINE is not cpu")
        self.assertEqual(post({"decision": NOUL})[1]["runtime"]["ep"], "CPUExecutionProvider")


class Published(unittest.TestCase):
    """The published TypeSafe contract (api.typesafe.ai/openapi.json, docs.typesafe.ai) beyond the reference."""

    def test_score_answer_has_the_legend(self):
        a = post({"s": SCORE})[1]["answers"]["s"]
        self.assertEqual(a["legend"], {str(i): d for i, d in enumerate(SCORE["criteria"])})
        self.assertEqual(set(a["legend"]), set(a["probabilities"]))

    def test_published_quickstart_request(self):
        """docs.typesafe.ai quick start / jevstation.com/docs: three types in one request, no criteria on the noul."""
        s, body = http("POST", "/v1/systemone", {
            "model": "jev-latest",
            "state": "Hi, I've been trying to connect my Stripe account for 3 days and it keeps failing. "
                     "I'm losing sales. Please help ASAP.",
            "questions": {
                "department": {"type": "choice", "instructions": "Which team should handle this?",
                               "criteria": {"billing": "Payments, invoicing, refunds",
                                            "technical": "Bugs, outages, integrations",
                                            "sales": "Pricing, upgrades, new accounts"}},
                "frustration": {"type": "score", "instructions": "How frustrated is the customer?",
                                "criteria": ["Calm", "Frustrated", "Very angry"]},
                "is_urgent": {"type": "noul", "instructions": "Does this convey urgency?"}}})
        self.assertEqual(s, 200)
        a = body["answers"]
        self.assertEqual({k: v["type"] for k, v in a.items()},
                         {"department": "choice", "frustration": "score", "is_urgent": "noul"})
        self.assertIn(a["department"]["choice"], ("billing", "technical", "sales"))
        self.assertTrue(0 <= a["frustration"]["score"] <= 2 and 0 <= a["is_urgent"]["noul"] <= 1)
        self.assertEqual(set(body), {"model", "answers", "usage", "runtime"})
        self.assertIsInstance(body["usage"]["input_tokens"], int)

    def test_null_and_structured_entries(self):
        s, body = post({
            "tone": {"type": "choice", "instructions": "What is the customer's tone?",
                     "criteria": {"calm": None, "frustrated": None, "angry": None}},        # SDK quick start
            "lvl": {"type": "score", "instructions": {"question": "How urgent?", "focus": "deadline"},
                    "criteria": [{"level": "can wait"}, ["this week"], "today"]},
            "n": {"type": "noul", "instructions": None, "criteria": {"true": {"means": "a refund is owed"}}}})
        self.assertEqual(s, 200, body)
        self.assertEqual(body["answers"]["lvl"]["legend"]["0"], {"level": "can wait"})

    def test_validation_errors_are_fastapi_shaped(self):
        s, body = http("POST", "/v1/systemone", {"questions": {"q": NOUL}})
        self.assertEqual(s, 422)
        self.assertEqual(body["detail"][0]["loc"], ["body", "state"])
        self.assertEqual(body["detail"][0]["type"], "missing")
        for bad in [{"state": STATE, "questions": {}},                  # no questions
                    {"state": STATE},                                   # questions missing
                    {"state": 5, "questions": {"q": NOUL}},             # state not str/object/array
                    {"state": "x" * 20_001, "questions": {"q": NOUL}},  # state too long
                    {"state": STATE, "questions": {"q": NOUL}, "model": 3},
                    {"state": STATE, "questions": {"q": {"type": "box", "instructions": "x"}}},   # unsupported type
                    {"state": STATE, "questions": {"q": NOUL}, "assets": {"a": {"type": "image"}}},
                    {"state": STATE, "questions": {"q": {**SCORE, "criteria": ["a", None]}}},     # null level
                    {"state": STATE, "questions": {"q": {**CHOICE, "criteria": {"a": 1, "b": "b"}}}},
                    [1, 2]]:
            with self.subTest(bad=bad):
                s, body = http("POST", "/v1/systemone", bad)
                self.assertEqual(s, 422)
                self.assertTrue(all({"loc", "msg", "type"} <= set(e) for e in body["detail"]))
        s, body = http("POST", "/v1/systemone", raw=b"{not json")
        self.assertEqual((s, body["detail"][0]["type"]), (422, "json_invalid"))

    def test_http_errors(self):
        self.assertEqual(http("GET", "/v1/systemone")[0], 405)
        self.assertEqual(http("GET", "/nope")[0], 404)
        s, _ = http("POST", "/v1/systemone", {"state": STATE, "questions": {"q": NOUL}},
                    headers={"Content-Type": "text/plain"})
        self.assertEqual(s, 415)
        s, _ = http("POST", "/v1/systemone", raw=json.dumps({"state": STATE, "questions": {"q": NOUL}}).encode(),
                    headers={"Content-Encoding": "br"})
        self.assertEqual(s, 415)

    @unittest.skipUnless(shutil.which("zstd"), "no zstd")
    def test_zstd_body_like_the_sdk_sends(self):
        raw = json.dumps({"state": STATE, "questions": {"q": NOUL}}).encode()
        z = subprocess.run(["zstd", "-cq"], input=raw, capture_output=True, check=True).stdout
        s, body = http("POST", "/v1/systemone", raw=z, headers={"Content-Encoding": "zstd"})
        self.assertEqual(s, 200, body)
        self.assertTrue(math.isclose(body["answers"]["q"]["noul"], post({"q": NOUL})[1]["answers"]["q"]["noul"]))

    def test_api_key_when_configured(self):
        APP.api_key = "k"
        try:
            self.assertEqual(post({"q": NOUL})[0], 401)
            s, _ = http("POST", "/v1/systemone", {"state": STATE, "questions": {"q": NOUL}},
                        headers={"Authorization": "Bearer k"})
            self.assertEqual(s, 200)
            self.assertEqual(http("GET", "/healthz")[0], 200)
        finally:
            APP.api_key = None

    def test_models_endpoint(self):
        s, body = http("GET", "/v1/models")
        self.assertEqual(s, 200)
        self.assertTrue({"name", "description", "release_date"} <= set(body["models"][0]))

    def test_concurrent_requests_reuse_handles_and_agree(self):
        ref = post({"c": CHOICE, "n": NOUL, "s": SCORE})[1]["answers"]
        out, errs = [], []

        def go():
            try:
                out.append(post({"c": CHOICE, "n": NOUL, "s": SCORE})[1]["answers"])
            except Exception as e:  # noqa: BLE001
                errs.append(e)
        ts = [threading.Thread(target=go) for _ in range(8)]
        [t.start() for t in ts]
        [t.join() for t in ts]
        self.assertFalse(errs)
        self.assertEqual(len(out), 8)
        for a in out:
            self.assertEqual(a["c"]["choice"], ref["c"]["choice"])
            self.assertTrue(math.isclose(a["n"]["noul"], ref["n"]["noul"], abs_tol=1e-6))
            self.assertTrue(math.isclose(a["s"]["score"], ref["s"]["score"], abs_tol=1e-6))


@unittest.skipUnless(os.environ.get("TYPESAFE_SDK_PYTHON"), "set TYPESAFE_SDK_PYTHON to a Python with typesafe-sdk")
class SDK(unittest.TestCase):
    def test_typesafe_sdk_end_to_end(self):
        env = {**os.environ, "TYPESAFE_BASE_URL": URL, "TYPESAFE_API_KEY": "local"}
        r = subprocess.run([os.environ["TYPESAFE_SDK_PYTHON"], "-I", str(HERE / "sdk_e2e.py")], env=env,
                           capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        print(r.stdout, end="")


if __name__ == "__main__":
    unittest.main()
