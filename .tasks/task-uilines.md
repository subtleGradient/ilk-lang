---
id: task-uilines
level: high
status: pending
blocked_by: ["task-uilines-research", "task-uilines-walk-a64", "task-uilines-host-headless", "task-uilines-native-host", "task-uilines-round5"]
---

# UI lines: a "JSX for machine code" that composes each platform's own controls

The question (2026-12-11, from Tom via the orchestrating session): a notation for native apps that use each
platform's own controls (AppKit, UIKit, Win32/WinUI, GTK, DOM, terminal), with logic and layout in one artifact
that tiny code, eventually machine code, can interpret; checkable by an agent without screenshots; writable by the
smallest models.

The research and the chosen notation are in [JSX for machine code](../proto/notes/jsx-for-machine-code.md); the lab
is [proto/notes/jsx-for-machine-code/](../proto/notes/jsx-for-machine-code/README.md).

**Progressive, the cheapest evidence first:** the walker as a machine-code cell (it is small and its law is the
existing cross-check), then the whole host headless in machine code (the headless host is just one more platform
table, so its transcripts are evidence about the machine code), then one real native host, then widen the notation
(dynamic shape, services) and test it again on the smallest models.

Done when a machine-code host runs the four reference apps headless with transcripts byte-equal to `tasks.py`'s, one
native host passes the same transcripts through its platform's accessibility API, and a fifth model round with the
widened notation is recorded.
