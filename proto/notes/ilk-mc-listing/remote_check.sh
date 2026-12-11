#!/bin/sh
# The heavy listing checks, for tosh (never gold): tools/ilk-remote tosh --detach -- sh proto/notes/ilk-mc-listing/remote_check.sh
set -x
ILK_MC_RANDOM="${ILK_MC_RANDOM:-1000000}" python3 ilk/mc/test_mclist.py || exit 1
python3 ilk/mc/test_mc.py || exit 1
PATH="$HOME/.elan/bin:$PATH" python3 ilk/mc/leancheck.py --lean 300 | tail -3 || exit 1
node proto/notes/ilk-mc-listing/shoot.js proto/notes/ilk-mc-listing/shots || exit 1
find "$HOME" -maxdepth 4 -name 'ISA_A64*' -type d 2>/dev/null
