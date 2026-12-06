---
id: task-mayaz-web-demo-apps
level: low
status: pending
blocked_by: ["task-mayaz-web-wasm"]
---

# Create multiple practical browser demos

Build at least two distinct interactive, browser-native Mayaz demos, such as
a question/context/choices decision playground and a support-ticket triage
tool adapted from the existing text demos. They must run real local inference
through the shared API, display probabilities and uncertainty, and make clear
that output is a draft for human review.

Show asset loading, progress, errors, current engine and fallback; allow
repeated decisions without reloading the model. Keep the page responsive
during loading and inference, handle user input safely, and provide accessible
controls. Document how to serve and use the demos, where assets come from,
what stays local, and any network requests needed for initial assets.

Done when both demos work in a real browser with the Wasm baseline and can
use other verified engines as they become available.
