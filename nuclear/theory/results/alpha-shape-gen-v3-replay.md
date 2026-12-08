# V3 validation on exposed M05 cores

This applies the [frozen v3 rule](alpha-shape-gen-search-rule-v3.md) (commit `97842a2`; code `cd52512`) to the
exposed counts. v3 keeps v2's seeds, ladder, acceptance and confirmation, and changes only how each local fit
is computed. Energies are \(E_\mathrm{LOCV4}\) in MeV (UPSTREAM-EXACT objective, M05 `03af72a`; search numerics
OURS). Accepted energies and all fine checks are double-precision m05core runs. That build is qualified by the
receipts [cake](alpha-shape-gen-fast-cake-v3.json) and [tosh](alpha-shape-gen-fast-tosh-v3.json): binding
`4bde8ae7`, 22/22 fixtures bit-identical to the builds that produced the v2 receipts. A negative Δ favours v3.
The [v2 replay](alpha-shape-gen-v2-replay.md) is the comparison.

| Core | Starts in best basin / tried | V3 best | \(r_\mathrm{ch}\) (fm) | Δ vs v2 best | Next basin gap | Verdict |
|---|---:|---:|---:|---:|---:|---|
| [¹⁶O](alpha-shape-gen-v3-oxygen/checkpoint-08.json) | 8/8, all three families | −132.600768 | 2.56142 | −0.000011 | none observed | Pass: same membership as v2 |
| [²⁰Ne](alpha-shape-gen-v3-neon/checkpoint-08.json) | 8/8, all three families | −165.762192 | 2.87678 | −0.000002 | none observed | Pass: same membership as v2 |
| [²⁴Mg](alpha-shape-gen-v3-magnesium/checkpoint-08.json) | 8/8, all three families | −200.646236 | 2.98163 | −0.000066 | none observed | Pass: same membership as v2 |
| [²⁸Si](alpha-shape-gen-v3-silicon/checkpoint-08.json) | 5/8, vertex and mixed | −245.422513 | 3.07179 | −0.000204 | 4.248496 | Pass: same membership as v2 |
| [³²S](alpha-shape-gen-v3-sulfur/checkpoint-08.json) | 3/8, compact and mixed | −285.358428 | 3.09154 | +0.000038 | 5.716135 | Pass (≤ 0.01): same membership as v2 |
| [³⁶Ar](alpha-shape-gen-v3-argon/checkpoint-08.json) | 3/8, compact and vertex | −336.863527 | 3.10100 | −0.000648 | 20.564181 | Pass: same membership as v2 |

All six counts are restart-confirmed at the first eligible checkpoint, with the same agreeing starts as v2.
Per start, the largest endpoint difference from v2 is 0.0009 MeV, with one exception: ²⁸Si start 1 (compact
family). v3 reached −241.174 MeV there, the second basin that v2 start 5 also found; v2's start 1 stopped at
−240.985 MeV. That start is outside the best basin and changes no decision.
Every accepted fit passed the double gradient certificate; the largest was 0.0500 MeV/fm, against a limit of 0.05.

## Cost by α count

cake (M4), 4 starts at a time, 1 kernel thread each, engine `auto`: CPU adjoint below 8 α, then Metal-GPU
differences at orders ≥ 14. *Summed* adds the per-start process walls, like v2's column. *Elapsed* is the
panel's search wall clock (blocks of four concurrent starts). Fine checks are separate.

| α count | Host / engine | Summed search (s) | Per start (s) | Elapsed search (s) | Fine check (s) | Peak per process (MiB) | v2 per start (s) |
|---:|---|---:|---:|---:|---:|---:|---|
| 4 | cake / cpu | 23.4 | 2.9 | 10.1 | 1.0 | 135.9 | 10.8 (tosh/3) |
| 5 | cake / cpu | 97.1 | 12.1 | 34.2 | 1.0 | 317.3 | 100.7 (tosh/3) |
| 6 | cake / cpu | 272.9 | 34.1 | 98.4 | 2.6 | 304.0 | 379.1 (tosh/3) |
| 7 | cake / cpu | 759.5 | 94.9 | 230.9 | 0.4 | 337.8 | 844.9 (tosh/3); 199.6 (cake/6) |
| 8 | cake / cpu+gpu | 852.8 | 106.6 | 269.0 | 14.1 | 369.7 | 1,522.8 (tosh/3) |
| 9 | cake / cpu+gpu | 2,289.8 | 286.2 | 622.4 | 19.6 | 435.2 | 2,013.7 (cake/6) |

³⁶Ar is the like-for-like host comparison. v2 used 6 threads per start, one start at a time: 16,109 s of
search wall clock. v3 took 622 s elapsed, **26× faster**, with roughly the same number of cores in use.

## 10, 13 and 14 α: v3 fails its own certificate

These counts are replay-only: v2 has no checkpoint for them.

- **[⁴⁰Ca](alpha-shape-gen-v3-calcium/checkpoint-08.json) (10 α): unresolved, numerical failure.** This ran on
  the tosh GTX 1080 with the FP32 GPU gradient, 4 starts at a time with 2 kernel threads each: 2,226 s of
  elapsed search, and 7,392 s summed over the eight starts.
  - Start 4 (vertex) passed v2's acceptance at −349.855 MeV, but its double certificate was 0.061 MeV/fm,
    above the 0.05 limit.
  - The best checked energy, −396.112216 MeV (\(r_\mathrm{ch}=3.13909\) fm), has two members: starts 0 and 5.
  - Start 2 reached −396.108379 MeV, 0.0038 MeV higher, with a different shape. So even without the
    failure this would have needed more than 8 starts.

  Per the rule, the best energy is an upper bound only.
- **[⁵²Fe](alpha-shape-gen-v3-iron/) (13 α): stopped. The outcome was already fixed as unresolved
  (numerical failure).** It ran on the same tosh setup.
  - Six starts finished, taking 2,738–4,185 s each.
  - Starts 0 and 2 accepted at −440.11 MeV with certificates of 0.088 and 0.092 MeV/fm.
  - Starts 1, 3, 6 and 7 accepted at −503.040 MeV.
  - Two unfinished starts were already lower, at −507.38 MeV (orders 20 and 28).

  The job was killed when v4 replaced v3, and no checkpoint was pooled.
- **[⁵⁶Ni](alpha-shape-gen-v3-nickel/) (14 α): stopped.** This ran on cake with 4 starts at a time, using
  `auto` (Metal GPU at orders ≥ 14).
  - One start finished, start 3: 2,188 s, −528.462 MeV, certificate 0.022.
  - The others were still running after 2.5 h, at −542 to −544.5 MeV (orders 28–40).

  The job was killed when v4 replaced v3.

In every certificate failure, the fit had been found with FP32 GPU differences. The CPU-adjoint fits at
4–9 α all passed. This is the reason for the [v4 rule](alpha-shape-gen-search-rule-v4.md).
