# Pinned light-nucleus replay inventory

[Observations](observations.csv) contains 124 printed model values for 15 `(Z,A)` keys, including the free neutron. Join to the [ground-state census](../ground-states.csv) on `(Z,A)` for **identity only**. Distinguish `state`, `final_state`, `observable`, `unit`, `approximation` and `variant` before matching quantities. `_1`, `_2` index states within a spin/parity; `ground_Jpi` describes the ground state, not necessarily the initial state. The ordinary ¹⁴N `1+_2` mapping is the author's trans-doorway assignment; only the section 20 variant uses orthogonal states of one matrix. For ⁸Be `ground_resonance` identifies the physical counterpart: some model variants bind it instead. In section 19 the `Ex` entries explicitly use resonance references, not necessarily the adjacent `E0`.

Every row points to a repo-relative, one-based stdout line in the [cb149d3 replay](../../upstream/replay/cb149d3/cake/). The adjacent `.receipt.txt` with the same stem identifies the upstream script, SHA-256, runtime, host and exit status. Values retain printed precision. `upstream_reference` is the author's comparison on that line, **not an independently verified measurement**; blank means none transcribed. Repeated values, operator alternatives and reused comparison values are not independent evidence. Rounded restatements within a summary are not additional results.

| `comparison_admissibility` | Use |
|---|---|
| `descriptive` | Match the same physical quantity and model variant for inspection. No blinded validation established. |
| `fit_target` | Calibration or cross-check against that same target. |
| `input_dependent` | Inspect conditional on the named empirical input or fixed energy reference. |
| `model_reference` | Internal model comparator, not a separate primary result. |
| `proxy_reference` | Upstream lists a radius comparator for the ⁸Be resonance; no measured charge-radius provenance established here. |

Signed nuclear ground energies are neither positive binding energies nor atomic masses. `mean_square_charge_radius` is signed and in fm²; it is not an rms radius. Level spacings differ from recoil-corrected laboratory photon energies. The only lifetime here is the **mean lifetime** of the excited ⁷Li state; both rates use an empirical photon energy. There is no printed ground-state half-life or absolute atomic mass to join. No conversion or residual scoring was performed.

The [exceptions](exceptions.csv) record the failed draft run and unavailable photon lines. Numerical misses remain in the main table, including the Part I ⁴He energy, ordinary ¹²C rotor and section 20 ¹⁴N line. Static potential minima, geometric distances and breakup comparisons are not substitutes for ground energies, charge radii or level spacings. For calibration history, basis changes and the fixed Hoyle reference see the [light-results audit](../../upstream/history-light-results.md).
