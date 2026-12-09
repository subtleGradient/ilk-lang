---
id: task-ilk-html-spec-schema
level: low
status: stale
blocked_by: []
---

> Stale (2026-12-09): superseded by [the multi-file layout](task-ilk-multifile.md); the user chose several files with their own extensions over one HTML contract.

# Define and parse the ILK HTML contract

Define a versioned HTML vocabulary for package metadata, imports, sections,
columns, signatures, intent, laws, evidence, budgets, capability limits,
and signature-less refinements of imported columns. For example:

```html
<ilk-column id="softmax">
  <ilk-signature><code>io s[M, ld] · out r[ld] · int M · int L · int ld</code></ilk-signature>
  <ilk-law><pre><code>s[:M, :L] = ...</code></pre></ilk-law>
</ilk-column>
```

Define which markup is semantic and how entity escaping, whitespace, and
multiline expressions are decoded. Keep arbitrary browser markup and
scripts out of the CLI's semantic input. Preserve the current sharing
semantics without settling their ratification.

Parse the HTML into the existing ILK package model without running a
browser. Keep source locations for diagnostics and later editor navigation.
Define deterministic discovery for legacy specs and for packages that
contain both filenames during migration; test the rule for direct loading
and sibling imports.

Done when representative legacy and HTML fixtures yield equivalent package
models, including an imported column with evidence/budget refinements and
a multiline law with `<` and `&`. Invalid contracts report the actual file
and source location. Document the format and include a working HTML fixture
for the viewer work.
