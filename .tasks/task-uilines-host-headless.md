---
id: task-uilines-host-headless
level: low
status: pending
blocked_by: ["task-uilines-walk-a64"]
---

# The UI-lines host in machine code, headless

Resolve, create and run as in [the note](../proto/notes/jsx-for-machine-code.md) §7.2: intern names, compile the
canonical actions to 4-word ops, build the state → nodes reverse map, call a six-entry platform table. The first
table is the headless one (record calls; answer `snapshot`). Input is the canonical wire (`ui.rows`), so the
tolerant reader stays in the Python checker for now; say so in the package README.

Evidence: the golden transcripts in `ref/*.transcript.txt` reproduced byte for byte by driving the machine-code host
with the same scripts; random act sequences compared with `ui.Host` (the act law); a mutant run.

Done when all four reference transcripts match on one AArch64 platform and the act law holds on a stated number of
random sequences.
