# Machine-code listing prototype and measurements

Evidence for [the listing design](../ilk-mc-listing-design.md) (2026-12-09). This is a prototype. The implementation is
[ilk/mc/mclist.py](../../../ilk/mc/mclist.py) with the shared table [ilk/mc/a64.toml](../../../ilk/mc/a64.toml)
([task-ilk-mc-roundtrip](../../../.tasks/task-ilk-mc-roundtrip.md)); `a64_proto.py` and `mclist_proto.py` are kept as the
record of what was measured, and `cells.json` is still the fixture of the eight cells' words that the tests use.
The prototype table was wider than Arm's in two places (`movz.w`/`movn.w`/`movk.w` ignored hw bit 1; `ld1`/`st1` took
any opcode); the real table fixes both.

| file | what | where to run |
|---|---|---|
| `a64_proto.py` | the 64 A64 encodings the eight non-AMX aarch64 cells use, as bit patterns; checks at load that entries are disjoint and that every non-fixed bit is rendered by exactly one field | anywhere (stdlib) |
| `mclist_proto.py` | words → `.ilk.a64.htm` listing → words, with the canonical-spelling check | anywhere (stdlib) |
| `extract.py` | assembles the 8 cells and 2 one-instruction mutants the way `ilk` does, and writes `cells.json` | an aarch64 host with binutils (gold is fine: light) |
| `cells.json` | words, code/data marks (`$x`/`$d`) and `objdump -d` lines | input |
| `make_sample.py` | writes [bias.ilk.a64.htm](../../mayaz.ilk/impl/aarch64/bias.ilk.a64.htm) with notes and annotations, then parses it back | anywhere (stdlib) |
| `make_toml.py` | one-off seed of [`ilk/mc/a64.toml`](../../../ilk/mc/a64.toml) from the table above; refuses to overwrite it | anywhere |
| `shoot.js` | the viewer in headless Chromium over `file://`, with no network: story, words, hover, branches, every listing in the repo, and a copied listing as plain text; writes `shots/`, exits 1 when something is wrong | tosh (`tools/ilk-remote tosh --fetch proto/notes/ilk-mc-listing/shots/ -- node proto/notes/ilk-mc-listing/shoot.js proto/notes/ilk-mc-listing/shots`) |
| `remote_check.sh` | the heavy checks of the listing tools: a million random words, the viewer, the Lean cross-check, `shoot.js` | tosh |
| `measure.py` | the token and diff table | tosh or cake (fetches the public tokenizer files; sends no repo content) |

```sh
python3 proto/notes/ilk-mc-listing/extract.py && python3 proto/notes/ilk-mc-listing/make_sample.py
tools/ilk-remote tosh --rm -- sh -c 'python3 -m venv /tmp/mcv && /tmp/mcv/bin/pip -q install tiktoken tokenizers \
    && /tmp/mcv/bin/python proto/notes/ilk-mc-listing/measure.py'
```

Checked on 2026-12-09:
- Each cell assembled alone has the same `.text` bytes as the published `libmayaz.so`/`libdllm.so`
  (`linux-aarch64-apple-amx-neon`).
- The decoded mnemonic family and registers agree with `objdump` on all 599 code words. The other 72 words are data.
- All 8 cells round-trip, as do 3 × 20,000 random words. That test found two bugs, both now fixed: reserved
  arrangements did not parse, and `adr` targets that are not word-aligned were given labels.
