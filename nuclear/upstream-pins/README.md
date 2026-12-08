# Pinned upstream files

`repos/asymmetric-tensor/` follows Binyamin's latest push (`22b2b43` since 2026-12-08). Our goldens, replays and
frozen calculators were built against `03af72a`, so they read that pin's files through
[`upstream_pin.py`](../theory/machines/upstream_pin.py):

```python
M05_PATH = upstream_pin.path("trefoil_05_supernucleon_periodic_ladder.py")   # 03af72a, sha256-checked
```

The helper returns the vendored file if it is still the pin. Otherwise it returns the copy in `03af72a/Nuclear Geometry/`.

- **Why copies are tracked.** `tools/ilk-remote` never sends `.git`, so cake and tosh can't run `git show`. Each copy
  is byte-identical to a blob already in history, so git stores it once and the copies add no repository size.
- **Regenerate and check.** `python3 nuclear/theory/machines/upstream_pin.py` regenerates the copies from git: blob
  id first, then `git show 39e97a1:<path>`. Add `--check` to verify them.
- **Which commit.** `39e97a1` is the last lane commit before the `22b2b43` subtree pull (old `4b3d387`), per
  [history-rewrite-2026-12-08](../decision-records/history-rewrite-2026-12-08.md).
- **`--ng` drivers.** For drivers that take a Nuclear Geometry directory (for example `trinucleon_ff*.py --ng`), pass
  `nuclear/upstream-pins/03af72a/Nuclear Geometry`. Its M01 and M03 are byte-identical to `d2bda8d`'s.

**Switched to the helper:**
- `m05final_common.py`, which serves `m05core` `setup()`/goldens and the M05 audit drivers
- `odd_spins.py`
- `proto/m04core.ilk/m04core.py`
- both `hooks.py`
- `nuclear/anytime/amt_chart.py`

**Not switched:**
- Frozen-by-hash calculators that hard-code the vendored path (`trinucleon_ff_locv.py` and the M04 state exporters
  that import it). They must not be edited; rerun them from a checkout of `39e97a1`, or with `--ng` where they take one.
- Drivers pinned to `01ada1f` or `d2bda8d` (`anchor_slater*`, `m05_crossing`, `gap-loop/*`, `np_sigma`). They were
  already off the vendored pin before today.
