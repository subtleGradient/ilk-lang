---
id: task-cake-offline-metal-toolchain
level: low
status: pending
blocked_by: []
---

# Restore offline Metal compilation on `cake`

Reproduced over `ssh lila@cake` with Xcode 27.0 (`27A266a`) selected from
`/Applications/Xcode.app/Contents/Developer`. `xcrun --find metal` returns
the Xcode shim, but `xcrun --sdk macosx metal --version` says the Metal
Toolchain is missing. `xcrun` cannot find `metallib` either.

Install the matching Xcode component using the diagnostic's suggested
`xcodebuild -downloadComponent MetalToolchain`. If the installation needs
interactive approval, record that in the daily human-blocker checklist.

Done when the same SSH login can use `xcrun --sdk macosx metal` to compile
a small compute shader into `.air` and `xcrun --sdk macosx metallib` to link
it into a `.metallib`. Record the Xcode and SDK versions and the smoke-test
result. The existing Mayaz Metal tier compiles shaders at runtime; its
on-device evidence does not verify this offline toolchain.
