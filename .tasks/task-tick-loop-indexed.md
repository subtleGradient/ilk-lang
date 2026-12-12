---
id: task-tick-loop-indexed
level: low
status: in-progress
blocked_by: ["task-tick-prove-cells"]
---

# Close tick's indexed ranges and literal preservation

Continue the [loop induction](../proto/tick.ilk/impl/aarch64/loop.ilk.lean) from the
[post-setup assumptions](../proto/tick.ilk/README.md#post-setup-proof-boundary-2026-12-12).
Check the event cursor (153), client indexing (163, 186, 202, 221) and tick scan
(296, 302, 304, 321) for every reachable access. Use the real guard flags and read results.
Keep the setup constants and image literals invariant across stores, calls and kernel replies.
In particular, `kernelReply` gives no frame for `other`: prove the accept flags and ADD event
contents before using a reply frame. Do not assume the reply leaves the image intact.

Done when `prefixRun` from setup suffices for the remaining mapped accesses and actual
`parseProgress` and `renderProgress` instances at 183 and 289, checked by both gates with ledger evidence.

## Evidence from `49185a4`

- `5041f38`, cake: `replyFrame` in the [loop binding](../proto/tick.ilk/laws/loop.aarch64.ilk.lean).
  From the live constants at the trap, reconstruct the request using the mandatory argument trail.
  For ADD, x14 is below 43064 and the low data word written at +1240 is exactly x2. For accept,
  x3 comes from the setup word at +1176. None of the twelve sites admits `other`. The length
  checks on wait/read and fixed clock range then bound kernel writes away from all constants.
