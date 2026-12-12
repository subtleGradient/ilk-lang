---
id: task-uilines-native-host
level: low
status: pending
blocked_by: ["task-uilines-host-headless"]
---

# One real native host, checked through its accessibility API

Pick the cheapest platform to verify without pixels: GTK 4 on tosh (AT-SPI over D-Bus, headless under a virtual
display) or the DOM through wasm in a headless browser (the accessibility tree via CDP). Implement the six-entry
platform table for it, map the roles as [vocab.toml](../proto/notes/jsx-for-machine-code/vocab.toml) says, and drive
the four reference apps through the platform's own accessibility actions (press, set value, select), never by
coordinates.

Evidence: the snapshot read back from the accessibility tree equals the headless host's at every step of the four
transcripts. Correct the `native` and `a11y` columns of vocab.toml where the platform disagrees (they are asserted
from memory today) and note each correction there.

Done when the four transcripts pass on that platform, and the vocab.toml rows for it are marked checked.
