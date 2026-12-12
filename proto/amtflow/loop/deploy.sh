#!/usr/bin/env bash
# deploy.sh [COMMIT]: put one commit's code on tosh and cake for the loop (run from gold; light).
#   ~/amtflow-loop/code-<sha>/ (git archive of proto/amtflow, proto/amtflow.ilk, proto/amtstream, ilk) and
#   ~/amtflow-loop/current -> it, plus ~/amtflow-loop/commit. Running drivers keep their code until restarted:
#   after a deploy, `loop.py stop` (they finish their run), then start them again (README.md "Start and restart").
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
C=$(git rev-parse --short "${1:-HEAD}")
# the solver's identity: every commit since its files last changed counts as the same solver (ACCEPT_COMMITS)
# cores.py is not listed: its tracker v2 is off unless AMTFLOW_TRACKER=v2, so the file's default behaviour is the pinned one
SOLVER=(proto/amtflow/run.py proto/amtflow/solver.py proto/amtflow/terms.py proto/amtflow/nucleon.py proto/amtflow/measure.py
        proto/amtflow/topo.py proto/amtflow/prov.py proto/amtflow/ref proto/amtflow/data proto/amtflow.ilk
        proto/amtstream/amtstream.py)
LAST=$(git log -1 --format=%h "$C" -- "${SOLVER[@]}")
ACCEPT=$(git log --format=%h "$LAST^..$C" | tr '\n' ' ')
# 2026-12-12 (no-fudge rule): the solver files changed (strict mode, floors gone). Runs made by the earlier solver stay valid for
# the loop and the report as historical runs (their run.json says solver_identity legacy-floors, or none); the legacy list is frozen:
ACCEPT="$ACCEPT $(cat "$(dirname "$0")/ACCEPT_LEGACY.txt" | tr '\n' ' ')"
echo "solver last changed in $LAST; accepted commits: $ACCEPT"
for H in tom@tosh lila@cake; do
  git archive --format=tar "$C" proto/amtflow proto/amtflow.ilk proto/amtstream ilk \
    | ssh "$H" "mkdir -p ~/amtflow-loop/code-$C && tar -x -C ~/amtflow-loop/code-$C && echo $ACCEPT > ~/amtflow-loop/code-$C/ACCEPT_COMMITS && ln -sfn code-$C ~/amtflow-loop/current && echo $C > ~/amtflow-loop/commit && echo \"$H: ~/amtflow-loop/current -> code-$C\""
done
