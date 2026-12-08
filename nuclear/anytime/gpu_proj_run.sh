#!/usr/bin/env bash
# Run a gpu_proj script on a lane host with pinned BLAS; tosh uses the NVRTC venv, cake the flake Python.
set -e
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
V=$HOME/ilk-lanes/.venv-gpuproj/bin/python
if [ -x "$V" ]; then exec "$V" "$@"; else exec ilk-python "$@"; fi
