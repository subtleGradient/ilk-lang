---
id: task-nuclear-sim-engine
level: low
status: pending
blocked_by: ["task-nuclear-relativity"]
---

# Side quest (brain dump): a 3D physics simulator / game engine for nuclei, atoms and chemistry

User idea (2026-12-07), captured for a separate side-quest thread; the main nuclear orchestrator
does not work on it. Not attached to `task-nuclear-physics`. Break it into real tasks when that
thread starts.

## The idea

A 3D, game-engine-style simulator where you can see and poke nuclear physics, atoms and
chemistry. It is at once a development tool, a playground and a debugger for the theory work.

## Jobs to be done (unsorted)

- **Playground:** build a nucleus from blocks (α, d, t, h, n, p; Binyamin's architectures), drag
  clusters apart, watch it relax, break up or decay; same for electrons in atoms and atoms in
  molecules.
- **Debugger for the calculators:** load a real calculator run (M04/M05 cores, the anchor-Slater
  calculator, the α-gas solver) and inspect its geometry, densities, Σ wakes, orbitals, level
  scheme and convergence knobs (Euler grid, box size, basis) live. See *why* a number came out as
  it did, e.g. scale collapse, box-limited thresholds, aliasing grids.
- **Decay and cascade viewer:** step through real β/α/γ/n cascades with sourced branchings (ENSDF,
  IAEA decay_rads). Emitted particles drawn with their energies; a detector view with
  escape-peak artifacts.
- **Reactions:** collisions and capture (¹²C + n, the triple-α process), with timelines from
  attoseconds to years.
- **Atoms and chemistry:** electron shells, ionization, the atomic aftermath of nuclear decay
  (recoil, shake-off), then up to bonds and simple molecules.
- **Comparisons:** toggle between Binyamin's continuum picture, conventional models (shell model,
  Woods–Saxon, liquid drop) and measured data on the same object; show the gaps.
- **Teaching and storytelling:** a scene and camera system shared with the storyboard and
  Love-Island video side quests (see [task-nuclear-cards-stories](task-nuclear-cards-stories.md)
  and [task-nuclear-cards-stories-video](task-nuclear-cards-stories-video.md)).
- **Recording:** export scenes or replays to video and stills.
- **Scripting and API:** drive the engine from Python or agents; reproducible scenes from a
  committed scene file plus pinned data.

## Constraints and existing pieces

- **Must run on available hardware:** gold (M1 Air), cake (M4), tosh (i7 + GTX 1080). Web
  (three.js/WebGPU) is the cheapest start: three.js r160 is already vendored at
  `nuclear/cards/viz/vendor/`, with a geometry catalogue in `nuclear/cards/viz/catalog.js`, and the
  storyboard pages under `nuclear/cards/viz/stories/` already render 3D nuclei. A native engine or
  ILK kernels could come later for heavy compute.
- **Physics fidelity is labelled per object:** measured, computed (which code, which pin),
  schematic. Never present a cartoon as a result. Keep "not to scale" explicit.
- **Data is sourced from `nuclear/cards/data/` and the calculators' results;** never invent
  numbers.

## Open questions for that thread

- Web, native or both?
- How real does the physics need to be: replaying precomputed runs, or live solving?
- What scene file format?
- Which first slice gives the most value: a calculator debugger for M05 cores, or a decay
  playground?

Done when the side-quest thread replaces this brain dump with its own scoped task graph.
