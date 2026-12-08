# V2 validation on exposed M05 cores

> **Handoff:** the lane is paused. Current state, what is validated, the next step and how to resume are in
> the [v4 replay](alpha-shape-gen-v4-replay.md#handoff-paused-2026-12-08).

The [frozen v2 rule](alpha-shape-gen-search-rule-v2.md) requires the best
basin to recur at least three times across at least two independently seeded
families. Passing a local Euler-grid check alone supplies only an upper
bound. All model energies below are \(E_\mathrm{LOCV4}\) in MeV; a negative
energy difference favours v2. The [v1 replay](alpha-shape-gen-replay.md)
remains the historical comparison.

The v2 rule is commit `5d58c8c` (`b1ce2c4` in receipts produced by drivers
synced before the [generated-papers history rewrite](../../decision-records/history-rewrite-2026-12-07.md)).
Both identify the same rule. The numerical receipts retain their original bytes.

| Exposed core | Starts in best basin / tried | V2 best | Δ vs best v1 | Δ vs audit mesh | Verdict |
|---|---:|---:|---:|---:|---|
| [¹⁶O](alpha-shape-gen-v2-oxygen/checkpoint-08.json) | 8/8, all three families | −132.600757 | +0.0000005 | −0.171114 | Matches confirmed v1; no second basin observed |
| [²⁰Ne](alpha-shape-gen-v2-neon/checkpoint-08.json) | 8/8, all three families | −165.762191 | −0.000014 | −3.947525 | Matches confirmed v1; no second basin observed |
| [²⁴Mg](alpha-shape-gen-v2-magnesium/checkpoint-08.json) | 8/8, all three families | −200.646170 | −0.000081 | −13.335293 | Matches confirmed v1; no second basin observed |
| [²⁸Si](alpha-shape-gen-v2-silicon/checkpoint-08.json) | 5/8, vertex and mixed | −245.422309 | −0.000134 | −16.617262 | Confirms v1's singleton; second basin 4.248405 MeV higher |
| [³²S](alpha-shape-gen-v2-sulfur/checkpoint-08.json) | 3/8, compact and mixed | −285.358466 | −0.000242 | −12.855769 | Confirms exploratory v1 energy; second basin 5.716068 MeV higher |
| [³⁶Ar](alpha-shape-gen-v2-argon/checkpoint-08.json) | 3/8, compact and vertex | −336.862879 | −0.000952 | −12.887385 | Matches v1's unconfirmed exploratory energy; second basin 20.563643 MeV higher |

## Cost by α count

Wall times are summed over completed start processes; fine checks are separate.
Peak memory is per process; it is not summed over starts.

| α count | Host / threads | Search wall (s) | Wall / start (s) | Fine check (s) | Search / fine peak (MiB) |
|---:|---|---:|---:|---:|---:|
| 4 | tosh / 3 | 86.1 | 10.8 | 1.8 | 98.1 / 95.3 |
| 5 | tosh / 3 | 805.8 | 100.7 | 4.2 | 130.2 / 95.3 |
| 6 | tosh / 3 | 3,032.7 | 379.1 | 0.1 | 131.2 / 79.2 |
| 7 | tosh / 3 (4 starts), cake / 6 (4 starts) | 3,379.7 + 798.5 | 844.9 tosh; 199.6 cake | 5.1 | 134.4 / 126.2 |
| 8 | tosh / 3 | 12,182.3 | 1,522.8 | 21.4 | 131.2 / 123.8 |
| 9 | cake / 6 | 16,109.3 | 2,013.7 (range 620.9–3,870.4) | 21.8 | 180.3 / 126.8 |

³⁶Ar ran on the [refactored cake build](alpha-shape-gen-fast-cake-refactor.json). Best start 2 gives
\(r_\mathrm{ch}=3.10110\) fm. Starts 1 and 5 reach the same basin within 0.0044 MeV. The other five
starts end at −316.30 MeV, which reproduces v1 seed zero, or at −307.90 MeV. Per-start cost varies
by a factor of 6.2 with the start (OURS, `alpha_shape_gen_v2_report.py`).

## ⁴⁰Ca: v2 stopped for cost

The 10 α panel ran on tosh with 5 kernel threads, alongside other workers'
jobs (load 10–12 on 8 cores). It started at 02:00 UTC on 2026-12-08 and was
killed at about 06:09 UTC, during start 0. By then
[start 0](alpha-shape-gen-v2-calcium/partial-000.jsonl) had finished two levels:

- order 10: 2,240 energies, 2,464 s, −396.576 MeV
- order 14: 532 energies, 2,160 s, −396.018 MeV

It then spent about 2.5 h at order 20 without finishing. At that rate the
eight-start checkpoint would need more than 30 h. The panel was stopped once
the [v3 rule](alpha-shape-gen-search-rule-v3.md), which changes only the
numerics, made it redundant. Stopping it also freed tosh for GPU work. The
partial is not an accepted endpoint, and v2 has **no** ⁴⁰Ca result.

## Silicon development test

[Starts 0–3](alpha-shape-gen-v2-silicon-seeds0-3.jsonl) took 3,379.7 s on
tosh (three threads; 131.2 MiB peak). Both vertex starts reached −245.422 MeV
without being seeded from the v1 result. The compact and mixed starts reached
−240.985 and −226.638 MeV. Four starts are not a frozen checkpoint, and two
hits in a single family did not confirm it. At the completed
[eight-start checkpoint](alpha-shape-gen-v2-silicon/checkpoint-08.json), all
four vertex starts (0, 2, 4, 6) and mixed start 7 reproduced the basin.
The best, start 4, gave \(r_\mathrm{ch}=3.07184\) fm. The mixed-family hit
was 0.000804 MeV above the best and passed the full shape test. Thus v2
resolved this exposed development case at its first eligible checkpoint.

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

The [refactored tosh build](alpha-shape-gen-fast-tosh-refactor.json) likewise
passed all 22 upstream fixtures (maximum relative error \(8.39\times10^{-11}\)).
Against its previous binary, every output was bit-identical on all 22
fixtures, **36 previously accepted v2 endpoints** (α counts 4–8) and **six
additional fine checks**. Wall time 201.3 s / 132.3 MiB. The new
`ilk_proj__x86_64_v3` library SHA-256 is
`120c1a687f44d86619f011a08fb5ef7194f5756a13398a21cd35414161408738`;
the Python binding hash is the same as cake's above. All earlier v2
validation endpoints on these hosts now either ran with the refactored
build or were replayed with it.
