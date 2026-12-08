#!/bin/sh
# cake, <= 3 threads in total: three single-threaded processes.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 M04CORE_THREADS=1 M05CORE_THREADS=1
W=nuclear/theory/results/upstream-22b2b43-work
mkdir -p $W/out   # outputs were moved up into $W for the commit; *.log stayed on cake (timing tails only)
PY=${PY:-python3}
( /usr/bin/time -l $PY $W/replay04.py py $W/out/m04-py.txt > $W/out/m04-py.log 2>&1 ) &
( /usr/bin/time -l $PY $W/replay05.py $W/out/m05-c.txt > $W/out/m05-c.log 2>&1 ) &
( /usr/bin/time -l $PY $W/replay04.py c $W/out/m04-c.txt > $W/out/m04-c.log 2>&1 ;
  /usr/bin/time -l $PY $W/funcs04.py $W/out/funcs04.json > $W/out/funcs04.log 2>&1 ) &
wait
echo done
