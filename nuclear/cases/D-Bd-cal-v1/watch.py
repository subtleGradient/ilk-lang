"""Hard POSIX watchdog outside the worker and its compiler/solver groups."""
import os
from pathlib import Path
import signal
import subprocess
import sys
import time


def kill_group(pgid):
    try:
        os.killpg(pgid,signal.SIGKILL)
    except ProcessLookupError:
        pass


def main():
    end = time.monotonic()+600
    rx, tx = os.pipe()
    os.set_blocking(rx, False)
    env = dict(os.environ,DBD_WATCH_FD=str(tx))
    p = subprocess.Popen([sys.executable,"-B",str(Path(__file__).with_name("worker.py")),*sys.argv[1:]],
                         start_new_session=True,env=env,pass_fds=(tx,))
    os.close(tx)
    active = set()

    def drain():
        # Atomic fixed-size messages from child-before-exec and worker-after-reap.
        try:
            while msg:=os.read(rx,8):
                value = int.from_bytes(msg,"big",signed=True)
                if value>0:
                    active.add(value)
                else:
                    active.discard(-value)
        except BlockingIOError:
            pass

    try:
        while time.monotonic()<end:
            drain()
            rc = p.poll()
            if rc is not None:
                return rc
            time.sleep(.025)
        return 124
    finally:
        if p.poll() is None:
            kill_group(p.pid)
            p.wait()
        drain()
        for pgid in active:
            kill_group(pgid)
        os.close(rx)


if __name__=="__main__":
    sys.exit(main())
