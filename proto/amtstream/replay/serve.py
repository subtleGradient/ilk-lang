"""Replay server: static viewer, amtstream runs and on-demand regeneration. Run it on tosh, isolated lane.

  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
    nice -n 15 python3 -B serve.py --data DIR [--port 8765] [--host 127.0.0.1]

DIR holds `archive/<name>/{run.json,epoch.npz}` (RECORD3 compact inputs; build-bound) and `runs/` (amtstream
output, created here). The server never writes into archive/. Jobs run one at a time in a child process.
It binds to localhost by default; reach it from a phone through an SSH tunnel, or pass --host deliberately.
"""
import argparse
import json
import mimetypes
import os
import subprocess
import sys
import threading
import time
import uuid
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
MODES = ("stored", "checkpoint", "recipe", "lost-seams")
JOBS, LOCK, RUN = {}, threading.Lock(), threading.Lock()


def run_job(job, data):
    with RUN:
        job.update(state="running", started=time.time())
        cmd = [sys.executable, "-B", str(HERE/"reconstruct.py"), str(data/"archive"/job["archive"]),
               str(data/"runs"), "--mode", job["mode"]]
        for k in ("lo", "hi"):
            if job.get(k) is not None:
                cmd += [f"--{k}", str(job[k])]
        p = subprocess.run(["nice", "-n", "15", *cmd], capture_output=True, text=True, timeout=3600,
                           env={**os.environ, **{k: "1" for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS",
                                                                    "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS")}})
        job.update(finished=time.time(), rc=p.returncode, stderr=p.stderr[-2000:])
        try:
            job.update(result=json.loads(p.stdout.strip().splitlines()[-1]))
        except Exception:
            pass
        job["state"] = "done" if p.returncode == 0 else "failed"


class H(SimpleHTTPRequestHandler):
    def __init__(self, *a, data, **k):
        self.data = data
        super().__init__(*a, directory=str(HERE), **k)

    def log_message(self, fmt, *a):
        if os.environ.get("REPLAY_QUIET") != "1":
            super().log_message(fmt, *a)

    def send_json(self, obj, code=200):
        raw = json.dumps(obj, allow_nan=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def translate_path(self, path):
        p = urlparse(path).path
        if p == "/amtstream.js":
            return str(HERE.parent/"amtstream.js")
        if p == "/expect.json":
            return str(self.data/"expect.json")
        if p.startswith("/runs/"):
            rel = Path(p[6:].lstrip("/"))
            if ".." in rel.parts:
                return str(HERE/"__nope__")
            return str(self.data/"runs"/rel)
        return super().translate_path(path)

    def do_GET(self):
        p = urlparse(self.path).path
        if p == "/api/archive":
            import reconstruct
            out = []
            for d in sorted((self.data/"archive").iterdir()):
                if (d/"run.json").exists():
                    out.append(reconstruct.archive_info(d))
            return self.send_json(dict(archive=out, host=os.uname().nodename, modes=MODES))
        if p == "/api/job":
            return self.send_json(dict(jobs=list(JOBS.values())))
        if p.startswith("/api/job/"):
            j = JOBS.get(p.rsplit("/", 1)[1])
            wait = float(dict(q.split("=") for q in urlparse(self.path).query.split("&") if "=" in q).get("wait", 0))
            end = time.time()+min(wait, 60)
            while j and j["state"] in ("queued", "running") and time.time() < end:
                time.sleep(0.2)   # long poll: one request per job instead of a timer loop
            return self.send_json(j or {"error": "no such job"}, 200 if j else 404)
        if p.startswith("/api/"):
            return self.send_json({"error": "unknown endpoint"}, 404)
        return super().do_GET()

    def do_POST(self):
        if urlparse(self.path).path != "/api/regenerate":
            return self.send_json({"error": "unknown endpoint"}, 404)
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            name, mode = body["archive"], body.get("mode", "stored")
            names = {d.name for d in (self.data/"archive").iterdir() if (d/"run.json").exists()}
            if name not in names or mode not in MODES:
                raise ValueError("unknown archive or mode")
            lo, hi = (None if body.get(k) is None else int(body[k]) for k in ("lo", "hi"))
        except Exception as e:
            return self.send_json({"error": f"bad request: {e}"}, 400)
        job = dict(id=uuid.uuid4().hex[:8], archive=name, mode=mode, lo=lo, hi=hi, state="queued",
                   queued=time.time())
        JOBS[job["id"]] = job
        threading.Thread(target=run_job, args=(job, self.data), daemon=True).start()
        return self.send_json(job, 202)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--host", default="127.0.0.1")
    a = ap.parse_args()
    (a.data/"runs").mkdir(parents=True, exist_ok=True)
    if not (a.data/"archive").is_dir():
        sys.exit(f"{a.data}/archive missing: write compact inputs with record3_check.py --keep first")
    mimetypes.add_type("text/javascript", ".js")
    srv = ThreadingHTTPServer((a.host, a.port), partial(H, data=a.data.resolve()))
    print(f"replay server on http://{a.host}:{srv.server_address[1]}/  data={a.data}", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
