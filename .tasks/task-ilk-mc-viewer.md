---
id: task-ilk-mc-viewer
level: low
status: pending
blocked_by: ["task-ilk-mc-design"]
---

# Custom-element viewer for listings

Write the module script [the listing design](../proto/notes/ilk-mc-listing-design.md)
names. Load it from a relative path first, then from a CDN pinned to a
release tag. It defines the custom elements. Start with colouring by
instruction class, labels and branches you can click, hover text showing
the conventional mnemonic and the raw hex, and annotations and notes shown
inline. With no script, the listing still reads as static HTML.

Done when `file://` opens the committed `bias` listing with the enhanced
view, both offline in a checkout and from a copied folder with no `ilk/`
next to it, with no server, no build step and no browser flags. A
screenshot goes in Evidence.
