"""TypeSafe/Jev-compatible System One HTTP API over the ILK MayaZ primitive (stdlib only).

    proto/.venv-ref/bin/python proto/systemone/server.py [--host 127.0.0.1] [--port 8077] [--engine cpu]

Endpoints
    POST /v1/systemone   {"model"?, "state", "questions": {id: {"type", "instructions"?, "criteria"?}}}
    GET  /v1/models      {"models": [{"name", "description", "release_date"}]}   (the SDK's list_models)
    POST /decide         the vendored reference's single-question endpoint (its tests compare against it)
    GET  /healthz /readyz /model

Contract: the vendored reference (refs/mayaz-src/server/app/systemone.py) plus the published TypeSafe API
(api.typesafe.ai/openapi.json, typesafe-sdk 0.7.6). Differences from the reference, all taken from the
published contract: score answers carry `legend`; `instructions` may be null, an object or an array; choice
descriptions and noul `true`/`false` may be null, objects or arrays; score levels may be objects or arrays
(structured values reach the model as compact JSON, the way the renderer already writes a JSON state); request
bodies may be zstd- or gzip-encoded (the SDK compresses bodies of 1 KiB and more). Validation failures return
422 {"detail": [{"loc", "msg", "type"}]} like FastAPI/TypeSafe; a request the model can't fit returns 422
{"detail": "..."} like the reference's token-budget handler.

Config (environment, overridden by flags): MAYAZ_HOST, MAYAZ_PORT, MAYAZ_ENGINE (an engine the platform folder's
manifest routes: cpu, gpu, auto, npu, ...; reached through mayaz_ctypes' routing resolver), MAYAZ_HANDLES (model handles shared by the request threads, default 1),
MAYAZ_API_KEY (if set, require `Authorization: Bearer <key>`), MAYAZ_MIN_CONFIDENCE (/decide abstain, 0.5).
"""
from __future__ import annotations

import argparse
import gzip
import json
import logging
import os
import queue
import shutil
import subprocess
import sys
import time
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import mayaz_ctypes  # noqa: E402

MODEL_NAME = "mayaz-17m"
RESERVED = ("<OPT>", "</OPT>")
MAX_STATE_CHARS = 20_000
MAX_QUESTION_CHARS = 1_000
MAX_KEY_CHARS = 80
MAX_DESC_CHARS = 500
MIN_OPTIONS, MAX_OPTIONS = 2, 256
MAX_QUESTIONS = 50
MAX_CHOICES = 255
MAX_LEVELS = 10
MAX_BODY_BYTES = 4 << 20
TYPES = ("choice", "noul", "score")

log = logging.getLogger("mayaz.systemone")


# ---------------------------------------------------------------- validation (pydantic-shaped errors)

class Invalid(Exception):
    def __init__(self, errors: list[dict]):
        self.errors = errors


def err(loc, msg, typ="value_error", value=None):
    e = {"loc": ["body", *loc], "msg": msg, "type": typ}
    if value is not None:
        s = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
        e["input"] = s if len(s) <= 200 else s[:199] + "…"
    return e


def is_entry(v, allow_null=True):
    """TypeSafe EntryType: string | object | array (| null)."""
    return isinstance(v, (str, dict, list)) or (allow_null and v is None)


def entry_text(v) -> str | None:
    """Model-facing text for an entry: strings as given, structure as compact JSON (as mayaz.text.state_text)."""
    if v is None or isinstance(v, str):
        return v
    return json.dumps(v, ensure_ascii=False)


def check_text(errors, loc, s, limit, what):
    if s is None:
        return
    if len(s) > limit:
        errors.append(err(loc, f"{what} longer than {limit} characters", "string_too_long"))
    if any(t in s for t in RESERVED):
        errors.append(err(loc, "Value error, reserved token", "value_error"))


class Question:
    def __init__(self, type, instructions, options):
        self.type, self.instructions, self.options = type, instructions, options   # options: [(key, text|None)]


def parse_question(qid, q, errors) -> Question | None:
    base = ("questions", qid)
    n0 = len(errors)
    if not isinstance(q, dict):
        errors.append(err(base, "Input should be a valid dictionary or object", "model_type", q))
        return None
    t = q.get("type")
    if t not in TYPES:
        errors.append(err((*base, "type"), "Input tag " + json.dumps(t) + " does not match any of the supported "
                          "question types 'choice', 'noul', 'score'" + (" (box questions need images, which this "
                          "server does not support)" if t == "box" else ""), "union_tag_invalid", q))
        return None
    ins = q.get("instructions")
    if not is_entry(ins):
        errors.append(err((*base, "instructions"), "Input should be a string, object, array or null", "entry_type", ins))
    else:
        ins = entry_text(ins)   # null or empty is accepted (published API); the model then reads the options alone
        check_text(errors, (*base, "instructions"), ins, MAX_QUESTION_CHARS, "instructions")
    c = q.get("criteria")
    opts: list = []
    if t == "choice":
        if not isinstance(c, dict) or not MIN_OPTIONS <= len(c) <= MAX_CHOICES:
            errors.append(err((*base, "criteria"), f"choice needs criteria {{label: description}} with "
                              f"{MIN_OPTIONS}-{MAX_CHOICES} labels", "value_error", c))
        else:
            for k, d in c.items():
                if not k:
                    errors.append(err((*base, "criteria", k), "label must not be empty", "string_too_short"))
                if not is_entry(d):
                    errors.append(err((*base, "criteria", k), "Input should be a string, object, array or null",
                                      "entry_type", d))
                    continue
                check_text(errors, (*base, "criteria", k), k, MAX_KEY_CHARS, "label")
                check_text(errors, (*base, "criteria", k), entry_text(d), MAX_DESC_CHARS, "description")
                opts.append((k, entry_text(d)))
    elif t == "score":
        if not isinstance(c, list) or not MIN_OPTIONS <= len(c) <= MAX_LEVELS:
            errors.append(err((*base, "criteria"), f"score needs criteria [level, ...] with {MIN_OPTIONS}-{MAX_LEVELS} "
                              "levels", "value_error", c))
        else:
            for i, d in enumerate(c):
                if not is_entry(d, allow_null=False):
                    errors.append(err((*base, "criteria", i), "Input should be a string, object or array", "entry_type", d))
                    continue
                check_text(errors, (*base, "criteria", i), entry_text(d), MAX_DESC_CHARS, "level")
                opts.append((str(i), entry_text(d)))
    else:  # noul
        if c is not None and (not isinstance(c, dict) or set(c) - {"true", "false"}):
            errors.append(err((*base, "criteria"), 'noul criteria may only describe "true" and "false"', "value_error", c))
        else:
            c = c or {}
            for k in ("true", "false"):
                if not is_entry(c.get(k)):
                    errors.append(err((*base, "criteria", k), "Input should be a string, object, array or null",
                                      "entry_type", c.get(k)))
                    continue
                check_text(errors, (*base, "criteria", k), entry_text(c.get(k)), MAX_DESC_CHARS, "description")
                opts.append((k, entry_text(c.get(k))))
    if len(errors) > n0:
        return None
    return Question(t, ins or "", opts)


def check_state(body, errors):
    if "state" not in body:
        errors.append(err(("state",), "Field required", "missing"))
        return None
    s = body["state"]
    if not isinstance(s, (str, dict, list)):
        errors.append(err(("state",), "Input should be a string, object or array", "state_type", s))
        return None
    text = s if isinstance(s, str) else repr(s)       # the reference measures structure by repr()
    if len(text) > MAX_STATE_CHARS:
        errors.append(err(("state",), f"Value error, state longer than {MAX_STATE_CHARS} characters"))
    if isinstance(s, str) and any(t in s for t in RESERVED):
        errors.append(err(("state",), "Value error, reserved token"))
    return s


def parse_systemone(body) -> tuple:
    if not isinstance(body, dict):
        raise Invalid([err((), "Input should be a valid dictionary or object", "model_type", body)])
    errors: list = []
    m = body.get("model")
    if m is not None and not isinstance(m, str):
        errors.append(err(("model",), "Input should be a valid string", "string_type", m))
    if body.get("assets") is not None:
        errors.append(err(("assets",), "assets (images) are not supported by this server", "unsupported"))
    if body.get("question_set_id") is not None:
        errors.append(err(("question_set_id",), "saved question sets are not supported; send questions", "unsupported"))
    state = check_state(body, errors)
    qs = body.get("questions")
    out = {}
    if "questions" not in body:
        errors.append(err(("questions",), "Field required", "missing"))
    elif not isinstance(qs, dict):
        errors.append(err(("questions",), "Input should be a valid dictionary", "dict_type", qs))
    elif not 1 <= len(qs) <= MAX_QUESTIONS:
        errors.append(err(("questions",), f"questions should have 1-{MAX_QUESTIONS} items, not {len(qs)}",
                          "too_short" if not qs else "too_long"))
    else:
        for qid, q in qs.items():
            p = parse_question(qid, q, errors)
            if p:
                out[qid] = p
    if errors:
        raise Invalid(errors)
    return state, out


def parse_decide(body) -> tuple:
    """The reference /decide request: {"type", "state", "question", "options": [{"key", "description"?}]}."""
    if not isinstance(body, dict):
        raise Invalid([err((), "Input should be a valid dictionary or object", "model_type", body)])
    errors: list = []
    t = body.get("type")
    if t not in TYPES:
        errors.append(err(("type",), "Input should be 'choice', 'score' or 'noul'", "literal_error", t))
    state = check_state(body, errors)
    q = body.get("question")
    if not isinstance(q, str) or not q.strip():
        errors.append(err(("question",), "question must be a non-empty string", "string_type", q))
    else:
        check_text(errors, ("question",), q, MAX_QUESTION_CHARS, "question")
    opts = body.get("options")
    out = []
    if not isinstance(opts, list) or not MIN_OPTIONS <= len(opts) <= MAX_OPTIONS:
        errors.append(err(("options",), f"options should be a list of {MIN_OPTIONS}-{MAX_OPTIONS} items", "value_error"))
    else:
        for i, o in enumerate(opts):
            if not isinstance(o, dict) or not isinstance(o.get("key"), str) or not o["key"]:
                errors.append(err(("options", i), "option needs a non-empty string key", "value_error", o))
                continue
            d = o.get("description")
            if d is not None and not isinstance(d, str):
                errors.append(err(("options", i, "description"), "Input should be a valid string", "string_type", d))
                continue
            check_text(errors, ("options", i, "key"), o["key"], MAX_KEY_CHARS, "key")
            check_text(errors, ("options", i, "description"), d, MAX_DESC_CHARS, "description")
            out.append((o["key"], d))
        if len({k for k, _ in out}) != len(out):
            errors.append(err((), "Value error, duplicate option keys"))
    if errors:
        raise Invalid(errors)
    return t, state, q, out


# ---------------------------------------------------------------- answers (reference app/systemone.py)

def choice_confidence(p_max: float, n: int) -> float:
    return 1.0 if n == 1 else max(0.0, (n * p_max - 1) / (n - 1))


def score_confidence(probs: list[float]) -> float:
    n = len(probs)
    m = max(range(n), key=lambda i: probs[i])
    mad_unif = sum(abs(i - (n - 1) / 2) for i in range(n)) / n
    return max(0.0, 1 - sum(p * abs(i - m) for i, p in enumerate(probs)) / mad_unif)


def answer(q: Question, r: dict, legend: dict | None = None) -> dict:
    p = r["probabilities"]
    if q.type == "noul":
        return {"type": "noul", "noul": float(p["true"]), "probabilities": {"true": p["true"], "false": p["false"]}}
    if q.type == "choice":
        return {"type": "choice", "choice": r["choice"], "probabilities": p,
                "confidence": choice_confidence(r["confidence"], len(p))}
    levels = [p[str(i)] for i in range(len(p))]
    return {"type": "score", "score": float(sum(i * x for i, x in enumerate(levels))), "probabilities": p,
            "confidence": score_confidence(levels), "legend": legend}


# ---------------------------------------------------------------- model handles

class CountingModel(mayaz_ctypes.Model):
    """mayaz_ctypes.Model that counts the tokens of every forward pass (usage.input_tokens)."""
    tokens = 0

    def logits_raw(self, ids, *a, **k):
        self.tokens += len(ids)
        return super().logits_raw(ids, *a, **k)


class Pool:
    """N model handles shared by the request threads; a handle's arena serves one decision at a time."""

    def __init__(self, n: int, engine: str):
        self.engine = engine
        self.q: queue.Queue = queue.Queue()
        self.all = [CountingModel(engine=engine) for _ in range(max(1, n))]
        for m in self.all:
            self.q.put(m)

    @contextmanager
    def handle(self):
        m = self.q.get()
        try:
            yield m
        finally:
            self.q.put(m)

    def close(self):
        for m in self.all:
            m.close()


def _mem_mb(field: str) -> float:
    try:
        with open("/proc/self/status") as f:
            for line in f:
                if line.startswith(field):
                    return int(line.split()[1]) / 1024
    except OSError:
        pass
    return -1.0


def provider(engine: str) -> str:
    """runtime.ep: the reference reports the ONNX execution provider; the CPU engine keeps its name."""
    return "CPUExecutionProvider" if engine == "cpu" else f"ILK:{engine}"


class App:
    def __init__(self, pool: Pool, api_key: str | None = None, min_conf: float = 0.5):
        self.pool, self.api_key, self.min_conf = pool, api_key, min_conf

    def decide(self, m, qtype, state, question, options):
        try:
            return m.decide(qtype, state, question, options)
        except ValueError as e:   # the renderer could not fit the item (reference: TokenBudgetError -> 422)
            raise Refused(f"request too long for this server: {e}") from e

    def systemone(self, body) -> dict:
        state, qs = parse_systemone(body)
        t0 = time.time()
        answers, tokens = {}, 0
        with self.pool.handle() as m:
            m.tokens = 0
            for qid, q in qs.items():
                r = self.decide(m, q.type, state, q.instructions, q.options)
                legend = None
                if q.type == "score":
                    legend = {str(i): lv for i, lv in enumerate(body["questions"][qid]["criteria"])}
                answers[qid] = answer(q, r, legend)
            tokens = m.tokens
        ms = 1000 * (time.time() - t0)
        log.info("systemone q=%d tokens=%d ms=%.0f", len(answers), tokens, ms)   # never the request text
        return {"model": MODEL_NAME, "answers": answers, "usage": {"input_tokens": tokens, "output_tokens": 0},
                "runtime": {"server_ms": round(ms, 1), "rss_mb": round(_mem_mb("VmRSS"), 1),
                            "hwm_mb": round(_mem_mb("VmHWM"), 1), "ep": provider(self.pool.engine),
                            "engine": self.pool.engine}}

    def decide_endpoint(self, body) -> dict:
        t, state, q, opts = parse_decide(body)
        with self.pool.handle() as m:
            r = self.decide(m, t, state, q, opts)
        return {"model": MODEL_NAME, "choice": r["choice"], "probabilities": r["probabilities"],
                "confidence": r["confidence"], "abstain": r["confidence"] < self.min_conf}

    def readyz(self) -> dict:
        with self.pool.handle() as m:
            r = m.decide("choice", "The card was charged twice.", "Which intent?", [("refund", None), ("greeting", None)])
        return {"ok": abs(sum(r["probabilities"].values()) - 1) < 1e-4}


class Refused(Exception):
    pass


class HTTPError(Exception):
    def __init__(self, status, detail):
        self.status, self.detail = status, detail


def decode_body(raw: bytes, encoding: str) -> bytes:
    enc = (encoding or "identity").strip().lower()
    if enc in ("", "identity"):
        return raw
    if enc == "gzip":
        return gzip.decompress(raw)
    if enc == "zstd":
        try:
            from compression import zstd   # Python 3.14+
            return zstd.decompress(raw)
        except ImportError:
            pass
        try:
            import zstandard
            return zstandard.ZstdDecompressor().decompressobj().decompress(raw)
        except ImportError:
            pass
        exe = shutil.which("zstd")
        if exe:
            r = subprocess.run([exe, "-dcq"], input=raw, capture_output=True)
            if r.returncode == 0:
                return r.stdout
            raise HTTPError(400, "request body is not valid zstd")
    raise HTTPError(415, f"unsupported Content-Encoding {encoding!r}")


def make_handler(app: App):
    class Handler(BaseHTTPRequestHandler):
        server_version = "mayaz-systemone/1"
        protocol_version = "HTTP/1.1"

        def log_message(self, fmt, *args):
            log.debug("%s " + fmt, self.address_string(), *args)

        def send_json(self, status, obj):
            data = json.dumps(obj, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def authorized(self) -> bool:
            if not app.api_key:
                return True
            return self.headers.get("Authorization", "") == f"Bearer {app.api_key}"

        def route(self, method):
            path = self.path.split("?", 1)[0].rstrip("/") or "/"
            try:
                if method == "POST":
                    n = int(self.headers.get("Content-Length") or 0)
                    if n > MAX_BODY_BYTES:
                        raise HTTPError(413, f"request body larger than {MAX_BODY_BYTES} bytes")
                    raw = self.rfile.read(n)
                if path in ("/healthz",) and method == "GET":
                    return self.send_json(200, {"ok": True})
                if not self.authorized():
                    raise HTTPError(401, "Invalid or missing API key")
                if method == "GET" and path == "/v1/models":
                    return self.send_json(200, {"models": [{"name": MODEL_NAME, "release_date": "2026-12-06",
                                                            "description": "MayaZ-17M System One model on the ILK "
                                                            "primitive; answers choice, noul and score questions."}]})
                if method == "GET" and path == "/model":
                    return self.send_json(200, {"model": MODEL_NAME, "engine": app.pool.engine,
                                                "handles": len(app.pool.all)})
                if method == "GET" and path == "/readyz":
                    return self.send_json(200, app.readyz())
                if method == "POST" and path in ("/v1/systemone", "/decide"):
                    if not self.headers.get("Content-Type", "").split(";")[0].strip().endswith("json"):
                        raise HTTPError(415, "send the request as application/json")
                    raw = decode_body(raw, self.headers.get("Content-Encoding", ""))
                    try:
                        body = json.loads(raw)
                    except (ValueError, UnicodeDecodeError) as e:
                        raise Invalid([{"loc": ["body", 0], "msg": "JSON decode error", "type": "json_invalid",
                                        "ctx": {"error": str(e)[:200]}}])
                    fn = app.systemone if path == "/v1/systemone" else app.decide_endpoint
                    return self.send_json(200, fn(body))
                if path in ("/v1/systemone", "/decide", "/v1/models", "/model", "/readyz"):
                    raise HTTPError(405, "Method Not Allowed")
                raise HTTPError(404, "Not Found")
            except Invalid as e:
                self.send_json(422, {"detail": e.errors})
            except Refused as e:
                self.send_json(422, {"detail": str(e)})
            except HTTPError as e:
                self.send_json(e.status, {"detail": e.detail})
            except Exception:
                log.exception("internal error")
                self.send_json(500, {"detail": "Internal Server Error"})

        def do_GET(self):
            self.route("GET")

        def do_POST(self):
            self.route("POST")

    return Handler


def serve(host="127.0.0.1", port=8077, engine="cpu", handles=1, api_key=None, min_conf=0.5):
    """-> (server, app); the caller runs server.serve_forever()."""
    t0 = time.time()
    app = App(Pool(handles, engine), api_key, min_conf)
    srv = ThreadingHTTPServer((host, port), make_handler(app))
    srv.daemon_threads = True
    log.info("%s on %s engine, %d handle(s), loaded in %.2f s, rss %.0f MB; listening on http://%s:%d",
             MODEL_NAME, engine, handles, time.time() - t0, _mem_mb("VmRSS"), host, srv.server_address[1])
    return srv, app


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--host", default=os.environ.get("MAYAZ_HOST", "127.0.0.1"))
    ap.add_argument("--port", type=int, default=int(os.environ.get("MAYAZ_PORT", "8077")))
    ap.add_argument("--engine", default=os.environ.get("MAYAZ_ENGINE", "cpu"), choices=mayaz_ctypes.engines(mayaz_ctypes.platform_dir()))
    ap.add_argument("--handles", type=int, default=int(os.environ.get("MAYAZ_HANDLES", "1")))
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    srv, app = serve(a.host, a.port, a.engine, a.handles, os.environ.get("MAYAZ_API_KEY") or None,
                     float(os.environ.get("MAYAZ_MIN_CONFIDENCE", "0.5")))
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
        app.pool.close()


if __name__ == "__main__":
    main()
