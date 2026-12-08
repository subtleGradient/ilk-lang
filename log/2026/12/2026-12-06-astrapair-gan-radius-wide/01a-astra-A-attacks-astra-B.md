<!-- openai/gpt-6.2-astra#high · attack · ses_db2667880ffeP5h7HpgOjuFoTI · 119 s -->

The two panels answer different questions, and the plan keeps them separate. I would proceed to the freeze. The weakest part is the interpretation of the upstream funding rule, not the residual calculation.

**MINOR — A relative win on the light panel could buy the wrong follow-up.** I counted identities in the [coverage CSV](nuclear/atlas/charge-radii/coverage.csv) and [variant CSV](nuclear/atlas/charge-radii/upstream-radius-variants.csv), without comparing radii:

| Proposed mass bin | Published rms identities | Matched upstream identities | Descriptive upstream rows |
|---|---:|---:|---:|
| 1–4 | 5 | 5 | 14 |
| 5–20 | 27 | 8 | 14 |
| 21–60 | 97 | 0 | 0 |
| 61–120 | 227 | 0 | 0 |
| 121+ | 552 | 0 | 0 |

Every upstream comparison is therefore against an **extrapolation** by the plan’s own definition. Both methods could be unusable in absolute fm and upstream could still pass. Also, the ratio of two medians is not a median paired improvement: the identities supplying the two median values need not coincide. The label should be “passes a relative screen on 13 legacy cases,” not “20% better on a typical nucleus.” This is not blocking because the plan promises only an exploration. Make its first step a cheap batch *coverage audit*: identify a frozen route that actually emits additional compatible outputs without per-isotope design. If there is none, stop. The [script inventory, §C](nuclear/upstream/inventory-cb149d3.md) describes fixed suites without CLI arguments, not a chart-wide predictor. Replaying the same suite would buy no transfer evidence.

**MINOR — Make the freeze check survive the actual transport.** [census.py, lines 77–78](nuclear/atlas/charge-radii/census.py) overwrites both derived CSVs. [tools/ilk-remote, lines 75–79 and 122–133](tools/ilk-remote) excludes `.git`, resyncs with `--delete`, and does not fetch either CSV by default. Thus the example command verifies counts, not byte identity against the commit; a second wrapper invocation can overwrite the remote files one intended to check. Generate expected SHA-256s locally from `git show "$REV:$path"`, then regenerate **and verify** on tosh in the same invocation. Preserve the resulting receipt outside the resynced lane before scoring. The work itself is small and needs no GPU or upstream replay. I did not verify tosh reachability.

**MINOR — Test a wrong-column extraction, not just a wrong sign.** In the [Part I stdout, lines 24–25](nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out), two variants share each line, and their order switches from *bare/dressed* to *dressed/bare*. Line 38 contains two calculated quantities and two reference quantities. A scraper can produce plausible decimals and pass every row-count test while reversing variant labels or copying a comparator. Read the named `value` column from the frozen inventory; use stdout as provenance, not as an instruction to take the first number on a line. Freeze the rounding classification too: for example, the pinned [Module 04, lines 1389–1390](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py) explicitly formats the model radius to three decimals. No solver run is needed to establish that.

**What survives falsification.** The source CSV hash matches the stated digest. [OpenStax (2016), §10.1, Eq. 10.3](https://openstax.org/books/university-physics-volume-3/pages/10-1-properties-of-nuclei) actually gives approximately 1.2 fm for the radius coefficient of the volume model; the plan correctly owns the extra uniform-*charge* assumption rather than attributing an rms coefficient to the textbook. Keeping fit targets visible but outside the descriptive median addresses the main trust objection: a reader can see both what was fitted and what was scored. No residual comparison was performed.

VERDICT: NO-BLOCKING-OBJECTIONS
