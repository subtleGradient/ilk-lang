"""colscale_record: `ilk check` then `ilk bounded` for colscale/aarch64, from colscale_bounded.result.json, in one remote run
(`ilk merge` takes a host's records only when its check is newer, so the two go together):

    tools/ilk-remote cake -- ilk-python proto/common.ilk/laws/colscale_record.py"""
import json
import subprocess
import sys

PKG = "proto/common.ilk"
ART = f"{PKG}/laws/colscale_bounded.result.json"
res = json.load(open(ART, encoding="utf-8"))
for argv in (["check", PKG, "--col", "colscale"],
             ["bounded", PKG, "--col", "colscale", "--tier", "aarch64", "--domain", res["domain"], "--count", str(res["cases"]),
              "--artifact", ART]):
    rc = subprocess.run([sys.executable, "ilk/ilk.py", *argv]).returncode
    if rc:
        sys.exit(rc)
