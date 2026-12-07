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
