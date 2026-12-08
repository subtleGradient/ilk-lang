"""Run only with cake's ilk-python. The child receives synthetic files."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
root = Path(os.__file__).resolve().parents[2]
python = root / "bin" / f"python{sys.version_info.major}.{sys.version_info.minor}"
assert sys.platform == "darwin" and root.parent == Path("/nix/store")
print("python", python, hashlib.sha256(python.read_bytes()).hexdigest(), flush=True)
with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp).resolve()
    script = folder / "probe.py"
    shutil.copyfile(HERE / "child.py", script)
    packet = folder / "packet.json"
    packet.write_text('{"value": 42}\n')
    catalogue = folder / "catalogue"
    catalogue.write_text("denial fixture")
    params = dict(PYTHON=python, LIB=root / "lib", SCRIPT=script, PACKET=packet)
    cmd = ["/usr/bin/sandbox-exec"]
    for key, value in params.items():
        cmd.extend(["-D", f"{key}={value}"])
    cmd.extend(["-f", HERE / "runtime.sb", python, "-I", "-B", "-S", script,
                packet, catalogue, HERE / "child.py"])
    result = subprocess.run(cmd, cwd="/", env={"LC_ALL": "C", "OPENBLAS_NUM_THREADS": "1",
                                              "OMP_NUM_THREADS": "1"},
                            stdin=subprocess.DEVNULL, timeout=5)
    print("exit", result.returncode)
    sys.exit(result.returncode != 0)
