"""Run an agent for a provider that may see only the packet: the task, the card and the listing.

Three layers, each enough for most leaks on its own:
  1. a bubblewrap sandbox: no network, its own hostname, user `agent`, an empty home, no host environment, and only
     /usr (read-only), one packet and its checker, staged under a neutral path. There is nothing personal to read;
  2. an opencode config with one small agent: its own system prompt, four tools (read, edit, write, shell), no skills,
     no AGENTS.md, no MCP, no title agent;
  3. a relay outside the sandbox, the agent's only way out (a unix socket). It forwards POSTs to the one provider,
     drops every header but the content type, adds the API key itself (the sandbox never holds it), logs each request
     to WAVE/requests/<packet>.jsonl exactly as forwarded, and refuses with 403 any request that contains the
     user's name, login, host name, e-mail address or home path (`leak_words`, read from this host at run time).

The relay speaks the OpenAI chat-completions API only. See `run_wave.py --isolated`.
"""
import contextlib, getpass, http.client, http.server, json, os, pwd, re, shutil, socket, socketserver, subprocess, sys
import tempfile, threading, time, urllib.parse
from pathlib import Path

SYSTEM = "You are a coding agent. Use the tools to do the task in the current directory. Be brief."
PORT = 8099
OPENCODE = "/usr/lib/opencode/opencode"       # what Arch's /usr/bin/opencode wrapper runs

ENTRY = '''import os, socket, subprocess, sys, threading
def pump(a, b):
    try:
        while d := a.recv(65536):
            b.sendall(d)
    except OSError:
        pass
    try:
        b.shutdown(socket.SHUT_WR)
    except OSError:
        pass
def serve(s):
    while True:
        c, _ = s.accept()
        u = socket.socket(socket.AF_UNIX)
        u.connect("/run/relay.sock")
        threading.Thread(target=pump, args=(c, u), daemon=True).start()
        threading.Thread(target=pump, args=(u, c), daemon=True).start()
s = socket.create_server(("127.0.0.1", %d))
threading.Thread(target=serve, args=(s,), daemon=True).start()
sys.exit(subprocess.run(sys.argv[1:], stdin=subprocess.DEVNULL).returncode)
''' % PORT


def leak_words():
    """What identifies this user and host. Read here, never written into the repository."""
    me = pwd.getpwuid(os.getuid())
    words = {me.pw_name, getpass.getuser(), me.pw_dir, socket.gethostname(), socket.gethostname().split(".")[0]}
    words |= set(me.pw_gecos.replace(",", " ").split())
    for k in ("user.name", "user.email"):
        v = subprocess.run(["git", "config", "--global", k], capture_output=True, text=True).stdout.strip()
        words |= {v, *re.split(r"[\s@]+", v)}
    words |= {w for w in os.environ.get("GOLF_LEAK_WORDS", "").split(",")}
    return sorted(w for w in words if len(w) > 2 and w not in ("gmail.com",))


def leaks(text, words):
    return [w for w in words if re.search(rf"(?<![A-Za-z0-9]){re.escape(w)}(?![A-Za-z0-9])", text, re.I)]


class Relay(socketserver.ThreadingMixIn, socketserver.UnixStreamServer):
    daemon_threads = True

    def __init__(self, sock, base_url, key, logs, words):
        self.up, self.key, self.logs, self.words = urllib.parse.urlsplit(base_url.rstrip("/")), key, logs, words
        self.refused = {}                       # packet -> leaked words
        super().__init__(str(sock), Handler)


class Handler(http.server.BaseHTTPRequestHandler):
    def address_string(self):
        return "sandbox"

    def log_message(self, *a):
        pass

    def deny(self, code, msg):
        body = json.dumps({"error": {"message": msg}}).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.deny(404, "only POST /chat/completions is relayed")

    def do_POST(self):
        R = self.server
        m = re.fullmatch(r"/([\w.-]+)/v1/chat/completions", self.path)
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        self.close_connection = True
        if not m:
            return self.deny(404, "only POST /chat/completions is relayed")
        text = body.decode("utf-8", "replace")
        with contextlib.suppress(ValueError):           # undo JSON escapes, so that nothing hides behind t
            text += json.dumps(json.loads(text), ensure_ascii=False)
        bad = leaks(text, R.words)
        sent = {"Content-Type": "application/json", "Accept": "text/event-stream"}
        with open(R.logs / f"{m[1]}.jsonl", "a") as f:
            f.write(json.dumps(dict(t=round(time.time(), 2), refused=bad, path=R.up.path + "/chat/completions",
                                    headers_forwarded=sent | ({"Authorization": "(added by the relay)"} if R.key else {}),
                                    headers_dropped=dict(self.headers), body=body.decode("utf-8", "replace"))) + "\n")
        if bad:
            R.refused.setdefault(m[1], set()).update(bad)
            return self.deny(403, "refused by the local relay")
        C = http.client.HTTPSConnection if R.up.scheme == "https" else http.client.HTTPConnection
        c = C(R.up.netloc, timeout=300)
        try:
            c.request("POST", R.up.path + "/chat/completions", body,
                      sent | ({"Authorization": f"Bearer {R.key}"} if R.key else {}))
            r = c.getresponse()
            self.send_response(r.status)
            self.send_header("Content-Type", r.headers.get("Content-Type", "application/json"))
            if r.headers.get("Retry-After"):
                self.send_header("Retry-After", r.headers["Retry-After"])
            self.send_header("Connection", "close")
            self.end_headers()
            while d := r.read1(65536):
                self.wfile.write(d)
                self.wfile.flush()
        except (OSError, http.client.HTTPException) as ex:
            with contextlib.suppress(OSError):
                self.deny(502, f"the provider did not answer: {type(ex).__name__}")
        finally:
            c.close()


def config(packet, model):
    deny = [{"action": "*", "resource": "*", "effect": "deny"}]
    allow = [{"action": a, "resource": "*", "effect": "allow"} for a in ("read", "edit", "shell", "external_directory")]
    return {
        "$schema": "https://opencode.ai/config.json",
        "model": "golf/m", "default_agent": "golf", "snapshots": False,
        "plugins": ["-opencode.tools"],     # its worktree_remove tool is gated by `edit`, so no permission rule hides it
        "permissions": deny + allow,
        "agents": {"golf": {"mode": "primary", "system": SYSTEM, "permissions": deny + allow}}
        | {a: {"disabled": True} for a in ("build", "plan", "general", "explore", "title", "summary")},
        "providers": {"golf": {"name": "golf", "package": "@opencode/ai/providers/openai-compatible",
                               "settings": {"baseURL": f"http://127.0.0.1:{PORT}/{packet}/v1", "apiKey": "none"},
                               "models": {"m": {"modelID": model, "name": "m", "limit": {"context": 128000, "output": 16000}}}}},
    }


class Isolated:
    """with Isolated(root, base_url, key) as iso: iso.run(packet, model, prompt, stdout, timeout)"""

    def __init__(self, root, base_url, key):
        self.root, self.base_url, self.key = Path(root), base_url, key

    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="golf-", dir="/var/tmp")        # a neutral path: mountinfo shows it
        self.dir = Path(self.tmp.name)
        logs = self.root / "requests"
        logs.mkdir(exist_ok=True)
        self.words = leak_words()
        self.relay = Relay(self.dir / "relay.sock", self.base_url, self.key, logs, self.words)
        threading.Thread(target=self.relay.serve_forever, daemon=True).start()
        lab = self.dir / "lab"
        lab.mkdir()
        site = next(Path(sys.prefix if (Path(sys.prefix) / "pyvenv.cfg").exists() else VENV).glob("lib/python3*/site-packages"))
        shutil.copytree(site / "unicorn", lab / "unicorn", ignore=shutil.ignore_patterns("__pycache__"))
        (lab / "entry.py").write_text(ENTRY)
        etc = self.dir / "etc"
        etc.mkdir()
        (etc / "passwd").write_text("agent:x:1000:1000::/home/agent:/bin/sh\n")
        (etc / "group").write_text("agent:x:1000:\n")
        (etc / "hosts").write_text("127.0.0.1 localhost\n")
        return self

    def __exit__(self, *a):
        self.relay.shutdown()
        self.relay.server_close()
        self.tmp.cleanup()

    def run(self, packet, model, prompt, stdout, timeout):
        st = self.dir / "agents" / packet.name
        work, home = st / "work", st / "home"
        run, key = (packet / "check").read_text().split()[-2:]
        state = (packet / run).resolve().parent
        wp, ws = work / "wave/task", work / ".state"          # the same relative path to .state as in the wave
        shutil.copytree(packet, wp)
        shutil.copytree(state / key, ws / key)
        shutil.copy(state / "check.pyz", ws)
        (ws / "run").write_text('#!/bin/sh\nexec python3 /work/.state/check.pyz . "/work/.state/$1"\n')
        (ws / "run").chmod(0o755)
        (home / ".config/opencode").mkdir(parents=True)
        (home / ".config/opencode/opencode.json").write_text(json.dumps(config(packet.name, model)))
        env = {"HOME": "/home/agent", "USER": "agent", "PATH": "/usr/bin", "PYTHONPATH": "/lab", "SHELL": "/bin/sh", "LANG": "C.UTF-8",
               "PYTHONDONTWRITEBYTECODE": "1", "OPENCODE_DISABLE_AUTOUPDATE": "1", "OPENCODE_DISABLE_MODELS_FETCH": "1",
               "OPENCODE_DISABLE_CLAUDE_CODE": "1", "OPENCODE_DISABLE_PROJECT_CONFIG": "1"}
        cmd = ["bwrap", "--unshare-all", "--uid", "1000", "--gid", "1000", "--hostname", "sandbox", "--die-with-parent", "--new-session",
               "--clearenv", *(x for k, v in env.items() for x in ("--setenv", k, v)),
               "--ro-bind", "/usr", "/usr", *(x for d in ("/usr/local", "/usr/lib/firmware", "/usr/share/omarchy") if os.path.isdir(d) for x in ("--tmpfs", d)),
               "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib", "/lib",
               "--symlink", "usr/lib", "/lib64", "--proc", "/proc", "--ro-bind", "/dev/null", "/proc/cmdline", "--ro-bind", "/dev/null", "/proc/version", "--dev", "/dev", "--tmpfs", "/tmp", "--ro-bind", str(self.dir / "etc"), "/etc",
               "--ro-bind", str(self.dir / "lab"), "/lab", "--bind", str(home), "/home/agent", "--bind", str(work), "/work",
               "--bind", str(self.dir / "relay.sock"), "/run/relay.sock", "--chdir", "/work/wave/task",
               "python3", "/lab/entry.py", OPENCODE, "run", "--standalone", "--format", "json", "--agent", "golf", "-m", "golf/m", prompt]
        try:
            subprocess.run(cmd, stdout=stdout, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, timeout=timeout)
        finally:
            refused = sorted(self.relay.refused.pop(packet.name, ()))
            for f in () if refused else wp.iterdir():                      # bring back the listing and the check log, nothing else (and nothing at all from a refused run)
                if f.name.startswith("listing.") and f.is_file() and not f.is_symlink():
                    shutil.copy(f, packet / f.name)
            if not refused and (ws / key / "log.jsonl").is_file():
                shutil.copy(ws / key / "log.jsonl", state / key / "log.jsonl")
            shutil.rmtree(st, ignore_errors=True)
        return refused


VENV = Path(os.environ.get("MCGOLF_VENV", Path.home() / ".cache/ilk-mc-golf/venv"))
