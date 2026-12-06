"""Use only pre-existing host facilities. A missing facility is a failed stage."""
import contextlib
import importlib.util
import json
import os
from pathlib import Path
import resource
import signal
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
LINUX = sys.platform == "linux"
MIB = 1024**2


def peak(who):
    return resource.getrusage(who).ru_maxrss * (1024 if LINUX else 1)


def child_limits():
    resource.setrlimit(resource.RLIMIT_CPU, (89, 89))
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    if LINUX:
        resource.setrlimit(resource.RLIMIT_AS, (128*MIB, 128*MIB))


@contextlib.contextmanager
def command(script, packet, args):
    if LINUX:
        path = HERE.parent / "balmer-inverse-v1/launch.py"
        spec = importlib.util.spec_from_file_location("linux_limits", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryFile() as filt:
            module.seccomp_filter(filt)
            cmd = ["/usr/bin/bwrap", "--unshare-all", "--die-with-parent", "--as-pid-1",
                   "--cap-drop", "ALL", "--ro-bind", "/usr", "/usr", "--ro-bind", "/lib", "/lib",
                   "--ro-bind-try", "/lib64", "/lib64", "--dev", "/dev", "--dir", "/worker",
                   "--dir", "/input", "--ro-bind", str(script), "/worker/run.py",
                   "--ro-bind", str(packet), "/input/packet.json", "--chdir", "/worker",
                   "--seccomp", str(filt.fileno()), "--", "/usr/bin/python3", "-I", "-B",
                   "-S", "/worker/run.py"]
            yield cmd + (args if args is not None else ["/input/packet.json"]), (filt.fileno(),)
    elif sys.platform == "darwin":
        python = Path(sys._base_executable).resolve()
        if not str(python).startswith(("/nix/store/", "/usr/bin/", "/Library/Developer/")):
            raise RuntimeError("unregistered Mac interpreter root")
        reads = " ".join('(subpath ' + json.dumps(s) + ')' for s in
                         ("/System", "/usr/lib", "/usr/share", "/Library/Developer", "/nix/store"))
        literals = " ".join('(literal ' + json.dumps(str(s)) + ')' for s in
                            (script, packet, python, "/dev/null", "/dev/urandom"))
        profile = f"""(version 1)(deny default)
            (allow file-read-metadata)(allow file-read* {reads} {literals})
            (allow process-exec (literal {json.dumps(str(python))}) (subpath "/nix/store"))
            (allow sysctl-read)(allow mach-lookup (global-name "com.apple.system.logger"))"""
        yield ["/usr/bin/sandbox-exec", "-p", profile, str(python), "-I", "-B", "-S",
               str(script), *(args if args is not None else [str(packet)])], ()
    else:
        raise RuntimeError("unsupported host")


def launch(script, packet, args, deadline):
    start = time.monotonic()
    with command(script, packet, args) as (cmd, fds):
        proc = subprocess.Popen(cmd, pass_fds=fds, start_new_session=True, cwd="/",
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, preexec_fn=child_limits,
                                env={"LC_ALL": "C", "OPENBLAS_NUM_THREADS": "1",
                                     "OMP_NUM_THREADS": "1"})
        timed_out = False
        try:
            out, err = proc.communicate(timeout=max(0, deadline-time.monotonic()))
        except subprocess.TimeoutExpired:
            timed_out = True
            os.killpg(proc.pid, signal.SIGKILL)
            out, err = proc.communicate()
    return dict(elapsed_s=time.monotonic()-start, exit=proc.returncode, timeout=timed_out,
                stdout=out.decode(), stderr=err.decode(errors="replace"),
                child_highwater_bytes=peak(resource.RUSAGE_CHILDREN))
