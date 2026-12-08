# Edge cases for Binyamin

**Division of labour (Tom, 2026-12-07).** Our R&D team goes wide with what the theory already has:
general cases, chart coverage, code performance, comparators, papers. Weird edge cases that need
real physics insight go to Binyamin as GitHub issues, so he can dig deep at his own pace. The
expectation is a series of small breakthroughs that improve the whole model.

## What counts as an edge case for him

A specific, reproducible place where the theory's own code (at a stated pin) disagrees with
measurement or with itself, *and* resolving it needs a physics decision only the author can make:
which reading, which missing term, which intended operator. Engineering problems (convergence,
speed, bookkeeping) and our own extensions stay in our task graph.

## Issue format (one edge case per issue, title starts "Edge case:")

1. **What holds up:** one or two lines on the result that worked.
2. **The edge case:** numbers against measurement, with sources, the pin, and file:line.
3. **Reproduce:** one command plus the results file in our repo (public:
   `subtleGradient/ilk-lang`, branch `backup/nuclear-wip`). His AI cannot fetch our repo, so put
   the essential numbers in the issue itself.
4. **The question:** the smallest decision we need from him.
5. **What we do meanwhile:** e.g. preregister both readings as labelled variants. Nothing waits
   on him.

The tone is curious and concise. Lead with what held up; gaps are milestones, not verdicts.

## Index

| File | Issue | Status |
|---|---|---|
| [LOCV correlated states](locv-correlated-states.md) | [#111 comment](https://github.com/lilalittle/asymmetric-tensor/issues/111#issuecomment-7491709481) | commented 2026-12-07 |
| [¹⁴C GT hindrance](c14-gt-hindrance.md) | [#113](https://github.com/lilalittle/asymmetric-tensor/issues/113) | posted 2026-12-07; answered 2026-12-08 ([replies](../theory/upstream-replies-2026-12-08.md)) |
| [M04 Hoyle and ¹³C thresholds](m04-thresholds.md) | [#105 audit comment](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7488724074) | already reported; changed in `22b2b43` (Hoyle Ex 8.371, ¹³C S_n +2.516; [impact](../theory/results/upstream-22b2b43-impact.md)) |
| [Single-particle spectrum](single-particle-spectrum.md) | [#108 comment](https://github.com/lilalittle/asymmetric-tensor/issues/108#issuecomment-7491709425) | commented 2026-12-07 |
| [Tritium β Σ](tritium-beta-sigma.md) | [#114](https://github.com/lilalittle/asymmetric-tensor/issues/114) | posted 2026-12-07; answered 2026-12-08, rule in `22b2b43` ([replies](../theory/upstream-replies-2026-12-08.md)) |
| [Odd-parent α hindrance](alpha-odd-hindrance.md) | [#107 comment](https://github.com/lilalittle/asymmetric-tensor/issues/107#issuecomment-7491709357) | commented 2026-12-07 |
| [A=7 mirror lines](a7-mirror-lines.md) | [#110 replay comment](https://github.com/lilalittle/asymmetric-tensor/issues/110#issuecomment-7478254392) | already asked |
| [Free α shapes](free-alpha-shapes.md) | [#105 comment](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7491709415) | commented 2026-12-07 |
| [Heavy-anchor stress response](heavy-anchor-stress.md) | [#105 comment](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7497986637) | commented 2026-12-07 |
| [M04 AMT charge-operator basis](m04-be2-amt-basis.md) | [#115](https://github.com/lilalittle/asymmetric-tensor/issues/115) | posted 2026-12-07; answered and fixed in `22b2b43` (2026-12-08) |
| [M05 unit P_tan step](m05-unit-ptan-step.md) | — | draft 2026-12-08 (`22b2b43`), not posted |
