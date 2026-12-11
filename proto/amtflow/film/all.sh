#!/bin/sh
# everything that is left, in order (on tosh, detached): plates are reused, so it can be stopped and started again
set -e
m="python make.py"
$m plates && $m cut
for l in loop-fluid-vs-medium loop-proton-neutron loop-helium4; do $m loop $l; done
$m plates --tall && $m cut --tall
for l in loop-fluid-vs-medium loop-proton-neutron loop-helium4; do $m loop $l --tall; done
echo ALL DONE
