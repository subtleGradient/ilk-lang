# Chart of the Nuclides wall poster

A wall chart of the nuclides, drawn live as SVG from our data, with an interactive page around it. It is Bun TypeScript with no npm dependencies. **UNRATIFIED** (lane/continuum, 2026-12-08).

```sh
cd proto/clebsch/wallchart
bun run start            # http://127.0.0.1:8793/
bun run snap             # one snapshot of every ink, then exit
bun run export [DIR]     # static copy of the site (default ./export, about 90 MB)
bun run check [URL]      # headless-Chromium test of the interactive page (needs a running server)
```

| File | What |
|---|---|
| [`data.ts`](data.ts) | everything that is read, cached by file mtime |
| [`cell.ts`](cell.ts) | one square: colours, shape glyphs, badges, γ strip |
| [`poster.ts`](poster.ts) | the bands, KEY, Parts A–C, inset placement and the hit map |
| [`pages.ts`](pages.ts) | the canvas page and the nuclide pages |
| [`server.ts`](server.ts) | routes, snapshots, export |
| [`check.ts`](check.ts) | browser test: click, permalinks, page zoom, phone pinch, drag and tap |

## Service on gold

The poster runs as the user service [`wallchart.service`](wallchart.service), on loopback and gold's tailnet address only: <http://gold.tailb4944b.ts.net:8793/>. It does not use `tailscale serve` or funnel.

```sh
cp proto/clebsch/wallchart/wallchart.service ~/.config/systemd/user/clebsch-wallchart.service
systemctl --user daemon-reload && systemctl --user enable --now clebsch-wallchart
systemctl --user restart clebsch-wallchart     # after a code change
journalctl --user -u clebsch-wallchart -f
```

The unit holds this worktree's path and bun's path, so edit both if either moves. Lingering was **off** when it was installed: the service stops when the user logs out and starts again at the next login. `loginctl enable-linger` would change that.

## URLs

| Address | What |
|---|---|
| `/` | the poster as a canvas, with the side panel. `?ink=` picks the ink; `#nuc-26-30` is the selection |
| `/nuclide/<id>/` | one nuclide, standalone. `/nuclide/56Fe`, `Fe56` and `Fe-56` redirect to it |
| `/chart.svg?ink=…` or `/chart-<ink>.svg` | the poster alone (`chart-residual-<plate>.svg`) |
| `/paper/<id>.txt` | the paper from [nuclear/papers](../../../nuclear/papers/README.md), if the file exists here |

| `ink` | Colour of a square |
|---|---|
| `colour` (default) | main decay mode; lightness = log half-life; black = stable |
| `halflife` | greyscale edition |
| `ba` | measured binding energy per nucleon |
| `residual&plate=<id>` | `<id>` from [the plates](../print/plates/) minus measured B/A |
| `split` | dev / holdout / lockbox membership |
| `confidence` | tier of the shape |
| `gamma` | pale decay colour, γ strips enlarged in place of shapes |

## The interactive page

It behaves like a zoomable PDF. The canvas is the SVG at a fixed natural size (9986 × 6232 CSS px, so a square is 80 px). Panning and zooming are the browser's own: scrollbars, page zoom and pinch. Nothing reflows. A click is looked up in a table of square positions, so the page does not hold the SVG's elements in its DOM.

- The panel keeps one size on screen. It undoes pinch zoom with `visualViewport` and desktop page zoom with `devicePixelRatio`. A zoom already set at load is guessed from the window widths; if the guess is wrong the panel is only a different size.
- On touch screens the panel is a collapsible bottom sheet.
- Chrome will not zoom out past 0.1. A phone therefore lays the canvas out at ten screen widths (3900 px on a 390 px phone) so that the whole poster fits. It is the same vector drawing.
- Tested only in Chromium (headless, with phone emulation). It has not been tried on a real phone, Safari or Firefox.

## What is drawn

- Ground states in [`nuclides.csv`](../../../nuclear/cards/data/measured/nuclides.csv), except those marked `estimated_only`. Isomers are left out.
- Three bands, Z 0–39, 40–79 and 80–118, stepped down the page by a stagger that makes the page about 1.6:1. Squares are square.
- **Main decay mode:** the primary branch with the largest listed value in NUBASE's `decay_modes_raw`. Delayed emission (β⁻n, β⁺p, …) never sets the colour.
- **Magic numbers:** double rules at 8, 20, 28, 50, 82, 126.
- **Drip lines:** orange (proton) or purple (neutron) where a square with a negative one- or two-nucleon separation energy meets one without. These are AME2020 values, estimates included, and only between observed squares.
- **Pink corner:** the card appears in `post2020_masses.csv` or `post2020_other.csv`.
- **Shapes:** from [the shape catalogue](data/README.md). The symmetry axis is upright, the view fixed, and each glyph is scaled to its square, so it shows shape and not size. "+4n −2p" counts the valence blocks the model lists but does not place.
- **γ fingerprint:** ENSDF *adopted* γ transitions from the nuclide's own 8 lowest excited levels ([`gammas.csv.gz`](../../../nuclear/cards/data/ensdf/gammas.csv.gz)). x is log energy, 20 keV – 8 MeV. Height is log intensity relative to the other γs of the same level. Colour is the level group. This is the level scheme, **not** the radiation of the ground state's decay: that needs the decay-radiation cache, which is not committed. ENSDF intensities compare only within one level, so there is no ranking across levels.

## Held-out values

The nuclide pages show no measured mass, B/A, separation energy, plate value or shape-check number for a holdout or lockbox cell. They say the cell is reserved. A dev cell's separation energy is also withheld when it involves a reserved neighbour. No ink prints a binding energy or residual for any cell. Split membership comes from [`judge.py`](../print/judge.py).

Two limits:

- The `ba` and `residual` inks **colour** holdout and lockbox cells by their value, as any measured chart does. Do not use them while choosing theory constants that must not see held-out cells. The residual colour range is set from dev cells only.
- Half-lives, decays, γ rays, drip lines and papers are not part of the judge's reference and are shown for every cell. A paper lists measured masses; its link on a reserved page says so.

An A-axis plate is shown on the most-bound measured isobar of each A, the projection the judge uses.

## Snapshots

At startup and every `SNAP_MINUTES`, the server checks the input files. When an ink's SVG hash has changed, it writes `snapshots/<YYYYMMDD-HHMMSS>-<ink>.svg`, a PNG made with headless Chromium (natural size for `colour`, half size for the rest) and an entry in `snapshots/index.json`. The folder is gitignored and is not pruned: one full set is about 50 MB. Code changes need a restart.

| Variable | Default |
|---|---|
| `HOST`, `PORT` | `127.0.0.1` (comma-separated list), `8793` |
| `SNAP_MINUTES` | `3` |
| `SNAP_PLATES` | `semf,ws4` (plates snapshotted and exported with the residual ink) |
| `SHAPES` | `data/shapes.json` |
| `CHROMIUM` | `/usr/bin/chromium` |

## Nucleus shapes

[`data/shapes.json`](data/shapes.json) holds one small 3D shape per nucleus where continuum (AMT) mechanics, or failing that measured deformation, gives one. Each has a tier: confirmed ✓, estimate ⚠, rough (blur + ⚠). A card missing from `shapes` is unknown (?). [`build_shapes.py`](build_shapes.py) builds it. The contract, the tier rules, custody and the counts are in [the shapes README](data/README.md).
