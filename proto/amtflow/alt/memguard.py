"""Memory guard for the alternatives' runs (cake died of memory on 2026-12-11; macOS does not enforce ulimit -v).

`start()` runs a daemon thread that reads this process's resident memory (plus its children's, for a multiprocessing pool) every
2 s and ends the process tree with exit code 70 above ALT_MEM_GB (default 6). Pool workers start their own guard."""
import os
import signal
import subprocess
import sys
import threading
import time


def rss_gb(pids):
    try:
        out = subprocess.run(["ps", "-o", "rss=", "-p", ",".join(str(p) for p in pids)], capture_output=True, text=True, timeout=10).stdout
        return sum(int(x) for x in out.split()) / 1024 ** 2
    except Exception:  # noqa: BLE001
        return 0.0


def children(pid):
    try:
        out = subprocess.run(["pgrep", "-P", str(pid)], capture_output=True, text=True, timeout=10).stdout
        return [int(x) for x in out.split()]
    except Exception:  # noqa: BLE001
        return []


def start(limit_gb=None):
    lim = float(limit_gb or os.environ.get("ALT_MEM_GB", 6))
    me = os.getpid()

    def watch():
        while True:
            kids = children(me)
            g = rss_gb([me, *kids])
            if g > lim:
                sys.stderr.write(f"memguard: {g:.1f} GB > {lim} GB; ending pid {me} and {kids}\n")
                sys.stderr.flush()
                for k in kids:
                    try:
                        os.kill(k, signal.SIGKILL)
                    except OSError:
                        pass
                os._exit(70)
            time.sleep(2)

    threading.Thread(target=watch, daemon=True).start()
