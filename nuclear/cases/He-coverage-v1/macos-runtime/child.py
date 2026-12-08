import errno
import hashlib
import json
import math
import os
from pathlib import Path
import socket
import sys

packet, catalogue, worktree = map(Path, sys.argv[1:])
raw = packet.read_bytes()
assert json.loads(raw)["value"] == math.floor(42.5)
print("packet", hashlib.sha256(raw).hexdigest(), flush=True)


def denied(label, operation):
    try:
        operation()
    except OSError as exc:
        if exc.errno not in (errno.EPERM, errno.EACCES):
            raise
        print(label, errno.errorcode[exc.errno], flush=True)
    else:
        raise RuntimeError(f"{label} permitted")


denied("catalogue", catalogue.read_bytes)
denied("worktree", worktree.read_bytes)
denied("write", lambda: packet.open("ab"))
denied("loopback bind", lambda: socket.socket().bind(("127.0.0.1", 0)))
denied("spawn", lambda: os.posix_spawn(sys.executable, [sys.executable, "-V"], {}))
