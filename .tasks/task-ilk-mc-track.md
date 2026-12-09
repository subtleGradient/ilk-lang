---
id: task-ilk-mc-track
level: low
status: pending
blocked_by: ["task-ilk-mc-roundtrip"]
---

# Commit listings and refuse builds that drift from them

Commit listings for every non-AMX aarch64 cell, starting with `bias`. Make
`ilk check`, `ilk build` and `ilk prove` compare the built words with the
committed listing, and on a mismatch refuse with the listing diff. Provide an
explicit command that accepts a new listing (it regenerates the listing from
the build, and the change shows up in the git diff for review). Add a git
`diff` driver or attributes if that makes listing diffs clearer.

Done when an edit to `bias.s` that changes one instruction shows up as a
one-line listing diff, an edit that keeps the words identical (a comment, a
renamed label) changes nothing, and `ilk build` refuses an unaccepted drift.
