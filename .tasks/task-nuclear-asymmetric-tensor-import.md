---
id: task-nuclear-asymmetric-tensor-import
level: low
status: done
blocked_by: []
---

# Vendor asymmetric-tensor as a squashed Git subtree

Imported `lilalittle/asymmetric-tensor` (`main`) into
[`repos/asymmetric-tensor/`](../repos/asymmetric-tensor/) at
`cb149d3ba7d35b41749ba769be4ae56bf76b13db` in merge `b34f170`.

Use the exact subtree revision in each solution receipt. Review the upstream
README's distinction between formal results and physical claims, and cite
the specific equation, proof, or script used from that snapshot.

## Evidence

On gold, `git rev-parse b34f170:repos/asymmetric-tensor 'cb149d3^{tree}'`
returned `4afb16961b8c082217a2105510c90262cc8bc553` for both trees. The
subsequent manual update in `37cc9ff` does not change which source the
earlier inventory and replay use.
