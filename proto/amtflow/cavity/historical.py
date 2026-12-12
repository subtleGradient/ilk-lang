"""The frozen cavity receipts are inputs only. See ../STRICT-CROSS.md."""
import sys
from pathlib import Path

FROZEN = Path(__file__).resolve().parent / "receipts"
REPLAY = FROZEN / "diagnostic"
HOLD = "gated: historical cavity results are held; --regularized replays diagnostics only (STRICT-CROSS.md)"


def replay_args():
    """Require the choice before dispatch, including table-only jobs."""
    args = sys.argv[1:]
    if "--regularized" not in args:
        raise SystemExit(HOLD)
    args.remove("--regularized")
    print("Historical cavity diagnostic only; no physical verdict.", file=sys.stderr)
    REPLAY.mkdir(parents=True, exist_ok=True)
    return args
