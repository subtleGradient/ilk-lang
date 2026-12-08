#!/bin/sh
# usage: seedscreen.sh batch-args...   (tosh: NVRTC venv; cake: flake Python)
here=$(dirname "$0")
exec $here/gpu_proj_run.sh -u $here/seedscreen.py "$@"
