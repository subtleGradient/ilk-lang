---
id: task-amtflow-overnight
level: low
status: pending
blocked_by: ["task-amtflow-loop"]
---

# The overnight run

Run the loop through the night. Progressive refinement: coarse runs over many variants first, then resolution and ensembles on the contested ones. Scheduled check-ins re-plan the queue from the gap tracker, at low AI cost.

Done when the queue is exhausted or the night is over, with the gap tracker and verdict tables current.
