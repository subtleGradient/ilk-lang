---
id: task-ilk-html-spec
level: medium
status: pending
blocked_by: ["task-ilk-html-spec-schema", "task-ilk-html-spec-viewer", "task-ilk-html-spec-migration"]
---

# Make `spec.ilk.html` the ILK package contract

Use one hand-editable HTML source for the checker and the human reader.
Represent columns and laws with custom elements such as `<ilk-column>` and
`<ilk-law>`, and reference `ilk/spec/ilk-elements.js` by relative path from a
module script tag. That entry point is where browser reading and editing
features can grow.

Done when all repository packages use the HTML contract, the CLI preserves
their existing semantics, and opening a spec via `file://` in a default
browser works without a server, build step, browser flags, or network.
The [ILK language server](task-ilk-html-spec-lsp.md) is a follow-up and does
not gate the format switch.
