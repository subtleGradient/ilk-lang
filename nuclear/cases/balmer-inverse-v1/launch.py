"""Controller sandbox: namespace, inherited hard limits and syscall denial on Linux x86-64."""
import base64
import ctypes
import errno
import os
from pathlib import Path
import resource
import signal
import subprocess
import sysconfig
import tempfile
import time


AS = 128 * 1024 * 1024
CPU = 2
WALL = 3


def seccomp_filter(file):
    lib = ctypes.CDLL("libseccomp.so.2")
    lib.seccomp_init.argtypes = [ctypes.c_uint32]
    lib.seccomp_init.restype = ctypes.c_void_p
    lib.seccomp_release.argtypes = [ctypes.c_void_p]
    lib.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
    lib.seccomp_rule_add.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint]
    lib.seccomp_export_bpf.argtypes = [ctypes.c_void_p, ctypes.c_int]
    ctx = lib.seccomp_init(0x7fff0000)  # SCMP_ACT_ALLOW
    if not ctx:
        raise RuntimeError("seccomp_init")
    try:
        for name in ("clone", "clone3", "fork", "vfork", "socket", "socketpair",
                     "setns", "unshare", "io_uring_setup", "ptrace"):
            nr = lib.seccomp_syscall_resolve_name(name.encode("ascii"))
            if nr < 0 or lib.seccomp_rule_add(ctx, 0x50000 | errno.EPERM, nr, 0):
                raise RuntimeError("cannot deny " + name)
        if lib.seccomp_export_bpf(ctx, file.fileno()):
            raise RuntimeError("cannot export seccomp filter")
        file.seek(0)
    finally:
        lib.seccomp_release(ctx)


def limits():
    resource.setrlimit(resource.RLIMIT_AS, (AS, AS))
    resource.setrlimit(resource.RLIMIT_CPU, (CPU, CPU))
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def sandbox(script, args, stdin, cpu, timeout=WALL):
    std = Path(sysconfig.get_path("stdlib"))
    # No home, /proc, synced tree, staging directory, oracle, batch/truth,
    # controller fd or host network. stdin is an anonymous pipe.
    cmd = ["/usr/bin/bwrap", "--unshare-all", "--die-with-parent", "--cap-drop", "ALL",
           "--clearenv", "--setenv", "LC_ALL", "C", "--ro-bind", "/usr", "/usr",
           "--ro-bind", "/lib", "/lib", "--ro-bind-try", "/lib64", "/lib64",
           "--dev", "/dev", "--tmpfs", "/tmp"]
    for hidden in (Path("/usr/local"), std/"site-packages", std/"dist-packages",
                   Path("/usr/lib/python3/dist-packages")):
        if hidden.is_dir():
            cmd.extend(("--tmpfs", str(hidden)))
    cmd.extend(("--dir", "/worker", "--ro-bind", str(script), "/worker/"+script.name,
                "--chdir", "/worker"))
    if os.sched_getaffinity(0) != {cpu}:
        raise RuntimeError("controller affinity differs from selected CPU")
    with tempfile.TemporaryFile() as filt:
        seccomp_filter(filt)
        cmd.extend(("--seccomp", str(filt.fileno()), "--", "/usr/bin/python3", "-I",
                    script.name, *args))
        before = resource.getrusage(resource.RUSAGE_CHILDREN)
        start = time.monotonic_ns()
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                             pass_fds=(filt.fileno(),), start_new_session=True, preexec_fn=limits)
        timeout_hit = False
        try:
            remaining = timeout - (time.monotonic_ns()-start)/1e9
            out, err = p.communicate(stdin, timeout=max(0., remaining))
        except subprocess.TimeoutExpired:
            timeout_hit = True
            os.killpg(p.pid, signal.SIGKILL)
            out, err = p.communicate()
        ns = time.monotonic_ns()-start
        after = resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu_s = (after.ru_utime-before.ru_utime) + (after.ru_stime-before.ru_stime)
    try:
        os.waitpid(p.pid, os.WNOHANG)
    except ChildProcessError:
        reaped = True
    else:
        reaped = False
    return dict(command=cmd, monotonic_ns=ns, child_cpu_s=cpu_s, exit=p.returncode,
                timeout=timeout_hit, reaped=reaped, within_limits=(
                    not timeout_hit and ns <= timeout * 1e9 and cpu_s <= CPU and reaped),
                stdout_b64=base64.b64encode(out).decode(), stderr_b64=base64.b64encode(err).decode())


PROBE = """\
import errno, json, os, resource, socket, sys, time
mode = sys.argv[1]
if mode == 'timeout':
    print('timeout probe started', flush=True)
    time.sleep(30)
elif mode == 'failure':
    print('retained failure', file=sys.stderr, flush=True)
    sys.exit(7)
else:
    def denied(fn):
        try:
            fn()
        except OSError as exc:
            return exc.errno == errno.EPERM
        return False
    def attempt_fork():
        pid = os.fork()
        if pid == 0:
            os._exit(0)
        os.waitpid(pid, 0)
    print(json.dumps(dict(socket_denied=denied(lambda: socket.socket(socket.AF_INET)),
                          fork_denied=denied(attempt_fork),
                          isolated=sys.flags.isolated == 1,
                          worker_files=os.listdir('/worker'),
                          controller_denied=all(not os.path.exists(p) for p in sys.argv[2:]),
                          cpus=sorted(os.sched_getaffinity(0)),
                          AS=resource.getrlimit(resource.RLIMIT_AS),
                          CPU=resource.getrlimit(resource.RLIMIT_CPU))))
"""
