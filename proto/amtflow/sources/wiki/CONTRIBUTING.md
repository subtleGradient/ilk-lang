# Leave a shorter path for the next reader

[Wiki](README.md) · [Source pins](../README.md) · [Repository rules](../../../../AGENTS.md#concrete-sources-required-for-every-subagent)

If you spent time finding a passage that the next person will need, leave the route here. A single well-placed link often suffices.

1. **Search by question and synonym first.** Extend the nearest page. Create a small page only for a distinct question that benefits from its own reading path.
2. **Read the original.** Explain the author’s starting object, conditions and conclusion in your own words. Link the precise TeX lines or named Lean declaration with its version and hypotheses. For a Master passage include the edition, section and PDF page. Keep unresolved interpretations visible.
3. **Make the link useful.** Say when to follow it and what mistake it prevents. Link back to the [index](README.md) and one neighboring question. Link *to* a new page from the index and the nearest existing page so it can be found from either direction.
4. **Keep the scope clear.** Label our reading questions separately. Keep experiments in their own records. If a later text changes a convention, preserve the earlier edition and point to both. A wiki entry does not lift the [source hold](../../../../.tasks/task-source-reset.md).
5. **Check before handing off.** Open the linked range and confirm that it contains the premise, not just the conclusion. Check relative paths, heading anchors, `tools/markdown-links --check` on the changed files and `git diff --check`. Report the page and original to the parent. If another worker owns the page, send them the proposed sentence and links instead of editing it concurrently.

## Small example

> **When a radius changes:** read [CM 225–235](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L225-L235) for the stream at a turning point, then [CM 564–569](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L564-L569) for the moving wall. Keep stream velocity separate from the rate of change of radius. See [wall motion](wall.md).

## Updating the section guides

Edit topic pages directly. The seven guides linked in [Browse by source](README.md#browse-by-source) are generated from [reading cues](../routes.txt) and the [Master register](../MASTER.md). Edit a cue by TeX heading line or Master section number, then run from the repository root:

```sh
python3 proto/amtflow/sources/index_sources.py --wiki
```

This works offline. It writes only the seven guides. [The generator](../index_sources.py) checks TeX identities and heading coverage before writing. If an edition changes, review the changed passages, their line links on topic pages, and the corresponding Lean declarations before updating the pins. Do not just replace a hash to make the check pass.
