# Outside repositories

Each folder here is someone else's repository, kept for reference: evidence, not code we ship. `asymmetric-tensor` is a subtree (`tools/subtree-pull`).
The others are gitignored clones listed with their pinned commit in `repos.tsv`; `tools/repos-pull` brings any missing one back at its pin,
`--update` moves to the branch tip and prints the new pin to commit. Cite the pinned commit wherever you use one. Don't edit them.
