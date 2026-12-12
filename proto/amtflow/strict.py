"""The no-fudge rule (Tom, 2026-12-12, binding): no floor, clamp, epsilon or flush that exists to keep an infinity, a
division by zero or an undefined law out of the arithmetic. Where a law is singular or undefined, the code takes an exact
branch that the source (TeX or Lean) justifies, or stops the run as UNRESOLVED with a diagnostic state, never counted as a
physical result. NaN stays NaN ("unknown"), an infinity stays an infinity.

STRICT is the default. AMTFLOW_LEGACY_FLOORS=1 restores the pre-rule arithmetic bit for bit, for replaying historical runs
only; every run records `solver_identity` ("strict-1" or "legacy-floors") in run.json, and a legacy-floors run is never a
verdict input. The audit is NO-FUDGE-AUDIT.md."""
import os

STRICT = os.environ.get("AMTFLOW_LEGACY_FLOORS") != "1"
IDENTITY = "strict-1" if STRICT else "legacy-floors"


class Unresolved(Exception):
    """The model is singular or undefined here. Carries the diagnostic state; run.py stops the run (exit 6), writes the
    receipt and closes the stream as `unresolved`."""

    def __init__(self, what, **state):
        super().__init__(what)
        self.what, self.state = what, state
