# H-A6 numerical checker

From the repository root, run the synthetic suite with:

```sh
python3 -B -m unittest discover -s nuclear/cases/H-A6-replay-v1/check -v
```

Check one full evaluation with `python3 -B nuclear/cases/H-A6-replay-v1/check/check.py RUN.json FACTS.json`. The equivalent Python call is `evaluate(run, facts)`. The checker never loads a measurement, a solver, or a host receipt by itself. Supply a single sample object extracted from the worker; keep the scorer's facts file outside the method process.

`RUN.json` requires `method` (`C`, `U`, or `F`) and `hz`. All binary64 values are strings: a lossless C99 hex float (e.g. `"0x1.ep+5"`) or a 16-digit IEEE binary64 word, most significant digit first. Decimal, nonfinite, null and rounded hex literals are rejected.

F also requires:

- `extrap`: two serialized levels, rank 1 then rank 2.
- `grids`: one record per frozen `(L, den)` combination, where `den` is the inverse mesh spacing. Each requires integers `L`, `den`, `initial_lo_count`, `initial_hi_count` and the two ordered `ranks`. The initial counts must be `0` and `2`.
- Each rank requires `lo`, `hi`, `mid` and integer `elo_count`, `ehi_count`. The bracket must be a cell on the 38-halving lattice. The checker verifies the reported counts, geometry, convergence, extrapolation and conversion; it does not recompute a Sturm sweep.

Other run fields are ignored. Caller audits worker success, reference and input identity, flags, freeze, provenance, replay, gas, timing and host agreement separately.

For example, this **synthetic** C run and scorer-only facts produce a signed residual of `1` Hz. Neither file uses A6:

```json
{"method":"C","hz":"0x1.ep+5"}
```

```json
{
  "K":100, "uK":"0.01", "M":4, "uM":"0.001",
  "reference":"0.059", "uReference":"0.0001", "reference_unit":"kHz",
  "unit":"Hz", "observable":"1H-1S-2S-hyperfine-centroid",
  "authorized_inputs":true, "prereg":"intact", "replay":"verified"
}
```

`K` and `uK` are in Hz; `M` and `uM` are dimensionless and used only for C/F. `reference_unit` applies to **both** reference and standard uncertainty (`Hz` or `kHz`). Supply printed values as decimal strings or JSON numbers; Python callers should use integers, `Decimal` or strings. The 1 GHz budget and fidelity thresholds are fixed. For a real replay the caller must bind the printed inputs and uncertainties to `contract.md`; these arguments exist so the exact same checks can be run on synthetic data.

`unit`, `observable` and `authorized_inputs` are audited facts about the method. The centroid identifier means the full positive ordinary-frequency gap for the isolated, at-rest, zero-field neutral ¹H transition with the contract's normalized hyperfine weights. `authorized_inputs` attests that the method used **only** its allowed inputs. Missing facts cannot yield an accuracy pass. An explicit mismatch is `noncomparable`.

Output quantities (`model_hz`, `numerical_error_hz`, `signed_residual_hz`, `margin_hz`) are exact rational Hz as strings, or `null` when unavailable. `fidelity` checks the implementation against its own formula and, for F, the four grids. On fidelity failure `reason` names the failed check, and `accuracy` is `null` for an otherwise comparable run; the signed difference survives when meaningful. On a fidelity pass the checker scales prediction, reference, guarded margin and budget to a common integer denominator and calls `nuclear/policy/score.py`. Its accuracy statuses are `pass`, `miss`, `unresolved` and `invalid` (`prereg=violated` or `replay=broken`). No delivery or independent-prediction verdict follows. Read the JSON fields for the decision; a zero CLI exit means a record was emitted, including failed records.
