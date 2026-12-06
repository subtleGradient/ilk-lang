---
id: task-ddpm-package
level: medium
status: pending
blocked_by: ["task-ddpm-oracle", "task-ddpm-spec", "task-ddpm-c99", "task-ddpm-cpu-tiers", "task-ddpm-gpu-tiers", "task-ddpm-demo"]
---

# ddpm.ilk: oracle, contract, tiers, demo

Build in Mayaz's order: a trusted fp32 oracle and golden fixture first,
then the contract, then the complete c99 tier, then faster CPU and GPU
tiers, then the demo. Each tier inherits columns it does not override from
c99 and from the shared code.

Done when the low tasks are done, `ilk.py align proto/ddpm.ilk` is clean,
and the evidence in `proto/ledger.json` covers every verified tier. The
package README must say which tiers were verified on which hosts and which
were not run.
