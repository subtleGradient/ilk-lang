---
id: task-ilk-mc-roundtrip
level: low
status: pending
blocked_by: ["task-ilk-mc-design", "task-lawdd-a64-semantics"]
---

# Lister and assembler: words ↔ listing, exactly

Implement both directions as [the listing design](../proto/notes/ilk-mc-listing-design.md)
specifies: `ilk list PKG [--col C] [--tier T]` writes listings from the
built object, and the reverse turns a listing back into words.

Done when the round trip is the identity on every non-AMX aarch64 cell and
on at least 1M random 32-bit words (unsupported words included). The
encoder agrees with the Lean decoder on every admitted encoding. Listing
and re-assembling a cell takes under 50 ms. Hand edits that break the
subset are rejected with file:line.
