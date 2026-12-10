# Chart of the Nuclides wall poster

A wall chart of the nuclides, drawn live as SVG from our data, with an interactive page around it. It is Bun TypeScript with no npm dependencies. **UNRATIFIED** (lane/continuum, 2026-12-08).

```sh
cd proto/clebsch/wallchart
bun run start            # http://127.0.0.1:8793/
bun run snap             # one snapshot of every ink, then exit
bun run record           # video of a morph tour (gold-slot, GPU; ~3 min)
bun run glyphs           # capture the paper's 3D glyphs (gold-slot, GPU; ~10 s)
bun server.ts zoo        # picture changed zoo shapes now and archive that round (gold-slot, GPU; ~4 min for all)
bun run export [DIR]     # static copy of the site (default ./export, about 90 MB)
bun run check [URL]      # headless-Chromium test of the interactive page (needs a running server)
```

| File | What |
|---|---|
| [`data.ts`](data.ts) | everything that is read, cached by file mtime |
| [`cell.ts`](cell.ts) | one square: colours, 3D glyph, badges, γ strip (and the knot drawing of the nuclide pages) |
| [`glyphs.ts`](glyphs.ts) | captures the assemblies as WebP pictures into `glyphs/` (gitignored) |
| [`shape.ts`](shape.ts) | principal axes, β₂ and γ of an arrangement; the field of the heavy pictures |
| [`zooData.ts`](zooData.ts) | reads the zoo index, one shape file at a time, and the record of what is pictured |
| [`cdp.ts`](cdp.ts) | headless Chromium over the DevTools protocol, for `glyphs.ts`, `check.ts` and `record.ts` |
| [`trefoilgl.client.js`](trefoilgl.client.js) | **the shared instanced trefoil renderer** (WebGL2, one draw call, flow colour, HDR, frame-rate governor). `/3d`, `/morph` and the nuclide pages draw with it; `/live` can import it. See [Fast 3D](#fast-3d-the-shared-renderer) |
| [`morph.ts`](morph.ts), [`morph.client.js`](morph.client.js) | the `/morph` animation: page and data, and the knots' motion, neighbour pull and tracers (the drawing is the shared renderer) |
| [`record.ts`](record.ts) | records a morph tour to `snapshots/morph-tour.mp4` |
| [`live.ts`](live.ts), [`live.sim.js`](live.sim.js), [`live.worker.js`](live.worker.js), [`live.client.js`](live.client.js) | the `/live` simulation: page and routes; the physics (WGSL compute and its JS twin, two models); the Web Worker that runs it; drawing, controls and readouts on the main thread |
| [`relax_cache.py`](relax_cache.py) | relaxed placements for `/live`, computed offline with `dynamics/dyn.py` into `data/live-relaxed/` (gitignored) |
| [`live-startup.ts`](live-startup.ts) | measures `/live` start-up on the main thread: long tasks, frame times, time to the relaxed state |
| [`record-live.ts`](record-live.ts) | records a `/live` tour to `snapshots/live-tour.mp4` (gold-slot, GPU; ~2 min) |
| [`poster.ts`](poster.ts) | the bands, KEY, Parts A–C, inset placement and the hit map |
| [`pages.ts`](pages.ts) | the canvas page and the nuclide pages |
| [`server.ts`](server.ts) | routes, snapshots, export |
| [`build_knots.py`](build_knots.py) | traces the vortex lines of the solved knots into `data/knots.json` |
| [`custody.ts`](custody.ts) | test: no value-showing ink depends on a reserved value (`bun run custody`) |
| [`check.ts`](check.ts) | browser test: click, permalinks, page zoom, phone pinch, drag and tap, glyphs, spinning viewer, flow/kind colour, off-screen pause, HDR pipeline, frame rate per size, no-WebGL fallback |
| [`bench.ts`](bench.ts) | frame cost per page and size on the real GPU (`GOLD_SLOT_GPU=1 tools/gold-slot bun bench.ts`), or SwiftShader with `--sw` |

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
| `/3d` | the paper's proton and neutron trefoils in WebGL, drag to rotate ([`viewer3d.ts`](viewer3d.ts)) |
| `/3d/<nuclide>/` | that nucleus as several trefoils, e.g. `/3d/4He/`; `?v=<key>` picks an architecture, `?medium=1` the in-medium proton, `?embed=1` is the bare spinning viewer of the nuclide pages. See [Nuclei as trefoils](#nuclei-as-trefoils) |
| `/trefoilgl.js` | the shared renderer's source ([Fast 3D](#fast-3d-the-shared-renderer)); `?rung=N&maxfps=1000` on any viewer page pins the governor and lifts the 120 Hz cap (for `bench.ts`), `?colour=kind` picks copper / silver, `?hdr=off|force` |
| `/morph` | animation between nuclei: `?from=4He&to=6Li`, or `?tour=` `light`, `stable`, `alpha`, `iso-<Z>` or a comma list. See [Morphing](#morphing) |
| `/morph-tour.mp4` | the recorded tour, if one has been made |
| `/live/<nuclide>` | a real-time simulation: kick a trefoil, watch the others turn. `/live/4He`, `/live/nuc-26-30`; `?model=spec\|placeholder`, `?replicas=64`, `?cpu=1`, `?noise=…&damp=…&gear=…&kstr=…&speed=…`. See [Live simulation](#live-simulation) |
| `/live-tour.mp4` | the recorded tour of ⁴He and ¹²C, if one has been made |
| `/glyphs/<card>.webp`, `/glyphs/<card>-768.webp` | the captured pictures of the paper's shapes |
| `/glyphs/zoo/<card>.webp`, `…-thumb.webp`, `history/<card>-rNNN.webp` | the zoo's pictures |
| `/3d/zoo/<card>/` | one zoo shape in the 3D viewer |
| `/zoo` | the archived posters, one per pictured zoo round |
| `/paper/<id>.txt` | the paper from [nuclear/papers](../../../nuclear/papers/README.md), if the file exists here |

| `ink` | Colour of a square |
|---|---|
| `colour` (default) | main decay mode; lightness = log half-life; black = stable |
| `halflife` | greyscale edition |
| `ba` | measured binding energy per nucleon |
| `residual&plate=<id>` | `<id>` from [the plates](../print/plates/) minus measured B/A |
| `split` | dev / holdout / lockbox membership |
| `confidence` | tier of the drawn shape |
| `gamma` | pale decay colour, γ strips enlarged in place of shapes |

## The interactive page

It behaves like a zoomable PDF. The canvas is the SVG at a fixed natural size (9986 × 6232 CSS px, so a square is 80 px). Panning and zooming are the browser's own: scrollbars, page zoom and pinch. Nothing reflows. A click is looked up in a table of square positions, so the page does not hold the SVG's elements in its DOM.

- The panel keeps one size on screen. It undoes pinch zoom with `visualViewport` and desktop page zoom with `devicePixelRatio`. A zoom already set at load is guessed from the window widths; if the guess is wrong the panel is only a different size.
- On touch screens held upright the panel is a collapsible bottom sheet; held sideways (landscape) it docks on the right like on desktop, at most half the screen wide.
- Chrome will not zoom out past 0.1. A phone therefore lays the canvas out at ten screen widths (3900 px on a 390 px phone) so that the whole poster fits. It is the same vector drawing.
- Tested only in Chromium (headless, with phone emulation). It has not been tried on a real phone, Safari or Firefox.

## What is drawn

- Ground states in [`nuclides.csv`](../../../nuclear/cards/data/measured/nuclides.csv), except those marked `estimated_only`. Isomers are left out.
- Three bands, Z 0–39, 40–79 and 80–118, stepped down the page by a stagger that makes the page about 1.6:1. Squares are square.
- **Main decay mode:** the primary branch with the largest listed value in NUBASE's `decay_modes_raw`. Delayed emission (β⁻n, β⁺p, …) never sets the colour.
- **Magic numbers:** double rules at 8, 20, 28, 50, 82, 126.
- **Drip lines:** orange (proton) or purple (neutron) where a square with a negative one- or two-nucleon separation energy meets one without. These are AME2020 values, estimates included, and only between observed squares.
- **Pink corner:** the card appears in `post2020_masses.csv` or `post2020_other.csv`.
- **Shapes: trefoil assemblies**, as captured 3D pictures: the paper's where it has one (sharp), else our zoo search's (soft). See [Poster glyphs](#poster-glyphs). A square with neither shows "?".
- **γ fingerprint:** ENSDF *adopted* γ transitions from the nuclide's own 8 lowest excited levels ([`gammas.csv.gz`](../../../nuclear/cards/data/ensdf/gammas.csv.gz)). x is log energy, 20 keV – 8 MeV. Height is log intensity relative to the other γs of the same level. Colour is the level group. This is the level scheme, **not** the radiation of the ground state's decay: that needs the decay-radiation cache, which is not committed. ENSDF intensities compare only within one level, so there is no ranking across levels.

## Vortex knots

Vortex lines of steady solutions of the asymmetric-metric-tensor (Clebsch) fluid. Since 2026-12-08 they are drawn on the nuclide pages only (folded away where a nuclide also has an assembly); the poster draws [the assemblies](#poster-glyphs). No cluster, deformed-body or other quantum-mechanical picture is drawn.

```sh
uv run --no-project --with numpy python proto/clebsch/wallchart/build_knots.py   # a few seconds
```

- Source: [`../runs/`](../README.md) `20261208-011343`, theory `z0.04-g0` (Lagrangian energy, ζ = 0.04, γ = 0, with our changes T1 and T2). The run's fields are not committed; [`data/knots.json`](data/knots.json) is.
- In this fluid, a curve of constant n is a vortex line. The silver tube is where n = −e₃, the copper tube where n = +e₁. Traced with marching tetrahedra, the pairs link 1.01, 2.01, 3.01, 4.01, 5.01 and 6.01 times for A = 1–6, which checks the tracing against the charge.
- **Only A = 1–6 have a solution.**
- The model has a topological charge Q = A and no electric charge. All isobars of one A therefore carry the same knot.
- Every solution is **rough** (⚠): one of two seeds keeps its charge, binding energies are far off, and the paper's own T₀₀ energy has held no knot. UNRATIFIED.
- [The shape catalogue](data/README.md) (`shapes.json`: α clusters, measured deformation, spheres) is **no longer read or drawn** (2026-12-08, at the user's direction: those are not continuum-mechanics shapes). The files are left in place.

## Nuclei as trefoils

`/3d/<nuclide>/` draws a nucleus as (2,3) trefoil nucleons. Each nucleon is placed exactly where the paper's own code puts it. The placements come from [`data/assemblies.json`](data/assemblies.json), which [`build_assemblies.py`](build_assemblies.py) writes. A nuclide page with an assembly shows it rotating and links to its 3D view. UNRATIFIED.

```sh
tools/ilk-remote tosh --lane wallchart-asm --detach -- ilk-python proto/clebsch/wallchart/build_assemblies.py capture  # ~10 min
tools/ilk-remote fetch tosh JOB --fetch proto/clebsch/wallchart/data/assemblies_capture.json
uv run --no-project --with numpy python proto/clebsch/wallchart/build_assemblies.py                                     # seconds
```

- **Source.** The modules in `repos/asymmetric-tensor/Nuclear Geometry/` (upstream 22b2b43) are imported unchanged. `capture` runs only the sections that place trefoils and records each final optimised placement in [`data/assemblies_capture.json`](data/assemblies_capture.json). It reads the result back out of the modules and copies none of their code:
  - Module 02 `build_seed_blocks`: p, n, ²H (the coaxial S = 1 block `d`), ³H, ³He, ⁴He and the singlet nn pair. Its sections 11–12 give every listed architecture of ⁶Li, ⁷Li, ⁷Be, ⁹Be, ¹⁰B, ¹¹Li, ¹²C, ¹⁴C and ¹⁴N.
  - Module 01, sections 8–9: ³H, ⁴He, ⁸Be, ⁹Be, ¹²C, three ¹⁶O and four ¹¹Li.
  - Module 05, stage 2A: the α centres of the ¹⁶O–⁵⁶Ni cores. Stage 2C gives ⁵⁶Fe.
- **What the paper fixes.** The curve and both b values (tex l.179–227), the arc lengths L_p and L_n and the tube radius r_t (tex l.306), and each nucleon's frame (spin axis plus a reference axis plus a phase, `frame_from_z_and_ref`). Centres come from exact tube contact plus the optimiser's offset. The JSON lists these with line references, under `specified` and in each variant's `source` and `tex`.
- **What is ours.** We draw one instant, τ = 0; the code averages each pair over a synchronous spin, τ ∈ [0, 2π/3). We re-centre each assembly and choose the colours. Each variant's `ours` list is shown on the page in amber. For the Module 05 cores we draw Module 02's ⁴He block, unrotated, at each α centre: Module 05 has Gaussian packets there and no trefoils. Module 01 was run with the couplings that Module 02's header gives as Module 01's baseline, not with its own BEM calibration. Its section-6 contact spectrum still matches the published output to about 0.02 MeV.
- **Default architecture.** Each nuclide defaults to the partition the text names for its ground state (tex l.1253–1276, ★ in the picker): for example, ⁶Li is α + d, not the deuteron ring that Module 02's static ranking prefers. The other architectures stay selectable.
- **Checks** (per variant, shown in the caption). Every frame must be a proper rotation, so all trefoils have the same handedness. The page reports the Gauss linking number of each pair, the number of pairs closer than tube contact at τ = 0, and the angles between spin axes.
- **Questions for Binyamin** are in the JSON (`questions`) and on each page in blue. One example: tex l.738 squeezes the in-nucleus proton onto b = √2/3, but the code builds every assembly with √2/6 protons. The page has a toggle for it; the default follows the code.

## The trefoil zoo

[`zoo.py`](zoo.py) gives every nuclide on the poster (the 3,340 observed ground states) a trefoil arrangement, and keeps improving them all, breadth-first. Every shape is OURS, UNRATIFIED and tier `rough`.

```sh
uv run --no-project --with numpy --with scipy python proto/clebsch/wallchart/zoo.py drive    # on gold: light loop over ssh
tools/ilk-remote tosh --lane zoo -- true; tools/ilk-remote cake --lane zoo -- true            # sync the code first
python3 proto/clebsch/wallchart/zoo.py fidelity      # our energy against his eval_assembly (minutes; run on tosh)
python3 proto/clebsch/wallchart/zoo.py star STATE.npz   # his 25 default shapes against the zoo -> data/zoo_star.json
```

- **Energy.** This is Module 02's static V (`eval_assembly`, M02 l.258–306), re-implemented and vectorised. The constants, tubes, frames and contact rule come from his module. The docstring lists every deviation (OURS-changes C1–C5): free nucleons instead of rigid blocks on rays, a far-field point limit beyond RC = 6 fm, a contact check that skips pairs too far apart to touch, greedy local search, and a round-0 compression that uses his uniform-scale contact rule.
- **Fidelity** ([`data/zoo_fidelity.json`](data/zoo_fidelity.json)). We checked 61 placements: every Module 02 architecture and seed block of the paper, the Module 01 section-9 shapes, the Module 05 cores, and three random zoo shapes up to A = 120. On all of them our exact energy equals his `eval_assembly` to 2 × 10⁻¹² MeV. The fast energy (RC = 6 fm) is within 1.8 × 10⁻⁴ of it (relative).
- **Rounds.** Round 0 builds a jittered random FCC cloud with random kinds and orientations, then compresses it to contact with his scale rule. Every later round gives each nuclide a time budget of about 0.4 + (A/100)^1.5 s. Within it, the round seeds from neighbours: add a nucleon to (Z−1, N) or (Z, N−1), remove one from (Z+1, N) or (Z, N+1), or turn a nucleon's kind in (Z±1, N∓1). It then runs greedy single-nucleon moves: jitter, inward drift, turns, spin flips. A result is kept only if the energy drops and contact holds. The search runs on cake and tosh, split by A² cost.
- **Stop rule** (fixed before round 1): stop when a round lowers the zoo's total energy by less than 0.5 % of the previous total, three rounds in a row.
- **Files** (gitignored; all regenerable from `data/zoo/state/`):
  - `data/zoo/best.json` is a small index: round, the improvement this round, the energy change in % (defined inside), and per nuclide `card_id`, Z, N, energy, round, `how`, `file` and `sha256_16`. Constant per-kind fields are under `kinds`.
  - `data/zoo/best/<card_id>.json` holds one shape: per trefoil `kind`, `centre` (fm, 1e-3), `frame` (3×3, columns e1, e2, e3, 1e-4), `b_u`, `scale_fm`, `r_t_fm`, `L_fm`, with the same names and units as `assemblies.json`. A file is rewritten only when its nuclide improves.
  - `round-NNN.json` is a copy of each round's index. `progress.jsonl` has one line per round.
  - Everything is written atomically (temp file, then rename).
- **Combined objective with the flow aligner** (written before first use): *alternation, static V decides.* E_static (Module 02 V) stays the only acceptance and ranking criterion. Each free-lane round also runs a flow stage on tosh's GPU (`flowstage`, torch 2.7.1+cu126). It visits the nuclides flowed least recently, smallest A first, for about 400 s. For each one, [`flow/flow.py`](flow/README.md) `flow_align` (4 restarts × 150 steps, centres fixed) proposes new orientations, contact is restored if a turn made tubes cross, and static local sweeps follow. The result is kept only if E_static drops. Every visited nuclide records its shape's flow energy F (`flow_energy` in the index, `flow_energy_MeV` in its file). F is not a binding energy. There is no weighted sum, because F's sign was chosen on ⁴He and its scale is unrelated to V. Caveat: the stage also gives each visited nuclide a second local-sweep budget, so an acceptance does not by itself show that flow helped.
- **Flow stage, decided by a matched control (rounds 5–7): dropped from the search.** From round 5, each nuclide the stage visited was randomly assigned to one of two arms, both with the same extra local-sweep budget. The flow arm got a flow_align proposal first; the control arm got none. Flow improved 10 of 178 nuclides (6%, ΔE −895 MeV in total); the control improved 131 of 155 (85%, ΔE −5,117 MeV). Per-nuclide records are in `data/zoo/flow_ab/`, totals in `progress.jsonl` (`ab_flow`, `ab_control`). Flow's orientations throw away statically good frames, and the static energy rarely recovers them within the budget. So from round 8 the free lane runs without the flow stage, and tosh's freed core goes to the static step. The control's 85% also shows that the search is budget-limited. A flow energy for any published shape can still be scored afterwards with `flow/flow.py zoo data/zoo/best.json OUT.json`. The 15 shapes published from the flow stage keep their `flow_energy`.
- **Cross-seeding from the blocks lane** (seeding move, from round 5): before each free-lane round, gold adopts the blocks lane's latest best (A ≤ 60) as an unconstrained free start wherever its static energy is lower. Block ids are dropped and `how` is set to `seed: blocks lane`. Counts are logged per round (`crossseed_adopted`): 413 in round 5, 357 in round 6, 321 in round 7. Per-round `pct_vs_prev` is measured against the published previous round, so these gains count in the stop rule like any other improvement.
- **Blocks lane** (`ZOO_LANE=blocks`, A ≤ 60, published to `data/zoo-blocks/` in the same format). This is the other answer to "free nucleons or rigid blocks?". Nucleons stay inside rigid copies of his Module 02 seed blocks (⁴He, ³H, ³He, d, as captured in `assemblies_capture.json`); leftover nucleons are single p or n. The partition rule (ours): as many ⁴He as possible; then one ³H or ³He if the remainder allows (³H first when neutrons are in excess); then d; the rest single, as his ¹¹Li and ¹⁴C ★ shapes keep extra neutrons single. Moves are rigid block moves. Contact uses his rule with rays through block centres, skipping pairs inside a block, as his `eval_assembly` does. Neighbour seeding adds or removes one whole block when the two nuclides' partitions differ by exactly one block. There is no isospin swap and no flow stage. Each trefoil record carries `block` (type#index). Same rounds and stop rule.
- **Pauli stand-in, OURS, re-ranking only** (`zoo.py pauli LABEL=state.npz ... --out data/zoo_pauli_rerank.json`): V_Pauli = κ Σ over like pairs (pp, nn) of (1 + ŝᵢ·ŝⱼ)/2 · G_S · S2ᵢⱼ · fac, with κ = 1 and near pairs only. Two identical nucleons in spatially symmetric contact must form a spin singlet, so this removes Module 02's G_S contact attraction for the spin-parallel share of every like pair. It stands in for the antisymmetrisation of Module 04, which the static V lacks. It re-ranks the candidates we keep per nuclide (free lane, blocks lane, his ★ shape) and is not used by the search.
- **Hosts:** the free lane uses cake 8 jobs and tosh 6, weighted 1.16 : 1 from round-1 timing. The flow stage takes the tosh GPU and one core. The blocks lane takes one core on each host. gold only drives (systemd units with memory caps).
- **His shapes as a reference.** [`data/zoo_star.json`](data/zoo_star.json) scores the 25 default (★) shapes of `assemblies.json` with the same energy, and says whether the zoo's best is lower, equal or higher. A lower static energy does not make a better nucleus. Module 02 notes that static V favours compact rings that its antisymmetrised Module 04 rejects (M02 l.15–19).
- **Phase 2, narrowing by data** (design, not run): [zoo-observables.md](zoo-observables.md).
- [`assemble.py`](assemble.py) is the first, block-based approach: his blocks on core sites, scored with his unchanged functions. It is kept for comparison and has not been run at scale.

## Fast 3D: the shared renderer

[`trefoilgl.client.js`](trefoilgl.client.js) draws every trefoil viewer: `/3d`, `/3d/<nuclide>/`, `/3d/zoo/<card>/` (the pages the nuclide pages embed), `/morph` and the glyph captures. One mesh, one draw call. UNRATIFIED; the look is OURS.

**Design principle (all our graphics: the 3D viewers, /morph, /live, the poster's glyphs): iconic when small, detailed when large; accuracy refined progressively.** The smaller a thing is on screen, the more iconic it becomes, so that it can be understood at a glance on a phone while staying as accurate as we can. Fine texture, flow particles, streamlines and wake patterns come later, with a more detailed simulation. Concretely, the renderer picks a tier from the tube's width on screen in CSS pixels and cross-fades between tiers, so nothing pops and fine detail fades out before it could alias:

| tier | tube width | what is drawn |
|---|---|---|
| icon | under about 5 px | flat colour by kind, a dark outline, no texture, no direction cue |
| readable | about 5 to 12 px | simple shading, 3 big chevrons per knot for the direction of the flow, smooth edges |
| detail | over about 14 px | the full flow colouring: hue along the knot, speed lightness, 6 stripes per knot, band-limited |

Each tier shows only what is true at that tier: the hue means the same everywhere (warm = vorticity along the spin, cool = against it; at icon size it is the knot's kind sign alone), and the legend says that the sign is set per kind from the label. Stripes are anti-aliased with screen-space derivatives and fade to their mean colour as their frequency approaches one cycle per two pixels, whatever the governor's resolution. `r.iconic = false` turns the tiers off (the poster captures do: their copper / silver pictures are unchanged, so KEY is unchanged too). New graphics, `/live` included, should follow the rule and add tiers rather than fine texture.

**For `/live` (and anything else that draws knots).** Load it with `<script src="/trefoilgl.js">` (relative `trefoilgl.js` from `/morph`) and:

```js
const r = TrefoilGL.create(canvas, { preserve: false, hdr: "auto", colour: "flow" });   // null without WebGL2: show your fallback
r.setStyle("viewer");                        // or "morph" (its look: bands, rim, glow), or pass your own {p, n, sh1, sh2, sh3, zk, wk}
r.reserve(n);                                // then per knot: r.pack(i, { c: [x, y, z], q: [x, y, z, w], lam, b, rad, kind: 0|1, env, phase, speed, shade })
r.count = n;                                 // or write r.inst directly (r.STRIDE floats a knot, offsets in TrefoilGL.F): no allocation
const loop = TrefoilGL.loop({ canvas, animating: () => true, frame(dt, quality) {
  const [w, h] = r.fit(quality.res); r.lod = quality.lod;           // size the buffer (dpr capped at 2, times the governor's res)
  r.begin([0, 0, 0, 0]);
  r.draw({ R: r.rotation(yaw, pitch), scale: [fit / (w / 2), fit / (h / 2)], time, pxPerUnit: fit });
  r.end();
} });                                         // loop.invalidate() when something changed and nothing animates
```

- A knot is the curve `lam * [rho sin2f, -rho cos2f, b sin3f]`, rho = 0.6 + 0.4 cos3f, rotated by the quaternion `q` (x y z w; `TrefoilGL.quatOf(rows)` makes one from a 3x3 whose rows are world coordinates) and moved to `c`. `rad` is the tube radius in the same units. `kind` is 0 proton, 1 neutron (a fraction blends the two palettes). `b` = √2/6 proton, √2/3 neutron in vacuum.
- **Deformation in the vertex shader.** `env` (0..1) switches on the /morph filament look: helical Kelvin waves, a slow breathing mode and the local-induction push, evaluated at the instant `time` from `phase` (the same formulas as before, now on the GPU, so a heavy nucleus costs the CPU nothing for them). `env = 0` is the exact trefoil. The neighbours' Biot–Savart pull is computed by the page (it needs the other knots) and handed over as `r.pull` (one row per knot, `r.pullN` coarse points of xyz, then `r.pullOn = true; r.touchPull()`); /morph does this for the knots in flight, at 12 to 24 points depending on the count.
- **Tube.** One template tube mesh per level of detail (rings × sides chosen from the knot count, the size on screen and `r.lod`; at most about 0.5 M triangles a frame), shaped in the vertex shader on a rotation-minimising frame, so the seam closes and nothing is re-meshed per frame.
- **Colour modes.** `r.setColourMode("flow" | "kind")`; every viewer page has a switch (`?colour=kind`). `kind` is copper proton, silver neutron, exactly the previous look (the poster's glyph captures always use it). `flow` is the default and is **OURS and UNRATIFIED**, computed per tube vertex from [dynamics/SPEC.md section 8](dynamics/SPEC.md), in the vertex shader's `flowOf()` (one function; change it there):
  - **The legend says it on screen:** the hue sign is set per kind (σ), taken from the label, not derived from the flow; the page names SPEC §8 draft 1, unratified.
  - **hue** = the sign of the vorticity density along the spin axis, h = σ κ (B·ẑ), σ = +1 proton, −1 neutron (SPEC 8.2 item 1; range ±2.1; warm h > 0, cool h < 0). The paper gives no derivation of σ (SPEC asks Binyamin); it is the one flow-level thing that tells p from n inside a nucleus, so protons come out mostly warm and neutrons mostly cool.
  - **lightness** = 0.35 + 0.5 tanh(|v| / v_ref), v the rigid-turn speed of the surface point: the synchronous spin about the knot's own axis (outer lobes lighter), plus the page's own `speed` (`/morph` passes how far a knot is travelling; a still drawing passes 0).
  - **stripes** = SPEC item 4: phase 2π[6 s/L + ϑ/2π − 0.5 t] + 2π·0.3·k·τ, with τ = 0.8 sin(0.7 t) in place of SPEC's ∫dt (which grows without bound and, after a minute, shears the stripes into a fine maze: the moiré the user saw, OURS), so they advect along +T, with one helical handedness for both kinds, and run ahead on the k > 0 side of the tube (k = −σ κ cos ϑ, SPEC item 2) and lag on the other: that shear is the visible "twist inward / outward". The profile is an asymmetric sawtooth (a slow ramp, then a sharp edge) so the direction reads in a still picture. Deviations, OURS: s/L is the arc length of the template (b = 0.354) and ϑ the mesh's own angle round the tube, not exactly the Frenet N; κ and B are those of the undeformed curve;  a faint 8 % of the kind colour is mixed in.
  - Not drawn: SPEC's optional charge glow and the Biot–Savart term of the speed.
  - Under `prefers-reduced-motion` the stripes stand still.
- **HDR.** Where the browser has canvas HDR (`canvas.configureHighDynamicRange`) *and* the display reports `(dynamic-range: high)`, the canvas is `rgba16float` in extended range (sRGB primaries, so the colours keep their meaning), drawn into a 4× multisampled float target and resolved. The specular glints (up to about ×2.4), the fast-flow heads (SPEC's fastest surface points) and the tracers (×1.7) then exceed SDR white; elsewhere they clamp at 1. `?hdr=force` takes the rgba16float path without the display test (it is what `check.ts` runs), `?hdr=off` never. **Only checked for the pipeline, not on an HDR display** (none here; Chromium 158 on gold lacks `configureHighDynamicRange`, so there it falls back to SDR on purpose).
- **Loop and governor.** `TrefoilGL.loop` draws nothing while the tab is hidden, the canvas is off screen (IntersectionObserver, so the iframes of the nuclide pages stop too) or nothing moves (`animating()` false and no `invalidate()`); never faster than 120 Hz; and holds the frame budget by stepping a ladder of (resolution, detail, frame rate) down when 5 of 20 frames are 40 % late, and back up one rung after 150 good frames (a failed probe waits longer): at the refresh rate (up to 120 Hz) with resolution 1 → 0.8 → 0.62, then 60 fps, 30, 24 and last a steady 12 fps at half resolution. A steady slow cadence looks smoother than an erratic fast one. The drawing buffer is the CSS size times min(devicePixelRatio, 2) times the rung's resolution, at most 4.2 megapixels.
- **No WebGPU.** WebGL2 draws a nucleus in one call, so WebGPU would not remove a bottleneck, and gold's Chromium has no `navigator.gpu` to test it on. The no-WebGL path is unchanged: the 768 px WebP.

**Measured** (gold's M1 GPU through ANGLE/Vulkan, headless Chromium, no frame limiter; `bun bench.ts`; "frame cost" = the page's CPU time plus the wait for the GPU in the frames that drew, so 1000 / cost is the most frames per second it could make). "Old" is the commit before this change, on the same machine:

Frame cost, p50 in ms, **new / old**, on the GPU (`bun bench.ts … --vs OLD --pin`; the old code was served beside it and every case measured on both back to back, because gold is shared and other jobs move the numbers by 10 to 20 %). Each viewer is 1000 px wide; the nuclei are the paper's (⁴He, ¹⁶O, ⁵⁶Fe) and zoo shapes (¹²⁰Sn, ²³⁸U); /morph steps to the next neutron number:

| trefoils | /3d (paper) | zoo viewer | /morph | | /3d (paper) dpr 2 | zoo dpr 2 | /morph dpr 2 |
|---|---|---|---|---|---|---|---|
| 4 | 1.7 / 1.5 | 1.9 / 1.5 | 3.2 / 6.1 | | 2.7 / 2.3 | 2.7 / 2.4 | 4.6 / 7.8 |
| 16 | 1.9 / 2.2 | 2.0 / 2.2 | 4.1 / 6.9 | | 2.9 / 2.7 | 3.0 / 2.8 | 6.8 / 10.4 |
| 56 | 2.1 / 3.6 | 2.1 / 3.7 | 6.8 / 11.2 | | 3.2 / 4.3 | 3.2 / 4.3 | 9.1 / 13.5 |
| 120 | | 2.4 / 3.7 | 6.6 / 11.4 | | | 4.1 / 4.3 | 9.5 / 16.3 |
| 238 | | 2.8 / 5.5 | 3.7 / 17.0 | | | 4.4 / 6.2 | 10.5 / 19.2 |

- On this M1 the old viewers were already cheap (the GPU wait of about 1.5 ms is the floor of the readback this test uses), so the viewers gain little here. What changed is how it scales: the viewer's CPU time is 0.1 ms at every size (the old one's was 0.2 to 0.9 ms and rose with A; a slower CPU multiplies that, which no phone was available to measure), and its cost grows only with the pixels and triangles drawn. /morph's CPU time (state, neighbour pull, tracers) is 15.8 → 4.3 ms at 238 trefoils (the tube meshing and 238 draw calls are gone); the remainder is the pull and the tracers, and at 90 Hz and up both run every other frame. The dpr 2 morph rows at 238 were measured before the last trimming of the triangle budget (the dpr 1 row after it: 3.7 ms).
- **Software rendering (SwiftShader, `--sw`, the weakest machine)**: the viewers are 1.3 to 5 times cheaper at 16 trefoils or more (⁵⁶Fe viewer 186 → 34 ms, ²³⁸U zoo 254 → 105 ms), but /morph's frame is not cheaper there (¹²C 36 → 44 ms, ²³⁸U 123 → 146 ms: a software GPU pays for the vertex-shader work and the heavier flow-colour shader). Its governor still holds up: in `check.ts` on SwiftShader the ²³⁸U viewer runs at 48 fps (before: 3.2) and the ²³⁸U morph at 30 fps (before: 6.5).
- **The governor on a slow CPU** (CDP CPU throttling, real GPU, a 60 Hz display, ²³⁸U morph): 60 fps at 1×, 4× and 6×; at 12× it settles at a steady 30 fps (resolution 0.9, tracers at 70 %). The ²³⁸U zoo viewer and the ⁴He morph hold 60 fps even at 12×. A 120 Hz display could not be tried; the loop runs at the refresh rate it measures, up to 120 Hz.


**Pages behind the iframe:** the viewer inside the poster page's panel (`/#nuc-26-30`, 1600 × 900, ⁵⁶Fe: a canvas page, an iframe of the nuclide page, an iframe of the viewer) costs 1.9 ms a frame (before: 3.4 ms). Nothing about the 10,000 px SVG behind it showed up in the viewer's frame cost; the page's own top-level frame rate is not a usable number any more, because the loops now pace themselves to the display and stop when the panel is closed, scrolled away or the tab is hidden.

Not measured: a real phone, Safari, Firefox, a 120 Hz display, an HDR display.

## Poster glyphs

A square whose nuclide has a paper assembly (25 of them) shows a sharp picture of its ★ default architecture. [`glyphs.ts`](glyphs.ts) loads the `/3d` viewer in headless Chromium, renders it on a transparent background and writes `glyphs/<card>.webp` (256 px) and `glyphs/<card>-768.webp`. The images are gitignored and never committed.

- **One camera** (yaw 0.5, pitch −0.95 rad) and one light for all; each picture is cropped to its pixels, so none is to scale. `GLYPH_CAMERA='{"yaw":1}' bun run glyphs` tries another (the server puts the usual one back only when its inputs change).
- **Ours:** tubes at 1.5 × the paper's r_t so that they read at 44 px, and a thin dark edge for contrast on pale and black squares. The embedded viewer also uses 1.5; the full `/3d` page defaults to 1.
- **Tier.** `assemblies.json` carries none. All are drawn as **estimate** (⚠): the paper's own placement, not solved or checked by us. None is "confirmed". The tiers of the [shape catalogue](data/README.md) describe other geometries and are not used.
- **Inlined.** The chart SVGs carry the pictures as `data:` URIs, because the poster is shown as an `<img>`, and an SVG image may not fetch other files. This also makes snapshots, downloads and the static export self-contained.
- **Regeneration.** `glyphs/manifest.json` holds a hash of `assemblies.json`, `viewer3d.ts` and `glyphs.ts`. At each snapshot check, a mismatch runs the capture in gold's GPU slot, under the same `RENDER_GAP_MINUTES` debounce as snapshot sets; with no manifest at all it runs at once. `export` does the same first.
- Without WebGL, the viewer shows the 768 px picture of the default architecture.
- The captures always draw in copper / silver (`colour: "kind"`, HDR off, an exact buffer size), whatever the pages default to, so the poster and its key are unchanged by the flow colouring. The capture key still hashes `viewer3d.ts`, so editing the viewer recaptures every picture.

### Zoo pictures

Every other square shows [the zoo search](#the-trefoil-zoo)'s current shape (free lane, `data/zoo/`; the blocks lane is not drawn): soft, ⚠, tier `rough`, marked "OURS zoo rN", where N is the round that last improved it. A box by the title gives the round, the count improved and the change in total energy (−21% means the total went down, more bound). Against round 0 it gives a ratio, since the percentage passes 100.

- **Capture.** `glyphs.ts zoo` draws shape after shape in one page, reading one file at a time, and redraws only those whose `sha256_16` changed. All 3,340 take about 3 minutes on gold's GPU, in a scope capped at 3 GB. It writes `glyphs/zoo/<card>.webp` (256 px, sharp) and `<card>-thumb.webp` (64 px, blur baked in, alpha squeezed with ImageMagick). The charts inline the thumbnails: about 8 MB more per SVG.
- **Debounce.** The server checks every `SNAP_MINUTES` and pictures at most once per `ZOO_GAP_MINUTES` (15). Rounds take about 10 minutes, so some rounds are never pictured.
- **Poster follows pictures.** The charts, the box and the labels come from `glyphs/zoo/manifest.json`, written when a capture finishes, not from the live index.
- **Round archive.** After each capture the colour poster goes to `snapshots/zoo/round-NNN-colour.png` and `.svg.gz` (about 25 MB a round), listed at `/zoo`. It is never pruned, so delete old rounds by hand. Zoo-only changes do not make ordinary snapshot sets.
- **Heavy nuclei (A ≥ 40) are sliced.** Seen from outside, our arrangements are near-identical dense balls, so their poster picture is a slice instead ([`shape.ts`](shape.ts), PART D of the poster):
  - Turned to the principal axes of the mass distribution (every nucleon's curve, weighted by arc length): longest across, shortest up, seen along the middle one. The rotation is proper, so handedness is kept.
  - Only nucleons within 1 fm of the middle plane, tubes 2 × the paper's radius. Copper and silver stay proton and neutron; each is darker near the centre and lighter at the surface.
  - **One scale.** Every picture covers 26 × 18.5 fm, so size compares between nuclides and rounds. The pictures are therefore smaller than the paper's fitted ones. A shape too big for the field would be scaled down (none is).
  - Thin ellipses at the true ratios of a uniform body with the same second moments (axes √(5λ)): solid longest × shortest, dashed longest × middle. β₂ and γ come from the same axes (R_k = R(1 + √(5/4π) β cos(γ − 2πk/3))). γ is left off below β₂ = 0.03. Our arrangement's own shape, not a measured deformation.
  - A bar on every zoo square: how much lower its energy got in the latest round (log scale, empty ≤ 0.1 %, full ≥ 30 %). The nuclide page gives Δ since round 0 (energy, ratio, rms radius) and the history strip with the same ellipses.
  - Most shapes are nearly round (round 5: median β₂ 0.05 for A ≥ 150, 0.08 for 70–150), so most ellipses look like circles. A = 40–70 flatten as the search goes on (β₂ median 0.09 at round 0, 0.35 at round 5). Static V favours compact rings (M02 l.15–19), so this may be the energy's preference and not physics.
  - Archives and history thumbnails from before 2026-12-08 22:30 (rounds 2 and 3) use the older fitted pictures.
- **Round 0** was archived after the fact from a saved copy of the search's `state-000.npz` (the driver deletes old states).
- **Nuclide pages** embed the zoo shape rotating, with a strip of its pictured shapes and energies. The static export has the 256 px picture instead of the live view, and is about 400 MB.

## Morphing

`/morph` animates one nucleus into another, or steps along a chain. **It is ours: artistic and approximate, not a simulation.** Only the two end states of a step are placements. The paper's default architecture is used where there is one, else the zoo search's `data/zoo/best/<card>.json` (gitignored; `ZOO_DIR` overrides `data/zoo`); the line under the title says which. UNRATIFIED.

- **Matching.** The target is turned as a whole to fit the source, since its orientation carries no meaning. Nucleons are then paired by least total squared distance, same kind preferred. Spare ones fly in or out. Where a kind has to change (3H → 3He) the knot changes colour and shape.
- **Motion.** Curved centre paths, slerped frames, and a turn of one or two thirds about each knot's own 3-fold axis.
- **Filament look.** Kelvin waves, a local-induction push and the neighbours' Biot–Savart velocity deform the centre lines. They are evaluated at each instant, not integrated (so scrubbing is exact), and vanish at both ends. Tracers drift in a regularised Biot–Savart field whose strength is chosen for looks. Tube radius is 1.15 × r_t. The waves and the push run in the vertex shader of the [shared renderer](#fast-3d-the-shared-renderer); the neighbour pull is on the CPU and cheaper for heavy nuclei (12 to 24 coarse points, 4 to 8 neighbours, only for knots in flight). Colour is the renderer's flow colour by default, with a copper / silver switch.
- **Not used yet:** a sampled flow field from a flow simulator.
- The nuclide pages and `/3d/<nuclide>/` link to "morph to neighbour" (N+1, else Z+1, else the next drawable).
- The static export carries the paper's nuclei only.
- Tested in headless Chromium only (see [Measured](#fast-3d-the-shared-renderer)). Not tried on a real phone or Safari.

## Live simulation

`/live/<nuclide>` runs the nucleus's trefoils in real time: tap a knot to ride its frame (below), long-press it to kick it, drag to orbit, pinch to zoom (the browser's own), and turn the noise slider to jiggle everything at once. It is **ours, UNRATIFIED**, and the page says which model is running. The placement is the one `/morph` uses (the paper's default architecture, else the zoo's shape file). `/live` is not in the static export (it needs the server). Nuclide pages, `/3d/<nuclide>/`, `/3d/zoo/<card>/` and `/3d` carry a "▶ simulate" link; the 3D ones are added by [`server.ts`](server.ts) (`withSimulate`), since `viewer3d.ts` belongs to the performance work.

```sh
bun server.ts serve        # serve only, no snapshots or zoo pictures: for tests on a spare port (PORT=8911)
bun check.ts BASE_URL      # includes the /live checks (CPU fallback, click, tap, pinch, GPU, ensemble, CPU = GPU)
GOLD_SLOT_GPU=1 ../../../tools/gold-slot bun record-live.ts [OUT.mp4] [BASE_URL]
```

- **Engine.** State per trefoil is 80 bytes (centre, quaternion, velocity, slow angular velocity, angular momentum, spin phase). With WebGPU the step is WGSL compute, with all `R` copies in one buffer; without it (no adapter, `?cpu=1`, a shader error) the same step runs in JS. Both use one integer hash for the noise, so the same state gives the same answer to float rounding: the check compares 100 steps (spec: 1.6e-3 of 183 in the state; placeholder: 1.8e-5 of 1.5). The motion is chaotic, so the two drift apart after a few hundred steps. The state stays on the GPU; one small read-back per frame (the displayed copy and the readouts) feeds the drawing. The CPU step computes each pair once (the GPU computes both orderings); it agrees with `dyn.py` as before.
- **Reference frame (tap a knot).** The camera rides the knot's rigid body: its centre and its full orientation, so its lobes and silhouette stand still on screen, and everything else orbits, turns and travels round it, at the usual viewing distance (the whole nucleus framed, the knot at the centre; drag and pinch work on top). In the spec model the synchronous spin R·R_z(ω_s t) is a *rigid turn of the shape* (SPEC §2, a gyrostat), so it is part of the frame and is locked; what keeps moving is the surface flow of the shared shader (stripes and lightness, driven by its own clock), like weather on the Earth you stand on. "show its own spin" leaves the synchronous turn out of the frame, so the knot is seen spinning (`&ownspin=1`). The pose is taken from the knot's rigid state (centre and quaternion, never from vertices) and low-passed with a 30 ms time constant; going in or out, or from one knot to another, is a 0.5 s blend (slerp) from wherever the camera is, so nothing jumps. The knots of `/live` are rigid, so no ripple or Kelvin wave can reach the camera; the check shows the camera steady at the highest noise. Selected knot: a bold ring round it (readable at phone size) and "frame: knot k (proton|neutron)" in the readout; the other knots' recent centres are drawn as faint trails in its frame when the picture is large (not at phone size). Release: tap the same knot, tap empty space, or "free camera". `?frame=k` opens in knot k's frame (`k` is the position in the trefoil list). **Kick** moved off the tap: **long-press a knot** (about 0.45 s, no movement; it works the same with a finger or a mouse, and needs no mode), the **"kick selected"** button for the reference knot, **"kick all"**, or shift-click.
- **Worker.** [`live.worker.js`](live.worker.js) owns the engine, the pacing, the relaxation and the cache load (WebGPU compute runs in the worker too). The main thread only draws the latest state it was sent and handles input; it never waits for physics. The placement as given is on screen from the first frame; the worker's answers (ready, model, progress, relaxed, state) swap in the rest, and a slow GPU or CPU step slows the simulation (the page then shows "N % of real time"), not the page. The CPU step keeps each worker turn near 10 ms, so kicks and sliders are answered at once. `?cache=0` acts as if there were no cached relaxed placement (a test switch). The page itself is `live.page.html`, read from disk at each request like the scripts, and the client tolerates a control the page lacks, so a service started before an edit cannot serve old HTML to new scripts. Remaining main-thread cost with a software GL (SwiftShader, as in headless tests) is the creation of the WebGL context, over a second, which only a canvas in the worker could move; a real GPU does it in about 8 ms.
- **Start: his placement, exactly.** Every nuclide starts from the paper's placement (the default architecture of `assemblies.json`, which is Module 02's seed blocks and the paper's own optimised shapes) or, where the paper has none, from the zoo search's shape (OURS), **not relaxed, in the browser or from a cache**, and the page says so. The reason (Binyamin, 2026-12-09): relaxing under the current draft model moved ⁴He far from his placement into a compact clump, which Module 02's static V favours and Module 04 rejects (M02 l.15–19). The readout says how far the state is from his placement (rms of the centres, centre of mass removed, and the mean turn of the slow orientation). **Interim tether** (SPEC §3.7, OURS, artistic, on by default; the "tether to his layout" box): V_tether = k_x/2 Σ|x − x⁰|² + k_r/2 Σ(3 − tr R⁰ᵀR), k_x = 3000 MeV/fm², k_r = 1000 MeV, per knot on its centre and orientation, so that the motion is jiggle and gears round his layout and the draft model's slide toward the clump is held. It pins the global position and orientation too (momentum is not conserved with it on). **Relaxing is an opt-in**: the box "relax under OURS draft model (not his layout)" (`?relax=1`) runs the nearest-minimum search in the worker (progress bar) and makes that state the layout the tether holds; un-ticking returns to his placement exactly.
- **Relax cache: superseded.** (RELAX_VERSION r2; the 175 files made under r1 stay in `data/live-relaxed` but are not served, so only the opt-in relaxation could use a cache entry, and none exists under r2.) The spec model's relaxed states were precomputed. That is the same for every visitor, so [`relax_cache.py`](relax_cache.py) computes it offline with `dyn.py quench` (damped dynamics, then L-BFGS, float64) and `server.ts` serves it at `/live/relaxed/<card>.json` (about 1 kB for ⁴He, 20 kB at A = 300; `{key, version, kinds, c, q, V_placement, V_quench, max_force, …}`). The page says where it started from: "relaxed by us (version, V, residual force; computed offline)", or "relaxed in your browser (a worker, N s)" when there is no entry, with a progress bar while it runs. The key is `RELAX_VERSION` (in `live.ts`; bump it when `dyn.py` changes the model) + source + the hash of the placement (the paper: `assemblies.json`; the zoo: that nuclide's `sha256_16` in `best.json`), so after a zoo round the server answers 404 for a changed shape until the script has refreshed it, and the worker relaxes that one itself. Refresh = run the script again (it resumes and skips current entries). **Batched:** many nuclides go through one tensor, padded to a common A per bucket (4, 6, 8 … 60), with the padded knots masked out of every pair term; the physics is `dyn.System.forces` with a per-nuclide kind list and a pair mask (`--check 3H,4He,6Li,7Li` compares the result with `dyn.quench`: V agrees to 1e-6 MeV, centres to 2e-3 fm). It runs float32 on CUDA or MPS, drops converged nuclides from the batch, and re-evaluates V and the residual in float64. A minimum that sits on a kink of the spin-axis term (the force has a jump there, as for many of the 90° pairs) never reaches zero force: such a nuclide stalls, is accepted, and keeps its true residual in the file (|F| ≲ 10 MeV/fm and |torque| ≈ 20 MeV for most of A ≥ 12). Two hosts at once: `--take 0,1 --of 3` on tosh and `--take 2 --of 3` on cake (MPS):

  ```sh
  # the zoo is gitignored, so send the shape files first (A <= 60 here), then run detached, niced
  tools/ilk-remote tosh --lane live-relax2 -- true && tools/ilk-remote cake --lane live-relax-cake -- true
  (cd proto/clebsch/wallchart/data/zoo && python3 -c "import json;print('best.json');[print('best/'+e['card_id']+'.json') for e in json.load(open('best.json'))['nuclides'] if e['A']<=60]" > /tmp/zoolist.txt
   rsync -a --files-from=/tmp/zoolist.txt ./ tosh:ilk-lanes/live-relax2/proto/clebsch/wallchart/data/zoo/ && rsync -a --files-from=/tmp/zoolist.txt ./ lila@cake:ilk-lanes/live-relax-cake/proto/clebsch/wallchart/data/zoo/)
  PYG='env DYN_DEVICE=cuda nice -n 10 uv run --no-project --index https://download.pytorch.org/whl/cu126 --index-strategy unsafe-best-match --with torch==2.7.1 --with numpy --with scipy python'
  PYC='env PATH=$HOME/.local/bin:$PATH DYN_DEVICE=mps PYTORCH_ENABLE_MPS_FALLBACK=1 nice -n 10 uv run --no-project --with torch --with numpy --with scipy python'
  tools/ilk-remote tosh --lane live-relax2 --detach -- sh -c "$PYG proto/clebsch/wallchart/relax_cache.py --amax 60 --take 0,1 --of 3 --budget 36000"
  tools/ilk-remote cake --lane live-relax-cake --detach -- sh -c "$PYC proto/clebsch/wallchart/relax_cache.py --amax 60 --take 2 --of 3 --work 2500 --budget 36000"
  tools/ilk-remote fetch tosh JOB --fetch proto/clebsch/wallchart/data/live-relaxed/   # and the same for cake
  ```

  **Rate.** One nuclide at a time (`dyn.quench`, float64, tosh's shared GTX 1080): about 100 s each for A ≤ 7 and 80–90 s at A ≈ 16–20. Batched: about 4–7 s per nuclide up to A = 12, 14–16 s at A ≈ 20, 22–37 s at A ≈ 24–28, and cake's MPS is as fast as the 1080 (4–30 s), so the two hosts together manage roughly one light nuclide every 2–4 s. Fitted as about 0.04·A² s per nuclide per host; the zoo's A ≤ 60 (519 nuclides) is then a matter of hours (about 4 h at the time of writing), the paper's 25 of minutes. The worker covers whatever is not there yet.
- **Drawing.** [`trefoilgl.client.js`](trefoilgl.client.js), the shared renderer ([Fast 3D](#fast-3d-the-shared-renderer)): one instanced draw call for the whole nucleus, written straight into `r.inst` each frame (no allocation), the flow colouring of SPEC §8 as the default and `?colour=kind` / the "colour" menu for copper and silver, HDR where there is a display for it (`?hdr=off` to refuse), and its governor: never above 120 Hz, down to a steady 12 fps; `/live` only supplies `frame(dt, quality)` and sizes the buffer with `quality.res`. The view follows the centre of the nucleus (a kick gives the assembly momentum). The spec model's synchronous spin is drawn by turning each knot at ω_s about its own axis; the shared stripes run with the flow, and a knot is lighter the faster its slow spin (`speed`). What the shared shader cannot show goes on a 2D overlay (the "spin marks" box): a dot on each knot, warm or cool by the sign of its slow spin about its own axis and sized by the rate, and a line between touching knots, green if they turn the same way and magenta if they counter-rotate. The earlier `/live` shader (beads sliding at the spin rate, a white mark, a warm/cool tint) is gone: it needed shader code, which the shared module's README does not invite changing. Flow colour, stripes and lightness are the shared module's, so what they mean is stated in its section.
- **Readouts.** Kinetic energy (the spec model also gives V in MeV), mean |ω|, and the **lockstep indicator** C = Σ ωᵢ·ωⱼ / Σ |ωᵢ||ωⱼ| over touching pairs (centres closer than 1.8 fm), smoothed over about 20 frames: +1 all turn the same way, −1 neighbours counter-rotate (gear-like), 0 no pattern. After a kick the whole assembly also turns, because angular momentum is conserved, so C drifts positive; the counter-rotation is the first moments (the plot shows both).
- **Ensemble.** "copies" runs 64, 256 or 1024 copies with different noise seeds and the same kicks; copy 0 is drawn. The plot shows the mean ± sd of C over the copies against time and a histogram of C now.
- **Models** (the "model" menu; the default is spec where it is cheap, else placeholder):
  - **SPEC draft 1** ([`dynamics/SPEC.md`](dynamics/SPEC.md)) is a port: gyrostat state (x, p, q, L), Module 02's pair potential over 18 stations × 3 spin phases, the soft wall (K_W = 2000), spin-axis torques, Coulomb, the optional gear friction, the Langevin bath, the kick (push Δp = MΔv n̂ and twist ΔL = I₃Δω e₃), and BAOAB with the exact gyrostat drift (h = 0.02 fm/c; the last kick of a step is merged with the first of the next). Units fm, c, MeV. **Checked against `dyn.py`**: V, F and torques of ⁴He and ⁷Li at jittered states, with and without friction, agree to 1e-4 (force) and 1e-3 (torque) MeV/fm; I₁, I₃, S and ω_s agree to 6 digits. **Two differences from SPEC.md draft 1, both from `dyn.py`, the newer text:** the Pauli stand-in κ = 1 in the like-pair coefficient and a friction shell of 2.0 (ρᵢⱼ), not 1.5. At the paper's placements the 90° pairs sit exactly on the kink of the spin-axis term (sign of e₃ᵢ·e₃ⱼ), so the tests start from a jittered copy. The placement is used as it is; the optional relaxation (above) is damped dynamics with the spin off, 60 fm/c, as `dyn.py quench`. The interim tether of §3.7 is on by default. The drawn frame is R·R_z(ω_s t): every knot turns at the synchronous rate (H4), ω_s = 0.414 c/fm. One second at speed 1 is 6 fm/c (300 steps). **Ours, not in SPEC.md:** the mapping of the sliders (noise s → T = 5s² MeV, with 2.42 MeV, the pocket bath of tex l.1611, near s = 0.7; damping d → γ = 0.04d c/fm; gears g → γ_gear = 25g; kick Δv = 0.05 c × strength, Δω = 0.05 c/fm × strength, random directions and twist sign), the relaxation at the start, and the stable-looking default of s = 0.35. With the sliders at zero noise and zero γ the model is velocity Verlet.
  - **placeholder-v0** (artistic, arbitrary units): a spring to the placement, a slip-friction contact (surfaces at the midpoint matched, so touching knots counter-rotate), damping, Langevin noise. `forces()` in [`live.sim.js`](live.sim.js) is the swappable part. It scales to the heaviest nuclei and 1024 copies.
- **Speed** (headless Chromium on gold, Vulkan, capped at 60 fps; 100% = 300 steps/s for spec, 200 for placeholder). spec, one copy: ⁴He, ¹²C, ¹⁶O, A = 40, 56, 120 all 60 fps at 100% (A = 64: 94%); A = 208: 51%. spec ensembles: ¹²C × 64 96%, × 256 33%; ¹⁶O × 256 21%, so keep ensembles of the spec model to ≤ 64 copies for light nuclei. placeholder: ¹⁶O × 1024 and A = 208 × 256 hold 60 fps at 3× speed. CPU fallback (software WebGL, so the frame rate is the rasteriser's; the simulation runs in the worker): spec ⁴He at 100%, ¹²C 90–93% (it was 68% before each pair was computed once), ¹⁶O 51%; the page picks spec on the CPU only up to A = 6. A WASM SIMD step was not built: the worker is no longer in the way of the page, and ¹²C is near real time without it. Not measured on a phone, Safari or Firefox.
- **Start-up on the main thread** ([`live-startup.ts`](live-startup.ts), headless Chromium on gold under gold-slot; first 7 s; "×4" = the page throttled to a 4× slower CPU). CPU engine with a real GL (`?cpu=1`), ⁴He, which relaxes at start: before the worker, ×4: 76 long tasks, 4445 ms in all, frames p95 67 ms; with the worker, ×4: no long task, p95 17 ms (and 1.3 s to the relaxed state, as before). ×1: before, 1 long task of 60 ms; now none. GPU engine, ⁴He to ⁵⁶Fe: no long tasks before and after at ×1; at ×4 before, ¹²C and ⁵⁶Fe had one long task each (54 and 57 ms), now none, except one of 51 ms on ⁴He. With the cache the relaxed state is there in 0.25 s (³He) instead of 2–3 s. With a software GL the one long task left is the creation of the WebGL context (1.1–1.3 s, as above); the check therefore measures the long tasks with real GL.
- **Not done:** HDR; the flow coupling of SPEC §3.5; the in-medium proton; `/live` in the static export.

## Held-out values

Reserved means holdout or lockbox, as [`judge.py`](../print/judge.py) splits them.

- In the `ba` and `residual` inks a reserved square is **hatched grey**, whatever it holds, and has no fit dot. Only dev squares are coloured. There is no option to reveal them. `residuals()` in [`data.ts`](data.ts) never returns a reserved residual, and `bun run custody` checks that these charts are byte-identical when every reserved B/A is scrambled.
- The nuclide pages show no measured mass, B/A, separation energy or plate value for a reserved cell. A dev cell's separation energy is also withheld when it involves a reserved neighbour.

What this does not cover:

- An A-axis plate is compared on the most-bound measured isobar of each A (the judge's projection). Which square that is depends on all the isobars, so a hatched or uncoloured column entry says that a reserved isobar is the most bound. That is an ordering, not a value. The custody test does not scramble these plates.
- The `colour` edition and other inks are unchanged: half-lives, decays, γ rays and drip lines are shown for every cell, and drip lines carry the sign of a separation energy. Papers list measured masses; the link on a reserved page says so.

## Snapshots

The server looks at the input files every `SNAP_MINUTES`. If any ink's SVG hash has changed, it writes a **set**: every ink as `snapshots/<YYYYMMDD-HHMMSS>-<ink>.svg` and `.png`, listed in `snapshots/index.json`.

- At most one set per `RENDER_GAP_MINUTES`; a change inside that window waits for a later check. The window survives restarts.
- The PNGs of a set are rendered by headless Chromium in one [`tools/gold-slot`](../../../tools/README.md#heavy-work-on-gold-toolsgold-slot) job, so there is one desktop notice per set. `colour` is natural size, the rest half size.
- After a set, old ones are pruned: the last `KEEP_SETS` stay, plus the first set of each day. Only files named in the index are removed, so crops and test screenshots stay.
- `bun run snap` writes a set at once, skipping the debounce but not the slot. Code changes need a service restart.

| Variable | Default |
|---|---|
| `HOST`, `PORT` | `127.0.0.1` (comma-separated list), `8793` |
| `SNAP_MINUTES`, `RENDER_GAP_MINUTES`, `KEEP_SETS` | `3`, `10`, `10` |
| `SNAP_PLATES` | `semf,ws4` (plates snapshotted and exported with the residual ink) |
| `KNOTS`, `SNAP_DIR`, `GLYPH_DIR`, `ZOO_DIR` | `data/knots.json`, `snapshots`, `glyphs`, `data/zoo` |
| `ZOO_GAP_MINUTES` | `15` (the service unit sets 30) |
| `CHROMIUM` | `/usr/bin/chromium` |

## Nucleus shapes (catalogue, not drawn)

[`data/shapes.json`](data/shapes.json), built by [`build_shapes.py`](build_shapes.py) and described in [the shapes README](data/README.md), collects shapes from cluster models and measured deformation. The chart does not draw it: see [Vortex knots](#vortex-knots).
