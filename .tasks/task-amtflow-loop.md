---
id: task-amtflow-loop
level: low
status: in-progress
blocked_by: ["task-amtflow-amt-terms", "task-amtflow-fallback-report"]
---

# The control loop on tosh and cake

An unattended driver (systemd on tosh, launchd or nohup on cake) that runs the experiment queue, refines resolution and parameters within PREREG's rules, replaces synthetic products with real ones, updates the gap tracker, and aborts a path the moment it deviates from his calculated results (the tripwire idea), logging the receipt. It must run all night without an AI agent in the loop.

Done when a short dry run completes a full cycle on both hosts.
