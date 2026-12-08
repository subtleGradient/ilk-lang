#!/bin/bash
# run args under the lane's numpy+scipy python (ilk-remote puts ilk-python on PATH); 2 BLAS threads;
# report wall time and peak RSS
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-2} OPENBLAS_NUM_THREADS=${OPENBLAS_NUM_THREADS:-2} VECLIB_MAXIMUM_THREADS=${VECLIB_MAXIMUM_THREADS:-2} MKL_NUM_THREADS=${MKL_NUM_THREADS:-2}
ilk-python -c 'import sys, numpy, scipy; print("python", sys.version.split()[0], "numpy", numpy.__version__, "scipy", scipy.__version__)'
if [ "$(uname)" = Darwin ]; then /usr/bin/time -l ilk-python "$@"; elif [ -x /usr/bin/time ]; then /usr/bin/time -v ilk-python "$@"; else ilk-python "$@"; fi
