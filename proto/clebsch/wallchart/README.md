# Chart of the Nuclides wall poster

A printed-style wall chart, drawn live as SVG from [`nuclides.csv`](../../../nuclear/cards/data/measured/nuclides.csv). The server is one Bun TypeScript file, [`server.ts`](server.ts), with no npm dependencies.

```sh
cd proto/clebsch/wallchart
bun run start     # http://127.0.0.1:8793/
bun run snap      # one snapshot of every ink, then exit
```

## URLs

`/` is a page with ink links and click-to-zoom. `/chart.svg` is the poster itself. Both take:

| Query | Ink |
|---|---|
| `ink=halflife` (default) | greyscale poster: shade by half-life, dark = stable |
| `ink=ba` | measured binding energy per nucleon |
| `ink=residual&plate=<id>` | `<id>` from [`../print/plates/`](../print/plates/) minus measured B/A (default `semf`) |
| `ink=split` | dev / holdout / lockbox membership |

Data files are re-read when their mtime changes. A change to `server.ts` needs a restart.

## What is drawn

- Ground states from the table, except those marked `estimated_only`. Isomers are left out.
- Three bands, Z 0–39, 40–79 and 80–118. They step down the page by a stagger picked so the page is near 1.6:1. Cells are square. The insets are placed in the corners the bands leave empty.
- A bar across the top of a square means the nuclide occurs naturally. `#` marks an estimated half-life.
- Binding energy colours use AME2020 measured values only, with A ≥ 2.

## Held-out values

No ink prints a binding energy or residual for any cell. Split membership comes from [`judge.py`](../print/judge.py) (`load_reference`), and only card IDs and split names are passed back. The B/A and residual inks do **colour** holdout and lockbox cells by their value, as any measured chart does. The residual colour range is set from dev cells only. Do not use those two inks while choosing theory constants that must not see held-out cells.

An A-axis plate is drawn on the most-bound measured isobar of each A, the same projection the judge uses.

## Snapshots

At startup and every `SNAP_MINUTES`, the server hashes each ink's SVG. When a hash has changed, it writes `snapshots/<YYYYMMDD-HHMMSS>-<ink>[-<plate>].svg`, a PNG made with headless Chromium, and an entry in `snapshots/index.json`. The folder is gitignored.

| Variable | Default |
|---|---|
| `HOST`, `PORT` | `127.0.0.1`, `8793` |
| `SNAP_MINUTES` | `3` |
| `SNAP_PLATES` | `semf,ws4` (plates snapshotted with the residual ink) |
| `CHROMIUM` | `/usr/bin/chromium` |
