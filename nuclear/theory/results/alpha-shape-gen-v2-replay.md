# V2 validation on exposed M05 cores

The [frozen v2 rule](alpha-shape-gen-search-rule-v2.md) requires the best
basin to recur at least three times across at least two independently seeded
families. Passing a local Euler-grid check alone supplies only an upper
bound. All model energies below are \(E_\mathrm{LOCV4}\) in MeV; a negative
energy difference favours v2. The [v1 replay](alpha-shape-gen-replay.md)
remains the historical comparison.

| Exposed core | Starts in best basin / tried | V2 best | Δ vs best v1 | Δ vs audit mesh | Verdict |
|---|---:|---:|---:|---:|---|
| [¹⁶O](alpha-shape-gen-v2-oxygen/checkpoint-08.json) | 8/8, all three families | −132.600757 | +0.0000005 | −0.171114 | Matches confirmed v1; no second basin observed |
| [²⁰Ne](alpha-shape-gen-v2-neon/checkpoint-08.json) | 8/8, all three families | −165.762191 | −0.000014 | −3.947525 | Matches confirmed v1; no second basin observed |
| [²⁴Mg](alpha-shape-gen-v2-magnesium/checkpoint-08.json) | 8/8, all three families | −200.646170 | −0.000081 | −13.335293 | Matches confirmed v1; no second basin observed |

## Cost by α count

Wall times are summed over completed start processes; fine checks are separate.
Peak memory is per process; it is not summed over starts.

| α count | Host / threads | Search wall (s) | Wall / start (s) | Fine check (s) | Search / fine peak (MiB) |
|---:|---|---:|---:|---:|---:|
| 4 | tosh / 3 | 86.1 | 10.8 | 1.8 | 98.1 / 95.3 |
| 5 | tosh / 3 | 805.8 | 100.7 | 4.2 | 130.2 / 95.3 |
| 6 | tosh / 3 | 3,032.7 | 379.1 | 0.1 | 131.2 / 79.2 |

## Silicon development test

[Starts 0–3](alpha-shape-gen-v2-silicon-seeds0-3.jsonl) took 3,379.7 s on
tosh (three threads; 131.2 MiB peak). Both vertex starts reached −245.422 MeV
without being seeded from the v1 result. The compact and mixed starts reached
−240.985 and −226.638 MeV. Four starts are not a frozen checkpoint, and two
hits in a single family are not confirmation.

Numerical comparisons use [the v2 reporting driver](../machines/alpha_shape_gen_v2_report.py).
No timing above was obtained on a forecast target.

## Kernel identity

The [`07f6c56` / `bcd87c1` refactor on cake](alpha-shape-gen-fast-cake-refactor.json)
passed all 22 original fidelity fixtures against M05 `03af72a` (maximum
relative error \(7.54\times10^{-10}\)). On the same machine it was bit-identical
to the previously qualified C build on all 22 fixture outputs and all four
accepted ³⁶Ar endpoints, including representative counts. Wall time 93.9 s,
peak 131.8 MiB. New SHA-256 identities:

- `ilk_proj__c99` library: `48503baa20192607c6d62ea06c0c6b29efbf43f3abe8eae008bafe0c8fe97ef4`
- Python binding: `512f20c89eb37676302a28bbb320f395ca0699589ece437b032d21dcf85cd007`

This qualifies the new cake build for v2; the older tosh panels retain their
recorded library and binding identities.
