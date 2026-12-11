---
id: task-lawdd-ratify-tool-v2
level: low
status: pending
blocked_by: ["task-lawdd-ratify-redteam"]
---

# Bring `ilk ratify` up to procedure v2

[`ilk/ratify.py`](../ilk/ratify.py) implements [the ratification procedure](../ilk/lean/RATIFY.md) v1
(`ratify.IMPLEMENTS = 1`). The procedure is v2 since the red-team round. Until the tool catches up it runs its v1
checks, says so, and ratifies nothing. Implement what the v2 entry of [RATIFY-LOG.md](../ilk/lean/RATIFY-LOG.md)
lists under "For the `ilk ratify` lane", and make the ladder real:

- A gate needs only its own artifacts. A law with nothing but `anchors.toml`, `scope.toml` and `xcheck.py` can run
  G1 and G3 and earn `cross-checked`; missing gates are listed, not fatal.
- An agent gate run inside one family is recorded `same-family`, which is not `pass`.
- The new checks of G1–G7, the three new artifacts (`scope-b.toml`, `reach.toml`, `reject.ilk.lean`), `history/`,
  the procedure hashes in the MANIFEST, and the rank-3 quotes in the summary.
- `ilk prove` splices `laws/<col>.<T>.ilk.lean` (`law_<T>`) after the cell's words.

Then set `IMPLEMENTS = 2`, point the tests back at the live files, and delete `ilk/fixtures/ratify-v1/`.

Done when `ilk ratify` on the test fixture earns `cross-checked` from G1 and G3 alone, refuses each v2 check when
its input is broken (with tests), and can stamp `ratified v2`. Run it on tosh or cake, never heavy on gold.
