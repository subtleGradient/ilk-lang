---
id: task-ilk-mc-import
level: low
status: pending
blocked_by: []
---

# Import source annotations into a listing, and list the aarch64 C cells

Two parts of [the listing design](../proto/notes/ilk-mc-listing-design.md) that
[task-ilk-mc-roundtrip](task-ilk-mc-roundtrip.md) did not need for its done-criteria:

1. **`//@` import (design section 7).** `ilk list` binds `//@ ...` and `/*@ ... @*/` comments in a `.s` or `.c`
   source to words with the DWARF line table (`ilk/a64cell.py` has the decoder and the rule) and inserts each one into
   the listing as an `<ilk-inv>`, `<ilk-region>` or `<ilk-note>`, unless the listing already has one of that name. When
   both exist and differ, the listing wins and `ilk list` names the conflict. Write the comment grammar down once (the
   `ilk.py` docstring or `ilk/mc/mclist.py`), then implement it.
2. **C cells in the `aarch64` tier** (`proto/dllm.ilk/impl/aarch64/*.c`): list them like assembly cells. Their words depend
   on the compiler and may hold relocations in a library, so decide what the listing records (the `-c` object's bytes
   or the library's) and write it into the design.

Done when a `//@` annotation in `bias.s` appears in a fresh `bias.ilk.a64.htm`, bound to the instruction the line
table puts it on, a conflicting listing annotation is reported, and the aarch64 `.c` cells either round-trip under a
written rule or the design says why they are out.
