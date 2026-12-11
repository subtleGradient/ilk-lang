#!/usr/bin/env bash
# deploy.sh [COMMIT]: put one commit's code on tosh and cake for the loop (run from gold; light).
#   ~/amtflow-loop/code-<sha>/ (git archive of proto/amtflow, proto/amtflow.ilk, proto/amtstream, ilk) and
#   ~/amtflow-loop/current -> it, plus ~/amtflow-loop/commit. Running drivers keep their code until restarted:
#   after a deploy, `loop.py stop` (they finish their run), then start them again (README.md "Start and restart").
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
C=$(git rev-parse --short "${1:-HEAD}")
for H in tom@tosh lila@cake; do
  git archive --format=tar "$C" proto/amtflow proto/amtflow.ilk proto/amtstream ilk \
    | ssh "$H" "mkdir -p ~/amtflow-loop/code-$C && tar -x -C ~/amtflow-loop/code-$C && ln -sfn code-$C ~/amtflow-loop/current && echo $C > ~/amtflow-loop/commit && echo \"$H: ~/amtflow-loop/current -> code-$C\""
done
