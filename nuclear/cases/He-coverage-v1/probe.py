import errno
import socket
import sys
import time

if sys.argv[1] == "watchdog":
    print("armed", flush=True)
    time.sleep(20)
else:
    for path in sys.argv[1:]:
        try:
            open(path, "rb").close()
        except OSError as e:
            if e.errno not in (errno.ENOENT, errno.EACCES, errno.EPERM):
                raise
        else:
            raise RuntimeError("readable: " + path)
    try:
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
    except PermissionError:
        pass
    else:
        raise RuntimeError("network allowed")
    print("denied")
