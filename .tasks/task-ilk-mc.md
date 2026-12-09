---
id: task-ilk-mc
level: medium
status: pending
blocked_by: ["task-ilk-mc-design", "task-ilk-mc-roundtrip", "task-ilk-mc-track", "task-ilk-mc-viewer", "task-ilk-mc-source", "task-ilk-mc-author", "task-ilk-mc-golf"]
---

# Make each cell's machine code the tracked source of truth

The user (2026-12-09): formalise and track the **generated machine code**, so
that no source language is load-bearing. C, assembly, or a new language
someone invents later are all welcome, and none is required. It should be
possible to throw away the C and the assembly and regenerate the least
unfit source that produces the same words.

So every cell gets a canonical text **listing** of its machine words,
committed to git:
- **For the machine, not for authoring.** Nobody writes it by hand. It is
  made to be read in diffs: side by side, two listings show exactly which
  instructions changed.
- **Exact round trip.** Words → listing → words is the identity, and is
  nearly instant. Every word has exactly one rendering, taken from its real
  encoding (no assembler aliases). A word outside the admitted encodings
  renders as raw hex, so every byte can be listed.
- **Dense.** Unicode and emoji glyphs encode the opcode and operand
  verbosity in the fewest tokens. Fewest is measured with real tokenizers,
  not assumed, because emoji often cost more tokens than ASCII.
- **An HTML subset with custom elements.** A browser shows colouring and
  richer views for free, while the CLI parses the subset deterministically
  without a browser. The format is existing HTML, not a new language.
- **Extension:** the last extension is the file format and the one before it
  names the subset, as with `.ilk.lean` (the user floated something like
  `.ilk.msc.htm`; [the design](task-ilk-mc-design.md) picks it).
- **Room for comments and proof annotations.** Proof annotations bind to
  instructions trivially here, because the listing *is* the instruction
  sequence.
- **Later, a language server and other tool integrations.**

Non-goal (user, 2026-12-09): using listings to decompile, lift or edit existing binaries or other projects. Listings are for new programs written this way. Anything we want from elsewhere is rebuilt from scratch, not lifted. The lister exists to render *our own* cells' words.

Done when every non-AMX aarch64 cell has a committed listing, `ilk` refuses a
build whose words differ from the committed listing (showing the listing
diff), the round trip is checked, and the listings open in a browser with the
custom-element viewer.
