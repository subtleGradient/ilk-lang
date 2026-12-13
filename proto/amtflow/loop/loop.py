#!/usr/bin/env python3
"""amtflow's unattended control loop (PLAN §4): one driver per host, a shared queue with atomic claims on tosh.

  loop.py status                         a short summary (< 40 lines): runs, hosts, rate, ETA, disk, verdicts, alerts
  loop.py start HOST                     start HOST's driver detached (setsid nohup loopd.sh; pid file); run ON HOST
  loop.py stop [--now]                   drivers finish their current run and exit (--now: SIGTERM it; it checkpoints)
  loop.py plan                           (tosh) write the queue from PLAN (report/plan.py); keeps claims and results
  loop.py cycle                          (tosh) summaries -> report (build, gaps), refine, invalid strata, status line
  loop.py driver HOST                    the driver itself (loopd.sh runs it and restarts it if it dies)
  loop.py rpc claim|finish|release|beat  the state operations, run on tosh; cake calls them over ssh

State, on tosh under DATA/loop/ (DATA = campaign.json `data`):
  queue.json        the plan plus refinement items, in priority order (only tosh's `plan` and `cycle` write it)
  claims/<run>.json created with O_EXCL: the one atomic step that gives a run to one host; holds attempts
  results/<run>.json done | aborted | failed (written once, then the claim is removed)
  invalid/<stratum>.json   a stratum whose negative control or mirror check failed: no more spending on it
  hosts/<host>.json heartbeat: state, current run and its time, disk, rate
  status.json, status.log, excluded.json, STOP
Per host: DATA/streams/ (amtstream runs), DATA/ckpt/<run>/, DATA/work/<run>/ (spec, runner status, log),
DATA/summaries/<host>/, DATA/receipts/aborts/. tosh also: DATA/report/ (the live report: build + gaps).

Never acts on outcomes: it chooses which declared run comes next (PLAN order, refinement rules that read floors,
convergence flags and class boundaries only); it never changes a physical parameter, a threshold or an exclusion.
Crashed runs are retried once from their checkpoint; aborted runs keep their receipt and are never retried.
Python 3.9+ (cake), stdlib only for the driver; the report cycle needs numpy.
"""
from __future__ import annotations

import argparse
import errno
import hashlib
import json
import os
import shutil
import signal
import socket
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODE = HERE.parent.parent.parent                    # the lane root (proto/amtflow/loop/ -> root)
REPORT = HERE.parent / "report"
CONFIG = HERE / "campaign.json"

EXIT_DONE, EXIT_SPEC, EXIT_ABORT, EXIT_BLOWUP, EXIT_UNSUPPORTED, EXIT_INTERRUPTED = 0, 2, 3, 4, 5, 75


# ------------------------------------------------------------------------------------------------- config

def _merge(base, over):
    """dicts merge recursively; anything else replaces."""
    out = dict(base)
    for k, v in over.items():
        out[k] = _merge(base[k], v) if isinstance(v, dict) and isinstance(base.get(k), dict) else v
    return out


def _read_config(path: Path):
    cfg = json.loads(path.read_text())
    if cfg.get("extends"):
        parent = Path(os.path.expanduser(cfg["extends"]))
        parent = parent if parent.is_absolute() else path.parent / parent
        cfg = _merge(_read_config(parent), {k: v for k, v in cfg.items() if k != "extends"})
    return cfg


def load_config(path=None):
    """campaign.json, or the file in $AMTFLOW_LOOP_CONFIG; `extends` chains are merged (dicts one level deep)."""
    path = Path(path or os.environ.get("AMTFLOW_LOOP_CONFIG") or CONFIG)
    if not path.is_absolute() and not path.exists():
        path = CODE / path
    cfg = _read_config(path)
    cfg["_path"] = str(path)
    cfg["_sha256"] = hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()
    return cfg


def accepted_commits():
    """Commits whose solver code equals the deployed one (deploy.sh writes ACCEPT_COMMITS: every commit since the
    solver files last changed). A result or an adopted run counts only if it was made by one of them; otherwise
    the run is done again with the deployed solver (one solver version per comparison)."""
    f = CODE / "ACCEPT_COMMITS"
    if not f.exists():
        return None                                   # tests and dry runs from a lane: no pinning
    return [c.strip() for c in f.read_text().split() if c.strip()]


def commit_ok(commit, acc):
    if acc is None:
        return True
    return bool(commit) and any(str(commit).startswith(a) or a.startswith(str(commit)) for a in acc)


def ex(p):
    return Path(os.path.expanduser(str(p)))


def data(cfg):
    return ex(cfg["data"])


def state_dir(cfg):
    return data(cfg) / "loop"


def now():
    return time.time()


def stamp(t=None):
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t or now()))


def atomic_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(obj, indent=1, default=str) + "\n")
    os.replace(tmp, path)


def read_json(path: Path, default=None):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, json.JSONDecodeError):
        return default


def disk_used_gb(cfg, host):
    """GB under DATA on this host (du), or the simulated value of $AMTFLOW_LOOP_DISK_USED_GB (tests)."""
    sim = os.environ.get("AMTFLOW_LOOP_DISK_USED_GB")
    if sim:
        return float(sim)
    d = data(cfg)
    if not d.exists():
        return 0.0
    try:
        out = subprocess.run(["du", "-sk", str(d)], capture_output=True, text=True, timeout=120).stdout.split()[0]
        return int(out) / 1e6
    except Exception:  # noqa: BLE001
        return 0.0


def disk_headroom_gb(cfg, host):
    h = cfg["hosts"][host]
    used = disk_used_gb(cfg, host)
    free = shutil.disk_usage(str(data(cfg) if data(cfg).exists() else ex("~"))).free / 1e9
    if os.environ.get("AMTFLOW_LOOP_DISK_USED_GB"):
        free = max(0.0, h["disk_cap_gb"] - used)
    return min(h["disk_cap_gb"] * 0.95 - used, free - h["reserve_gb"]), used


# ------------------------------------------------------------------------------------------------- state (on tosh)

class State:
    def __init__(self, cfg):
        self.cfg = cfg
        self.d = state_dir(cfg)
        for sub in ("claims", "results", "invalid", "hosts", "incomplete"):
            (self.d / sub).mkdir(parents=True, exist_ok=True)

    def queue(self):
        return read_json(self.d / "queue.json", {"items": []})["items"]

    def results(self, all_=False):
        """run -> result; by default only results made by the deployed solver (accepted commits)."""
        acc = accepted_commits()
        out = {p.stem: read_json(p, {}) for p in (self.d / "results").glob("*.json")}
        return out if all_ else {r: x for r, x in out.items() if commit_ok(x.get("commit"), acc)}

    def claims(self):
        return {p.stem: read_json(p, {}) for p in (self.d / "claims").glob("*.json")}

    def invalid(self):
        return {p.stem: read_json(p, {}) for p in (self.d / "invalid").glob("*.json")}

    def machine(self, h):
        """The machine a host name (or an `external:HOST` claim) runs on: tosh2 is a second driver on tosh."""
        h = h.split(":")[-1]
        return self.cfg["hosts"].get(h, {}).get("machine", h)

    def gates_passed(self, q, res):
        gates = [it["run"] for it in q if it["category"] == "gate"]
        return all(res.get(g, {}).get("state") == "done" for g in gates)

    def fits(self, it, host, caps, headroom, skip, max_N=None):
        h = self.cfg["hosts"][host]
        if max_N is not None and it["N"] > max_N:
            return False
        if it.get("host") not in h["takes"]:
            return False
        if it["est_mem_gb"] > h["gpu_mem_gb"] or it["est_disk_gb"] > headroom:
            return False
        if caps is not None and not set(it.get("needs", [])) <= set(caps):
            return False
        return it["run"] not in skip

    def claim(self, host, caps=None, headroom=1e9, skip=(), only_own=False, max_N=None):
        """This host's own open claim (resume) first; else the highest-priority runnable item for HOST, claimed
        atomically; or None. A run another host holds is never taken (no cross-host resumption)."""
        q, res, cl, inv = self.queue(), self.results(), self.claims(), self.invalid()
        mine = [r for r, c in cl.items() if c.get("host") == host and r not in res]
        if caps is not None:                    # an own claim the runner here cannot run any more (capabilities changed): release it
            qd = {x["run"]: x for x in q}
            for r in list(mine):
                if r in qd and not set(qd[r].get("needs", [])) <= set(caps) and not (c := cl[r]).get("runner_pid"):
                    self.release(r)
                    mine.remove(r)
        qd0 = {x["run"]: x for x in q}
        for r in list(mine):                    # a held item (no-fudge, plain-fluid) is not resumed from an old claim
            if qd0.get(r, {}).get("hold") and not cl[r].get("runner_pid"):
                self.release(r)
                mine.remove(r)
        if mine:
            it = next((x for x in q if x["run"] == mine[0]), None)
            if it:
                return {"item": it, "claim": cl[mine[0]], "resume": True}
        if only_own:
            return None
        if (self.d / "STOP").exists():
            return None
        gates_ok = self.gates_passed(q, res)
        h = self.cfg["hosts"][host]
        prefN = h.get("prefer_N") or []
        # order for this host: its preferred grid sizes first, each in queue priority;
        # tosh takes 256/384 and cake 96-192 first (orchestrator, 2026-12-10), then each falls back to the rest
        order = sorted(q, key=lambda it: (bool(prefN) and it["N"] not in prefN, it["prio"]))
        for pref in [0]:
            for it in order:
                if it["run"] in res or it["run"] in cl or it.get("hold"):
                    continue
                if it["N"] > h.get("N_max", 10 ** 6):
                    continue
                if not gates_ok and it["category"] != "gate":
                    continue
                if "-".join(it["stratum"]) in inv or ".".join(it["stratum"]) in inv:
                    continue
                if not self.fits(it, host, caps, headroom, skip, max_N):
                    continue
                pw = it.get("pair_with")
                if pw and not it.get("host"):
                    # a control runs on the host of its partner (two GPUs round differently, by about as much as the
                    # chaos perturbation); it waits until the partner has a host
                    ph = (res.get(pw) or cl.get(pw) or {}).get("host")
                    if ph is None and pw in {x["run"] for x in q}:
                        continue
                    if ph is not None and self.machine(ph) != self.machine(host):
                        continue
                c = {"run": it["run"], "host": host, "t": now(), "attempts": 0}
                try:
                    fd = os.open(self.d / "claims" / f"{it['run']}.json", os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
                except OSError as e:
                    if e.errno == errno.EEXIST:
                        continue                                  # another driver won this one: take the next
                    raise
                with os.fdopen(fd, "w") as f:
                    json.dump(c, f)
                return {"item": it, "claim": c, "resume": False}
        return None

    def queue_ids(self):
        return [it["run"] for it in self.queue()]

    def parked_ids(self):
        return [it["run"] for it in self.queue() if it.get("parked")]

    def result_ids(self):
        return sorted(self.results())

    def held(self):
        return [it["run"] for it in self.queue() if it.get("hold")]

    def adopt_claim(self, run, host):
        """Claim a specific queued run for HOST (a run found half-done on HOST's disk). False if held or finished."""
        if run in self.results():
            return False
        try:
            fd = os.open(self.d / "claims" / f"{run}.json", os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        except FileExistsError:
            return read_json(self.d / "claims" / f"{run}.json", {}).get("host") == host
        with os.fdopen(fd, "w") as f:
            json.dump({"run": run, "host": host, "t": now(), "attempts": 1, "adopted": True}, f)
        return True

    def update_claim(self, run, **kw):
        p = self.d / "claims" / f"{run}.json"
        c = read_json(p, {})
        c.update(kw)
        atomic_json(p, c)
        return c

    def finish(self, run, result):
        p = self.d / "results" / f"{run}.json"
        acc = accepted_commits()
        if p.exists():
            old = read_json(p, {})
            if commit_ok(old.get("commit"), acc):                 # written once per solver version
                return old
            arch = self.d / "results-superseded" / f"{run}.{int(now())}.json"
            arch.parent.mkdir(parents=True, exist_ok=True)
            os.replace(p, arch)
        result = {"commit": os.environ.get("AMTFLOW_COMMIT"), **result, "run": run, "t": now()}
        atomic_json(p, result)
        try:
            (self.d / "claims" / f"{run}.json").unlink()
        except FileNotFoundError:
            pass
        if result["state"] == "aborted":
            self.publish_excluded()
        return result

    def release(self, run):
        try:
            (self.d / "claims" / f"{run}.json").unlink()
        except FileNotFoundError:
            pass

    def beat(self, host, info):
        atomic_json(self.d / "hosts" / f"{host}.json", {**info, "host": host, "t": now()})

    def mark_incomplete(self, run, info):
        atomic_json(self.d / "incomplete" / f"{run}.json", {**info, "run": run, "t": now(),
                                                             "note": "partial stream: never read as finished"})

    def repin(self, run, host):
        q = self.queue()
        for x in q:
            if x["run"] == run:
                x["host"], x["parked"] = host, None
        atomic_json(self.d / "queue.json", {"generated": now(), "items": q})

    def publish_excluded(self):
        ex_ = [{"run": r, "host": x.get("host"), "reason": x.get("reason"), "receipt": x.get("receipt"), "t": x.get("t")}
               for r, x in sorted(self.results().items()) if x.get("state") == "aborted"]
        atomic_json(self.d / "excluded.json", {"note": "runs excluded by a failed instrument check (PREREG §9); never retried",
                                               "runs": ex_})


# ------------------------------------------------------------------------------------------------- remote state calls

class Remote:
    """The State API over ssh to the state host (cake -> tosh). Each call is one short ssh; failures retry."""

    def __init__(self, cfg, host):
        self.cfg, self.host = cfg, host
        sh = cfg["state_host"]
        self.target = cfg["hosts"][sh].get("ssh", sh)
        self.py = cfg["hosts"][sh]["python"]
        self.code = cfg["code"]
        self.conf = cfg.get("_remote_config") or str(Path(cfg["code"]) / Path(cfg["_path"]).resolve().relative_to(CODE))

    def call(self, op, payload, tries=20):
        cmd = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", self.target,
               f"AMTFLOW_LOOP_CONFIG={self.conf} {self.py} {self.code}/proto/amtflow/loop/loop.py rpc {op}"]
        for i in range(tries):
            try:
                r = subprocess.run(cmd, input=json.dumps(payload), capture_output=True, text=True, timeout=120)
                if r.returncode == 0:
                    return json.loads(r.stdout or "null")
            except (subprocess.TimeoutExpired, json.JSONDecodeError):
                pass
            time.sleep(min(60, 5 * (i + 1)))
        raise RuntimeError(f"state host unreachable for {op}")

    def claim(self, host, caps=None, headroom=1e9, skip=(), only_own=False, max_N=None):
        return self.call("claim", {"host": host, "caps": caps, "headroom": headroom, "skip": list(skip), "only_own": only_own, "max_N": max_N})

    def update_claim(self, run, **kw):
        return self.call("update_claim", {"run": run, **kw})

    def finish(self, run, result):
        return self.call("finish", {"run": run, "result": result})

    def release(self, run):
        return self.call("release", {"run": run})

    def beat(self, host, info):
        try:
            return self.call("beat", {"host": host, "info": info}, tries=1)
        except RuntimeError:
            return None

    def stop_requested(self):
        return self.call("stopped", {}, tries=3)

    def queue_ids(self):
        return self.call("queue", {})

    def parked_ids(self):
        return self.call("parked", {})

    def result_ids(self):
        return self.call("results", {})

    def adopt_claim(self, run, host):
        return self.call("adopt_claim", {"run": run, "host": host})

    def mark_incomplete(self, run, info):
        return self.call("mark_incomplete", {"run": run, "info": info})

    def repin(self, run, host):
        return self.call("repin", {"run": run, "host": host})


def rpc(op):
    cfg = load_config()
    st = State(cfg)
    a = json.loads(sys.stdin.read() or "{}")
    if op == "claim":
        out = st.claim(a["host"], a.get("caps"), a.get("headroom", 1e9), set(a.get("skip", [])), a.get("only_own", False), a.get("max_N"))
    elif op == "update_claim":
        run = a.pop("run")
        out = st.update_claim(run, **a)
    elif op == "finish":
        out = st.finish(a["run"], a["result"])
    elif op == "release":
        out = st.release(a["run"])
    elif op == "beat":
        out = st.beat(a["host"], a["info"])
    elif op == "stopped":
        out = {"stop": (st.d / "STOP").exists(), "now": (st.d / "STOP-NOW").exists()}
    elif op == "queue":
        out = [it["run"] for it in st.queue()]
    elif op == "parked":
        out = [it["run"] for it in st.queue() if it.get("parked")]
    elif op == "results":
        out = sorted(st.results())
    elif op == "adopt_claim":
        out = st.adopt_claim(a["run"], a["host"])
    elif op == "mark_incomplete":
        out = st.mark_incomplete(a["run"], a["info"])
    elif op == "repin":
        out = st.repin(a["run"], a["host"])
    else:
        raise SystemExit(f"unknown rpc {op}")
    print(json.dumps(out, default=str))


# ------------------------------------------------------------------------------------------------- the driver

def check_grids(cfg, it):
    g = cfg["grids"]
    lv, rd, am = it["stratum"]
    bad = []
    for k, v in (("levels", lv), ("readings", rd), ("amps", am), ("N", it["N"]), ("cfl", it["cfl"]), ("box_fm", it["box_fm"]),
                 ("precision", it["precision"]), ("seeds", it["seed"]), ("horizon_tau0", it["horizon_tau0"]), ("tier", it["tier"])):
        if v not in g[k]:
            bad.append(f"{k}={v}")
    return bad


class Driver:
    def __init__(self, cfg, host):
        self.cfg, self.host = cfg, host
        self.h = cfg["hosts"][host]
        self.local = host == cfg["state_host"] or self.h.get("state_local", False)   # tosh2: a second driver on tosh
        self.st = State(cfg) if self.local else Remote(cfg, host)
        fin, cm = self.st.finish, os.environ.get("AMTFLOW_COMMIT")
        self.st.finish = lambda r, res: fin(r, {"commit": cm, **res})   # every result names the solver that made it
        self.D = data(cfg)
        for sub in ("streams", "ckpt", "work", f"summaries/{host}", "receipts/aborts", "loop"):
            (self.D / sub).mkdir(parents=True, exist_ok=True)
        self.log_path = self.D / "loop" / f"driver-{host}.log"
        self.t_start = now()
        dl = read_json(self.D / "loop" / f"deadline-{host}.json")
        # no deadline unless one is asked for (2026-12-11: the budget cap is gone): `stop` is the way to end the loop
        h_ = os.environ.get("AMTFLOW_LOOP_DEADLINE_H")
        self.deadline = (self.t_start + 3600 * float(h_)) if h_ else float("inf")
        if dl and h_ is None and cfg.get("deadline_hours") and os.environ.get("AMTFLOW_LOOP_HONOUR_DEADLINE_FILE"):
            self.deadline = float(dl)
        self.skip = set()
        self.alert = None
        self.ext_held = set()
        self.noted = set()
        self.last_cycle = 0.0
        self.done_times = []
        self.caps = self.runner_caps()

    def log(self, msg):
        line = f"{stamp()} {self.host} {msg}"
        print(line, flush=True)

    def runner_cmd(self, it=None):
        """Synthetic tests must never select an inherited physical runner."""
        fmt = {"python": str(ex(self.h["python"])), "code": str(ex(self.cfg["code"]))}
        return [c.format(**fmt) for c in self.cfg["runner"]["cmd"]]

    def runner_caps(self):
        try:
            r = subprocess.run(self.runner_cmd() + ["caps"], capture_output=True, text=True, timeout=300)
            return json.loads(r.stdout) + list(self.h.get("extra_caps", self.cfg["runner"].get("extra_caps", [])))
        except Exception as e:  # noqa: BLE001
            self.log(f"runner caps unknown ({e}); assuming M0/R1/A1 only")
            return []

    def stop_requested(self, now_only=False):
        if self.local:
            return (self.st.d / ("STOP-NOW" if now_only else "STOP")).exists()
        try:
            r = self.st.stop_requested()
            return bool(r.get("now" if now_only else "stop"))
        except RuntimeError:
            return False

    def heartbeat(self, state, run=None, t_tau=None, extra=None):
        head, used = disk_headroom_gb(self.cfg, self.host)
        rate = len([t for t in self.done_times if t > now() - 3600])
        info = {"state": state, "run": run, "t_tau0": t_tau, "disk_used_gb": round(used, 2), "disk_headroom_gb": round(head, 2),
                "disk_cap_gb": self.h["disk_cap_gb"], "runs_last_hour": rate, "pid": os.getpid(), "started": self.t_start,
                "deadline": self.deadline, **(extra or {})}
        self.st.beat(self.host, info)
        atomic_json(self.D / "loop" / f"heartbeat-{self.host}.json", {**info, "t": now()})
        return head

    # -- adoption: runs already on this host's disk (a first block started by hand, or our own before a restart)
    def adopt(self):
        """Runs already on this host's disk that the queue has: a finished one is recorded done (not repeated); an
        unfinished one without a claim is claimed for this host and resumed (from its checkpoint, if any)."""
        try:
            sys.path.insert(0, str(CODE / "proto" / "amtstream"))
            import amtstream as ams
        except Exception:  # noqa: BLE001
            return
        q = set(self.st.queue_ids())
        res = set(self.st.result_ids())
        parked = set(self.st.parked_ids())             # parked for scheduling: the queue brings them back, not adoption
        for d in sorted((self.D / "streams").iterdir()):
            if not (d / "run.json").is_file() or d.name in res:
                continue
            if d.name not in q:
                self.log(f"found {d.name} on disk, not in the queue: left alone")
                continue
            try:
                run = ams.open_run(d)
            except Exception:  # noqa: BLE001
                continue
            hs = read_json(self.D / "status" / f"{d.name}.json", {})
            why = self.not_adoptable(run)
            if why:
                if d.name not in self.noted:
                    self.log(f"{d.name} on disk is not adopted ({why}); it will be run again, the old copy kept aside")
                    self.noted.add(d.name)
                continue
            if run.end and str(run.end["data"].get("status")) == "ok":
                self.st.finish(d.name, {"state": "done", "host": self.host, "adopted": True, "exit": None,
                                        "commit": run.meta.get("provenance", {}).get("git_commit"),
                                        "synthetic": bool(run.meta.get("synthetic"))})
                self.log(f"adopted finished run {d.name}")
                self.after_run(d.name, True)
            elif run.end and hs.get("state") in ("aborted", "blowup"):
                self.st.finish(d.name, {"state": "aborted", "host": self.host, "adopted": True, "exit": hs.get("exit"),
                                        "commit": run.meta.get("provenance", {}).get("git_commit"),
                                        "reason": hs.get("message"), "receipt": hs.get("receipt")})
                self.log(f"adopted aborted run {d.name} (receipt kept)")
            elif not run.end and d.name not in self.ext_held and d.name not in parked and now() - hs.get("heartbeat", 0) > 600 \
                    and self.st.adopt_claim(d.name, self.host):
                self.log(f"adopted unfinished run {d.name}: resumes here")

    def external_runs(self):
        """Run ids that a hand-started process on this host owns: `run.py ID` processes, and every id of a running
        `bench/block LIST` file (finished ids included; adopt() records them done). Linux /proc or macOS lsof."""
        out = set()
        ps = subprocess.run(["ps", "-eo", "pid=,command="], capture_output=True, text=True).stdout
        for line in ps.splitlines():
            pid, _, cmd = line.strip().partition(" ")
            if " loop.py " in cmd or "runner_stub" in cmd or " run --spec " in cmd:
                continue
            toks = cmd.split()
            dd = toks[toks.index("--data") + 1] if "--data" in toks[:-1] else "~/amtflow-data"     # run.py's default
            if ex(dd).resolve() != data(self.cfg).resolve():
                continue                                    # a process writing to another data folder is not ours
            for i, t in enumerate(toks):
                if t.endswith("run.py") and i + 1 < len(toks) and "." in toks[i + 1]:
                    out.add(toks[i + 1])
                if t.endswith("bench/block") and i + 1 < len(toks):
                    f = Path(toks[i + 1])
                    if not f.is_absolute():
                        cwd = None
                        if Path(f"/proc/{pid}/cwd").exists():
                            cwd = os.readlink(f"/proc/{pid}/cwd")
                        else:
                            r = subprocess.run(["lsof", "-a", "-p", pid, "-d", "cwd", "-Fn"], capture_output=True, text=True).stdout
                            cwd = next((x[1:] for x in r.splitlines() if x.startswith("n")), None)
                        f = Path(cwd or ".") / f
                    try:
                        for ln in f.read_text().splitlines():
                            ln = ln.strip()
                            if ln and not ln.startswith("#"):
                                out.add(ln.split()[0])
                    except OSError:
                        pass
        return out

    def claim_external(self):
        """Hold external claims for runs a hand-started block owns on this host, and drop them when it is gone."""
        ext = self.external_runs() & set(self.st.queue_ids())      # only runs this campaign's queue has
        mine = f"external:{self.host}"
        held = set(self.ext_held)
        for r in sorted(ext - held):
            if self.st.adopt_claim(r, mine):
                self.ext_held.add(r)
                self.log(f"external: {r} belongs to a hand-started block here; the loop leaves it alone")
        for r in sorted(held - ext):
            self.adopt()                                   # finished by the block? record it done
            if r not in set(self.st.result_ids()):
                self.st.release(r)
                self.log(f"external: block no longer owns {r}; released to the queue")
            self.ext_held.discard(r)

    def not_adoptable(self, run):
        """Why a run found on disk cannot count (None if it can): smoke runs, a core cadence coarser than PREREG's
        0.05 tau0, or a solver other than the deployed one."""
        prm = run.meta.get("params", {})
        if prm.get("smoke_only"):
            return "smoke_only"
        core = [r.t for r in run.records("polylines", "core") if r.t is not None]
        if len(core) >= 3:
            import statistics
            dt = statistics.median(b - a for a, b in zip(core, core[1:])) / 0.37758
            if dt > 0.05 + 1e-6:
                return f"core cadence {dt:.3g} tau0 > 0.05 (smoke by the orchestrator's rule)"
        c = run.meta.get("provenance", {}).get("git_commit")
        if not commit_ok(c, accepted_commits()):
            return f"made by commit {c}, not the deployed solver"
        return None

    def set_aside(self, run):
        """Move an earlier copy of RUN (smoke, another solver, a fresh start) out of the way, keeping it."""
        dst = self.D / "superseded" / f"{run}.{int(now())}.{os.getpid()}.{int(now() * 1000) % 1000}"
        moved = []
        for src in (self.D / "streams" / run, self.D / "ckpt" / run, self.D / "status" / f"{run}.json"):
            if src.exists():
                dst.mkdir(parents=True, exist_ok=True)
                shutil.move(str(src), str(dst / src.name))
                moved.append(src.parent.name)
        if moved:
            self.log(f"{run}: earlier copy set aside in {dst} ({', '.join(moved)})")

    def runner_alive(self, claim):
        pid = claim.get("runner_pid")
        if not pid or claim.get("host") != self.host:
            return False
        r = subprocess.run(["ps", "-p", str(pid), "-o", "command="], capture_output=True, text=True)
        return r.returncode == 0 and claim["run"] in r.stdout

    def run_item(self, got, lock=None):
        it, claim = got["item"], got["claim"]
        run = it["run"]
        bad = check_grids(self.cfg, it)
        if bad:
            self.st.finish(run, {"state": "failed", "host": self.host, "reason": f"refused: not in campaign grids {bad}"})
            return
        work = self.D / "work" / run
        work.mkdir(parents=True, exist_ok=True)
        ck = self.D / "ckpt" / run
        attempts = int(claim.get("attempts", 0))
        resume = got.get("resume") or attempts > 0
        cfl = it["cfl"] / 2 if claim.get("halve_step") else it["cfl"]
        spec = {**it, "cfl": cfl, "campaign_sha256": self.cfg["_sha256"], "prereg_sha256": "94ca1d6c37fa28021dd3227bcb7df8248ca8ace9ab4d0ec88bfa197583245a55",
                "host": self.host, "attempt": attempts + 1, "step_halved": bool(claim.get("halve_step"))}
        status = work / "status.json"
        if got.get("resume") and self.runner_alive(claim):
            if lock:
                lock.close()                          # the live runner holds the GPU lock itself
            self.log(f"re-attaching to {run}: its runner (pid {claim['runner_pid']}) outlived the driver")
            while self.runner_alive(claim):
                time.sleep(5)
                if now() % 30 < 5:
                    self.heartbeat("running", run, read_json(status, {}).get("t_tau0"))
            s = read_json(status, {})
            rc = s.get("exit")
            self.handle_exit(it, claim, -9 if rc is None else int(rc), s, attempts)
            return
        atomic_json(work / "spec.json", spec)
        cmd = self.runner_cmd(it) + ["run", "--spec", str(work / "spec.json"), "--root", str(self.D / "streams"),
                                   "--ckpt", str(ck), "--status", str(status), "--receipts", str(self.D / "receipts" / "aborts")]
        same_solver = commit_ok(claim.get("commit"), accepted_commits())     # never resume across solver versions
        pk = it.get("parked") or {}
        parked_ok = pk.get("host") == self.host and commit_ok(pk.get("commit"), accepted_commits())
        if parked_ok and ck.exists():
            resume, same_solver, attempts = True, True, max(attempts, 1)     # parked for scheduling: continue it
        if resume and ck.exists() and (claim.get("host") == self.host or parked_ok) and attempts > 0 and same_solver:
            cmd.append("--resume")
        else:
            self.set_aside(run)                       # no own checkpoint to resume from: start clean, keep old copies
        env = {**os.environ, **self.cfg["runner"].get("env", {})}
        nice = ["nice", "-n", str(self.h.get("nice", 10))]
        self.st.update_claim(run, attempts=attempts + 1, started=now(), pid_host=self.host, commit=os.environ.get("AMTFLOW_COMMIT"))
        self.log(f"run {run} attempt {attempts + 1}{' (resume)' if '--resume' in cmd else ''} est {it['est_gpu_min']} GPU-min")
        if it.get("device") != "gpu" and lock:
            lock.close()                              # a CPU run needs no GPU
            lock = None
        elif it.get("device") == "gpu" and lock is None:
            lock = self.gpu_lock(run)
        with open(work / "runner.log", "ab") as logf:
            p = subprocess.Popen(nice + cmd, stdout=logf, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, env=env,
                                 start_new_session=True, pass_fds=(lock.fileno(),) if lock else ())
            if lock:
                lock.close()                          # the runner holds it now (inherited fd), until it exits
            self.st.update_claim(run, runner_pid=p.pid)
            limit = now() + 60 * max(30.0, 6 * it["est_gpu_min"])
            last = 0.0
            while p.poll() is None:
                time.sleep(2)
                if now() - last > 10:
                    s = read_json(status, {})
                    self.heartbeat("running", run, s.get("t_tau0"))
                    last = now()
                if now() > self.deadline or now() > limit or (now() - last < 3 and self.stop_requested(now_only=True)):
                    why = "deadline" if now() > self.deadline else "time limit" if now() > limit else "stop --now"
                    self.log(f"interrupting {run}: {why}")
                    os.kill(p.pid, signal.SIGTERM)          # the runner only: SIGTERM to its group breaks its worker pool
                    try:
                        p.wait(120)
                    except subprocess.TimeoutExpired:
                        os.killpg(p.pid, signal.SIGKILL)
                        p.wait()
            rc = p.returncode
        s = read_json(status, {})
        self.handle_exit(it, claim, rc, s, attempts + 1)

    def big_flag(self):
        return Path(str(ex(self.h["gpu_lock"])) + ".big-waiting")

    def gpu_free_mib(self):
        try:
            return float(subprocess.run(["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"],
                                        capture_output=True, text=True, timeout=10).stdout.split()[0])
        except Exception:  # noqa: BLE001
            return 0.0

    def try_gpu_lock(self):
        """EX for the main driver (it downgrades to SH for a small job, so a second slot can join); SH for the second
        slot, which stands back while a big job is waiting for exclusive use (flag file) and when the GPU's free
        memory is below the small-job margin. Both share the flock with every other GPU user: an EX holder keeps
        SH takers out and the other way round."""
        import fcntl
        small = self.h.get("small_slot")
        if small:
            fl = self.big_flag()
            if fl.exists() and now() - fl.stat().st_mtime < 300:
                return None
            if self.gpu_free_mib() < 1024 * float(self.h.get("small_margin_gb", 2.5)):
                return None
        f = open(ex(self.h["gpu_lock"]), "a")
        try:
            fcntl.flock(f, fcntl.LOCK_SH | fcntl.LOCK_NB if small else fcntl.LOCK_EX | fcntl.LOCK_NB)
            if not small:
                self.big_flag().unlink(missing_ok=True)
            return f
        except OSError:
            f.close()
            if not small and self.h.get("share_small_N"):
                self.big_flag().touch()          # tell the small slot to stand back until we have had our turn
            return None

    def gpu_lock(self, run):
        """Hold the host's GPU flock (shared with the solver worker's bench/gpulock.py) for the run: one GPU user at
        a time. Waits, with heartbeats, while another process has it."""
        path = self.h.get("gpu_lock")
        if not path:
            return None
        import fcntl
        f = open(ex(path), "a")
        waited = False
        while True:
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                if self.h.get("share_small_N"):
                    self.big_flag().unlink(missing_ok=True)
                return f
            except OSError:
                if not waited:
                    self.log(f"{run}: waiting for the GPU lock {path}")
                    waited = True
                if self.h.get("share_small_N"):
                    self.big_flag().touch()
                self.heartbeat("waiting_gpu", run)
                time.sleep(15)

    def handle_exit(self, it, claim, rc, s, attempt):
        run = it["run"]
        if rc == EXIT_DONE:
            self.done_times.append(now())
            self.st.finish(run, {"state": "done", "host": self.host, "exit": rc, "attempts": attempt, "t_tau0": s.get("t_tau0")})
            self.after_run(run, True)
        elif rc == EXIT_ABORT:
            self.st.finish(run, {"state": "aborted", "host": self.host, "exit": rc, "attempts": attempt,
                                 "reason": s.get("message"), "receipt": s.get("receipt")})
            self.after_run(run, False)
        elif rc == EXIT_BLOWUP and not claim.get("halve_step"):
            self.log(f"{run}: blow-up; retried once at half the step (PLAN §4)")
            self.st.update_claim(run, halve_step=True)
            self.set_aside(run)
        elif rc == EXIT_BLOWUP:
            self.st.finish(run, {"state": "aborted", "host": self.host, "exit": rc, "attempts": attempt, "reason": "blow-up at half step",
                                 "receipt": s.get("receipt")})
        elif rc == EXIT_UNSUPPORTED:
            self.log(f"{run}: the runner cannot run it here ({s.get('message')}); released, marked incomplete")
            self.skip.add(run)
            self.st.mark_incomplete(run, {"host": self.host, "t_tau0": s.get("t_tau0"), "message": (s.get("message") or "")[:300],
                                          "commit": os.environ.get("AMTFLOW_COMMIT")})
            if it.get("fallback_host") and it.get("host") != it["fallback_host"]:
                self.st.repin(run, it["fallback_host"])
                self.log(f"{run}: re-pinned to {it['fallback_host']} (fresh start there)")
            self.st.release(run)
        elif rc == 6:                    # unresolved: the model is singular here (no-fudge rule); not retried, never a result
            self.st.finish(run, {"state": "unresolved", "host": self.host, "exit": rc, "attempts": attempt,
                                 "reason": s.get("message"), "receipt": s.get("receipt")})
        elif rc == EXIT_SPEC:
            self.st.finish(run, {"state": "failed", "host": self.host, "exit": rc, "reason": f"spec refused: {s.get('message')}"})
        elif rc == EXIT_INTERRUPTED:
            self.log(f"{run}: interrupted, checkpointed; resumes on the next start")
        else:
            crashes = int(claim.get("crashes", 0)) + 1
            if crashes >= 2:
                self.st.finish(run, {"state": "failed", "host": self.host, "exit": rc, "attempts": attempt,
                                     "reason": "crashed twice (retried once from checkpoint)"})
            else:
                self.st.update_claim(run, crashes=crashes)
                self.log(f"{run}: crashed (exit {rc}); retrying once from its checkpoint")

    def discard_stream(self, run):
        d = self.D / "streams" / run
        if d.exists():
            dst = self.D / "streams-discarded" / f"{run}.{int(now())}"
            dst.parent.mkdir(parents=True, exist_ok=True)
            os.replace(d, dst)

    def after_run(self, run, done):
        """Summarize the run; on cake, push summaries (and, if configured, the stream) to the state host."""
        sd = self.D / "streams" / run
        if sd.is_dir():
            atomic_json(sd / "loop.json", {"run": run, "host": self.host, "commit": os.environ.get("AMTFLOW_COMMIT"),
                                           "accepted_commits": accepted_commits(), "campaign_sha256": self.cfg["_sha256"]})
        py = str(ex(self.h["python"]))
        rb = CODE / "proto" / "amtflow" / "report" / "build.py"
        one = self.D / "summaries" / f"one-{self.host}"
        shutil.rmtree(one, ignore_errors=True)
        (one / "s").mkdir(parents=True)
        os.symlink(self.D / "streams" / run, one / "s" / run)
        r = subprocess.run([py, "-W", "ignore", str(rb), "summarize", str(one / "s"), "--out", str(self.D / "summaries" / self.host)],
                           capture_output=True, text=True)
        if r.returncode:
            self.log(f"summarize {run} failed: {r.stderr[-300:]}")
        if not self.local:
            sh = self.cfg["state_host"]
            tgt = self.cfg["hosts"][sh].get("ssh", sh)
            dst = f"{tgt}:{self.cfg['data']}/summaries/{self.host}/".replace("~/", "")
            subprocess.run(["rsync", "-a", f"{self.D / 'summaries' / self.host}/", dst], capture_output=True, timeout=600)
            if done and self.h.get("ship_to") and self.cfg.get("ship_streams", False):
                self.ship(run, tgt)

    def ship(self, run, tgt):
        src = self.D / "streams" / run
        dst = f"{tgt}:{self.cfg['data']}/streams/".replace("~/", "")
        if subprocess.run(["rsync", "-a", str(src), dst], capture_output=True, timeout=7200).returncode:
            self.log(f"ship {run}: rsync failed; kept here")
            return
        py, code = self.cfg["hosts"][self.cfg["state_host"]]["python"], self.cfg["code"]
        v = subprocess.run(["ssh", tgt, f"{py} {code}/proto/amtstream/amtstream.py verify {self.cfg['data']}/streams/{run}"],
                           capture_output=True, text=True, timeout=3600)
        if v.returncode == 0:
            shutil.rmtree(src)
            self.log(f"shipped {run} to {tgt} (sha256 verified), pruned here")
        else:
            self.log(f"ship {run}: verify failed on {tgt}; kept here")

    def maybe_cycle(self, force=False):
        if self.host != self.cfg["state_host"]:          # one report writer: the state host's own driver
            return
        if force or now() - self.last_cycle > 60 * float(os.environ.get("AMTFLOW_LOOP_CYCLE_MIN") or self.cfg["cycle_minutes"]):
            self.last_cycle = now()
            acc = accepted_commits()
            r = subprocess.run([str(ex(self.h["python"])), "-W", "ignore", __file__, "cycle"], capture_output=True, text=True,
                               env={**os.environ, "AMTFLOW_LOOP_CONFIG": self.cfg["_path"],
                                    **({"AMTFLOW_ACCEPT_COMMITS": " ".join(acc)} if acc else {})}, timeout=3600)
            self.log("cycle: " + (r.stdout.strip().splitlines() or ["(no output)"])[-1] + (f" ERR {r.stderr[-300:]}" if r.returncode else ""))

    def loop(self):
        self.log(f"driver up (pid {os.getpid()}), caps {self.caps}, deadline {stamp(self.deadline) if self.deadline < 1e12 else 'none'}")
        self.claim_external()
        self.adopt()
        idle_since = None
        while True:
            if now() > self.deadline:
                self.log("deadline reached")
                break
            if self.stop_requested():
                self.log("STOP requested")
                break
            head = self.heartbeat("claiming")
            if head <= 0:
                self.alert = "disk above 95 % of cap or below reserve: not claiming"
                self.heartbeat("disk_full", extra={"alert": self.alert})
                self.log(f"disk: no headroom ({head:.1f} GB); not claiming")
                self.maybe_cycle()
                if os.environ.get("AMTFLOW_LOOP_EXIT_WHEN_IDLE"):
                    break
                time.sleep(120)
                continue
            self.claim_external()
            got = self.st.claim(self.host, self.caps, head, sorted(self.skip), only_own=True)
            lock = None
            if not got and self.h.get("gpu_lock"):
                # take the GPU before claiming new work, so a claim never sits waiting behind another GPU user
                lock = self.try_gpu_lock()
                if lock is None:
                    self.heartbeat("waiting_gpu")
                    self.maybe_cycle()
                    time.sleep(30)
                    continue
            small = self.h.get("small_slot")
            if not got:
                got = self.st.claim(self.host, self.caps, head, sorted(self.skip), max_N=self.h.get("max_N_slot") if small else None)
            if got and lock and not got.get("resume"):
                it_ = got["item"]
                fits_small = it_.get("device") == "gpu" and it_["N"] <= (self.h.get("share_small_N") or 0)
                if small and self.gpu_free_mib() < 1024 * (it_["est_mem_gb"] + float(self.h.get("small_margin_gb", 2.5)) - 1.0):
                    self.st.release(it_["run"])
                    self.log(f"{it_['run']}: GPU memory too tight for the second slot; released")
                    got = None
                elif fits_small and not small:
                    import fcntl
                    fcntl.flock(lock, fcntl.LOCK_SH)          # a small job leaves room for the second slot
            if not got and lock:
                lock.close()
                lock = None
            if not got:
                self.maybe_cycle(force=idle_since is None)
                idle_since = idle_since or now()
                self.heartbeat("idle")
                if os.environ.get("AMTFLOW_LOOP_EXIT_WHEN_IDLE") and now() - idle_since > float(os.environ.get("AMTFLOW_LOOP_IDLE_S", "20")):
                    self.log("queue has nothing for this host; exiting (test mode)")
                    break
                time.sleep(30 if not os.environ.get("AMTFLOW_LOOP_EXIT_WHEN_IDLE") else 3)
                continue
            idle_since = None
            self.run_item(got, lock)
            self.maybe_cycle()
        self.maybe_cycle(force=True)
        self.heartbeat("stopped", extra={"alert": self.alert} if self.alert else None)
        return 0


# ------------------------------------------------------------------------------------------------- cycle (tosh)

def cycle(cfg):
    """Summaries -> report (build assemble, gaps), invalid strata, refinement, status. Light; numpy needed."""
    sys.path.insert(0, str(REPORT))
    import build as B
    import gaps as G
    D = data(cfg)
    st = State(cfg)
    out = D / "report"
    out.mkdir(parents=True, exist_ok=True)
    B.summarize_root(D / "streams", D / "summaries" / cfg["state_host"]) if (D / "streams").exists() else None
    sums = [p for p in (D / "summaries").iterdir() if p.is_dir() and not p.name.startswith("one-")]
    build = B.assemble(sums, REPORT / "fallback", out)
    g = G.track(out)
    # invalid strata: a failed negative control or mirror check (PREREG §7.3, §7.4): stop spending, keep the runs
    # A-005: a failed negative control invalidates the stratum only once its scaled-box p_med run is in and does not
    # match n (None: that run is not in yet, so spending continues until it is)
    expl = build.get("pmed_scaled_explains_a007") or {}       # A-007: the check in the knot's own units (A-005 erratum)
    for sid, ok in (build.get("negative_control_pass") or {}).items():
        if ok is False and expl.get(sid) is False and not (st.d / "invalid" / f"{sid}.json").exists():
            atomic_json(st.d / "invalid" / f"{sid}.json", {"stratum": sid, "t": now(),
                                                         "reason": "negative control p_med vs n failed; the scaled-box p_med does not explain it (A-005)"})
    mirror = read_json(out / "tables" / "mirror.json", {"rows": []})["rows"]
    for r in mirror:
        # a t = 0 miss in a tracker-based quantity (Gc, dmin, Wr, ...) is a verdict matter (the cells read
        # instrument_check_failed, PREREG §7.4) but does not stop spending; pending the orchestrator's ruling (2026-12-11)
        if r.get("metric") in ("Gc", "dmin", "Wr", "ncomp", "adet", "sigma_core", "axial_flux"):
            continue
        if not r["synthetic"] and r.get("pass") is False and not (st.d / "invalid" / f"{r['stratum']}.json").exists():
            atomic_json(st.d / "invalid" / f"{r['stratum']}.json", {"stratum": r["stratum"], "reason": f"mirror check failed ({r['metric']})", "t": now()})
    added = refine(cfg, st, out)
    st.publish_excluded()
    line = status_line(cfg, st, g, added)
    with open(st.d / "status.log", "a") as f:
        f.write(line + "\n")
    atomic_json(st.d / "status.json", status_doc(cfg, st))
    print(line)


def refine(cfg, st, report):
    """PLAN §4 refinement rules: they read floors, convergence flags and class boundaries only, and only append
    declared runs (seeds, the next grid up, the next horizon, the refine tier). At most max_refine_rounds per key."""
    sys.path.insert(0, str(REPORT))
    import plan
    import schema as S
    q = st.queue()
    have = {it["run"] for it in q}
    rounds = read_json(st.d / "refine_rounds.json", {})
    deferred = {}
    new = []

    def add(key, items):
        if rounds.get(key, 0) >= cfg["max_refine_rounds"]:
            return
        fresh = [x for x in items if x["run"] not in have and x["N"] in cfg["grids"]["N"]
                 and not x["stratum"][0].startswith("M0")]          # plain Navier-Stokes is held (2026-12-11)
        if fresh:
            rounds[key] = rounds.get(key, 0) + 1
            for x in fresh:
                have.add(x["run"])
                new.append(x)

    tab = lambda n: [r for r in read_json(report / "tables" / f"{n}.json", {"rows": []})["rows"] if not r["synthetic"]]  # noqa: E731
    nxt = {144: 192, 192: 256, 256: 384, 384: 512}
    import products as PR
    for r in tab("pn"):
        rtf = PR.fnum(r.get("ratio_to_floor"))
        rtf = None if rtf is not None and rtf != rtf else rtf
        if r["metric"] in ("w999", "s999", "Z", "E") and rtf is not None and 1.5 <= rtf <= 6:
            st_ = tuple(r["stratum"].split("."))
            n_have = r.get("n_seeds") or 3
            target = 8 if n_have < 8 else 16
            add(f"seeds:{r['stratum']}:{r['grid_N']}", [plan.item("refine", ic, st_, r["grid_N"], s, block="Q6", why=f"effect {rtf:.2g} floors: seeds to {target}")
                                                       for ic in ("p", "n", "p_med") for s in range(n_have, target)])
    for r in tab("ladder"):
        if r["axis"] == "grid" and r.get("converged") is False:
            st_ = tuple(r["stratum"].split("."))
            N = nxt.get(max(r["grids"]))
            if N:
                host = "cake" if N >= 384 else None
                items = [plan.item("refine", ic, st_, N, 0, host=host, block="Q6", why=f"{r['metric']} not converged: next grid")
                         for ic in ("p", "n")]
                items += [plan.item("refine", ic, st_, N, 0, variant="chaos", control="chaos", pair_with=S.run_id(ic, st_, N, 0),
                                    host=host, block="Q6", why="chaos twin at the next grid") for ic in ("p", "n")]
                add(f"grid:{r['stratum']}", items)
    for r in tab("lifetimes"):
        t = PR.fnum(r.get("t_life_median"))
        st_ = tuple(r["stratum"].split("."))
        if t is not None and (abs(t - 10) <= 2 or abs(t - 60) <= 12):
            add(f"life:{r['stratum']}:{r['ic']}:{r['grid_N']}", [plan.item("refine", r["ic"], st_, r["grid_N"], s, block="Q6",
                                                                             why="lifetime near a class boundary: seeds to 8")
                                                                   for s in range(r.get("n_seeds") or 1, 8)])
        # PLAN §4 also asks for the next horizon (no event by T1) and a refine-tier re-run (cause unclassified). run.py
        # has no run-id variant for either yet (an id names one run), so they are listed, not queued
        if r.get("censored_count") and r["censored_count"] == r.get("n_seeds") and r["ic"] in ("p", "n", "p_med"):
            deferred[f"horizon:{r['stratum']}:{r['ic']}:{r['grid_N']}"] = "no event by the horizon: wants T2 (needs a run.py variant)"
        if r.get("cause") == "unclassified":
            deferred[f"cause:{r['stratum']}:{r['ic']}:{r['grid_N']}"] = "cause unclassified: wants a refine-tier re-run (needs a run.py variant)"
    atomic_json(st.d / "deferred.json", deferred)
    if new:
        base = len(q)
        for i, x in enumerate(new):
            x["prio"] = base + i
        atomic_json(st.d / "queue.json", {"generated": now(), "items": q + new})
        atomic_json(st.d / "refine_rounds.json", rounds)
    return len(new)


# ------------------------------------------------------------------------------------------------- status

def status_doc(cfg, st):
    q, res, cl, inv = st.queue(), st.results(), st.claims(), st.invalid()
    hosts = {p.stem: read_json(p, {}) for p in (st.d / "hosts").glob("*.json")}
    by = {}
    for r in res.values():
        by[r.get("state")] = by.get(r.get("state"), 0) + 1
    left = [it for it in q if it["run"] not in res and it["run"] not in cl and ".".join(it["stratum"]) not in inv]
    alerts = []
    stale = 60 * cfg["heartbeat_stale_min"]
    for h, x in hosts.items():
        if x.get("state") not in ("stopped",) and now() - x.get("t", 0) > stale:
            alerts.append(f"no heartbeat from {h} for {int((now() - x.get('t', 0)) / 60)} min")
        if x.get("disk_cap_gb") and x.get("disk_used_gb", 0) > 0.9 * x["disk_cap_gb"]:
            alerts.append(f"{h} disk above 90 % of cap")
        if x.get("alert"):
            alerts.append(f"{h}: {x['alert']}")
    last3 = sorted(res.values(), key=lambda r: r.get("t", 0))[-3:]
    if len(last3) == 3 and all(r.get("state") == "aborted" for r in last3):
        alerts.append("three aborts in a row")
    for g in [it["run"] for it in q if it["category"] == "gate"]:
        if res.get(g, {}).get("state") in ("aborted", "failed"):
            alerts.append(f"gate {g} {res[g]['state']}: nothing else runs")
    for sid, x in inv.items():
        alerts.append(f"stratum {sid} invalid: {x.get('reason')}")
    rate = sum(x.get("runs_last_hour", 0) for x in hosts.values() if now() - x.get("t", 0) < stale)
    gmin_left = sum(it["est_gpu_min"] for it in left)
    ext = sum(1 for c in cl.values() if str(c.get("host", "")).startswith("external:"))
    inc = sorted(p.stem for p in (st.d / "incomplete").glob("*.json") if p.stem not in res)
    held = sum(1 for it in q if it.get("hold") and it["run"] not in res)
    left = [it for it in left if not it.get("hold")]
    return {"t": now(), "counts": {**by, "running": len(cl) - ext, "external": ext, "held": held, "incomplete": len(inc), "queued": len(left), "total": len(q)}, "hosts": hosts,
            "alerts": alerts, "ALERT": bool(alerts), "invalid": inv, "rate_runs_per_hour": rate, "est_gpu_min_left": round(gmin_left),
            "stop": (st.d / "STOP").exists()}


def status_line(cfg, st, g=None, added=0):
    d = status_doc(cfg, st)
    c = d["counts"]
    syn = sum(p["status"] == "synthetic" for p in (g or {}).get("products", [])) if g else None
    return (f"{stamp()} done {c.get('done', 0)} aborted {c.get('aborted', 0)} failed {c.get('failed', 0)} running {c['running']} "
            f"queued {c['queued']} | +{added} refine | {d['rate_runs_per_hour']} runs/h | synthetic products {syn} | "
            f"{'ALERT: ' + '; '.join(d['alerts']) if d['alerts'] else 'ok'}")


def print_status(cfg):
    st = State(cfg)
    d = status_doc(cfg, st)
    c = d["counts"]
    q_all, res_all = st.queue(), st.results()
    inval = []
    for sid, x in sorted(d["invalid"].items()):
        n_drop = sum(1 for it in q_all if ".".join(it["stratum"]) == sid and it["run"] not in res_all)
        inval.append(f"INVALID {sid}: {x.get('reason')} -> {n_drop} queued runs dropped")
    L = inval + [f"amtflow loop {stamp()}  {'ALERT' if d['ALERT'] else 'ok'}{'  STOP requested' if d['stop'] else ''}",
         f"runs: done {c.get('done', 0)}, aborted {c.get('aborted', 0)}, failed {c.get('failed', 0)}, "
         f"incomplete {c.get('incomplete', 0)} (partial streams, not finished), unresolved {c.get('unresolved', 0)} (singular model, not results), running {c['running']}, "
         f"queued {c['queued']} of {c['total']}" + (f", held by hand-started blocks {c['external']}" if c.get("external") else "")
         + (f", on hold {c['held']} (M0 plain fluid held by direction; not excluded)" if c.get("held") else "")]
    for h, x in sorted(d["hosts"].items()):
        age = int(now() - x.get("t", 0))
        L.append(f"  {h}: {x.get('state')} {x.get('run') or ''} t={x.get('t_tau0')} | {x.get('runs_last_hour', 0)}/h | disk "
                 f"{x.get('disk_used_gb')}/{x.get('disk_cap_gb')} GB | beat {age}s ago")
    rate_min = max(1e-9, d["rate_runs_per_hour"])
    eta = "unknown" if not d["rate_runs_per_hour"] else "%.1f h" % (c["queued"] / rate_min)
    L.append(f"est GPU-min left {d['est_gpu_min_left']}; at {d['rate_runs_per_hour']} runs/h the queue ETA is {eta}")
    for a in [x for x in d["alerts"] if not x.startswith("stratum ")][:6]:
        L.append(f"ALERT {a}")
    rep = data(cfg) / "report" / "verdicts.json"
    v = read_json(rep)
    if v:
        L.append("verdicts (primary strata):")
        prim = ["M0r2000.R1.A1", "M2b.R1.A1", "M0r2000.R2.A1"]
        for h in ("H0", "H1a", "H1b", "H1c"):
            cells = []
            for s in prim:
                r = next((x for x in v["rows"] if x["hypothesis"] == h and x["stratum"] == s), None)
                cells.append("-" if not r else ("SYN" if r["synthetic"] else f"{r['verdict'][:4]}{'/' + r['reason'][:10] if r.get('reason') else ''}{'/' + r['grade'] if r.get('grade') else ''}"))
            L.append(f"  {h:4s} " + " | ".join(f"{s}: {x}" for s, x in zip(prim, cells)))
    recent = sorted(st.results().values(), key=lambda r: r.get("t", 0))[-4:]
    for r in recent:
        L.append(f"  last: {r['run']} {r.get('state')} on {r.get('host')}{' (' + str(r.get('reason')) + ')' if r.get('reason') else ''}")
    tail = (st.d / "status.log").read_text().splitlines()[-1:] if (st.d / "status.log").exists() else []
    L += [f"cycle: {t}" for t in tail]
    print("\n".join(L[:39]))


# ------------------------------------------------------------------------------------------------- plan, start, stop

def park(cfg, run, front=False):
    """Move RUN to the end of the queue for scheduling (not its outcome): its claim is released, the item is pinned to
    the host that holds its checkpoint and resumes from it there later. Not an exclusion, not a retry. Then SIGTERM
    its runner on that host (it checkpoints and exits 75)."""
    st = State(cfg)
    q = st.queue()
    c = read_json(st.d / "claims" / f"{run}.json", {})
    it = next(x for x in q if x["run"] == run)
    host = c.get("host") or it.get("host")
    cm = c.get("commit") or read_json(data(cfg) / "streams" / run / "run.json", {}).get("provenance", {}).get("git_commit")
    new = dict(it, host=host, prio=(min(x["prio"] for x in q) - 1) if front else max(x["prio"] for x in q) + 1,
               parked={"host": host, "commit": cm, "t": now(),
                       "why": "resumes from its checkpoint" + (" (front of the queue)" if front else " (moved to the end for scheduling)")})
    q = ([new] if front else []) + [x for x in q if x["run"] != run] + ([] if front else [new])
    atomic_json(st.d / "queue.json", {"generated": now(), "items": q})
    st.release(run)
    print(f"parked {run}: end of the queue, pinned to {host}; runner pid there: {c.get('runner_pid')}")


def write_plan(cfg, test_queue=None):
    st = State(cfg)
    if test_queue:
        items = json.loads(Path(test_queue).read_text())
    else:
        sys.path.insert(0, str(REPORT))
        import plan
        items = plan.queue()
    old = {it["run"]: it for it in st.queue()}
    for it in items:
        bad = check_grids(cfg, it)
        if bad:
            raise SystemExit(f"plan: {it['run']} not in the campaign grids: {bad}")
    extra = [it for r, it in old.items() if r not in {x["run"] for x in items} and it.get("category") in ("refine", "survivor")
             and it.get("block") == "Q6"]                                       # keep the refinement rules' items only
    for it in extra:                                    # refinement items are plain-fluid M0 ones too: held like the rest
        if it["stratum"][0].startswith("M0") and not it.get("hold"):
            it["hold"] = "held 2026-12-12: plain Navier-Stokes (the user: only the AMT fluid matters); a hold, not an exclusion"
    parked = {r: it for r, it in old.items() if it.get("parked")}
    items = [x for x in items if x["run"] not in parked] + list(parked.values())  # parked runs stay at the end
    atomic_json(st.d / "queue.json", {"generated": now(), "campaign_sha256": cfg["_sha256"], "items": items + extra})
    print(f"queue: {len(items)} planned + {len(extra)} kept; {len(st.results())} results, {len(st.claims())} claims kept")


def start(cfg, host):
    D = data(cfg)
    (D / "loop").mkdir(parents=True, exist_ok=True)
    pidf = D / "loop" / f"loopd-{host}.pid"
    pid = read_json(pidf)
    if pid:
        try:
            os.kill(int(pid), 0)
            print(f"already running (pid {pid})")
            return 0
        except OSError:
            pass
    env = {**os.environ, "AMTFLOW_LOOP_CONFIG": cfg["_path"]}
    log = open(D / "loop" / f"loopd-{host}.log", "ab")
    p = subprocess.Popen(["bash", str(HERE / "loopd.sh"), host], stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                         env=env, start_new_session=True, cwd=str(CODE))
    pidf.write_text(str(p.pid))
    dl = D / "loop" / f"deadline-{host}.json"
    if not dl.exists() or os.environ.get("AMTFLOW_LOOP_NEW_DEADLINE"):
        hours = float(os.environ.get("AMTFLOW_LOOP_DEADLINE_H") or cfg["deadline_hours"])
        dl.write_text(json.dumps(now() + 3600 * hours))
    print(f"started {host} driver wrapper pid {p.pid}; log {D / 'loop' / f'loopd-{host}.log'}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    s = sub.add_parser("start")
    s.add_argument("host")
    s = sub.add_parser("stop")
    s.add_argument("--now", action="store_true")
    s.add_argument("--clear", action="store_true", help="remove STOP so drivers may start again")
    s = sub.add_parser("plan")
    s.add_argument("--test-queue")
    sub.add_parser("cycle")
    s = sub.add_parser("park")
    s.add_argument("run")
    s.add_argument("--front", action="store_true")
    s = sub.add_parser("driver")
    s.add_argument("host")
    s = sub.add_parser("rpc")
    s.add_argument("op")
    s = sub.add_parser("python", help="print HOST's Python (loopd.sh)")
    s.add_argument("host")
    a = ap.parse_args(argv)
    if a.cmd == "rpc":
        return rpc(a.op)
    cfg = load_config()
    if a.cmd in ("start", "driver") or (a.cmd == "stop" and a.clear):
        # The archived physical queue predates relativistic admission. Only
        # the isolated, synthetic loop harness may clear STOP or take work.
        if (cfg["runner"]["cmd"] != ["{python}", "{code}/proto/amtflow/loop/runner_stub.py"]
                or cfg["data"] not in ("~/amtflow-data-test", "~/amtflow-data-test-disk")):
            ap.error("legacy physical campaign retired; see .tasks/task-shatter-relativity.md")
    if a.cmd == "python":
        print(ex(cfg["hosts"][a.host]["python"]))
        return 0
    if a.cmd == "status":
        print_status(cfg)
    elif a.cmd == "start":
        return start(cfg, a.host)
    elif a.cmd == "stop":
        d = state_dir(cfg)
        d.mkdir(parents=True, exist_ok=True)
        if a.clear:
            for f in ("STOP", "STOP-NOW"):
                (d / f).unlink(missing_ok=True)
            print("STOP cleared")
        else:
            (d / "STOP").write_text(stamp())
            if a.now:
                (d / "STOP-NOW").write_text(stamp())
            print("STOP written; drivers exit after their current run" + (" (interrupted now, checkpointed)" if a.now else ""))
    elif a.cmd == "plan":
        write_plan(cfg, a.test_queue)
    elif a.cmd == "cycle":
        cycle(cfg)
    elif a.cmd == "park":
        park(cfg, a.run, a.front)
    elif a.cmd == "driver":
        return Driver(cfg, a.host).loop()
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
