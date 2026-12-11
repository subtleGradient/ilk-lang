---
id: task-tick-x64-listings
level: low
status: paused
blocked_by: []
---

> Paused (2026-12-11): the user paused all x86 work until it is actually needed. AArch64 on renegade comes first.
> Work so far is on branch `lane/tick-x64-listings` (`54267df`, unmerged): a 129-row table and an interpreter that has never run. Its Evidence
> there says where to pick up.

# Machine-code listings for x86-64

Today listings exist for AArch64 only ([design](../proto/notes/ilk-mc-listing-design.md), `ilk/mc/`). Add x86-64: `.ilk.x64.htm`, standard AT&T or
Intel spelling as GNU `objdump` prints it (choose one and say why), the same HTML, annotations, generators, `ilk fmt`, `ilk words`, viewer.

x86 instructions vary in length and one instruction has several encodings, so the hard part is keeping one word sequence ↔ one text: choose a
canonical encoding per spelling (what GNU `as` emits), and render other byte sequences as raw bytes. Table only the instructions `tick` needs plus
the everyday integer set, checked against GNU `as`, `objdump` and a million random byte strings round-tripped.

Done when round trip, assembler agreement and teaching errors hold as they do for AArch64, and a hand-written x86-64 `hello` program runs on tosh.
