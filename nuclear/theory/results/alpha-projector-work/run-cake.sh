#!/bin/bash
# run args under the lane's numpy+scipy python (ilk-remote puts ilk-python on PATH) with time/peak RSS
ilk-python -c 'import sys, numpy, scipy; print("python", sys.version.split()[0], "numpy", numpy.__version__, "scipy", scipy.__version__)'
if [ "$(uname)" = Darwin ]; then /usr/bin/time -l ilk-python "$@"; else /usr/bin/env time -v ilk-python "$@" 2>&1 || ilk-python "$@"; fi
