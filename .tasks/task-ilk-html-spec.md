---
id: task-ilk-html-spec
level: medium
status: pending
blocked_by: ["task-ilk-html-spec-schema", "task-ilk-html-spec-viewer", "task-ilk-html-spec-migration"]
---

# Make `spec.ilk.html` the ILK package contract

Use one hand-editable HTML source for the checker and the human reader.
Represent columns and laws with custom elements such as `<ilk-column>` and
`<ilk-law>`, and load `ilk/spec/ilk-elements.js` from a relative path first,
with a CDN fallback pinned to a GitHub release tag. That shared entry point
is where browser reading and editing features can grow.

Done when all repository packages use the HTML contract, the CLI preserves
their existing semantics, and `file://` gives the enhanced viewer both
offline in a checkout and online from a relocated `.ilk` folder with no
local `ilk/` directory. Neither case requires a server, build step, or
browser flags. A relocated spec is still readable offline as static HTML.
The [ILK language server](task-ilk-html-spec-lsp.md) is a follow-up and does
not gate the format switch.
