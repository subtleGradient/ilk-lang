---
id: task-flight-npm
level: low
status: paused
blocked_by: ["task-flight-prove", "task-flight-bench"]
---

> Paused (2026-12-11): the user plans to publish to npm "someday but not yet". Don't start it, and don't publish anything, until the user resumes it.

# Publish the machine-code Flight encoder to npm

The user (2026-12-11): "publish this machine code flight stuff to npm someday but not yet".

When resumed, decide with the user before anything goes out: the package name and scope, the licence (React is MIT; ours isn't chosen), what ships (the
WebAssembly module first, native AArch64 and x86-64 builds as optional packages per platform), and how the shipped bytes are tied to the proved and
checked ones, so that a user can verify the build. Publishing is outward-facing and hard to undo: the user approves each release.

Until then, keep it publishable: no dependency on anything that can't be shipped, and a README that would make sense to a stranger.
