"""The no-fudge rule (Tom, 2026-12-12, binding): no floor, clamp, epsilon or flush that exists to keep an infinity, a
division by zero or an undefined law out of the arithmetic. Where a law is singular or undefined, the code takes an exact
branch that the source (TeX or Lean) justifies, or stops the run as UNRESOLVED with a diagnostic state, never counted as a
physical result. NaN stays NaN ("unknown"), an infinity stays an infinity.

STRICT is the default. AMTFLOW_LEGACY_FLOORS=1 restores the pre-rule arithmetic bit for bit, for replaying historical runs
only; every run records `solver_identity` in run.json. See NO-FUDGE-AUDIT.md and STRICT-CROSS.md."""
import os

STRICT = os.environ.get("AMTFLOW_LEGACY_FLOORS") != "1"
IDENTITY = "strict-2" if STRICT else "legacy-floors"


def compliance_divisor(u2, alpha):
    # Torch 2.7 CUDA scalar division multiplies by a rounded reciprocal: the
    # first float above alpha then looks exactly on the wall (STRICT-CROSS).
    # Keep the divisor in the field's precision on device. Preserve legacy replay.
    return u2.new_tensor(alpha) if STRICT and u2.is_cuda else alpha


class Unresolved(Exception):
    """The model is singular or undefined here. Carries the diagnostic state; run.py stops the run (exit 6), writes the
    receipt and closes the stream as `unresolved`."""

    def __init__(self, what, **state):
        super().__init__(what)
        self.what, self.state = what, state


def require_valid(quantity, field, valid, *, index="cell_index"):
    """Locate the first invalid value only on the failure path (including on Metal)."""
    if not bool(valid.all()):
        ix = tuple((~valid).cpu().nonzero()[0].tolist())
        raise Unresolved(f"{quantity} outside numerical domain", quantity=quantity,
                         value=str(field[ix].item()), **{index: list(ix)})
