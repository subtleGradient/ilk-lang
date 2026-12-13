"""Resolve a STORE3 key into a viewer archive directory (run.json + epoch.npz), whatever tier holds it.

T2 holds the epoch next to the T0 recipe: link both. T1 holds only a mesh preview and T0 only the recipe, so the
state is regenerated from the recipe alone (no reference frames, no source path) and must reproduce the receipt's
state digest before it is offered. Nothing in the store is modified. Same host/build only (RECORD3).
"""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1]/"amtflow"/"shatter")]
import reconstruct  # noqa: E402,F401  (path setup)
import record3  # noqa: E402
from store3 import state_digest  # noqa: E402


def resolve(store, key, dest, regenerate):
    """Write dest/{run.json,epoch.npz}; return {tier, how, state}. dest must not exist."""
    tier, _ = store.entries[key]
    recipe_dir = store.t0/key
    receipt = store.receipt(key)
    spec = record3.read_recipe(recipe_dir)
    if spec["sha256"] != receipt["recipe"]:
        raise ValueError("store recipe does not match its receipt")
    if tier == 2:
        dest.mkdir()
        (dest/"run.json").hardlink_to(recipe_dir/"run.json")
        (dest/"epoch.npz").hardlink_to(store.tiers[2]/key/"epoch.npz")
        how = "T2 epoch"
    else:
        frames = regenerate(recipe_dir)
        store.verify_replay(key, frames)   # raises on any mismatch with the receipt digest
        record3.record(dest, spec, frames)
        how = f"regenerated from the T0 recipe (entry is in T{tier})"
    frames = record3.load(dest)
    if state_digest(frames) != receipt["state"]:
        raise ValueError("resolved state does not match the store receipt")
    return dict(tier=tier, how=how, state=receipt["state"], recipe=spec["sha256"])
