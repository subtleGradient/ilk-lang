#!/bin/sh
# usage: fastsearch_env.sh THREADS script.py args...   (BLAS pinned; kernel gets THREADS)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export M05CORE_THREADS=$1; shift
exec ilk-python -u "$@"
